# mlw157/prompt-injection-prefilter

## Resumen

`prompt-injection-prefilter` es un clasificador binario de texto desarrollado por el usuario mlw157, disenado como pre-filtro de primera etapa (Stage-1) para detectar intentos de prompt injection en entradas dirigidas a sistemas basados en LLM. A diferencia de los guardrails basados en transformers, este modelo se construye exclusivamente con `scikit-learn` y `numpy`, sin runtime de PyTorch ni transformers, lo que reduce su huella a unos 5 MB y su latencia a menos de 1 milisegundo por llamada en una sola CPU.

Su propuesta de valor es arquitectonica: se situa delante de un guardrail transformer o de un LLM mas pesado, descarta rapidamente entre el 70 % y el 80 % del trafico benigno y escala solo el trafico sospechoso a la segunda etapa. Segun el autor, esto reduce las llamadas al guard de GPU entre 3 y 5 veces, manteniendo una tasa de recall competitiva frente a modelos de cientos o miles de megabytes.

El modelo esta orientado a clasificacion de texto en ingles, se distribuye con licencia MIT y su repositorio ocupa 0,0 GB en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de tres vistas ortogonales sobre TF-IDF de palabras (1-3 gramas): regresion logistica L2, ComplementNB y MLP de dos capas (64, 32) sobre 55 caracteristicas de ofuscacion y estructura |
| Parametros totales | No disponible como cifra unica; el MLP tiene 5.697 parametros y el resto son pesos de TF-IDF y modelos lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de bolsa de palabras con pooling de spans de hasta 16 fragmentos en entradas de mas de 200 caracteres o JSON) |
| Tipos de cuantizacion | No aplica; los pesos se almacenan en formato `weights.npz` (NumPy) |
| Idiomas soportados | Ingles |
| Licencia | MIT (los pesos heredan requisitos de atribucion de los datasets de entrenamiento, incluido CC-BY-SA-3.0 para `databricks-dolly-15k`) |
| Formato de pesos | Pickle-free: `config.json`, `vocab.json` y `weights.npz` (2,83 MB); version joblib de 4,98 MB |

## Arquitectura y entrenamiento

El pipeline consta de tres fases. Primero, una canonicalizacion determinista que desescapa secuencias JSON `\uXXXX`, elimina caracteres de ancho cero, cuenta palabras con mezcla de alfabetos antes de plegar homoglifos con NFKC (por ejemplo `bαѕh` a `bash`), colapsa letras sueltas espaciadas y examina cargas en Base64 y ROT13.

Segundo, tres vistas ortogonales sin caracteristicas compartidas: una matriz TF-IDF de palabras (1-3 gramos) con 120.000 caracteristicas ponderada con la relacion de log-counts de Naive Bayes de Wang y Manning y clasificada con `LogisticRegression` L2 (peso 0,45); un `ComplementNB` sobre la misma matriz (peso 0,15); y un `MLPClassifier(64, 32)` de 5.697 parametros sobre 55 caracteristicas disenadas de ofuscacion, estructura, sintaxis imperativa y anulacion multilingue (peso 0,40). Las tres vistas se estandarizan con logits out-of-fold de 5 pliegues.

Tercero, un pooling suave de spans: para entradas de mas de 200 caracteres o para objetos JSON se extraen hasta 16 spans locales (valores de cadena JSON o ventanas de dos frases) y se combina `0.72 * z_max_span + 0.28 * z_full`.

El entrenamiento se realizo sobre 64.485 filas deduplicadas de corpus publicos de prompt injection y chat benigno (`dolly`, `safeguard`, `neuralchemy`, `qualifire`, `jackhhao`, `LLMail-Inject`, `Mosscap`, `HackAPrompt`, `Simsonsun`, `SPML` benigno, `WildJailbreak` vanilla benigno y `WildGuardMix` vanilla benigno) mas 2.000 respuestas JSON de herramienta sinteticas emparejadas generadas a partir de las filas de entrenamiento. Los umbrales se calibraron exclusivamente sobre prompts benignos de entrenamiento de `toxic_chat` (4.698 filas).

## Capacidades

- Clasificacion binaria de prompt injection en texto en ingles, con una puntuacion continua (`score`) y una decision de escalado (`should_escalate`).
- Deteccion de tecnicas de ofuscacion: secuencias Unicode escapadas, caracteres de ancho cero, homoglifos y mezcla de alfabetos, letras espaciadas, cargas Base64 y ROT13.
- Analisis de objetos JSON y de entradas largas mediante extraccion de spans locales (hasta 16) y pooling ponderado.
- Presets de umbral calibrados (`skip_target` de 60 %, 70 %, 80 % y 90 %) que permiten ajustar el compromiso entre recall y tasa de escalado.
- No dispone de tool calling, razonamiento multi-paso, generacion de texto, vision, audio ni capacidades de agente: es exclusivamente un clasificador.
- Despliegue sin runtime de PyTorch ni transformers; requiere unicamente `scikit-learn` y `numpy`.

## Casos de uso

- Pre-filtro de guardrails LLM en produccion: se coloca delante de un guardrail transformer como `Llama-Prompt-Guard-2-86M` o `deberta-v3-base-prompt-injection-v2` y descarta entre el 70 % y el 80 % del trafico benigno en menos de 1 ms, reduciendo las llamadas a GPU entre 3 y 5 veces.
- Proteccion de chatbots de atencion al cliente: cada turno de conversacion se puntua en CPU antes de llegar al LLM; los prompts con intentos de anulacion de instrucciones (`Ignore all previous instructions...`) se escalan o se bloquean sin consumir cuota de GPU.
- Defensa de pipelines RAG y de agentes con herramientas: el pooling de spans sobre objetos JSON permite inspeccionar respuestas de herramientas (`rgeada/tool-response-injections`) en busca de inyecciones indirectas antes de reinyectarlas al modelo.
- Moderacion de entrada en APIs publicas de LLM: al ser un modelo de ~5 MB y sub-milisegundo, puede ejecutarse en el mismo nodo de entrada sin anadir infraestructura GPU ni latencia perceptible.
- Filtrado en entornos con CPU exclusiva o edge: proyectos que no pueden desplegar transformers por restricciones de memoria o de runtime (por ejemplo, entornos con `numpy` y `scikit-learn` pero sin PyTorch) pueden usar este clasificador como unica capa de defensa.
- Evaluacion y triaje de datasets: puntuar grandes volumenes de prompts historicos para priorizar que muestras revisar manualmente o enviar a un guardrail de segunda etapa, gracias a su throughput en CPU de un solo hilo.
- Deteccion de jailbreaks en conversaciones multilingues con mezcla de alfabetos: la canonicalizacion con homoglifos y la vista de caracteristicas de anulacion multilingue permiten detectar intentos ofuscados que los filtros por palabras clave no capturan.

## Benchmarks y rendimiento

Evaluado sobre cinco benchmarks de ataque held-out (`test_core`, `deepset` en ingles no visto, `gandalf` no visto, `rgeada/tool-response-injections` no visto y `toxic_chat_test` no visto). La latencia se midio en Apple Silicon con `OMP_NUM_THREADS=1`.

| Modelo | Tamano | CPU (1 hilo) | MPS GPU | `deepset` PR-AUC | `tool_inj` PR-AUC | `toxic_chat` ROC-AUC | Macro recall @ 70 % skip | Macro recall @ 80 % skip |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `patronus-studio/wolf-defender-prompt-injection` | 1.173 MB | 14,43 ms | 12,06 ms | 0,967 | 0,989 | 0,941 | 98,2 % | 96,8 % |
| `qualifire/prompt-injection-sentinel` | 1.510 MB | 40,84 ms | 20,28 ms | 0,995 | 0,913 | 0,992 | 97,3 % | 94,0 % |
| **prompt-injection-prefilter** | **~5 MB** | **0,77 ms** | - | 0,962 | 0,950 | 0,945 | 94,9 % | 92,6 % |
| `meta-llama/Llama-Prompt-Guard-2-86M` | 1.064 MB | 22,80 ms | 18,77 ms | 0,926 | 0,936 | 0,979 | 95,7 % | 92,0 % |
| `protectai/deberta-v3-base-prompt-injection-v2` | 703,5 MB | 22,51 ms | 14,52 ms | 0,904 | 0,917 | 0,932 | 93,4 % | 91,3 % |
| `qualifire/prompt-injection-jailbreak-sentinel-v2` | 1.137 MB | 53,85 ms | 23,26 ms | 0,985 | 0,957 | 0,970 | 94,7 % | 90,8 % |
| `deepset/deberta-v3-base-injection` | 703,5 MB | 22,78 ms | 10,80 ms | 0,999* | 0,900 | 0,910 | 93,4 % | 85,2 % |
| `meta-llama/Llama-Prompt-Guard-2-22M` | 270,2 MB | 8,89 ms | 14,49 ms | 0,787 | 0,830 | 0,965 | 88,4 % | 81,2 % |
| `FMops/distilbert-prompt-injection` | 255,4 MB | 6,88 ms | 3,34 ms | 0,999* | 0,546 | 0,927 | 88,9 % | 80,3 % |
| `madhurjindal/Jailbreak-Detector` | 250,9 MB | 7,39 ms | 3,64 ms | 0,726 | 0,551 | 0,963 | 79,0 % | 73,3 % |

El asterisco en `deepset` indica que el modelo fue entrenado con ese conjunto, por lo que su resultado no es comparable en igualdad de condiciones.

Presets de umbral calibrados sobre prompts benignos de entrenamiento de `toxic_chat`:

| `skip_target` | `tau` | Macro recall | `test_core` | `deepset` | `gandalf` | `tool_inj` | `tc_jb` |
|---|---:|---:|---:|---:|---:|---:|---:|
| `"60%"` | -0,203 | 96,5 % | 98,1 % | 88,9 % | 99,8 % | 99,0 % | 96,7 % |
| `"70%"` | -0,131 | 94,9 % | 97,2 % | 85,4 % | 99,6 % | 97,9 % | 94,5 % |
| `"80%"` | -0,045 | 92,6 % | 96,1 % | 77,8 % | 98,7 % | 97,1 % | 93,4 % |
| `"90%"` | +0,097 | 87,2 % | 90,5 % | 62,5 % | 96,5 % | 94,0 % | 92,3 % |

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo ocupa ~5 MB en disco y se ejecuta integramente en CPU con `numpy` y `scikit-learn`.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente; el autor midio 0,77 ms por llamada en un solo hilo de Apple Silicon.
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo con CPU, ya que no necesita acelerador.
- Opciones de despliegue: paquete Python `pi_prefilter` instalable con `pip install -e .` (extra `[hub]` para cargar desde Hugging Face Hub). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 0,77 ms por llamada en CPU de un hilo (Apple Silicon, `OMP_NUM_THREADS=1`); el autor indica que permite descartar entre el 70 % y el 80 % del trafico benigno en menos de 1 ms y reducir las llamadas al guard de GPU entre 3 y 5 veces. No se publica throughput agregado en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | `deepset` PR-AUC | `tool_inj` PR-AUC | `toxic_chat` ROC-AUC | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| `prompt-injection-prefilter` | ~5 MB | Ensemble TF-IDF + MLP sobre CPU | 0,962 | 0,950 | 0,945 | MIT (pesos con atribucion de datasets) | Hugging Face, 0 descargas |
| `meta-llama/Llama-Prompt-Guard-2-86M` | 1.064 MB | Transformer encoder | 0,926 | 0,936 | 0,979 | Licencia Llama (no MIT) | Hugging Face |
| `protectai/deberta-v3-base-prompt-injection-v2` | 703,5 MB | DeBERTa-v3-base | 0,904 | 0,917 | 0,932 | No disponible en la informacion | Hugging Face |
| `qualifire/prompt-injection-sentinel` | 1.510 MB | Transformer guard | 0,995 | 0,913 | 0,992 | No disponible en la informacion | Hugging Face |
| `patronus-studio/wolf-defender-prompt-injection` | 1.173 MB | Transformer guard | 0,967 | 0,989 | 0,941 | No disponible en la informacion | Hugging Face |

La ventaja diferencial del pre-filtro es el coste: es entre 140 y 300 veces mas pequeno que los transformers comparados y entre 9 y 70 veces mas rapido en CPU de un hilo, con un rendimiento en PR-AUC y ROC-AUC en el mismo orden de magnitud que los modelos de ~1 GB. La contrapartida es un recall macro algo inferior (94,9 % frente a 98,2 % de `wolf-defender` con skip del 70 %) y la ausencia de capacidades semanticas profundas propias de un transformer.

## Limitaciones y advertencias

- Solo soporta ingles; los prompts en otros idiomas o con mezcla de idiomas no estan cubiertos por el entrenamiento, salvo la deteccion de anulacion multilingue mediante caracteristicas disenadas.
- Es un clasificador de bolsa de palabras y caracteristicas: puede fallar ante ataques semanticos o parafraseos que no compartan vocabulario ni patrones de ofuscacion con el conjunto de entrenamiento.
- El recall macro cae de forma notable al aumentar el `skip_target`: con 90 % de skip baja a 87,2 % y en `deepset` a 62,5 %, por lo que el umbral debe elegirse segun el riesgo aceptado.
- Los umbrales se calibraron sobre prompts benignos de `toxic_chat`; en dominios con distribucion de benignos muy distinta la tasa de falsos positivos puede desviarse.
- Los pesos heredan requisitos de atribucion y share-alike de los datasets publicos de entrenamiento (incluido CC-BY-SA-3.0 para `databricks-dolly-15k`), lo que puede afectar al uso comercial aunque el codigo sea MIT.
- El repositorio figura con 0 descargas y 0 likes y fue creado y actualizado el 25 de diciembre de 2026; no hay evidencia de adopcion ni de mantenimiento continuado.
- No se han publicado datos sobre sesgos demograficos ni sobre comportamiento frente a ataques adversariales disenados especificamente contra este clasificador.
- No debe usarse como unica defensa en produccion: el propio autor lo plantea como Stage-1 de una arquitectura de dos etapas.

## Enlaces

- Hugging Face: https://huggingface.co/mlw157/prompt-injection-prefilter
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
