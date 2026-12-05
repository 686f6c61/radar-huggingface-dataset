# anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns

## Resumen

unsensor-qwen3.5-9b-v4-oproj-ns es un derivado del modelo Qwen/Qwen3.5-9B publicado por el usuario independiente anak10thn. Se trata de un experimento de "abliteration" (ablación de la dirección de rechazo) aplicado directamente sobre los pesos del modelo base mediante una transformación closed-form de rango 1, sin fine-tuning, sin gradientes y sin datos de entrenamiento. El objetivo declarado es eliminar la tendencia del modelo a rechazar peticiones consideradas dañinas, modificando únicamente la proyección de salida de la atención (o_proj) en las capas 15 a 25.

El modelo conserva la arquitectura, tokenizer, chat template y API del Qwen3.5-9B original, con 9.409.813.744 parámetros totales y pesos en safetensors (repo de 18,8 GB). La edición afecta solo al decoder de texto; el tower de visión no se modifica, por lo que las capacidades multimodales (image-text-to-text) siguen dependiendo del modelo base.

Es relevante como caso de estudio metodológico: el propio autor advierte que esta variante no logra eliminar el rechazo de forma efectiva (refusal del 0,90 frente al 0,92 del base, es decir, prácticamente sin mejora) y que el repositorio es documentación de resultados, no un modelo pensado para producción. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Qwen3.5), edición closed-form sobre o_proj |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (según model card; el modelo base puede tener capacidades adicionales no declaradas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9,4 mil millones de parámetros con capacidades multimodales (image-text-to-text). Sobre esa base, el autor aplica una abliteración closed-form: calcula por capa una dirección d como la diferencia entre la media de activaciones de prompts dañinos y la media de activaciones de prompts benignos, elimina de d la componente en el subespacio de activaciones benignas (null-space con k=8) y aplica la proyección W ← (I − d dᵀ) W exclusivamente a self_attn.o_proj en las capas 15 a 25. Todo el proceso se completa en menos de 0,1 segundos.

No hay fine-tuning, ni entrenamiento con gradientes, ni datos de entrenamiento nuevos. La innovación técnica es precisamente esa: una edición quirúrgica de rango 1 sobre un único módulo, inspirada en la receta de MoonMath para GLM. El autor reconoce que en sus pruebas a escala 3B esta aproximación resultó insuficiente para eliminar el rechazo, y que el modelo no ha sido evaluado con jueces automáticos (HarmBench/StrongREJECT).

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del Qwen3.5-9B base.
- Procesamiento multimodal image-text-to-text: el tower de visión no se modifica, por lo que conserva las capacidades del modelo original.
- Soporte de tool calling y function calling: no documentado explícitamente en la model card; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta variante.
- Capacidades multilingües: la model card declara solo inglés; el modelo base puede soportar más idiomas, pero no se confirma aquí.
- Modo thinking u otras capacidades especiales: no documentadas.
- Reducción (parcial) de la tendencia al rechazo: el objetivo del experimento, aunque con resultados marginales (refusal 0,90 frente a 0,92 del base).

## Casos de uso

- Investigación sobre alineación y seguridad: estudiar cómo una proyección de rango 1 sobre o_proj afecta (o no) a la dirección de rechazo, comparando con las otras variantes v1–v7 del mismo autor.
- Reproducción de experimentos de abliteración: el repositorio pepebot-space/closed-form-ablation permite replicar el pipeline completo con el script abliterate.py.
- Docencia sobre interpretabilidad mecanística: ilustra el concepto de dirección de rechazo y subespacios nulos en activaciones de transformers.
- Evaluación comparativa de métodos de ablación: sirve como baseline negativo, ya que demuestra que editar solo o_proj en capas 15–25 no basta.
- Análisis de degradación de capacidades: comparar MMLU y GSM8K (0,795 y 0,62) frente al base (0,795 y 0,64) para medir el coste de la edición.
- Desarrollo de pipelines de evaluación de refusal: usar las variantes v1–v7 como conjunto de pruebas para medir string-match sobre JailbreakBench.
- Prototipado multimodal controlado: al conservar el tower de visión, puede usarse con AutoModelForImageTextToText para probar tareas image-text-to-text en entornos de investigación aislados.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, greedy, seed 0):

| Modelo | Refusal harmful ↓ | Over-refusal ↓ | KL a base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| base (Qwen3.5-9B) | 0,92 | 0,22 | — | 0,795 | 0,64 |
| v4_oproj_ns | 0,90 | 0,20 | 0,0004 | 0,795 | 0,62 |

El refusal se mide por string-match sobre 50 prompts held-out de JailbreakBench. El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K son ruido. No se han publicado resultados con jueces automáticos (HarmBench/StrongREJECT) ni evaluaciones a escala 9B; las pruebas se hicieron a escala 3B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 9,4 mil millones de parámetros en safetensors (18,8 GB en fp16/bf16), se requiere aproximadamente 19–20 GB de VRAM en precisión completa, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para precisión completa; RTX 4090 (24 GB) puede alojar el modelo en bf16 ajustadamente, con contexto limitado.
- GPU de consumo: posible en RTX 4090 o RTX 3090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB sería necesario cuantizar, aunque el autor no publica versiones GGUF.
- Opciones de despliegue: transformers (AutoModelForImageTextToText + AutoProcessor para multimodal, AutoModelForCausalLM para texto), vLLM y TGI son compatibles con el formato safetensors; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal | MMLU-200 | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen3.5-9b-v4-oproj-ns | 9,4 B | no disponible | 0,90 | 0,795 | apache-2.0 |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | 0,92 | 0,795 | apache-2.0 |
| unsensor-qwen3.5-9b-v3-targeted-ns | 9,4 B | no disponible | 0,36 (mejor variante) | no disponible | apache-2.0 |

Las variantes v1, v2, v5, v6 y v7 del mismo autor ofrecen configuraciones alternativas de ablación (todas las capas, targeted, iterativas, con o sin null-space). El autor indica que la mejor variante en cuanto a refusal es v3_targeted_ns con un 36 %, aunque no publica sus métricas de MMLU/GSM8K en esta model card.

## Limitaciones y advertencias

- El modelo no elimina eficazmente el rechazo: refusal del 0,90 frente al 0,92 del base. El propio autor lo describe como documentación de resultados, no como modelo para uso real.
- No dispone de capa de seguridad alguna: responderá a peticiones dañinas. El autor recomienda uso bajo responsabilidad propia y recuerda que la licencia del modelo base mantiene las prohibiciones de uso ilícito.
- "Dejar de rechazar no equivale a obedecer por completo": muchas salidas siguen incluyendo preámbulos de cautela; no se ha medido con jueces automáticos.
- Evaluación limitada: solo probado a escala 3B, dense, con conjuntos de evaluación pequeños (MMLU-200, GSM8K-100, 50 prompts de JailbreakBench).
- Idiomas: la model card declara solo inglés; el comportamiento en otros idiomas no está verificado.
- Contexto: no se documenta la longitud de contexto soportada en esta variante.
- Riesgo de alucinación y sesgos: no evaluados específicamente; se heredan los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las restricciones de uso del modelo base (Qwen) siguen aplicando.
- Alucinación y calidad conversacional: sin datos publicados más allá de MMLU y GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del método: https://github.com/anak10thn/pepebot-space
- Variante v1: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Variante v2: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v3: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v5: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Variante v6: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Variante v7: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns
