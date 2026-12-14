# mxwashington/daisy-gemma4-e2b-sft-gguf

## Resumen

Daisy Gemma 4 E2B SFT es un ajuste fino por supervisión (SFT) del modelo google/gemma-4-E2B-it, publicado por el usuario mxwashington en Hugging Face. Se distribuye únicamente en formato GGUF (cuantización Q4_K_M) y está etiquetado explícitamente por su autor como artefacto de investigación, no como modelo listo para producción. Forma parte de un estudio de tres niveles sobre roleplay (270M, E2B y E4B), y su propósito es hacer inspeccionables las mejoras y regresiones introducidas por el ajuste fino.

El dato más relevante para evaluar el modelo es que, según la propia model card, el modelo base original (Stock google/gemma-4-E2B-it) superó a este ajuste en los casos emparejados observados: una media Sol de 57,74 frente a 53,29, con un delta de −3,83 puntos en 23 pares emparejados, cuatro flags de continuidad adicionales y más bucles de 4 gramos en la variante ajustada. El autor recomienda usar el modelo base como referencia real para despliegue en teléfono o edge.

El checkpoint tiene 4.628.569.635 parámetros según los metadatos del Hub, un repositorio de 3,4 GB y una licencia Apache 2.0. La conversión a GGUF se realizó desde el checkpoint aprobado con SHA-256 `5dec56c705f8d5cdde54a8ad22f260085e75914de4516f7c239e62997c259b58`, usando llama.cpp en el commit `88405c1afe4557e6e90e078650d94d61a3a568aa` (runtime b13171).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (verificado en pruebas de humo con llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (único formato publicado); matrices de importancia (imatrix) ajustadas solo con texto de entrenamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto únicamente); no se seleccionó formato de respaldo adicional |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint google/gemma-4-E2B-it. La model card no detalla la arquitectura interna más allá de la referencia al modelo base Gemma 4, ni especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El ajuste se orientó a roleplay conversacional, dentro de un estudio de tres niveles (270M, E2B y E4B) con brazos Stock y ajustados.

La innovación técnica documentada es la verificación de la cuantización: los GGUF se generaron con llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171) y se validaron con pruebas de humo en una GPU L4 con contexto de 8.192 y guarda de 1.024 tokens generados. Las ocho respuestas comprobadas por GGUF (dos diálogos cortos de dos turnos bajo cada sampler) terminaron con el token nativo EOT ID 106, sin fugas detectadas de pensamiento, protocolo ni `unused49`. La perplejidad del Q4_K_M fue de 40,3995 frente a 41,3527 del BF16 de referencia en el mismo slice privado de validación (cuatro fragmentos de 256 tokens), una variación de −2,31 %.

## Capacidades

- Generación de texto conversacional orientada a roleplay y diálogo multi-turno.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat; las pruebas se realizaron con razonamiento desactivado.
- Finalización controlada de turnos con token nativo EOT ID 106.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación de regresiones en SFT: el modelo sirve para comparar brazos ajustados frente al base en estudios controlados de roleplay, con la tabla de seis brazos ya publicada como referencia metodológica.
- Evaluación de cuantización GGUF: permite reproducir el pipeline de conversión y las pruebas de humo con llama.cpp b13171 en una L4, verificando perplejidad y finalización EOT.
- Reproducción de experimentos de roleplay: los 24 briefs independientes con cinco beats bloqueados y control fijo frente a adaptativo determinista acotado ofrecen un protocolo replicable.
- Docencia y formación en evaluación de modelos: útil como caso práctico de cómo un ajuste fino puede degradar el rendimiento respecto al base y cómo detectarlo con pares emparejados.
- Pruebas de integración con llama.cpp y Ollama: la model card documenta comandos verificados con `llama-server`, `llama-cli` y `ollama create` sobre la versión 0.40.22.
- Estudio de matrices de importancia: las imatrix se ajustaron solo con texto de entrenamiento, sin usar el pack de desarrollo bloqueado, lo que permite analizar su efecto en la cuantización.

## Benchmarks y rendimiento

Los datos disponibles son de la evaluación interna `eval_v2` del autor sobre BF16 (no GGUF), con 24 intercambios por modo (Adaptive / Fixed). Se reproduce el subconjunto relevante:

| Brazo | Bytes BF16 | Sol media (válidos) | Delta de calidad emparejado | Sol agency | Sol continuity |
|---|---:|---:|---:|---:|---:|
| 270M Stock | 536.223.056 | 31,10 | referencia | 1/20 (5,0 %) | 12/20 (60,0 %) |
| 270M Daisy E3 | 536.223.056 | 41,18 | +9,58 (19 pares) | 9/22 (40,9 %) | 19/22 (86,4 %) |
| E2B Stock | 10.246.621.918 | 57,74 | referencia | 2/23 (8,7 %) | 13/23 (56,5 %) |
| Daisy-E2B | 10.208.852.910 | 53,29 | −3,83 (23 pares) | 2/24 (8,3 %) | 18/24 (75,0 %) |
| E4B Stock | 15.992.595.884 | 67,22 | referencia | 3/23 (13,0 %) | 11/23 (47,8 %) |
| Daisy-E4B | 15.882.477.500 | 58,21 | −8,70 (23 pares) | 3/24 (12,5 %) | 19/24 (79,2 %) |

Otros indicadores del brazo Daisy-E2B: 24/24 intercambios completos en ambos modos, 0 cutoffs, 0 vacíos, 0 controles crudos o decodificados, 2 bucles de 4 gramos en ambos modos, agencia mecánica 5/6, longitud blanda 8/120 y 11/120, mediana de palabras 26,5 y 26,0, y 24/24 válidos en Sol. La perplejidad del GGUF Q4_K_M fue de 40,3995 frente a 41,3527 del BF16 (−2,31 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 3.416.114.432 bytes (unos 3,4 GB), por lo que la inferencia cabe en GPUs de consumo con al menos 4-6 GB de VRAM libre, aunque el autor no caracteriza memoria ni throughput.
- GPU verificada: NVIDIA L4 con contexto de 8.192 y guarda de 1.024 tokens generados.
- `-ngl 99` es opcional en entornos sin CUDA o en CPU; no se documentan latencia ni throughput.
- Despliegue: llama.cpp b13171 o posterior compatible, `llama-server` y `llama-cli`; importación en Ollama 0.40.22 mediante `Modelfile`.
- Sampler de paridad de evaluación: temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado. También se probó temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0.
- No se establece velocidad, consumo de memoria ni comportamiento fiable a largo plazo en dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Sol media | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Daisy Gemma 4 E2B SFT | 4.628.569.635 | 8.192 | 53,29 | Apache 2.0 | GGUF Q4_K_M |
| google/gemma-4-E2B-it (Stock) | no disponible (BF16 10,25 GB) | no disponible | 57,74 | no disponible | BF16 |
| Daisy-E4B | no disponible (BF16 15,88 GB) | 8.192 | 58,21 | Apache 2.0 | no disponible |
| 270M Daisy E3 | 536.223.056 | 8.192 | 41,18 | Apache 2.0 | no disponible |

El modelo base Stock supera a este ajuste en calidad media y el brazo E4B lo supera tanto en media como en tamaño. La comparación con modelos de la misma categoría fuera del estudio del autor no está disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente no listo para producción, con fallos esperables en estado de roleplay, seguimiento de instrucciones y agencia del jugador.
- El modelo base Stock rinde mejor en los casos emparejados: −3,83 puntos de media Sol, cuatro flags de continuidad más y más bucles de 4 gramos.
- Solo se publica GGUF Q4_K_M en texto; no hay formato de respaldo ni pesos BF16 en el repositorio.
- Las pruebas de humo son comprobaciones de cordura (8 respuestas por GGUF), no nuevas puntuaciones Sol ni garantías sobre prompts arbitrarios.
- La perplejidad se calcula sobre un slice privado de validación de cuatro fragmentos de 256 tokens; es un diagnóstico direccional, no una puntuación de roleplay en held-out.
- Las matrices de importancia se ajustaron solo con texto de entrenamiento; no se incluyen dataset, trazas ni matrices.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigación y las regresiones documentadas desaconsejan su uso en producción.
- El autor recomienda el modelo base como referencia real para despliegue en teléfono o edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwashington/daisy-gemma4-e2b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp (commit `88405c1afe4557e6e90e078650d94d61a3a568aa`, runtime b13171)
