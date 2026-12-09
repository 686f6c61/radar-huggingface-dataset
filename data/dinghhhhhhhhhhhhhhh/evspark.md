# dinghhhhhhhhhhhhhhh/EvSpark

## Resumen

EvSpark es un conjunto de checkpoints "drafter" para decodificación especulativa sin pérdida sobre Evo2, el modelo fundacional de ADN desarrollado por el Arc Institute. No es un modelo de lenguaje de ADN autónomo: son pequeños modelos destilados que se acoplan a Evo2 (arquitectura StripedHyena2) para acelerar la generación de secuencias genéticas manteniendo una salida greedy idéntica token a token a la decodificación nativa. Lo publica el autor dinghhhhhhhhhhhhhhh junto con el motor EvSpark en GitHub y un artículo en bioRxiv.

El problema que resuelve es el coste de inferencia de los modelos genómicos grandes: Evo2 en sus variantes de 7B, 20B y 40B parámetros es lento en generación autorregresiva de un solo flujo. EvSpark introduce drafters de una sola capa (d_model=1024) inyectados en un bloque concreto del modelo objetivo (bloque 27 en el 7B, 20 en el 20B, 45 en el 40B), destilados offline a partir de estados ocultos congelados de Evo2, sin reentrenar el modelo objetivo.

La relevancia actual es doble: por un lado ofrece aceleraciones de 2,5× a 3,3× en suites de prompts genómicos de 1024 tokens, y por otro demuestra que la aceleración es exacta (lossless) en decodificación greedy, algo poco habitual en propuestas de speculative decoding. Además, el coste de destilación es muy bajo: el drafter de 30M se entrena en aproximadamente 1,06 horas de GPU en una RTX 4090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafters de una sola capa sobre target Evo2 (StripedHyena2 híbrido Hyena/atención); inyección en bloque único, d_model=1024, con embedding congelado, cabeza Markov y cabeza de confianza |
| Parámetros totales | Variable por checkpoint: 30M (cost-optimal), 150M (flagship) para target 7B; drafters para 20B y 40B con presupuestos de destilación de 10M, 30M y 80M tokens |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del target: Evo2 soporta contextos largos; se reportan pruebas en *E. coli* y *B. subtilis* con 262k tokens |
| Tipos de cuantización | No disponible (los checkpoints se distribuyen en formato `.pt` autocontenido; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo genómico, no lingüístico); no disponible en el sentido de idiomas naturales |
| Licencia | MIT para checkpoints y código; los pesos y runtime de Evo2/Vortex siguen sus licencias upstream |
| Formato de pesos | `.pt` (PyTorch), autocontenido con embedding congelado, cabeza Markov, cabeza de confianza y metadatos; SHA-256 publicados por fichero |

## Arquitectura y entrenamiento

EvSpark no modifica Evo2: congela el modelo objetivo y destila drafters pequeños a partir de sus estados ocultos. Cada drafter es una única capa de inyección (bloque 27 en Evo2 7B, bloque 20 en 20B, bloque 45 en 40B) con dimensión de modelo 1024, que incorpora un embedding congelado, una cabeza Markov para proponer tokens y una cabeza de confianza para decidir cuándo aceptar el borrador. El motor EvSpark implementa verificación por bloques y rollback de estado mediante "state-slice" sobre las capas Hyena y de atención, lo que permite retroceder el estado recurrente sin recalcular desde cero.

El entrenamiento es offline y muy económico: el drafter de 30M se destila con un presupuesto de 30M tokens en aproximadamente 1,06 horas de GPU en una RTX 4090; el flagship de 150M usa 150M tokens. Para los targets 20B y 40B se publican varios checkpoints con presupuestos de 10M, 30M y 80M tokens. La innovación clave es la propiedad de prefijo causal exacto: un mismo checkpoint sirve para cualquier longitud de borrador en tiempo de decodificación γ′ ≤ γ de entrenamiento, sin reentrenar. La decodificación greedy es token a token idéntica a la nativa (0 divergencias no empate en 48 prompts × 6 checkpoints), lo que convierte la aceleración en lossless en ese régimen.

## Capacidades

- Aceleración de generación de secuencias de ADN sobre Evo2 7B, 20B y 40B mediante decodificación especulativa.
- Decodificación greedy lossless: la salida coincide token a token con la decodificación nativa de Evo2.
- Soporte de decodificación estocástica (T=1.0, top_k=4 en el ejemplo de la model card) además de greedy.
- Un único checkpoint sirve para longitudes de borrador γ′ ≤ γ de entrenamiento gracias al prefijo causal exacto.
- Rollback de estado eficiente sobre arquitecturas híbridas Hyena/atención (block verify + state-slice).
- Contextos largos: se reportan aceleraciones de 1,84× a 2,43× en secuencias de 262k tokens (*E. coli*, *B. subtilis*).
- Flujo de diseño de ADN regulatorio guiado por predictor con una aceleración mediana de 1,57× en diseños completos frente a una línea base nativa por lotes calibrada.
- No soporta tool calling, agentes, visión ni audio: es una pieza de infraestructura de inferencia para genómica.

## Casos de uso

- Generación de genomas sintéticos a escala: el drafter flagship sobre Evo2 7B ofrece 3,27× de aceleración en la suite de 48 prompts, lo que reduce el tiempo de barrido de miles de candidatos en pipelines de diseño génico.
- Diseño de ADN regulatorio: el flujo guiado por predictor descrito en el artículo logra una aceleración mediana de 1,57× en diseños completos, útil para optimizar secuencias reguladoras con múltiples iteraciones de evaluación.
- Análisis de contextos largos en genomas bacterianos: con aceleraciones de 1,84× a 2,43× en secuencias de 262k tokens, es adecuado para tareas que requieren modelar regiones extensas de *E. coli* o *B. subtilis* sin penalizar el throughput.
- Despliegue en hardware de consumo: el drafter de 30M se entrena en aproximadamente una hora de GPU en una RTX 4090 y el conjunto 7B funciona en esa misma GPU con flash-attn, lo que permite prototipado genómico en estaciones de trabajo individuales.
- Servicio de inferencia genómica de bajo coste: al no reentrenar el target y usar drafters pequeños, se puede mantener Evo2 congelado y añadir aceleración sin tocar los pesos ni el proceso de validación del modelo base.
- Reproducibilidad y auditoría: los SHA-256 por fichero y la garantía de losslessness greedy permiten integrar EvSpark en flujos regulados donde la salida debe ser idéntica a la del modelo de referencia.
- Investigación en decodificación especulativa: la propiedad de prefijo causal exacto y el rollback sobre capas híbridas sirven como banco de pruebas para técnicas de speculative decoding en arquitecturas no transformer puras.

## Benchmarks y rendimiento

| Target | Checkpoint | Aceleración suite (all-48 / real-43) | Setup |
|---|---|---|---|
| Evo2 7B | `L27_g12_150M` (flagship) | 3,27× / 2,96× | RTX 4090, flash-attn, 3 semillas |
| Evo2 7B | `L27_g12_30M` (cost-optimal) | 3,15× / 2,82× | ~1,06 GPU-h de destilación en una 4090 |
| Evo2 20B | `phase3_20b_L20_g12_b1` | 2,53× / 2,18× | H20, SDPA, 1 semilla |
| Evo2 20B | `phase3_20b_L20_g12_b2` | 2,51× / 2,22× | H20, SDPA, 1 semilla |
| Evo2 40B | `phase3_40b_L45_g12_b1` | 2,72× / 2,44× | H20, SDPA, 1 semilla |
| Evo2 40B | `phase3_40b_L45_g12_b2` | 2,78× / 2,46× | H20, SDPA, 1 semilla |
| Evo2 40B | `phase3_40b_L45_g12_b3` | 2,72× / 2,42× | H20, SDPA, 1 semilla |

Suite de referencia: 48 prompts genómicos × 1024 tokens, flujo único. Contexto largo: *E. coli* 262k con 1,97×–2,43× y *B. subtilis* 262k con 1,84×–2,05×. Losslessness greedy: 0 divergencias no empate en 48 prompts × 6 checkpoints. Flujo de diseño regulatorio: aceleración mediana de 1,57× sobre línea base nativa por lotes calibrada. No se publican resultados de benchmarks genómicos estándar (tipo MMLU, HumanEval o GSM8K) porque no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del target Evo2. El 7B se ejecuta en una RTX 4090 (24 GB) con flash-attn; los targets 20B y 40B se midieron en una H20 de 96 GB.
- GPU recomendadas: RTX 4090 para el target 7B; H20 96 GB para 20B y 40B. Los drafters de 20B y 40B requieren la ruta oficial de Transformer-Engine del target y no hay ruta oficial en arquitecturas Ada.
- Cabe en GPU de consumo: sí para el target 7B en una RTX 4090; no para 20B y 40B.
- Opciones de despliegue: motor EvSpark (obligatorio) con verificación por bloques y rollback de estado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aceleraciones de 2,5× a 3,3× sobre la decodificación nativa del target según el checkpoint y la suite; no se publican valores absolutos de tokens por segundo.
- Almacenamiento: el repositorio ocupa 2,4 GB; cada `.pt` es autocontenido y los SHA-256 están publicados para verificación.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Aceleración / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EvSpark (este) | Drafters de speculative decoding para Evo2 | 30M–150M (drafters) | Heredado del target; probado a 262k | 2,5×–3,3× con losslessness greedy | MIT | Hugging Face, ModelScope, GitHub |
| Evo2 nativo (7B/20B/40B) | Modelo fundacional de ADN (StripedHyena2) | 7B / 20B / 40B | Largo (probado a 262k) | Línea base sin aceleración | Según upstream | Arc Institute |
| Drafters genéricos de speculative decoding (EAGLE, Medusa) | Cabezas/drafters para transformers | Variable | Limitado al target transformer | No evaluados sobre arquitecturas híbridas Hyena en la información disponible | Variable | Amplia |

La comparación directa con otros drafters para modelos genómicos no está disponible en la información proporcionada; EvSpark es, según su model card, una propuesta específica para modelos híbridos de ADN con garantía de losslessness greedy.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Evo2 y el motor EvSpark; los `.pt` no generan secuencias por sí solos.
- Los drafters de 20B y 40B necesitan la ruta oficial de Transformer-Engine de sus targets y no tienen ruta oficial en GPUs Ada, lo que limita su despliegue a hardware tipo H20.
- Las aceleraciones reportadas para 20B y 40B provienen de una sola semilla, frente a tres semillas en el caso 7B; la varianza no está caracterizada.
- La garantía de losslessness se demuestra para decodificación greedy; en muestreo estocástico (T=1.0, top_k=4) la equivalencia distribución a distribución se afirma en la model card, pero los detalles de verificación no se exponen en la información disponible.
- Riesgo de alucinación biológica: como cualquier modelo generativo de secuencias, puede producir secuencias plausibles pero no funcionales; la aceleración no mejora la calidad del target.
- Sesgos: no se documentan sesgos específicos del dataset genómico utilizado para destilar los drafters.
- Restricciones de licencia: los checkpoints y el código son MIT, pero los pesos y el runtime de Evo2/Vortex siguen sus licencias upstream, que deben revisarse para uso comercial.
- El repositorio tiene un uso muy bajo (35 descargas, 1 like) y fue creado en septiembre de 2026; la madurez del ecosistema y el soporte de la comunidad son limitados.
- No se documentan tipos de cuantización ni formatos GGUF, lo que restringe las opciones de despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/dinghhhhhhhhhhhhhhh/EvSpark
- GitHub del motor EvSpark: https://github.com/dhnihaoya/EvSpark
- Artículo bioRxiv: https://www.biorxiv.org/content/10.64898/2026.09.02.749017
- DOI: https://doi.org/10.64898/2026.09.02.749017
- ModelScope: https://www.modelscope.cn/models/dinghao1120/EvSpark
- Modelo base Evo2 7B: https://huggingface.co/arcinstitute/evo2_7b
