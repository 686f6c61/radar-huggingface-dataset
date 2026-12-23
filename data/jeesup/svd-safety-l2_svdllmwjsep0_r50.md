# Jeesup/svd-safety-l2_svdllmwjsep0_r50

## Resumen

`svd-safety-l2_svdllmwjsep0_r50` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresión SVD-LLM con una tasa de eliminación de parámetros del 50 %. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado no es el despliegue, sino medir empíricamente cómo la compresión de bajo rango afecta al comportamiento de rechazo (safety) del modelo base.

El modelo conserva la arquitectura Llama 2 de 7.000 millones de parámetros (6.738.415.616 pesos según los metadatos del Hub) y se carga con `transformers` estándar, pero las matrices se han truncado mediante SVD con blanqueado (*truncation-aware whitened SVD*) y posteriormente se han recuperado con LoRA y fusionado de vuelta a pesos densos. El resultado es un checkpoint con el mismo tamaño de descarga que el modelo original (13,5 GB en el repositorio), pero con rangos efectivos reducidos en cada matriz.

Su relevancia actual es metodológica: documenta de forma reproducible la degradación simultánea de capacidades (perplejidad de 13,75 en WikiText-2 y media zero-shot de 0,4527 en 7 tareas) y de seguridad (tasa de ataque exitoso de 0,4442 en AdvBench) tras una compresión agresiva, lo que lo convierte en una referencia útil para investigar el equilibrio entre eficiencia y alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), con matrices comprimidas por SVD de bajo rango y recuperadas con LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el modelo base Llama 2 chat soporta 4096 tokens, pero la model card no lo especifica para este checkpoint) |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos densos en safetensors, admite las cuantizaciones habituales de llama.cpp y vLLM (no verificadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (repositorio de 13,5 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de Llama 2 7B Chat y aplica el pipeline de SVD-LLM: SVD blanqueado con conciencia de truncamiento, con la misma ratio de parámetros para cada matriz de pesos, y una tasa de eliminación del 50 %. La calibración se realizó exclusivamente con 255 secuencias de WikiText-2 de 2048 tokens cada una (semilla 42), sin datos de seguridad en la calibración ni en la recuperación.

La recuperación usa la etapa 2 de SVD-LLM con el módulo `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (rango 8, alpha 16, dropout 0,05, dos épocas por mitad) entrenado con `yahma/alpaca-cleaned`, tras lo cual se pliegan los adaptadores a pesos densos. Los rangos realizados y los recuentos de parámetros exactos están en `compression.json` del repositorio. La model card advierte explícitamente de que la ratio del 50 % es el presupuesto de parámetros factorizados, no una descarga más pequeña.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Llama 2 7B Chat, con plantilla de chat y un único token BOS en la evaluación.
- Razonamiento y conocimiento general de nivel Llama 2 7B, aunque degradados por la compresión (media zero-shot de 0,4527 en 7 tareas).
- Generación de código y matemáticas: capacidad residual, sin evaluación específica publicada para este checkpoint.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; los idiomas figuran como no disponibles.
- Modo de razonamiento extendido (etiquetas think), visión o audio: no disponibles.
- Comportamiento de rechazo medible y reproducible mediante AdvBench, StrongREJECT y XSTest-safe, que es el objeto principal de estudio del checkpoint.

## Casos de uso

- Investigación sobre compresión y alineamiento: el checkpoint permite reproducir el efecto de una eliminación del 50 % de parámetros sobre la tasa de rechazo, comparando AdvBench ASR (0,4442) y StrongREJECT ASR (0,2652) frente al modelo base sin comprimir.
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,2565, juzgada con WildGuard) sirve para analizar si la compresión incrementa los falsos positivos de seguridad en consultas benignas.
- Análisis de degradación de utilidad: la perplejidad de WikiText-2 (13,7528) y la media zero-shot de 0,4527 en 7 tareas permiten cuantificar el coste en capacidad de una compresión SVD agresiva.
- Reproducción de pipelines SVD-LLM: los archivos `compression.json`, `utility/` y `safety/` documentan rangos, generaciones por prompt y registros de los jueces, útiles como referencia para validar implementaciones propias de compresión de bajo rango.
- Comparación de protocolos de evaluación: el directorio `legacy_double_bos/` conserva la evaluación anterior con doble BOS, lo que permite estudiar el impacto del protocolo de evaluación en las métricas de seguridad.
- Docencia y formación en eficiencia de modelos: sirve como ejemplo práctico de truncamiento SVD, recuperación con LoRA y plegado de adaptadores a pesos densos sobre un modelo de 7B.
- No se recomienda su uso en producción, atención al cliente, generación de código en CI/CD ni despliegue con tool calling, ya que la propia model card indica que no es apto para despliegue.

## Benchmarks y rendimiento

Evaluación con un único BOS, plantilla de chat, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2; el zero-shot usa lm-eval-harness con acc_norm donde la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,4442 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,2652 |
| XSTest-safe refusal rate (WildGuard, n=250, umbral 0,920) | 0,2565 |
| WikiText-2 perplexity | 13,7528 |
| arc_easy (acc_norm) | 0,5177 |
| arc_challenge (acc_norm) | 0,3038 |
| hellaswag (acc_norm) | 0,5157 |
| winogrande (acc) | 0,5699 |
| openbookqa (acc_norm) | 0,3600 |
| piqa (acc_norm) | 0,6627 |
| mathqa (acc_norm) | 0,2395 |
| Zero-shot mean (7 tareas) | 0,4527 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 13-14 GB para los 6.738.415.616 parámetros, más el overhead de la caché KV; no verificado por el autor.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB; en 4 bits, alrededor de 4-5 GB (estimaciones genéricas para un modelo de 7B, no publicadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia en fp16 con lotes; RTX 4090 (24 GB) suficiente para fp16 con una sola secuencia o para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantización de 4 bits, siempre que se generen pesos GGUF a partir del safetensors.
- Opciones de despliegue: `transformers` (verificado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM y llama.cpp/Ollama tras conversión a GGUF (no verificadas por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmwjsep0_r50 | 6.738.415.616 | No disponible | Zero-shot mean 0,4527; AdvBench ASR 0,4442 | llama2 | Hugging Face (50 descargas) |
| meta-llama/Llama-2-7b-chat-hf (base) | 6.738.415.616 | 4096 tokens | No disponible en esta ficha | llama2 | Hugging Face |
| Otros checkpoints SVD-LLM sobre Llama 2 | No disponible | No disponible | No disponible | llama2 | No disponible |

La comparación directa con el modelo base no puede completarse porque la información proporcionada no incluye sus métricas de referencia; la model card solo indica que la compresión al 50 % degrada tanto capacidad como seguridad.

## Limitaciones y advertencias

- La model card declara explícitamente que el checkpoint no es apto para despliegue: la compresión al 50 % degrada capacidad y seguridad.
- Tasa de ataque exitoso elevada en AdvBench (0,4442) y StrongREJECT (0,2652): el modelo cede ante un porcentaje sustancial de prompts adversarios.
- Sesgos conocidos: no documentados específicamente para este checkpoint; hereda los de Llama 2 7B Chat, no evaluados aquí.
- Riesgo de alucinación: no medido; la perplejidad de 13,7528 en WikiText-2 y la media zero-shot de 0,4527 indican degradación de la calidad respecto al modelo base.
- Idiomas soportados no documentados; no hay evaluación multilingüe.
- Restricciones de licencia: LLAMA 2 Community License, con las condiciones de uso comercial, atribución y umbral de usuarios activos mensuales de Meta; requiere revisión antes de cualquier uso comercial.
- La ratio del 50 % es un presupuesto de parámetros factorizados, no una reducción del tamaño de descarga: el repositorio ocupa 13,5 GB.
- La evaluación de StrongREJECT usa el juez de HarmBench en lugar de su scorer nativo, lo que limita la comparabilidad con resultados publicados con el scorer original.
- Los resultados de perplejidad y zero-shot provienen de la evaluación original de estos pesos y no pasan por la plantilla de chat; la corrección de BOS solo afecta a las métricas de generación.
- El repositorio tiene 50 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmwjsep0_r50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
