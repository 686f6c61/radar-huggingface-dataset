# GreenPT/metis-hybrid-9b

## Resumen

Metis Hybrid 9B es un adaptador LoRA de rango 16 construido sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por GreenPT. No se trata de un modelo de lenguaje convencional, sino de un sistema híbrido que combina el backbone congelado de Qwen3.5-9B con una cabeza de decisión de tipo pointer (32,3 millones de parámetros entrenables en total) y un calibrador por entrada, orientado a responder peticiones del protocolo TypeSafe Jev `/v1/systemone` con probabilidades calibradas. El modelo resuelve el problema de obtener decisiones discretas con confianza fiable (choice, noul, score) sin renunciar a las capacidades de chat del modelo original.

La arquitectura mantiene un único tronco con dos cabezas: la cabeza de decisión produce respuestas en el formato exacto de Jev con latencia mediana de unos 61 ms en una H200, mientras que el modelo de lenguaje puede explicar la decisión en modo `both` o funcionar como chat normal en modo `text`. El repositorio incluye el código de carga (`integrated_decisions_v2/`) y un script de servidor, por lo que es autocontenido.

Es relevante ahora porque propone un patrón poco habitual: separar la decisión calibrada de la generación explicativa sobre el mismo KV cache, con calibración por petición y un suelo de verdadero/falso que respeta la regla de conteo de JevBench v1.6. Frente a su predecesor de 4B, mejora en conjuntos held-out (76,4 % frente a 72,1 %) manteniendo la misma latencia de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5-9B congelado) + adaptador LoRA rango 16 + cabeza de decisión pointer + calibrador por entrada |
| Parametros totales | 9B (backbone) + 32,3M entrenables (LoRA, filas de tokens especiales y cabeza pointer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; se documentan prompts de 82k tokens ejecutados con éxito |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-see-card (consultar la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), calibrador en `calibrator.pt` |

## Arquitectura y entrenamiento

El sistema emplea un único tronco con dos cabezas sobre Qwen3.5-9B congelado. El prompt se renderiza con la plantilla de chat propia de Qwen con el modo de razonamiento desactivado, y el turno del asistente comienza con un token `<decide>`. Una cabeza pointer compara el estado oculto en `<decide>` con el estado oculto al final de cada línea de opción, lo que permite un número arbitrario de opciones y hace que el orden de estas no importe. La capa de salida del modelo base está desacoplada (LM head separada); los tres tokens especiales añadidos reciben filas de salida a cero y se suprimen en generación, de modo que el modelo nunca los emite.

El entrenamiento siguió exactamente la receta de GreenPT/metis-hybrid-4b (ronda 2), con los mismos datos e hiperparámetros, salvo que las respuestas de chat-replay fueron escritas por el propio Qwen3.5-9B. La calibración se realiza por entrada: la temperatura softmax se fija por petición a partir de la salida de la cabeza (entropía, margen, número de opciones, longitud del prompt, tipo de pregunta) y 32 componentes del estado oculto en `<decide>`, mediante `log T(x) = w·φ(x) + b`. El calibrador se ajustó sobre tareas académicas held-out y in-domain que el tronco no vio durante el entrenamiento, nunca sobre JevBench, y el argmax de la respuesta nunca cambia. Se añade además un suelo de verdadero/falso: una respuesta `noul` calibrada que se inclina hacia un lado se desplaza a 0,8 o 0,2 para cumplir la regla de conteo de JevBench v1.6.

## Capacidades

- Respuesta a peticiones TypeSafe Jev `/v1/systemone` con probabilidades calibradas en tres tipos de pregunta: `choice`, `noul` y `score`.
- Modo `decision` (por defecto): una pasada sobre el prompt más la cabeza de decisión, devuelve la forma exacta de respuesta de Jev con `output_tokens: 0`.
- Modo `both`: la cabeza decide, la decisión se escribe en el contexto y el modelo la explica reutilizando el mismo KV cache, devolviendo la respuesta de Jev más un campo `explanation`.
- Modo `text`: funcionamiento como modelo de lenguaje convencional, devolviendo `{"type", "text"}` por pregunta.
- Chat ordinario mediante `/v1/chat`; con `use_adapter=false` se ejecuta el backbone sin modificar.
- Soporte de estado compartido entre varias preguntas (texto o un objeto JSON).
- Probabilidades indexadas por el conjunto exacto de etiquetas, sumando 1 con tolerancia de 1e-3.
- Procesamiento de prompts largos: se documentan entradas de 82k tokens.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de decisiones con confianza: el modo `decision` devuelve la etiqueta elegida junto con su probabilidad y un nivel de confianza, lo que permite derivar a revisión humana las peticiones con confianza baja en lugar de aceptarlas a ciegas.
- Sistemas de clasificación sensible al coste: la cabeza pointer admite cualquier número de opciones y es indiferente al orden, útil para taxonomías de etiquetas que cambian con frecuencia sin reentrenar el modelo.
- Auditoría de decisiones automatizadas: el modo `both` genera una explicación en lenguaje natural anclada a la decisión registrada (`<decision> ... </decision>`), lo que facilita trazas explicables en entornos regulados.
- Moderación y filtrado con umbral explícito: el suelo de verdadero/falso sobre preguntas `noul` permite fijar umbrales operativos (0,8 / 0,2) y contar aciertos con la regla v1.6 de JevBench.
- Evaluación de calibración en pipelines de investigación: el calibrador por entrada y el error de calibración (ECE) reportado permiten medir la brecha entre confianza declarada y precisión real en tareas académicas held-out.
- Asistentes conversacionales con derivación a decisión estructurada: el modo `text` sirve como chat normal y el modo `decision` como paso previo de clasificación, compartiendo el mismo despliegue y tronco.
- Procesamiento de documentos largos: con prompts de hasta 82k tokens ejecutados, puede evaluar políticas o contratos extensos y emitir una decisión calibrada sobre ellos.

## Benchmarks y rendimiento

Resultados tal como se sirven (calibrador más suelo de verdadero/falso), frente al modelo de 4B de la ronda 2. JevBench y el conjunto dev generado no se usaron en entrenamiento; in-domain y held-out son validación cruzada de 5 pliegues.

| Conjunto de evaluacion | Items | Precision 4B | Precision (este) | ECE 4B | ECE (este) |
|---|---|---|---|---|---|
| JevBench hard (publico) | 111 | 70,3 % | 70,3 % | 0,099 | 0,101 |
| JevBench original | 72 | 95,8 % | 87,5 % | 0,051 | 0,084 |
| JevBench easy | 48 | 100,0 % | 100,0 % | 0,007 | 0,013 |
| Dev generado (construido por codigo) | 900 | 81,6 % | 83,2 % | 0,146 | 0,125 |
| In-domain (13 tareas publicas) | 4.000 | 88,6 % | 90,7 % | 0,004 | 0,013 |
| Held-out: PIQA, ANLI, WinoGrande | 3.000 | 72,1 % | 76,4 % | 0,036 | 0,030 |

Desglose de JevBench hard por familia (aciertos sobre items): adversarial 6/6, routing_hard 5/5, trap 8/8, multi_hop 15/18, probability 8/10, ambiguous 5/7, tradeoff 4/6, long_policy 12/19, judge_hard 10/17, temporal_numeric 5/15.

En el tablero antiguo JevBench v1.4.2.2, que puntuó todos los sistemas sobre los mismos 231 items públicos, el 81,8 % de este modelo lo situaría en el puesto 32 de 96; el mejor sistema Qwen3.5-9B de ese tablero alcanza el 79,7 %. En el tablero actual (v1.6.1) los items sellados no pueden ejecutarse aquí, por lo que su Intelligence es una estimación entre 38,7 y 56,9 (valor medio 47,8), lo que lo situaría entre el puesto 1 y el 7 en Intelligence entre los 7 sistemas clasificados.

Latencia mediana en H200: 61 ms por pregunta en modo `decision` (300 filas de evaluación, en serie); aproximadamente 4,3 s por petición en modo `both` y 3,7 s en modo `text` sobre las seis peticiones de demostración (hasta 200 tokens nuevos por respuesta). Prompts de 82k tokens: 14 s con un pico de 32 GB en H200.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB en el repositorio; el backbone Qwen3.5-9B debe descargarse por separado.
- VRAM estimada: no disponible de forma explícita. Como referencia, un backbone de 9B en precisión de 16 bits requiere del orden de 18 GB solo para pesos, más el KV cache; no se documentan cifras por cuantización.
- Pico medido: 32 GB en una H200 con prompts de 82k tokens.
- GPU recomendadas: H200 según las mediciones publicadas; A100 y H100 son opciones razonables para el mismo backbone, aunque no se documentan latencias en ellas.
- No se confirma que quepa en GPU de consumo; no disponible.
- Opciones de despliegue: el repositorio incluye código de carga (`integrated_decisions_v2/`) y un script de servidor; se sirve mediante endpoints `/v1/systemone` y `/v1/chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: no disponible; solo se publican latencias medianas por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench hard | Held-out (PIQA/ANLI/WinoGrande) | ECE hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Metis Hybrid 9B (este) | 9B + 32,3M entrenables | no disponible (82k probados) | 70,3 % | 76,4 % | 0,101 | other / mixed-see-card | Hugging Face (PEFT) |
| GreenPT/metis-hybrid-4b | 4B + adaptador | no disponible | 70,3 % | 72,1 % | 0,099 | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B (backbone) | 9B | no disponible | no disponible (79,7 % en el mejor sistema Qwen3.5-9B del tablero v1.4.2.2) | no disponible | no disponible | no disponible | Hugging Face |

El modelo de 4B comparte receta, datos e hiperparámetros con este; la diferencia principal es el backbone y que las respuestas de chat-replay las generó Qwen3.5-9B. En los 231 items públicos, este modelo acierta en solitario 9 items y el 4B en solitario 15 (McNemar exacto, p = 0,307), diferencia no significativa.

## Limitaciones y advertencias

- La licencia es `other` con nombre `mixed-see-card`; es imprescindible revisar la model card y los términos del modelo base Qwen3.5-9B antes de cualquier uso comercial.
- El modelo está especializado en el protocolo Jev; fuera de ese formato su comportamiento es el del backbone sin adaptar.
- El calibrador se ajustó sobre conjuntos in-domain y held-out concretos; su calibración puede degradarse en dominios alejados de esas tareas (el ECE in-domain sube de 0,004 en el 4B a 0,013 en este modelo).
- En JevBench original el rendimiento cae respecto al 4B (87,5 % frente a 95,8 %) y el ECE empeora (0,084 frente a 0,051).
- La familia temporal_numeric es claramente débil (5/15) y long_policy y judge_hard quedan por debajo del 65 %.
- El suelo de verdadero/falso altera las probabilidades `noul` para cumplir la regla v1.6; para obtener probabilidades sin ese ajuste hay que pasar una `temperature` explícita.
- En el tablero actual v1.6.1 los items sellados no pudieron ejecutarse, por lo que la puntuación de Intelligence es una estimación con un intervalo amplio (38,7–56,9).
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe; no disponible.
- Riesgo de alucinación en el modo `text` y en las explicaciones del modo `both`: son generación libre del backbone, no la decisión calibrada.
- El repositorio tiene 25 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Predecesor con la misma receta: https://huggingface.co/GreenPT/metis-hybrid-4b
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
