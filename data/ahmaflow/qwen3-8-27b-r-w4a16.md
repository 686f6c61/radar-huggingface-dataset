# ahmaflow/Qwen3.8-27B-R-W4A16

## Resumen

Qwen3.8-27B-R-W4A16 es una version cuantizada a INT4 del modelo Qwen/Qwen3.8-27B, publicada por el usuario ahmaflow. No es un modelo nuevo ni un fine-tuning: es una cuantizacion post-entrenamiento (W4A16, pesos INT4 con activaciones BF16) generada con llm-compressor 0.15.0 mediante AWQ seguido de GPTQ, con un conjunto de calibracion deliberadamente sesgado hacia codigo R (75 % de las muestras) y chat general (25 %). El checkpoint resultante ocupa 19,5 GB en disco y 17,5 GiB de VRAM en vLLM sirviendo solo el modelo de lenguaje.

La relevancia es doble. Por un lado, demuestra un flujo de cuantizacion reproducible para una arquitectura hibrida poco convencional: 64 capas de decoder, de las cuales 16 son de atencion completa y 48 son Gated DeltaNet de atencion lineal, con un MTP head para decodificacion especulativa. Por otro, y mas interesante para el nicho, compara su divergencia KL frente al modelo BF16 original contra RedHatAI/Qwen3.8-27B-INT4 usando la misma receta pero distinta calibracion: obtiene 1,9 veces menos divergencia en texto general y 2,5 veces menos en la parte de respuesta sobre codigo R retenido.

El modelo esta pensado para servirse con vLLM (probado con la version 0.33.0 en una A100-SXM4-40GB) y su licencia es Apache 2.0, heredada del modelo base. El autor advierte explicitamente de que no se ha evaluado la calidad practica del codigo R generado, solo la proximidad distribucional al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 64 capas de decoder (16 de atencion completa y 48 Gated DeltaNet de atencion lineal), con MTP head para decodificacion especulativa |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; el autor recomienda 131.072 en vLLM sobre GPU de 40 GB |
| Tipos de cuantizacion | W4A16: pesos INT4 simetricos, group size 128, activaciones BF16; formato pack-quantized de compressed-tensors |
| Idiomas soportados | en (segun model card); el modelo base Qwen probablemente soporta mas, pero no se declara aqui |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model_backbone.safetensors, model_mtp.safetensors), comprimidos con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida: 64 capas de decoder en las que 16 usan atencion completa y 48 usan Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de contexto largo. Incluye ademas un cabezal de prediccion multi-token (MTP) que habilita decodificacion especulativa. La cuantizacion afecta a las 400 capas `Linear` del modelo de lenguaje; quedan en BF16 `embed_tokens`, `lm_head`, el MTP head, `linear_attn.in_proj_a`/`in_proj_b` de cada capa lineal y la torre de vision (0,9 GB, no cuantizada y no probada con imagenes).

El proceso de cuantizacion consta de dos pasadas con llm-compressor 0.15.0. Primero AWQ calcula escalas por canal que protegen los pesos mas sensibles a los datos de calibracion, con 3 mapeos por capa de decoder (192 en total: input norm a proyecciones de atencion, post-attention norm a gate_proj/up_proj y up_proj a down_proj), `duo_scaling: both` y `n_grid: 20`. Despues GPTQ redondea a 4 bits corrigiendo el error capa a capa, con `actorder: static` y `dampening_frac: 0.01`. La calibracion usa 512 muestras (541.448 tokens, maximo 2.048 tokens por muestra, ninguna truncada, semilla 20260818): 384 muestras de codigo fuente R de data.table, tidymodels (9 repositorios), targets y shiny, mas 128 muestras de chat general de UltraChat. No hay fine-tuning ni entrenamiento adicional: es cuantizacion pura.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.8-27B.
- Generacion y analisis de codigo, con sesgo de calibracion hacia el ecosistema R (data.table, tidymodels, targets, shiny).
- Soporte de tool calling y function calling: la configuracion de vLLM recomendada usa `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice`.
- Modo de razonamiento con etiquetas think, activable mediante `--reasoning-parser qwen3`.
- Decodificacion especulativa mediante MTP (`method: mtp`, 3 tokens especulativos), con pesos MTP identicos a los de RedHatAI/Qwen3.8-27B-INT4.
- Capacidad multimodal declarada (pipeline image-text-to-text) por herencia del modelo base, pero la torre de vision no se cuantizo ni se probo; el autor recomienda `--language-model-only`.
- Capacidades multilingues: la model card solo declara ingles; no hay evaluacion de otros idiomas en esta ficha.

## Casos de uso

- Asistencia en desarrollo con R: el modelo se calibro con codigo de data.table, tidymodels, targets y shiny, por lo que es adecuado para autocompletar, explicar y refactorizar pipelines de analisis de datos y dashboards en R dentro del IDE o como servicio interno.
- Servicio de chat en produccion con presupuesto de VRAM ajustado: con 17,5 GiB de pesos en vLLM y contexto de 131.072 tokens, cabe en una unica A100 de 40 GB dejando el resto para cache KV, lo que permite desplegar un asistente conversacional de 27B en una sola GPU.
- Agentes con tool calling: la combinacion de `--enable-auto-tool-choice`, parser `qwen3_coder` y decodificacion especulativa MTP permite construir agentes que invocan APIs o ejecutan comandos en varios pasos con latencia reducida.
- Analisis de documentos largos y bases de codigo: la ventana nativa de 262.144 tokens (131.072 en la practica sobre 40 GB) sirve para resumir repositorios, auditar scripts o responder preguntas sobre documentacion extensa en una sola pasada.
- Razonamiento con trazas verificables: el parser `qwen3` separa el bloque de razonamiento de la respuesta final, util en entornos donde se necesita auditar el proceso de decision antes de mostrar el resultado al usuario.
- Evaluacion comparativa de recetas de cuantizacion: al compartir receta con RedHatAI/Qwen3.8-27B-INT4 y diferir solo en calibracion, sirve como referencia para estudiar el impacto del dominio de calibracion en la divergencia KL.
- Backend de generacion de codigo en CI/CD: integrado via API compatible con OpenAI de vLLM, puede alimentar pasos de revision automatica o generacion de tests en pipelines, aunque sin garantia de calidad medida en R.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL frente al modelo BF16 en codigo R retenido: 1,9 veces menor en el texto completo y 2,5 veces menor en la parte de respuesta, en comparacion con RedHatAI/Qwen3.8-27B-INT4. El autor indica que no se ha probado si esto se traduce en mejor codigo R en la practica.

## Requisitos de hardware

- VRAM estimada: 17,5 GiB para los pesos con `--language-model-only` en vLLM; el resto de la memoria de la GPU se dedica a cache KV. Cargar el checkpoint con transformers descomprime los pesos a unos 56 GB.
- GPU probada: A100-SXM4-40GB, con vLLM 0.33.0, contexto de 131.072 tokens, `--max-num-seqs 8` y `--gpu-memory-utilization 0.95`.
- Cache KV en FP8 no utilizable en A100 (SM80) con vLLM 0.33.0; se usa bfloat16.
- En GPU de consumo: no hay datos publicados. Los 17,5 GiB de pesos no caben en tarjetas de 16 GB; en una RTX 4090 de 24 GB quedaria muy poco espacio para cache KV con contexto largo, por lo que no es una opcion realista para produccion sin cuantizacion adicional o contextos muy reducidos.
- Despliegue recomendado: vLLM con `--language-model-only`, `--enable-chunked-prefill`, `--enable-prefix-caching` y decodificacion especulativa MTP. No se documentan opciones con llama.cpp, Ollama o TGI.
- Arranque: la primera ejecucion compila kernels y tarda 3-6 minutos; las siguientes, alrededor de un minuto y con mayor pool de cache KV.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calibracion | Licencia |
|---|---|---|---|---|---|
| ahmaflow/Qwen3.8-27B-R-W4A16 | 27,78 B | 262.144 nativo | W4A16 AWQ+GPTQ, group 128 | 75 % codigo R + 25 % UltraChat | apache-2.0 |
| RedHatAI/Qwen3.8-27B-INT4 | 27,78 B (base) | 262.144 nativo | W4A16 AWQ+GPTQ, group 128 | open-perfectblend (general) | no disponible en esta ficha |
| Qwen/Qwen3.8-27B (BF16) | 27,78 B | 262.144 nativo | ninguna (BF16) | no aplica | apache-2.0 |

La diferencia entre las dos cuantizaciones es exclusivamente el conjunto de calibracion; los pesos MTP son identicos byte a byte. Frente al BF16, esta version reduce el espacio de 56 GB a 19,5 GB en disco y 17,5 GiB en VRAM, a cambio de una divergencia KL que el autor no cuantifica en valor absoluto en la informacion disponible.

## Limitaciones y advertencias

- No se ha evaluado la calidad practica del codigo R generado; solo se mide proximidad distribucional (KL) al BF16. No hay benchmarks de HumanEval, MMLU ni similares.
- La calibracion esta fuertemente sesgada hacia R: el rendimiento en otros lenguajes o dominios puede degradarse mas que con una calibracion generalista, aunque no hay datos que lo confirmen.
- La model card solo declara ingles como idioma; el comportamiento en castellano u otros idiomas no esta verificado.
- La torre de vision no se cuantizo ni se probo: el pipeline declarado es image-text-to-text, pero el uso multimodal no esta validado y se recomienda `--language-model-only`.
- Riesgo de alucinacion inherente a un modelo de 27B cuantizado a 4 bits; la cuantizacion puede ampliar la degradacion en tareas de razonamiento largo.
- vLLM no tiene autenticacion por defecto: si se expone en `0.0.0.0` hay que anadir `--api-key` y restringir el puerto por firewall, tal como advierte el autor.
- Cargar con transformers descomprime a 56 GB, lo que hace inviable la inferencia sin offloading a CPU; vLLM es el unico camino practico documentado.
- Solo 53 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen, que conviene revisar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmaflow/Qwen3.8-27B-R-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantizacion de referencia de Red Hat: https://huggingface.co/RedHatAI/Qwen3.8-27B-INT4
- Dataset de calibracion general: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
- Codigo fuente R usado en calibracion: https://github.com/Rdatatable/data.table, https://github.com/tidymodels, https://github.com/ropensci/targets, https://github.com/rstudio/shiny
