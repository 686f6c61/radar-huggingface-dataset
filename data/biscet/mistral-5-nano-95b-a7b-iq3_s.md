# biscet/Mistral-5-Nano-95B-A7B-IQ3_S

## Resumen

Mistral-5-Nano-95B-A7B-IQ3_S es una cuantizacion GGUF en formato IQ3_S del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el autor independiente Egor Prokhorov (biscet). No es un modelo nuevo, sino una redistribucion optimizada para inferencia local de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7B activos por token.

El modelo resuelve el problema de ejecutar un MoE de ~95B con un presupuesto de memoria moderado: aplica cuantizacion IQ3_S a los 56 tensores de expertos enrutados (14.336 expertos enrutados y 28 compartidos) y mantiene los 992 tensores restantes en su precision original (Q8_0, BF16 y F32). El repositorio incluye, como archivos opcionales, un modulo MTP en MXFP4 para decodificacion especulativa y un proyector de vision en Q8_0.

Su relevancia es practica: el artefacto principal ocupa 41,19 GiB, lo que permite desplegar un MoE de 95B en configuraciones consumer o mixtas GPU+CPU, como el propio setup del autor (RTX 3060 de 12 GiB mas Tesla V100 de 32 GiB). El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card declara `inference: false`, es decir, el autor no garantiza inferencia gestionada en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con modulo MTP opcional |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | ~7B (según el sufijo A7B del nombre; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (56 tensores de expertos enrutados); Q8_0, BF16 y F32 en los otros 992 tensores; MXFP4 en MTP; Q8_0 en vision |
| Idiomas soportados | no disponible (el tag declara `multilingual`) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" segun el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Otros datos del repositorio: tamano total 49,6 GB, biblioteca `gguf`, pipeline `text-generation`, creado el 2026-12-28, actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral Labs/AI con 95.192.439.439 parametros totales y unos 7B activos, segun la nomenclatura A7B. La model card indica que la cuantizacion afecta exclusivamente a los tensores de expertos enrutados: 14.336 expertos enrutados y 28 expertos compartidos, repartidos en 56 tensores. Los 992 tensores restantes conservan su precision original (Q8_0, BF16 y F32), lo que sugiere que el autor ha evitado cuantizar agresivamente atencion, embeddings, routers y capas normativas para preservar calidad.

El tag `mtp` indica soporte de Multi-Token Prediction: el archivo opcional MTP en MXFP4 (3,29 GiB) habilita decodificacion especulativa, un mecanismo que acelera la generacion proponiendo varios tokens y validandolos con el modelo principal. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas mas alla de las implicitas en la arquitectura MoE y el MTP.

## Capacidades

- Generacion de texto conversacional y multi-turno (tags `conversational`, `text-generation`).
- Razonamiento y generacion de codigo: capacidades esperables de un MoE de 95B, aunque no hay evaluaciones publicadas en la informacion disponible.
- Capacidad multilingue declarada por tag, sin lista de idiomas confirmada.
- Entrada de imagenes mediante el proyector de vision opcional Q8_0 (`mmproj`, 1,70 GiB).
- Decodificacion especulativa mediante el modulo MTP en MXFP4.
- No se documentan tool calling, function calling, modo de pensamiento ni capacidades de audio en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B con hardware mixto: cargando el GGUF IQ3_S y descargando pares de expertos de los bloques 12 y 18 a CPU, el autor consigue operar el modelo en un setup de RTX 3060 12 GiB + Tesla V100 32 GiB. Es el caso de uso principal del artefacto.
- Aceleracion de generacion con decodificacion especulativa: anadiendo el archivo MTP MXFP4 (3,29 GiB) se aprovecha el mecanismo de prediccion multi-token del modelo base para reducir latencia por token en entornos con llama.cpp.
- Asistentes conversacionales autoalojados: un MoE de 95B con 7B activos ofrece calidad de modelo grande con coste de inferencia de modelo mediano, adecuado para chat multi-turno en entornos con requisitos de privacidad.
- Procesamiento de documentos e imagenes: con el proyector de vision Q8_0 se puede construir un flujo multimodal basico (descripcion de imagenes, extraccion de informacion de capturas o escaneos) sin servidor remoto.
- Prototipado de agentes y razonamiento de varios pasos: la combinacion de capacidad de razonamiento de un 95B con coste por token bajo permite iteraciones rapidas en desarrollo; sin embargo, no hay confirmacion de soporte de tool calling en la informacion disponible.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta el reparto por tensor (56 tensores IQ3_S, 992 con precision original), lo que sirve como referencia para estudiar el impacto de cuantizaciones mixtas en MoE.
- Despliegue offline en equipos sin conexion: el GGUF es autocontenido (modelo, tokenizer y plantilla de chat en un solo archivo de 41,19 GiB) y el autor incluye un planificador offline (`planner.html`) para estimar el reparto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal IQ3_S ocupa 41,19 GiB, por lo que la carga completa en GPU exige al menos ~42-48 GiB de memoria de video, dependiendo de la longitud de contexto y del cache KV.
- Con los archivos opcionales: +3,29 GiB para MTP y +1,70 GiB para el proyector de vision.
- GPU recomendadas: una A100 80 GB o H100 permite cargar el modelo completo en una sola tarjeta. En tarjetas de 32 GiB (V100) o 24 GiB (RTX 3090/4090) es necesario offload de expertos a CPU.
- Configuracion del autor: RTX 3060 12 GiB + Tesla V100 32 GiB con reparto `--dual` 13/28 y los pares de expertos de los bloques 12 y 18 en CPU. El GGUF no requiere Volta.
- Opciones de despliegue: llama.cpp y runtimes que soporten la arquitectura `nemochonk` e IQ3_S; el autor menciona ThunderLLM como su setup de inferencia. No hay soporte confirmado en vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-IQ3_S (esta ficha) | 95B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | Cuantizacion GGUF IQ3_S, 41,19 GiB, con MTP y vision opcionales |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | ~7B | no disponible | no disponible | Modelo base sin cuantizar del que deriva este artefacto |
| Alternativas MoE open source equivalentes | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion IQ3_S en 56 tensores de expertos introduce perdida de precision frente al modelo base BF16/ F32; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- La model card declara `inference: false`: el autor no garantiza que el modelo se ejecute en la inferencia gestionada del Hub.
- Requiere un runtime que soporte la arquitectura `nemochonk` y el formato IQ3_S; no se confirma compatibilidad con vLLM, Ollama o TGI.
- La licencia es `mistral-5-ecosystem-open-weight-license` (tipo "other"); sus terminos no estan detallados en la informacion disponible, por lo que hay que revisar `LICENSE.md` antes de cualquier uso comercial.
- El soporte multilingue solo esta declarado por tag; no hay lista de idiomas ni evaluaciones.
- No se dispone de longitud de contexto, datos de alucinacion ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, y se creo el 2026-12-28: es un artefacto muy reciente y sin validacion comunitaria.
- Riesgo de alucinacion inherente a modelos de lenguaje: no disponible y no mitigado en la documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_S
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- ThunderLLM (setup de inferencia del autor): https://github.com/biscet/ThunderLLM
- Planificador offline: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_S/resolve/main/planner.html?download=true
- Sumas SHA-256: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_S/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/biscet/Mistral-5-Nano-95B-A7B-IQ3_S/blob/main/LICENSE.md
