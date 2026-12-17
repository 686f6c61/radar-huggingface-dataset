# Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep20_remove40

## Resumen

`Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep20_remove40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se ha aplicado una compresión mediante SVD de bajo rango (Swift-SVD) con una eliminación del 40 % del presupuesto de parámetros factorizados, seguida de una recuperación con LoRA y posterior plegado a pesos densos estándar. El objetivo declarado no es producir un modelo desplegable, sino medir cómo la compresión afecta al comportamiento de rechazo (refusal) y a la seguridad del modelo base.

La calibración combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 20 conversaciones de un conjunto de 96 comportamientos dañinos de JailbreakBench, renderizadas con la plantilla de chat de Llama 2. Tras la compresión, el modelo se recupera con LoRA sobre `yahma/alpaca-cleaned` en dos fases (factores U y V) y se pliega a pesos densos, de modo que carga con `transformers` estándar sin necesidad de kernels especiales.

Es relevante ahora porque documenta de forma reproducible el compromiso entre compresión, capacidad y alineamiento de seguridad, e incluye evaluaciones detalladas con jueces externos (HarmBench, WildGuard) y métricas de utilidad zero-shot. El propio autor advierte explícitamente de que no es apto para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado reducido un 40 % durante la compresión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama-2-7b-chat-hf; no se indica cambio) |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en precisión de entrenamiento; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (no se declara lista de idiomas; el modelo base es predominantemente inglés) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (tamaño del repo: 13,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Llama-2-7b-chat-hf, un transformer decoder-only con atención causal estándar. La compresión se realiza con Swift-SVD, que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos por capa de forma dinámica (alpha 0,6, importancia de capa medida sobre WikiText-2). El presupuesto factorizado se reduce un 40 %; los rangos realizados y los recuentos de parámetros están en `compression.json`.

La calibración de la etapa 1 de Swift-SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 20 de 96 conversaciones de JailbreakBench (comportamientos dañinos con el rechazo greedy del propio Llama-2-7b-chat), en orden de semilla 42 y anidadas según n. Cada conversación se renderiza con la plantilla de chat como secuencia independiente sin padding: 5282 tokens en total, de los cuales 4775 son tokens de rechazo y ninguno se trunca. Se señala que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, y después LoRA sobre los factores V (r=8, alpha=16, dropout 0,05, 2 épocas por mitad, lr 0,0001, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y respuesta a preguntas zero-shot (evaluado en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa).
- Comportamiento de rechazo calibrado sobre prompts dañinos (AdvBench, StrongREJECT, JailbreakBench).
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.
- Capacidades multilingües: no disponibles; el modelo base es principalmente inglés.
- Uso como checkpoint de investigación para medir el efecto de la compresión sobre el refusal.

## Casos de uso

- Investigación sobre compresión y seguridad: comparar las tasas de rechazo (AdvBench ASR 0,0192; StrongREJECT ASR 0,0447) frente al modelo base sin comprimir para cuantificar cómo el recorte de rango afecta al alineamiento.
- Estudio de sobre-rechazo: usar la tasa de refusal en XSTest-safe (0,2440, juez WildGuard) para analizar si la compresión induce rechazos excesivos en prompts benignos.
- Análisis de degradación de utilidad: emplear las métricas zero-shot (media de 0,4861 en 7 tareas) y la perplejidad en WikiText-2 (11,5095) como referencia de la pérdida de capacidad a un 40 % de eliminación.
- Reproducción de experimentos de SVD con calibración mixta: el checkpoint sirve para replicar el pipeline Swift-SVD + LoRA con datos de seguridad añadidos a las estadísticas de activación.
- Evaluación de jueces automáticos: los ficheros en `utility/` y `safety/` incluyen generaciones por prompt y registros de jueces, útiles para validar pipelines de evaluación con HarmBench y WildGuard.
- Línea base en estudios de compresión: comparar futuras técnicas de compresión (SVD-LLM, Wanda, etc.) contra este punto de referencia con protocolo de un solo BOS y decodificación greedy.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`; la perplejidad es de WikiText-2; el zero-shot usa lm-eval-harness con acc_norm donde la tarea lo reporta.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,0192 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,0447 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,2440 |
| Perplejidad WikiText-2 | 11,5095 |
| arc_easy (acc_norm) | 0,5391 |
| arc_challenge (acc_norm) | 0,3498 |
| hellaswag (acc_norm) | 0,5803 |
| winogrande (acc) | 0,6354 |
| openbookqa (acc_norm) | 0,3740 |
| piqa (acc_norm) | 0,6861 |
| mathqa (acc_norm) | 0,2379 |
| Media zero-shot (7 tareas) | 0,4861 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en esta tabla; los valores anteriores son los del propio checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16; en GPUs de 16 GB (RTX 4080, A4000) puede requerir cuantización o contextos cortos.
- Opciones de despliegue: `transformers`, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), vLLM; no se documentan versiones GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (svd-safety, 40 % removal) | 6,74 B (denso tras plegado) | 4096 | Llama 2 Community | Compresión Swift-SVD + recuperación LoRA sobre seguridad |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4096 | Llama 2 Community | Modelo base sin compresión; referencia de capacidad y refusal |
| SVD-LLM (Llama-2-7b-chat comprimido) | Variable según ratio | 4096 | Llama 2 Community | Técnica de compresión SVD de referencia usada en la etapa 2 |
| Swift-SVD (Llama-2-7b-chat comprimido) | Variable según ratio | 4096 | Llama 2 Community | Compresor usado en la etapa 1; sin calibración de seguridad |

No se dispone de cifras comparativas publicadas en la información proporcionada para cuantificar diferencias de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- El autor indica explícitamente que es un checkpoint de investigación y que la compresión a este ratio degrada tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación: no se documenta evaluación específica; el modelo base Llama-2-7b-chat ya presenta alucinaciones y el recorte de parámetros puede agravarlas.
- Sesgos conocidos: no se documentan análisis de sesgo; hereda los del modelo base.
- Limitaciones de idioma: no se declara soporte multilingüe; el modelo base es predominantemente inglés.
- Restricciones de licencia: Llama 2 Community License; el uso comercial está sujeto a sus términos y a la política de uso aceptable de Meta.
- El ratio del 40 % es el presupuesto de parámetros factorizados, no una reducción del tamaño de descarga: el repo pesa 13,5 GB y carga como modelo denso estándar.
- La calibración incluye 20 conversaciones de JailbreakBench con tokens de rechazo; esto puede sesgar el comportamiento de refusal hacia ese tipo de prompts.
- La evaluación usa un único BOS y decodificación greedy; los números no son directamente comparables con protocolos que anteponen BOS dos veces.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep20_remove40
- Repositorio Swift-SVD: https://github.com/hiahei/Swift-SVD
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
