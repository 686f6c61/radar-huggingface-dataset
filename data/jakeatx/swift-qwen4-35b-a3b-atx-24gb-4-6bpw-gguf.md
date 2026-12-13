# jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF

## Resumen

Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF es una cuantizacion GGUF del fine-tune Swift-Qwen4-35B-A3B, desarrollado por UkisAI a partir de Qwen4-35B-A3B. El modelo base es un transformer MoE con 35.896 millones de parametros totales y 3B activos por token, orientado a generacion de texto, razonamiento y tareas multimodales (image-text-to-text). Este repositorio, publicado por jakeatx, proporciona una conversion y cuantizacion especifica para GPUs Ampere (RTX 30-series) usando el formato propietario AmpInt+ de llamAmpere, con un peso de 4,6 bits por peso y un tamano de 20,44 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en una unica RTX 3090 de 24 GB, algo que con cuantizaciones GGUF estandar requeriria mas VRAM o descarga a CPU. El autor reporta mejoras de velocidad de decodificacion del 35-36% y reduccion de divergencia KL del 18,9% frente a la cuantizacion UD-IQ4_XS de Unsloth, con un tamano ligeramente inferior.

El modelo conserva la tabla de embeddings N-gram externa de Qwen4-35B-A3B (20B parametros por capa), que debe descargarse por separado y que llamAmpere transmite desde SSD NVMe sin consumir VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y sensible, segun la model card |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible (la model card menciona "deep context" con KV cache de 4 bits, sin cifra concreta) |
| Tipos de cuantizacion | 4,6 bpw AmpInt+ (AI6.5NL y AmpInt+ 4/5 bits para expertos, Q8_0 para shared experts/embeddings/routers, F32 para norms); tabla N-gram externa en q8_0, q5_1 o iq4_nl |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp modificado, llamAmpere v0.8.2.2+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35.896 millones de parametros totales con aproximadamente 3B activos por token. Incorpora atencion lineal y atencion sensible, proyecciones de salida y una tabla de embeddings N-gram por capa de 20B parametros que se mantiene identica a la del modelo original (verificada byte a byte). El fine-tune Swift de UkisAI se describe como un ajuste de "concise-thinking", es decir, orientado a reducir la verbosidad del razonamiento, aunque no se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La cuantizacion de jakeatx emplea el formato AmpInt+ de llamAmpere: proyecciones de atencion y salida en AI6.5NL (6,5 bits) y AmpInt+ de 4 bits; expertos MoE enrutados calibrados con Hessiano completo por experto en 4 y 5 bits (sin tensores de 3 bits); expertos compartidos, embeddings, routers y residuales de hiperconexion en Q8_0; norms en F32. Incluye la cabeza MTP (multi-token prediction) integrada, cuantizada in-place, que actua como draft head para decodificacion especulativa. El resultado es un unico fichero de 20,44 GB.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "concise-thinking" (el fine-tune reduce la verbosidad del razonamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision identica a Qwen4-35B-A3B que se carga mediante el fichero mmproj opcional.
- Procesamiento de video (segun la model card, la torre de vision soporta imagenes y video).
- Generacion de codigo y tareas agenticas (evaluado en los benchmarks KLD del autor sobre coding, agentic y RAG).
- Recuperacion aumentada (RAG) con contexto largo.
- Decodificacion especulativa mediante cabeza MTP integrada.
- Soporte de API compatible con OpenAI a traves de llama-server.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en una unica RTX 3090: el modelo cabe en 24 GB con KV cache de 4 bits, lo que permite desplegar un chatbot multi-turno en estacion de trabajo sin GPU de datacenter.
- Generacion de codigo en pipelines de desarrollo: el autor evalua el modelo en tareas de coding con KLD de 0,023 frente a BF16, adecuado para autocompletado y refactorizacion en entornos con GPU consumer.
- Analisis de documentos e imagenes: al cargar el mmproj de Qwen4-35B-A3B, el modelo procesa entradas image-text-to-text, util para extraer informacion de capturas, diagramas o documentos escaneados.
- RAG sobre corpus extensos: la ventana de contexto profunda (con KV cache de 4 bits SJ-KVaRN) y el bajo KLD en tareas RAG (0,0097) lo hacen apto para responder sobre bases documentales largas.
- Servicio multiusuario en 2x RTX 3090: el modo Replica permite distribuir el modelo en dos GPUs para atender varias sesiones concurrentes con API compatible con OpenAI.
- Agentes multi-paso: las tareas agenticas evaluadas (KLD 0,019) y la decodificacion especulativa con MTP permiten cadenas de razonamiento y llamadas a herramientas con latencia reducida.
- Prototipado de investigación en NLP: al ser Apache 2.0 y ejecutable en hardware consumer, sirve para experimentar con un MoE de 35B sin infraestructura cloud.

## Benchmarks y rendimiento

Rendimiento de velocidad en una RTX 3090 a 300 W (benchmark ABBA de 6 semillas, KV cache SJ-KVaRN de 4 bits, MTP integrado, respuestas de 5.120 tokens):

| Profundidad de prompt | Este modelo (4,6 bpw) | Unsloth UD-IQ4_XS | Mejora decodificacion | Mejora prefill | Delta VRAM |
|---|---:|---:|---:|---:|---:|
| 100K | 314,3 tok/s | 230,5 tok/s | +36,3% | +14,8% | -208 MiB |
| 3K | 298,7 tok/s | 220,3 tok/s | +35,6% | +14,5% | no disponible |

Calidad frente a referencia BF16 (9 ejecuciones de coding, agenticas y RAG, 48.600 tokens puntuados):

| Modelo | Tamano tronco | KLD media | vs baseline | Same top token | Runs ganados | KLD coding | KLD agentic | KLD RAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (4,6 bpw) | 20,44 GB | 0,017 | -18,9% | 95,6% | 9/9 | 0,023 | 0,019 | 0,0097 |
| Unsloth UD-IQ4_XS | 20,52 GB | 0,021 | — | 95,0% | 0/9 | 0,029 | 0,022 | 0,013 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20,44 GB para el tronco; cabe en una RTX 3090 / 3090 Ti de 24 GB con KV cache de 4 bits y contexto profundo.
- La tabla N-gram externa (11,52-21,76 GB segun cuantizacion) se transmite desde SSD NVMe por defecto, sin consumir VRAM ni RAM de sistema.
- GPU recomendadas: 1x RTX 3090 o 3090 Ti (24 GB); 2x RTX 3090 en modo Replica para servicio multiusuario.
- GPUs Ampere requeridas: los formatos AmpInt+ no cargan en llama.cpp estandar; se necesita llamAmpere v0.8.2.2 o superior (Linux y Windows).
- Opciones de despliegue: llama-server de llamAmpere con `--preset auto`; API compatible con OpenAI en 127.0.0.1:8080. No compatible con vLLM, Ollama ni TGI en su formato actual.
- Torre de vision opcional: fichero mmproj-Qwen4-35B-A3B-BF16.gguf adicional.
- Throughput: 298,7-314,3 tok/s de decodificacion y +14,5-14,8% de mejora en prefill frente a UD-IQ4_XS en RTX 3090 a 300 W.
- Muestreo recomendado: temperature=1.0, top_p=0.95, top_k=20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B ATX 4,6 bpw (este) | 35,9B totales / 3B activos | no disponible | 20,44 GB | Apache 2.0 | llamAmpere (Ampere) |
| Unsloth UD-IQ4_XS (Qwen4-35B-A3B) | 35,9B totales / 3B activos | no disponible | 20,52 GB | Apache 2.0 | llama.cpp estandar |
| Qwen4-35B-A3B BF16 (referencia) | 35,9B totales / 3B activos | no disponible | no disponible (BF16) | Apache 2.0 | transformers / llama.cpp |

La ventaja de este build frente a UD-IQ4_XS es un KLD un 18,9% menor, +0,6 pp de acuerdo top-1, 9/9 victorias en ejecuciones de evaluacion y un 35-36% mas de velocidad de decodificacion, con 73 MB menos de tamano. La desventaja principal es la dependencia de un fork no estandar (llamAmpere) y de hardware Ampere.

## Limitaciones y advertencias

- Requiere llamAmpere v0.8.2.2 o superior; no carga en llama.cpp estandar, lo que limita la portabilidad y el soporte de herramientas del ecosistema.
- Disenado especificamente para GPUs Ampere (RTX 30-series); no se garantiza funcionamiento en Ada, Hopper u otras arquitecturas.
- El modo de drafting por defecto sesga la distribucion de muestreo respecto al muestreo exacto, segun advierte el propio autor.
- La tabla N-gram externa es obligatoria y debe descargarse por separado; su ausencia impide el funcionamiento correcto.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.
- Longitud de contexto no especificada numericamente; el rendimiento a 100K se mide pero no se declara el maximo soportado.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork propietario de inferencia puede afectar al soporte en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; sin validacion de la comunidad.
- El fine-tune "concise-thinking" puede reducir la profundidad de razonamiento en tareas que requieran cadenas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Swift-Qwen4-35B-A3B-ATX-24GB-4.6bpw-GGUF
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram y companions: https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- llamAmpere (repositorio): https://github.com/JakeATX/llamAmpere
- llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- UkisAI: https://ukisai.com
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
