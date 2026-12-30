# jalenluorion/DeepSeek-V4.1-Flash-prefetchable-store

## Resumen

DeepSeek-V4.1-Flash-prefetchable-store es un empaquetado alternativo del modelo DeepSeek-V4.1-Flash de DeepSeek, con 510.000 millones de parametros y arquitectura Mixture-of-Experts (MoE) combinada con tablas de memoria Engram. Lo publica el usuario jalenluorion bajo licencia MIT, y su proposito no es entrenar un modelo nuevo, sino redistribuir los pesos del modelo base en un formato optimizado para el motor de inferencia C++/Metal `prefetchable-store`, que respalda los expertos en SSD y los carga de forma asincrona en una cache de memoria acotada.

El empaquetado esta disenado para ejecutarse en Macs con Apple Silicon de 32 GB de RAM o mas. Los 15.360 expertos enrutados (384 por capa en 40 capas, top-k = 6, cuantizacion MXFP4) y las tablas Engram en FP8 residen en disco y se transmiten al vuelo, mientras que las capas de atencion (MLA), los expertos compartidos y los embeddings permanecen residentes en memoria. El repositorio ocupa 501,3 GB.

Su relevancia actual radica en que propone una via para ejecutar modelos MoE de escala frontera en hardware consumer con memoria unificada limitada, mediante enrutamiento consciente de cache (`DMG2-SW`) que reduce los fallos de cache LRU simulados en un 64,02 % con una divergencia KL de 0,13930 respecto a la ejecucion exacta. Es un proyecto experimental, sin descargas ni likes en el momento de la consulta, no un lanzamiento oficial de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE + memoria Engram (atención MLA, 40 capas) |
| Parametros totales | 510.000 millones (510B) |
| Parametros activos | 6 expertos enrutados por token de 384 por capa (15.360 expertos en total) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; FP8 para tablas Engram; Q8 para pesos residentes (`resident_q8`) |
| Idiomas soportados | No disponibles (el autor indica "Text only") |
| Licencia | MIT |
| Formato de pesos | MXFP4/FP8 propietario (`store/layer_00..39.bin`, `engram/layer_01.rows.partNN`, `engram/layer_14.rows.partNN`) y safetensors para embeddings (`embeddings.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, de arquitectura Mixture-of-Experts con atencion Multi-head Latent Attention (MLA) y dimension oculta de 5120 en sus 40 capas. Cada capa contiene 384 expertos enrutados, de los cuales se activan los 6 mas altos por token (top-k = 6), distribuidos en 15.360 expertos totales. Ademas, el modelo incorpora tablas de memoria Engram (en las capas 01 y 14) que almacenan n-gramas de tokens mediante hashing (`engram_hash.npz`), una innovacion que amplia el acceso a memoria factual mas alla de los parametros densos. Los expertos compartidos y las capas de atencion residen en memoria; los expertos enrutados y las tablas Engram se almacenan en SSD.

El empaquetado no menciona datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base y no estan en la informacion disponible. La innovacion tecnica del repositorio es el enrutamiento consciente de cache: un sesgo de gate por capa `DMG2-SW` (30,7 KB) que favorece la reutilizacion de expertos ya cargados, combinado con un numero dinamico de expertos activos (`dynk`) y descarte de expertos ausentes en modo `fast`. El modo `exact` garantiza ejecucion sin perdida respecto a los pesos almacenados, con identidad de tokens entre ejecuciones.

## Capacidades

- Generacion de texto (el autor indica "Text only"; sin soporte multimodal).
- Razonamiento y generacion de codigo, sujetos al comportamiento del modelo base DeepSeek-V4.1-Flash.
- Dos modos de ejecucion: `exact` (sin perdida) y `fast` (con enrutamiento aproximado y descarte de expertos).
- API local compatible con OpenAI y Anthropic mediante `dmserve.py`.
- Ejecucion en Apple Silicon con Metal y respaldo en SSD.
- No se documentan capacidades de tool calling, agentes, multilingues, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 510B en un Mac de 32-128 GB: el reparto en SSD permite generar texto con el modelo completo sin cargar los 15.360 expertos en RAM, usando `fetch.py` para descargar y recomponer los fragmentos `.partNN`.
- Servidor de API local para desarrollo: `dmserve.py` expone un endpoint compatible con OpenAI/Anthropic en el puerto 8090, util para probar aplicaciones que esperan esas interfaces sin salir del entorno local.
- Prototipado de agentes con contexto de razonamiento pesado: el modo `exact` mantiene identidad de tokens entre ejecuciones, lo que facilita la depuracion determinista.
- Investigacion sobre enrutamiento MoE consciente de cache: el sesgo `DMG2-SW` y los parametros `lam` y `dynk` permiten experimentar con politicas de carga de expertos y medir el compromiso perdida de calidad / tasa de fallos de cache.
- Evaluacion de modelos en entornos con memoria unificada limitada: permite medir la viabilidad de ejecutar modelos de 510B en hardware sin VRAM dedicada.
- Integracion como backend de investigacion en dialectos de DeepSeek: al ser un empaquetado del modelo base, sirve para estudiar la arquitectura Engram + MLA sin reentrenar.
- Benchmarking de motores C++/Metal: el repositorio incluye perfiles y manifiestos (`moved-store.json`) con checksums SHA-256 para reproducir mediciones de latencia y cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas internas del motor:

| Metrica | Modo exacto | Modo fast (`DMG2-SW`, `lam=7.00`) | Modo fast (`lam=2.00`) |
|---|---|---|---|
| Divergencia KL respecto a la ejecucion exacta | 0 (referencia) | 0,13930 (por debajo del umbral `W3_g64` de 0,23812) | No disponible |
| Reduccion de fallos de cache LRU simulados | No aplica | -64,02 % | -36,54 % |
| Delta de NLL | No aplica | No disponible | -0,01772 |

## Requisitos de hardware

- Perfil oficial: Apple Silicon con 32 GB a 128 GB o mas de memoria unificada.
- Los pesos residentes (`dmeng_resident.bin`, `embeddings.safetensors`) ocupan memoria; el resto del modelo (501,3 GB de repositorio) permanece en SSD y se transmite de forma asincronica a una cache de memoria bloqueada de tamano acotado.
- No se documenta soporte para GPU NVIDIA ni para CUDA; el motor es C++/Metal.
- No se indican estimaciones de VRAM para cuantizaciones alternativas ni de latencia o throughput; no disponibles.
- Opciones de despliegue: motor propio `prefetchable-store` (`build/dmeng`), servidor local `dmserve.py` (compatible con OpenAI y Anthropic) y `python/fetch.py` para descarga y recomposicion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / Hardware | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-prefetchable-store (este) | 510B (MoE, 6 activos/token) | No disponible | MIT | Apple Silicon 32 GB+ | Empaquetado SSD-backed con `prefetchable-store` |
| deepseek-ai/DeepSeek-V4.1-Flash | 510B (MoE) | No disponible | MIT | Formato original de DeepSeek | Modelo base; requisitos de hardware no disponibles |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Empaquetado experimental: 0 descargas y 0 likes en el momento de la consulta; no es un lanzamiento oficial de DeepSeek.
- Requiere 501,3 GB de almacenamiento en SSD para los pesos, y la calidad en modo `fast` se degrada respecto a `exact` (KL 0,13930 en el mejor caso reportado, aunque el autor afirma que mejora el umbral `W3_g64`).
- El modo `fast` descarta expertos ausentes (`drop`) y reduce dinamicamente el numero de expertos activos (`dynk`), lo que puede afectar a la calidad en dominios poco representados en la cache.
- Solo texto; sin soporte multimodal.
- Idiomas soportados no documentados.
- Riesgo de alucinacion no evaluado en el material disponible; los benchmarks de calidad no estan publicados.
- Licencia MIT en el empaquetado; conviene verificar las condiciones de uso comercial del modelo base.
- Dependencia de una toolchain especifica: cmake, compilador C++, Metal, `huggingface_hub`, `tokenizers` y `jinja2`.
- Los planes de enrutamiento y checksums estan en `moved-store.json`; no hay garantia de compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/jalenluorion/DeepSeek-V4.1-Flash-prefetchable-store
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Repositorio del motor: https://github.com/jalenluorion/prefetchable-store
- Documentacion de modelos: https://github.com/jalenluorion/prefetchable-store/blob/main/docs/MODELS.md
