# GreenPT/metis-hybrid-27b

## Resumen

Metis Hybrid 27B es un adaptador LoRA (rango 16) desarrollado por GreenPT sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo de lenguaje al uso: su proposito principal es responder a peticiones del protocolo TypeSafe Jev `/v1/systemone` con probabilidades calibradas, explicar sus decisiones bajo demanda y, al mismo tiempo, seguir funcionando como un modelo de chat convencional. El autor puede elegir por peticion que parte del sistema se ejecuta.

El sistema combina un tronco congelado (Qwen3.8-27B) con dos cabezas: una cabeza de puntero (pointer head) para la decision y el cabezal LM original para generacion de texto. En total entrena 83,7 millones de parametros, incluyendo el adaptador LoRA, tres filas de tokens especiales y la cabeza de decision. Incluye ademas un calibrador por entrada (`calibrator.pt`) que ajusta la temperatura del softmax segun caracteristicas de la peticion.

Su relevancia radica en que aborda el problema de la calibracion de confianza en modelos de decision: no solo acierta mas que su predecesor de 4B (78,4% frente a 70,3% en JevBench hard), sino que reduce el error de calibracion (ECE) y mejora sustancialmente en conjuntos held-out como PIQA, ANLI y WinoGrande (82,9% frente a 72,1%). Todo ello manteniendo latencias de decision de ~122 ms en H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B congelado) + adaptador LoRA rango 16 + cabeza de puntero (pointer head) + calibrador por entrada |
| Parametros totales | 27B (modelo base) + 83,7M entrenables (LoRA + cabeza + tokens especiales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | soporta prompts de hasta 82k tokens (probado en H200) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-see-card (consultar model card) |
| Formato de pesos | safetensors (adaptador PEFT), `calibrator.pt` |
| Libreria | peft |
| Tamano del repo | 0,3 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas | 29 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura se basa en un unico tronco (Qwen3.8-27B congelado) con dos cabezas. El prompt se renderiza con la plantilla de chat propia de Qwen con el modo thinking desactivado. El turno del asistente comienza con un token `<decide>`. Una cabeza de puntero compara el estado oculto en `<decide>` con el estado oculto al final de cada linea de opcion, lo que permite manejar cualquier numero de opciones sin que el orden importe.

El entrenamiento siguio exactamente la receta de GreenPT/metis-hybrid-4b (ronda 2), con los mismos datos e hiperparametros, salvo que las respuestas de chat-replay fueron escritas por el propio Qwen3.8-27B. Se anaden tres filas de tokens especiales entrenadas. La capa de salida no esta atada (untied): Qwen3.8-27B tiene un cabezal LM separado, y los tres tokens anadidos reciben filas de salida a cero y se suprimen en generacion, de modo que el modelo nunca los emite. El calibrador por entrada ajusta la temperatura del softmax por peticion a partir de la entropia, el margen, el numero de opciones, la longitud del prompt, el tipo de pregunta y 32 componentes del estado oculto en `<decide>`, mediante `log T(x) = w·φ(x) + b`. Se ajusto sobre tareas academicas held-out e in-domain que el tronco no entreno, nunca sobre JevBench. El argmax de la respuesta nunca cambia. Ademas, se aplica un suelo de verdadero/falso: una respuesta `noul` calibrada que se inclina hacia un lado se desplaza a 0,8 o 0,2 para cumplir la regla v1.6 de JevBench.

## Capacidades

- Respuesta a peticiones TypeSafe Jev `/v1/systemone` con probabilidades calibradas y sumadas a 1 (tolerancia 1e-3).
- Tres modos de operacion por peticion: `decision` (solo cabeza de decision, ~122 ms), `both` (decision + explicacion en el mismo KV cache, ~7,7 s) y `text` (solo modelo de lenguaje, ~7,3 s).
- Tipos de pregunta soportados: `choice` (etiquetas con descripcion o lista de etiquetas), `noul` (probabilidad de verdadero) y `score` (lista ordenada de niveles, devuelve nivel esperado y distribucion).
- Explicacion de decisiones bajo demanda en modo `both`, anadiendo el registro `<decision> ... </decision>` tras `<decide>`.
- Funcionamiento como modelo de chat convencional mediante `/v1/chat`; con `use_adapter=false` se ejecuta el tronco sin modificar.
- Capacidad de manejar multiples preguntas que comparten un mismo `state` (texto o JSON).
- Procesamiento de prompts largos (hasta 82k tokens probados).
- No se mencionan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion con confianza calibrada en produccion: el modo `decision` devuelve etiquetas con probabilidades que suman 1 y un ECE bajo (0,093 en JevBench hard), lo que permite umbralizar decisiones automaticas de forma fiable.
- Enrutamiento de consultas (routing): el tipo `choice` con etiquetas descriptivas permite dirigir peticiones a distintos servicios o colas segun la opcion mas probable, con latencia de ~122 ms por pregunta en H200.
- Evaluacion de afirmaciones verdadero/falso: el tipo `noul` con suelo de calibracion a 0,8/0,2 es adecuado para moderacion o verificacion de hechos donde se requiere una decision binaria con confianza declarada.
- Puntuacion ordinal (score): util para encuestas, evaluacion de calidad o priorizacion de tickets, devolviendo el nivel esperado y la distribucion completa sobre los niveles.
- Asistentes que explican sus decisiones: el modo `both` genera la decision y una explicacion en el mismo KV cache, apropiado para sistemas auditables donde se requiere justificar cada clasificacion.
- Chat general sobre el mismo despliegue: el modo `text` y `/v1/chat` permiten reutilizar el mismo modelo base para conversacion ordinaria sin cambiar de infraestructura.
- Procesamiento de documentos largos: con prompts de hasta 82k tokens, puede evaluar politicas extensas o contratos y responder preguntas de decision sobre ellos.

## Benchmarks y rendimiento

Resultados publicados por el autor (calibrador + suelo, frente al modelo de 4B de la ronda 2). JevBench y el dev set generado nunca se entrenaron; in-domain y held-out son validacion cruzada de 5 pliegues.

| Conjunto de evaluacion | Items | Precision 4B | Precision (este) | ECE 4B | ECE (este) |
|---|---|---|---|---|---|
| JevBench hard (publico) | 111 | 70,3% | 78,4% | 0,099 | 0,093 |
| JevBench original | 72 | 95,8% | 97,2% | 0,051 | 0,004 |
| JevBench easy | 48 | 100,0% | 100,0% | 0,007 | 0,001 |
| Dev generado (code-built) | 900 | 81,6% | 88,9% | 0,146 | 0,143 |
| In-domain (13 tareas publicas) | 4.000 | 88,6% | 91,4% | 0,004 | 0,008 |
| Held-out: PIQA, ANLI, WinoGrande | 3.000 | 72,1% | 82,9% | 0,036 | 0,023 |

Otros datos del autor:

| Metrica | 4B (Qwen3.5-4B) | Este modelo |
|---|---|---|
| JevBench publico, aciertos de 231 | 195 | 205 |
| · hard 111 / original 72 / easy 48 | 78 / 69 / 48 | 87 / 70 / 48 |
| JevBench hard, respuestas verdadero/falso correctas (regla v1.6) | 0,71 | 0,84 |
| Latencia de decision, mediana (H200) | 61 ms | 122 ms |

Desglose de JevBench hard por familia (aciertos): adversarial 6/6, ambiguous 7/7, probability 10/10, routing_hard 5/5, trap 8/8, tradeoff 5/6, long_policy 15/19, multi_hop 13/18, judge_hard 12/17, temporal_numeric 6/15.

En el tablero antiguo JevBench v1.4.2.2 (231 items publicos), el 88,7% de este modelo lo situaria en el puesto 9 de 96; el mejor sistema Qwen3.8-27B alli tiene 87,0%. En el tablero actual (v1.6.1) los items sellados no pueden ejecutarse aqui, por lo que su Intelligence es una estimacion entre 46,1 y 69,9 (valor medio 58,0).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 27B parametros, por lo que en precision completa requiere del orden de 54 GB solo para pesos, mas KV cache.
- GPU recomendadas: H200 (usada por el autor para las mediciones); para 27B en BF16 se necesitan GPUs de 80 GB (A100/H100) o multiples GPUs.
- Cabe en GPU consumer: no disponible en la informacion; un 27B en cuantizacion agresiva podria caber en GPUs de 24 GB, pero no se confirma ni se documentan cuantizaciones.
- Opciones de despliegue: el repositorio incluye el codigo de carga (`integrated_decisions_v2/`) y un script de servidor que expone `/v1/systemone` y `/v1/chat`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decision ~122 ms mediana por pregunta (300 filas de evaluacion en serie, H200); modo `both` ~7,7 s por peticion; modo `text` ~7,3 s por peticion (hasta 200 tokens nuevos por respuesta, seis peticiones de showcase). Prompts de 82k tokens: 23 s y 71 GB de pico en H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench hard | Held-out (PIQA/ANLI/WinoGrande) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metis Hybrid 27B (este) | 27B + 83,7M entrenables | 82k tokens probados | 78,4% | 82,9% | other / mixed-see-card | Hugging Face (29 descargas) |
| GreenPT/metis-hybrid-4b | 4B + adaptador | no disponible | 70,3% | 72,1% | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros sistemas comparables en la informacion proporcionada; el autor solo compara contra su propio modelo de 4B y contra el tablero JevBench.

## Limitaciones y advertencias

- El modelo esta especializado en el protocolo Jev `/v1/systemone`; fuera de ese formato su utilidad como clasificador calibrado no esta documentada.
- El calibrador se ajusto sobre tareas academicas held-out e in-domain; su generalizacion a dominios muy distintos no esta garantizada.
- El suelo de verdadero/falso altera las probabilidades de las respuestas `noul` (las desplaza a 0,8 o 0,2); para obtener la probabilidad sin ese ajuste hay que pasar una `temperature` explicita.
- En el tablero JevBench v1.6.1 los items sellados no se pudieron ejecutar, por lo que la puntuacion Intelligence es una estimacion (46,1-69,9), no una medida directa.
- La licencia es `other` con nombre `mixed-see-card`; es imprescindible revisar la model card completa antes de cualquier uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de idioma en la informacion disponible.
- El repositorio es pequeno (0,3 GB) porque contiene solo el adaptador y el calibrador; requiere descargar el modelo base Qwen3.8-27B por separado.
- El modelo tiene muy poca traccion (29 descargas, 1 like), lo que limita la validacion independiente de sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo predecesor (receta de referencia): https://huggingface.co/GreenPT/metis-hybrid-4b
