# kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF

## Resumen

Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF es una cuantizacion de 4 bits del modelo multimodal Ornith-1.5-9B (desarrollado por ornith-ai), publicada por el usuario kingjones777. El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration` (qwen35), un stack hibrido de 32 capas que combina 24 capas gated-deltanet (atencion lineal) con 8 capas de atencion completa, con 8.953.803.264 parametros y un vocabulario de 248.320 tokens. La cuantizacion usa el formato propietario `Q4_0_ROCMFP4_COHERENT` (ftype 102), disenado especificamente para GPU AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el fork ROCmFPX de llama.cpp, con tipos de tensor FP4/FP8 nativos de AMD que no existen en el llama.cpp principal.

El artefacto principal pesa 5,19 GiB con 4,98 bits por peso (BPW), protege las embeddings y la cabeza de salida en Q6_K, e incluye el proyector de vision `mmproj-Ornith-1.5-9B-BF16.gguf` (921.704.416 bytes) para tareas image-text-to-text. Su relevancia radica en que ofrece una via de despliegue local de alta eficiencia para hardware AMD con memoria unificada, con metricas medidas (36,27 tok/s de decodificacion, 1206,6 tok/s de procesamiento de prompt) y soporte de contexto de hasta 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen35), hibrida: 24 capas gated-deltanet + 8 capas full-attention |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (cargados y verificados) |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102); embeddings y output.weight en Q6_K; variantes del repo: FAST_COHERENT (104), STRIX_LEAN (106), 114/111/115 con Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tipos de tensor ROCmFP4/ROCmFPX no presentes en llama.cpp mainline) |

Datos adicionales: 427 tensores, 32 capas, hidden size 4096, vocabulario 248.320, `tie_word_embeddings: false`, tamano del repo 6,5 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que alterna 24 capas gated-deltanet (un mecanismo de atencion lineal de estado recurrente) con 8 capas de atencion completa clasica. Esta combinacion reduce el coste computacional en secuencias largas manteniendo capacidad de recuperacion precisa en las capas de atencion completa. El modelo tiene 32 capas, dimension oculta de 4096 y un vocabulario de 248.320 tokens, lo que indica soporte de tokenizacion multilingue amplia aunque el autor no documenta los idiomas concretos.

La cuantizacion se realizo a partir del GGUF BF16 oficial de ornith-ai (17.920.696.768 bytes), sin reconversion desde safetensors, y ambos ficheros fuente fueron verificados byte a byte contra el Hub. El autor documenta explicitamente que el `config.json` declara `mtp_num_hidden_layers: 1`, pero los safetensors publicados no contienen pesos MTP y el GGUF convertido carece de la clave `nextn_predict_layers`; por tanto, la decodificacion especulativa no esta disponible. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`, `image-text-to-text`).
- Razonamiento con modo thinking opcional: el autor indica que se activa por peticion mediante `chat_template_kwargs.enable_thinking`; en el ejemplo de despliegue se desactiva con `--think off`. El modelo genera etiquetas think cuando el modo esta activo.
- Vision: el paquete incluye el proyector `mmproj-Ornith-1.5-9B-BF16.gguf` y se verifico con 4/4 aciertos sobre una imagen de cuatro cuadrantes de colores.
- Tool calling / function calling: el autor reporta 7/8 en llamadas requeridas y 7/8 en llamadas automaticas.
- Contexto largo: 131.072 tokens cargados, con cache de prompt que reutiliza 6.962 de 6.986 tokens en el segundo turno.
- Capacidades multilingues: no documentadas explicitamente, aunque el vocabulario de 248.320 tokens sugiere cobertura amplia.
- Generacion de codigo: se midio a 40,4 tok/s de media en dos prompts de codigo.

## Casos de uso

- Asistente de vision local en hardware AMD: el modelo procesa imagenes y texto en un unico flujo mediante el proyector mmproj incluido, lo que permite construir asistentes de escritorio o de analisis documental completamente locales en un Ryzen AI Max+ 395 sin GPU dedicada.
- Atencion al cliente automatizada con contexto largo: los 131.072 tokens de ventana permiten mantener conversaciones multi-turno extensas con historial completo y documentos adjuntos, y la cache de prompt reduce el coste de los turnos sucesivos (6.962 tokens reutilizados de 6.986 en la medicion del autor).
- Generacion de codigo en pipelines locales: el modelo alcanza 40,4 tok/s en prompts de codigo y soporta tool calling, por lo que puede integrarse en asistentes de edicion o revision de codigo que invoquen herramientas externas (linters, compiladores, tests) mediante function calling.
- Agentes multi-paso con herramientas: los 7/8 aciertos en tool calling requerido y automatico lo hacen apto para flujos de agente donde el modelo decide cuando invocar una funcion y con que argumentos, aunque el 12,5% de fallos exige validacion en produccion.
- Razonamiento con modo thinking para analisis complejo: la posibilidad de activar o desactivar el modo thinking por peticion permite usar el modelo en modo rapido para tareas simples y en modo razonamiento para problemas que requieren cadenas de pensamiento, sin cambiar de artefacto.
- Procesamiento de documentos con imagenes y texto: la combinacion de vision y contexto de 128K permite extraer y razonar sobre informacion de capturas, tablas o formularios junto con texto largo en un mismo prompt.
- Despliegue en entornos con memoria unificada: al caber en 5,19 GiB, el modelo puede convivir con otros servicios en un equipo de 128 GB de memoria unificada, sirviendo como modelo por defecto de calidad 4-bit en un stack local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor proporciona mediciones de rendimiento de inferencia y verificaciones funcionales:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 8 s |
| Prompt tok/s (p1k) | 1206,6 |
| Prompt tok/s (p8k) | 1231,5 |
| Generacion tok/s (p1k) | 40,11 |
| Generacion tok/s (p8k) | 37,21 |
| Generacion de codigo tok/s | 40,4 (media de 2 prompts) |
| Tool calls (requeridas / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Vision | pass (4/4) |
| Drafter | off |
| Decodificacion medida (mediana de 5, 300 tokens) | 36,27 tok/s |

Las mediciones de decodificacion se realizaron en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, ROCm 7.13.0, Super Roc 0.20.0, con 2 calentamientos descartados y mediana de 5 ejecuciones. Las verificaciones de correccion fueron 3/3 (17x23 = 391, capital de Japon = Tokio, dias de 2024 = 366) comprobadas tanto en `content` como en `reasoning_content`.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero principal ocupa 5,19 GiB; el proyector de vision anade 921.704.416 bytes (~0,86 GiB). Con contexto de 131.072 tokens la memoria total depende del tamaño de la cache KV.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada es el objetivo declarado y el unico hardware con metricas publicadas. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no se documenta; los tipos de tensor ROCmFP4/ROCmFPX son especificos de AMD y requieren una build de llama.cpp con soporte ROCmFPX.
- Opciones de despliegue: Super Roc 0.20.0 (motor local para Strix Halo, comando `superroc serve`), Lemonade (via `lemonade config set llamacpp.rocm_bin` y `lemonade pull`), y builds de llama.cpp con ROCmFPX (toolboxes de Strix Halo de kyuz0). No carga en llama.cpp mainline, Ollama ni LM Studio.
- Latencia y throughput: 1206,6 tok/s de prompt processing (p1k), 1231,5 tok/s (p8k), 40,11 tok/s de generacion (p1k), 37,21 tok/s (p8k), 36,27 tok/s de mediana en decodificacion de 300 tokens, con una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF (este) | 8,95 B | 131.072 | apache-2.0 | GGUF en Hugging Face, 417 descargas | Requiere build ROCmFPX; 4,98 BPW; vision incluida |
| ornith-ai/Ornith-1.5-9B (base) | 8,95 B | no disponible | apache-2.0 | safetensors en Hugging Face | Modelo original sin cuantizar; sin metricas de inferencia publicadas aqui |
| ornith-ai/Ornith-1.5-9B-GGUF | 8,95 B | no disponible | apache-2.0 | GGUF en Hugging Face | GGUF BF16 fuente (17,9 GB) del que deriva esta cuantizacion |
| Variantes del mismo repo (FAST_COHERENT 104, STRIX_LEAN 106) | 8,95 B | 131.072 | apache-2.0 | GGUF en Hugging Face | Mismo modelo base con menor BPW; STRIX_LEAN usa Q5_K en embeddings |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad frente a modelos de otros autores.

## Limitaciones y advertencias

- Incompatibilidad con herramientas estandar: los tipos de tensor `Q4_0_ROCMFP4_*` y `Q*_0_ROCMFPX*` no existen en llama.cpp mainline, por lo que el fichero no carga en llama.cpp, Ollama ni LM Studio sin una build ROCmFPX.
- Dependencia de hardware especifico: las metricas publicadas corresponden exclusivamente a un Ryzen AI Max+ 395 (gfx1151) con ROCm 7.13.0; no hay datos de rendimiento en otras GPU.
- Sin decodificacion especulativa: aunque `config.json` declara `mtp_num_hidden_layers: 1`, no hay pesos MTP ni drafter GGUF publicado, por lo que no se puede acelerar la decodificacion con speculative decoding.
- Tool calling imperfecto: el autor reporta 7/8 aciertos tanto en llamadas requeridas como automaticas; en produccion conviene validar los argumentos y manejar los fallos.
- Idiomas no documentados: la model card no enumera los idiomas soportados, por lo que no se puede garantizar calidad multilingue sin evaluacion propia.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad ni de tasas de alucinacion en la informacion disponible; como cualquier modelo generativo, requiere verificacion en tareas factuales.
- Sesgos: no se documentan sesgos conocidos del modelo base ni de la cuantizacion.
- Licencia: apache-2.0 permite uso comercial, pero la cuantizacion hereda las condiciones del modelo base; conviene revisar la model card de ornith-ai/Ornith-1.5-9B para terminos adicionales.
- Proteccion de cabeza: el autor advierte que la proteccion de `output.weight` en Q6_K no es automatica en algunos ftypes (por ejemplo, 106 STRIX_LEAN emite un `output.weight` de 4 bits si no se solicita explicitamente); en este fichero 102 se verifico Q6_K tanto en `token_embd.weight` como en `output.weight`.
- Fecha de creacion y actualizacion: el repositorio se creo el 2026-08-20 y se actualizo el 2026-12-14, con 417 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-9B-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- GGUF base: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- ROCmFPX (fork de llama.cpp con tipos FP4/FP8 de AMD): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia local para Strix Halo): https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Toolboxes de Strix Halo de kyuz0 (builds ROCmFPX): https://github.com/kyuz0
