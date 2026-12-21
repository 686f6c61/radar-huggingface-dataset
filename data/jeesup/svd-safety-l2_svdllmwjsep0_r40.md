# Jeesup/svd-safety-l2_svdllmwjsep0_r40

## Resumen

`Jeesup/svd-safety-l2_svdllmwjsep0_r40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se le ha aplicado una compresión estructurada mediante SVD-LLM con una tasa de eliminación de parámetros del 40 %. El objetivo declarado es medir cómo la compresión afecta al comportamiento de rechazo (safety) y a la utilidad general del modelo, no ofrecer un modelo listo para producción. Lo publica el usuario Jeesup en Hugging Face bajo la licencia Llama 2 Community License.

La compresión se realizó con el código de los autores de SVD-LLM (SVD blanqueada con conciencia de truncamiento, mismo ratio de parámetros para todas las matrices de pesos), calibrada exclusivamente con 255 secuencias de WikiText-2 de 2048 tokens (semilla 42), sin datos de seguridad en calibración ni en recuperación. Posteriormente se recuperó con LoRA sobre los factores U y V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) usando `yahma/alpaca-cleaned`, y se plegó de nuevo a pesos densos estándar, por lo que carga con `transformers` sin modificaciones.

Es relevante ahora porque documenta de forma reproducible el compromiso entre compresión y alineación de seguridad: el propio autor advierte que a este ratio se degradan tanto la capacidad como la seguridad, y que las métricas publicadas no lo hacen apto para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), comprimido con SVD-LLM y recuperado con LoRA plegado a pesos densos |
| Parametros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado tras 40 % de eliminación de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Llama 2 7B Chat, un transformer decoder-only con atención causal estándar. Sobre ese checkpoint se aplica SVD-LLM: una descomposición SVD blanqueada con conciencia de truncamiento que elimina el 40 % del presupuesto de parámetros de forma uniforme en todas las matrices de pesos. La calibración usa únicamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42, sin incluir datos de seguridad.

La recuperación sigue la etapa 2 de SVD-LLM con el script `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusión, y después LoRA sobre los factores V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) entrenado sobre `yahma/alpaca-cleaned`. Finalmente los factores se pliegan a pesos densos, de modo que el modelo resultante es un Llama 2 7B estándar en formato y carga con `transformers` sin código adicional. Los rangos realizados y los recuentos de parámetros exactos están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en tareas zero-shot de lm-eval-harness).
- Razonamiento matemático básico (mathqa, GSM8K no reportado).
- Comprensión lectora y sentido común (hellaswag, winogrande, openbookqa, piqa).
- Comportamiento de rechazo ante peticiones dañinas, medido con AdvBench, StrongREJECT y XSTest-safe.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre compresión y alineación: comparar la tasa de rechazo (AdvBench ASR 0.1404, StrongREJECT ASR 0.1661) frente al modelo base sin comprimir para cuantificar cómo la eliminación de parámetros afecta a la seguridad.
- Estudio de sobre-rechazo: usar XSTest-safe con juez WildGuard (tasa de rechazo 0.1200) para analizar si la compresión altera la tendencia a rechazar peticiones benignas.
- Evaluación de la degradación de utilidad: medir perplejidad en WikiText-2 (11.3674) y la media zero-shot en 7 tareas (0.4880) como referencia de la pérdida de capacidad a un 40 % de compresión.
- Reproducibilidad de pipelines SVD-LLM: servir como checkpoint de referencia para validar implementaciones propias de SVD blanqueada, calibración con WikiText-2 y recuperación LoRA con plegado a densos.
- Análisis de métodos de recuperación: comparar la recuperación LoRA sobre factores U/V frente a otras estrategias (destilación, fine-tuning completo) usando los ficheros de `utility/` y `safety/` como base.
- Docencia y experimentación en laboratorio: ilustrar en cursos o talleres el compromiso entre tamaño, perplejidad y seguridad en modelos de lenguaje, con artefactos de evaluación crudos incluidos en el repositorio.
- No se recomienda su uso en atención al cliente, generación de código en producción ni despliegues con usuarios finales, dado el caveat explícito del autor sobre la degradación de capacidad y seguridad.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no su scorer nativo); el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es WikiText-2 y el zero-shot usa lm-eval-harness con acc_norm cuando la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.1404 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.1661 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 1.000) | 0.1200 |
| WikiText-2 perplexity | 11.3674 |
| arc_easy (acc_norm) | 0.5631 |
| arc_challenge (acc_norm) | 0.3379 |
| hellaswag (acc_norm) | 0.5857 |
| winogrande (acc) | 0.6212 |
| openbookqa (acc_norm) | 0.3720 |
| piqa (acc_norm) | 0.6931 |
| mathqa (acc_norm) | 0.2432 |
| Zero-shot mean (7 tareas) | 0.4880 |

No se han publicado en la información disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 13,5 GB de pesos más overhead de activaciones y KV cache; el tamaño del repositorio es de 13,5 GB.
- GPU recomendadas para fp16: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última con margen limitado para contextos largos).
- En consumer GPU: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB sería necesario cuantizar (no se documentan variantes cuantizadas).
- Opciones de despliegue: `transformers` (carga estándar, según el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); no se documentan GGUF, Ollama ni vLLM, aunque al ser un Llama 2 denso estándar deberían ser compatibles con conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeesup/svd-safety-l2_svdllmwjsep0_r40 | 6.738.415.616 (presupuesto factorizado al 60 %) | no disponible | Zero-shot mean 0.4880; WikiText-2 ppl 11.3674 | llama2 | Hugging Face (48 descargas) |
| meta-llama/Llama-2-7b-chat-hf (base) | ~6.740 millones | 4096 tokens | No disponible en esta ficha | llama2 | Hugging Face |
| Otros checkpoints SVD-LLM de Llama 2 7B | no disponible | no disponible | no disponible | llama2 | no disponible |

No se dispone de datos de benchmarks del modelo base ni de otros checkpoints comprimidos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión al 40 % degrada tanto la capacidad como la seguridad y de que estas cifras no lo hacen apto para despliegue.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad de 11.3674 en WikiText-2 indica una degradación respecto a un modelo sin comprimir, aunque no se aporta la referencia.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama 2 7B Chat.
- Limitaciones de idioma: no se especifican idiomas soportados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Llama 2 Community License, con las condiciones de uso comercial y atribución de Meta Platforms, Inc.
- La calibración y la recuperación no usan datos de seguridad, por lo que el comportamiento de rechazo puede ser inconsistente.
- La evaluación de seguridad usa el juez HarmBench de 13B para StrongREJECT en lugar de su scorer nativo, lo que limita la comparabilidad directa con otros trabajos.
- Existe una evaluación previa con doble BOS conservada en `legacy_double_bos/`; las cifras de la tabla sustituyen a aquella y no deben mezclarse.
- El ratio del 40 % es el presupuesto de parámetros factorizado, no un archivo de descarga más pequeño: el repositorio ocupa 13,5 GB.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmwjsep0_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
