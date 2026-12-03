# joeynyc/CellGemma-E4B-MLX-6bit-Mixed

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado originalmente por Google DeepMind, disenado para predecir respuestas transcripcionales a perturbaciones genéticas en células individuales. El modelo base `google/cellgemma-e4b` se distribuye en BF16, y esta ficha describe la conversión no oficial a MLX con cuantización mixta de 6 bits realizada por el usuario joeynyc, optimizada para Apple Silicon. No es un modelo conversacional: su etapa 1 emite una lista ordenada de genes con signo a partir de un prompt de línea base y perturbación, y las 13 etapas 2 (decodificadores de expresión específicos por dataset) se incluyen sin modificar en el directorio `decoders/`.

La conversión aplica precisión mixta: las proyecciones MLP usan pesos afines de 6 bits (group size 32), las proyecciones de atención usan 8 bits (group size 32) y el lookup de embeddings por capa usa 8 bits (group size 64), mientras que el embedding de tokens atado y las lineales de proyección/compuerta por capa permanecen en BF16. El resultado medido es de 8,6787 bits por peso de media, con los dos shards principales sumando 8,39 GB en decimal.

Esta ficha es relevante para desarrolladores e investigadores que trabajan con modelos biológicos en hardware Apple: permite ejecutar un modelo de 7.730 millones de parámetros con una asignación pico de 8,64 GiB en un Mac mini M4 de 24 GB de memoria unificada, sin swap neto del sistema, manteniendo una correlación de Pearson de 0,817-0,877 en log-fold-change frente a la referencia BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 text), decodificadores de expresión específicos por dataset en `decoders/` |
| Parametros totales | 7.730.531.328 (7,73 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el benchmark usó un límite de 8.192 tokens de generación) |
| Tipos de cuantizacion | MLX mixta: 6 bits afín (group size 32) en MLP, 8 bits (group size 32) en atención, 8 bits (group size 64) en embedding por capa, BF16 en embedding de tokens y proyección/compuerta; media medida 8,6787 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX-LM), dos shards principales de 8,39 GB decimales |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4 con 7,73 mil millones de parámetros, adaptado por Google DeepMind para el dominio de transcriptómica de célula única. La arquitectura de dos etapas es la innovación central: la etapa 1 genera una lista ordenada de genes con signo a partir de un prompt que combina una línea base y una perturbación, y las 13 etapas 2 (decodificadores de expresión específicos por dataset) reconstruyen los vectores de log-fold-change. Los decodificadores se incluyen sin cambios en el directorio `decoders/` de esta conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión MLX no aplica destilación: los tensores cuantizados son los mismos que se evaluaron, no una nueva conversión. La política de precisión mixta está registrada en `recipe.json` y las versiones de las librerías de conversión en `conversion-runtime.json`.

## Capacidades

- Predicción de respuesta transcripcional: genera listas ordenadas de genes con signo (up/down) ante una perturbación genética dada.
- Reconstrucción de expresión génica: los 13 decodificadores de etapa 2 producen vectores de log-fold-change comparables a la referencia BF16.
- Procesamiento de prompts largos: el benchmark utilizó hasta 8.192 tokens de generación en el caso Tahoe.
- Ejecución en Apple Silicon: integración nativa con MLX-LM, sin código remoto (`trust_remote_code=False`).
- No es un modelo de chat: no soporta tool calling, function calling, agentes ni razonamiento multi-paso conversacional según la información disponible.
- Capacidades multilingües: no disponibles.
- No se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Análisis de perturbaciones genéticas in silico: el modelo permite evaluar el efecto transcripcional de un gen knock-down o sobreexpresión antes de realizar el experimento húmedo, usando la etapa 1 para obtener el ranking de genes afectados.
- Priorización de experimentos de cribado: con una correlación de Spearman de 0,939-0,942 en rangos con signo sobre genes compartidos, el modelo sirve para ordenar candidatos en pantallas CRISPR antes de validación experimental.
- Reproducción de perfiles de expresión en líneas celulares: los decodificadores de etapa 2 permiten reconstruir vectores de log-fold-change para datasets específicos (K562, Tahoe y otros), útiles para comparar con datos públicos.
- Prototipado en estaciones de trabajo Apple: con 8,64 GiB de pico en un Mac mini M4 de 24 GB, investigadores sin acceso a GPUs dedicadas pueden ejecutar inferencia local sin swap del sistema.
- Validación de pipelines bioinformáticos: los archivos `validation.json`, `recipe.json` y `SHA256SUMS` permiten verificar la integridad y reproducibilidad de la conversión en entornos de CI.
- Docencia y formación en biología computacional: el ejemplo de 32 tokens incluido (`examples/k562-input.txt`) sirve como prueba de humo de carga y generación sin necesidad de instalación de Studio ni código remoto.
- Investigación de cuantización en modelos científicos: la política de precisión mixta (6/8/BF16 bits) documentada permite estudiar el impacto de la cuantización en tareas de regresión biológica frente a la referencia BF16.

## Benchmarks y rendimiento

Evaluación nativa en un Apple M4 Mac mini con 24 GB de memoria unificada, MLX 0.32.2 y MLX-LM 0.32.0, decodificación greedy y referencia BF16 original guardada (Spark).

| Caso | Tokens | Motivo de fin | LFC Pearson | Spearman de rango con signo |
|---|---:|---|---:|---:|
| K562 | 1.705 | stop | 0,817 | 0,939 |
| Tahoe | 8.192 | límite de longitud | 0,877 | 0,942 |

Asignación pico de MLX: 8,64 GiB. Crecimiento neto de swap del sistema: 0 GiB. Las comprobaciones automáticas de salida y memoria pasaron; el informe de Studio es `review_needed`, no aprobado por operador. Estas comparaciones miden la concordancia con el modelo original en dos entradas, no la precisión experimental, la validez clínica ni el rendimiento en otras cargas de trabajo.

## Requisitos de hardware

- VRAM/unified memory estimada: 8,64 GiB de asignación pico de MLX medida en inferencia.
- GPU recomendadas: Apple Silicon (M4 Mac mini con 24 GB validado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon con al menos 24 GB de memoria unificada; no se documenta compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX-LM (librería nativa); el ejemplo de Transformers de la model card original aplica solo a los pesos BF16, no a esta conversión.
- Latencia y throughput: no disponibles; el benchmark reporta tokens generados (1.705 y 8.192) pero no tiempos por token.
- Entorno validado: Python 3.12 con `requirements-mac.txt`, MLX 0.32.2 y MLX-LM 0.32.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B MLX 6-bit mixed (esta ficha) | 7,73 mil millones | no disponible | safetensors MLX | Apache 2.0 | Hugging Face, 170 descargas |
| google/cellgemma-e4b (BF16 original) | 7,73 mil millones | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (Google DeepMind) |
| Otros modelos biológicos de célula única | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no debe usarse para chat, tool calling ni tareas de agente.
- Las métricas de concordancia (Pearson 0,817-0,877, Spearman 0,939-0,942) miden acuerdo con el modelo original en dos entradas, no precisión experimental ni validez clínica.
- El informe de Studio es `review_needed`, no aprobado por operador; la conversión es no oficial y no es un lanzamiento de Google.
- El caso Tahoe alcanzó el límite de longitud de 8.192 tokens sin finalizar por stop, lo que puede indicar truncamiento en entradas largas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; tratándose de un modelo generativo de listas de genes, requiere validación contra datos experimentales.
- Limitaciones de idioma: no disponibles; la model card no documenta idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero la atribución a Google DeepMind y la condición de derivado no oficial deben mantenerse (ver LICENSE y NOTICE).
- El ejemplo de 32 tokens es solo una prueba de humo de carga y generación, no una predicción completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joeynyc/CellGemma-E4B-MLX-6bit-Mixed
- Modelo base original: https://huggingface.co/google/cellgemma-e4b
- Revisión específica del modelo base citada en la model card: https://huggingface.co/google/cellgemma-e4b/tree/6212145e0131d3744171739ea5232afc6aaa7c76
- Model card original incluida en el repo: `UPSTREAM_README.md`
- Licencia: `LICENSE`
- Atribución: `NOTICE`
- Mediciones de validación: `validation.json`
- Política de precisión: `recipe.json`
- Versiones de conversión: `conversion-runtime.json`
- Sumas de verificación: `SHA256SUMS`
- Requisitos de entorno: `requirements-mac.txt`
- Ejemplo de entrada: `examples/k562-input.txt`
