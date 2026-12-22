# Davizig10jojo/qwen2.5-0.5b-merge-v5v6-7030

## Resumen

`qwen2.5-0.5b-merge-v5v6-7030` es un modelo de lenguaje de 494 millones de parametros derivado de Qwen2.5-0.5B, publicado por el usuario Davizig10jojo. Se trata de un merge lineal de pesos (no un entrenamiento nuevo) que combina el 70 % de los pesos de `qwen2.5-0.5b-sft-v6` con el 30 % de `qwen2.5-0.5b-sft-v5`, ambos a su vez derivados de un checkpoint base con preentrenamiento continuado (CPT) en portugues de aproximadamente 209 millones de tokens y ajuste supervisado (SFT) en portugues de Brasil.

El objetivo del merge es corregir un fallo de bucle degenerado en generacion greedy que presentaba la version v6 en ciertas consultas factuales, manteniendo las mejoras de v6 en saludos y respuestas culinarias. El modelo esta disenado para ejecutarse en dispositivos moviles modestos, como un Moto G34 5G con 4 GB de RAM, mediante el runtime PocketPal con cuantizacion GGUF Q4_K_M.

Es un candidato experimental de un autor individual, no un modelo de produccion: la propia model card lo describe como "candidato experimental para teste no aparelho, nao substituto declarado do v6". Su relevancia radica en documentar un caso de merge de pesos con verificacion empirica acotada (26 sondas en fp32 y 13 en GGUF) para un caso de uso muy concreto: asistente conversacional en portugues de Brasil en hardware de gama baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen2 (derivado de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado, ~398 MB); pesos fp32 en la raiz del repo |
| Idiomas soportados | Portugues (pt), con foco en portugues de Brasil |
| Licencia | other (uso personal/gratuito; hereda CC-BY-NC-4.0 de Canarim en los datos de entrenamiento) |
| Formato de pesos | safetensors (fp32) y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B, un transformer decoder-only denso con atencion causal estandar y tokenizador Qwen2.5. Sobre ese checkpoint se aplico un CPT en portugues de aproximadamente 209 millones de tokens (`qwen2.5-0.5b-cpt-shard-4`), seguido de dos rondas de SFT independientes en portugues de Brasil (v5 y v6) con formato de conversacion ChatML.

El modelo final no incorpora ningun entrenamiento adicional: es un merge lineal de pesos con ponderacion 70/30 entre v6 y v5, realizado localmente el 21 de diciembre de 2026. La hipotesis del autor es que v6 mejoro el comportamiento en saludos y en respuestas sobre "bolo" pero introdujo un bucle de lista en generacion greedy al responder sobre "feijoada", mientras que v5 no presentaba ese bucle. Una variante 50/50 fue descartada por regresiones (bucle nuevo en "festa junina", perdida de espejamiento de saludos y mediana de longitud mayor). No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

Las fuentes de datos de entrenamiento heredadas de v5 y v6 incluyen Gigaverbo v3 (Apache-2.0), Canarim (CC-BY-NC-4.0), wiki_chat_pt, Dolci/Aya, destilacion propia filtrada, ejemplos escritos a mano, destilacion via NVIDIA NIM y blazerrouter con profesores Qwen/Inkling, y traduccion EN→PT-BR mediante un profesor NIM. No se especifican hiperparametros de SFT, numero exacto de ejemplos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil con plantilla ChatML/Qwen2.5.
- Mantenimiento de contexto multi-turno en conversaciones cortas: la verificacion local reporta que recuerda nombre y ciudad del usuario.
- Respuestas factuales basicas: capitales y aritmetica sencilla ("conta") se reportan correctas en las sondas.
- Espejamiento de saludos ("Bom dia", "Boa tarde") en fp32; el espejamiento de "Boa noite" se pierde en fp32 y el de saludos en general se pierde en GGUF greedy.
- Generacion de recetas y contenido culinario simple ("bolo de chocolate completo").
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al portugues; no hay evidencia de rendimiento en castellano u otros idiomas.

## Casos de uso

- Asistente conversacional offline en movil de gama baja: el modelo cabe en ~398 MB en GGUF Q4_K_M y esta pensado para ejecutarse en PocketPal sobre un Moto G34 5G con 4 GB de RAM, gestionando conversaciones multi-turno con system prompt en portugues y stop strings `<|im_end|>` y `<|endoftext|>`.
- Chat de acompanamiento en portugues de Brasil con presupuesto de memoria minimo: util en escenarios sin conectividad donde se requiere un asistente que recuerde datos basicos del usuario dentro de la sesion (nombre, ciudad).
- Generacion de recetas y contenido culinario domestico: la verificacion local muestra respuestas completas para "bolo de chocolate" y, con la formulacion "O que e feijoada?", terminacion limpia en greedy.
- Prototipado de pipelines de SFT y merge de pesos: sirve como caso reproducible de merge lineal 70/30 con evaluacion por sondas, util para investigadores que quieran estudiar regresiones por merge en modelos sub-1B.
- Evaluacion de tecnicas anti-bucle en decodificacion: el modelo documenta explicitamente el efecto de temperatura ~0,6, top_p 0,95, top_k 30, repeat penalty ~1,15 y limite de N Predict (~200) como mitigacion de bucles de lista, lo que lo hace util como banco de pruebas de parametros de muestreo.
- Base para experimentos de CPT/SFT en portugues: al estar construido sobre un checkpoint con CPT en portugues de ~209M tokens, puede servir de punto de partida para ajustes adicionales en ese idioma, siempre respetando las restricciones de licencia no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una verificacion local con sondas, no un benchmark estandarizado:

| Prueba | Resultado reportado |
|---|---|
| Bateria de 26 sondas en fp32 | 25/26 generaciones terminaron limpias (v6: 24/26) |
| Mediana de tokens por respuesta en sondas comparables | 18 tokens (v6: 16; v5: 18) |
| Bateria en llama-cli con GGUF Q4_K_M | 13/13 generaciones terminaron limpias (v6: 12/12) |
| "O que e feijoada?" en fp32 greedy | Termina limpio (v6 entraba en bucle) |
| "o que nao pode faltar na feijoada?" en fp32 greedy | Sigue entrando en bucle, igual que v6 |
| "Boa noite" en fp32 | Pierde el espejamiento (Bom dia/Boa tarde lo mantienen) |
| Conocimiento factual de cultura y vida cotidiana | Debil, igual que v6 |

El propio autor advierte que la muestra de sondas es pequena y no constituye un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: ~400 MB en GGUF Q4_K_M; aproximadamente 2 GB en fp32 (494M parametros a 4 bytes por peso).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4 GB o mas es suficiente, y el modelo esta pensado para CPU en movil.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) con margen amplio; tambien en CPU y en moviles con 4 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`) y PocketPal con GGUF Q4_K_M; los pesos safetensors en fp32 permiten otros runtimes compatibles con Qwen2, aunque no se documentan configuraciones para vLLM, TGI, Ollama ni transformers.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de generacion ni tokens por segundo.
- Nota operativa del autor: antes de cambiar de modelo en PocketPal hay que descargar el actual (Unload) para no agotar la RAM, y comenzar una conversacion nueva tras cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-merge-v5v6-7030 | 494M | No disponible | pt | other (uso personal/gratuito) | Hugging Face, safetensors fp32 + GGUF Q4_K_M |
| Qwen2.5-0.5B (base oficial) | ~494M | No disponible en esta ficha | Multilingue (incluye portugues) | Apache-2.0 (segun el modelo original de Qwen) | Hugging Face, safetensors y GGUF |
| qwen2.5-0.5b-sft-v6 (modelo de origen) | ~494M | No disponible | pt | other | Hugging Face, mismo autor |
| qwen2.5-0.5b-sft-v5 (modelo de origen) | ~494M | No disponible | pt | other | Hugging Face, mismo autor |

La comparativa se limita a los modelos de la misma familia y autor, ya que la informacion disponible no incluye resultados de benchmarks que permitan contrastar con alternativas de otros desarrolladores. Frente a Qwen2.5-0.5B oficial, este merge anade CPT y SFT en portugues de Brasil, pero pierde la licencia Apache-2.0 al heredar restricciones no comerciales de los datos de entrenamiento.

## Limitaciones y advertencias

- Modelo experimental de autor individual: la model card lo declara candidato de prueba, no sustituto del v6, y con verificacion basada en 26 sondas en fp32 y 13 en GGUF, sin benchmark estandarizado.
- Bucles de generacion: persiste un bucle de lista en greedy para la formulacion "o que nao pode faltar na feijoada?" en fp32, igual que en v6. El autor recomienda limitar N Predict (~200) y usar repeat penalty ~1,15 como mitigacion.
- Perdida de espejamiento de saludos: "Boa noite" no se espeja en fp32 y el espejamiento de saludos se pierde en GGUF greedy.
- Conocimiento factual debil: cultura general y vida cotidiana siguen siendo flojos, con deslices factuales puntuales (por ejemplo, en capitales) tambien presentes en v6.
- Restricciones de licencia: la licencia es "other" y los datos de entrenamiento incluyen Canarim bajo CC-BY-NC-4.0, por lo que el uso comercial no esta permitido; el autor lo restringe a uso personal/gratuito.
- Cobertura idiomatica: solo portugues (con foco en portugues de Brasil); no hay evidencia de calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada: no se especifica en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinacion: inherente a un modelo de 494M parametros con SFT acotado; el autor reporta explicitamente debilidad en conocimiento factual.
- Despliegue en movil: requiere descargar el modelo anterior antes de cargar el nuevo para evitar agotar la RAM, y reiniciar la conversacion tras la carga.

## Enlaces

- Hugging Face: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-merge-v5v6-7030
- Modelo de origen v6: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v6
- Modelo de origen v5: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-sft-v5
- Checkpoint base con CPT en portugues: https://huggingface.co/Davizig10jojo/qwen2.5-0.5b-cpt-shard-4
