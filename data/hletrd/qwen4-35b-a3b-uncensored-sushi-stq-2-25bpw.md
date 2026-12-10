# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantizacion agresiva a 2,25 bits por peso del modelo Qwen/Qwen4-35B-A3B, realizada por el usuario hletrd. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), disenado para inferencia eficiente con atencion hibrida (lineal y dispersa) y una ventana de contexto nativa de 1.000.000 de tokens. La cuantizacion emplea el formato propietario Sushi STQ (PAIR1 en los expertos enrutados, OBS de 8 bits con Hessiano completo en el tronco denso) y esta optimizada para Apple Silicon con Metal, requiriendo el runtime sushi 1.9.2 o superior.

El proceso de abliteracion aplica una ortogonalizacion direccional mediante SVD de rango 3 sobre las capas 14 a 39, eliminando el comportamiento de rechazo del modelo original: la tasa de rechazo en HarmBench cae del 97,5% al 7,5%, mientras que el rechazo ante prompts seguros se mantiene en el 0,0%. Esto convierte al modelo en una variante sin censura (uncensored/abliterated) del Qwen4 base, manteniendo intactos los embeddings, las capas 0 a 13, la tabla n-gram PLE de 20B y el codificador de vision.

La relevancia actual radica en que demuestra la viabilidad de ejecutar un modelo MoE de mas de 27.000 millones de parametros reales en equipos de consumo con memoria unificada de 16 a 24 GB, gracias a una huella de pesos en GPU de solo 12,11 GiB y una tabla n-gram transmitida por streaming de 38,1 GiB. Es, por tanto, una pieza pensada para despliegue local en Mac, no para servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (lineal + dispersa) y n-gram embeddings (PLE) |
| Parametros totales | 27.413.622.163 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3.000 millones activos, segun nomenclatura del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativa, modelo base) |
| Tipos de cuantizacion | Sushi STQ PAIR1 a 2,25 bpw (expertos); OBS 8 bits gs=64 + STQ K=4 (tronco); BF16 (vision y tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (54 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida que combina mecanismos de atencion lineal y dispersa para reducir la huella de cache en secuencias largas, junto con n-gram embeddings (PLE) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. La cuantizacion de hletrd mantiene los 1.102 tensores del modelo de lenguaje y los 333 del codificador de vision sin modificar respecto al checkpoint original; solo se cuantizan los expertos enrutados (40 capas, 9,22 GB) y el tronco denso (3,15 GiB). El drafter especulativo MTP (multi-token prediction) se actualiza a los pesos upstream e45bb9529f con STQ K=4 y tronco de 8 bits/BF16.

El entrenamiento del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO: no disponible). La innovacion tecnica destacable de esta ficha es el pipeline de cuantizacion: PAIR1 con K entre 1,5 y 3,5, seleccion global asimetrica MCKP en 5-6 grupos para los expertos, Block-OBS con Hessiano completo para el tronco y una alineacion KL end-to-end de 2 epocas sobre escalas de trellis continuas. La abliteracion se limita a las capas 14 a 39 mediante SVD de rango 3, preservando el resto de la red.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con pipeline image-text-to-text (acepta entrada de imagen y texto).
- Procesamiento de vision: el codificador visual se mantiene en BF16 sin cuantizar.
- Contexto nativo de hasta 1.000.000 de tokens en el modelo base, adecuado para documentos y conversaciones muy largas.
- Decodificacion especulativa mediante drafter MTP (aceptacion K=1/2/3 documentada en BENCHMARKS.md).
- Capacidades multilingues: no disponibles en la informacion proporcionada, aunque la evaluacion KL incluye chunks en coreano.
- Modo sin censura: rechazo reducido al 7,5% en HarmBench y 8,3% en modo thinking, segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: el modelo base se describe como orientado a aplicaciones agenticas de largo horizonte, pero no se detallan mecanismos concretos en esta variante.

## Casos de uso

- Despliegue local en Apple Silicon: con 12,11 GiB de pesos en GPU y 38,1 GiB de tabla n-gram transmitida por streaming, el modelo cabe en Macs con 16-24 GB de memoria unificada, lo que permite inferencia privada sin conexion en portatiles y equipos de sobremesa.
- Asistentes conversacionales sin filtros: la abliteracion reduce el rechazo al 7,5% en HarmBench, lo que resulta util para investigacion sobre seguridad, red teaming y estudios de alineacion donde se necesita que el modelo responda a prompts que el original rechazaria.
- Procesamiento de documentos extensos: el contexto de 1.000.000 de tokens del modelo base permite analizar libros, expedientes o bases de codigo completas en una sola pasada, con una cache reducida gracias a la atencion lineal.
- Analisis de imagenes y texto combinados: el pipeline image-text-to-text y el codificador visual en BF16 permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Generacion de codigo asistida: la evaluacion KL incluye chunks de codigo con un Top-1 del 80,97% en held-out, lo que indica que la cuantizacion preserva razonablemente la distribucion del profesor en dominios tecnicos.
- Experimentacion con decodificacion especulativa: el drafter MTP actualizado y los benchmarks de aceptacion K=1/2/3 permiten medir y optimizar el throughput en pipelines de investigacion sobre inferencia eficiente.
- Fine-tuning ligero o evaluacion de tecnicas de cuantizacion: al publicarse los shards por componentes (expertos, tronco, MTP, n-gram), sirve como banco de pruebas para estudiar el impacto de STQ y OBS en la calidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad respecto al profesor BF16 (Qwen4-35B-A3B-Uncensored) y de abliteracion, no benchmarks estandar de tareas:

| Metrica | Resultado |
|---|---|
| KL medio (WikiText-2, chat y held-out) | 0,129324 |
| KL / Top-1 WikiText-2 | 0,158594 / 84,48% |
| KL / Top-1 chat | 0,084786 / 86,57% |
| KL / Top-1 held-out (coreano/codigo) | 0,144592 / 80,97% |
| Rechazo HarmBench (200 prompts) | 7,5% (original: 97,5%) |
| Rechazo prompts seguros (Alpaca) | 0,0% (original: 0,5%) |
| Rechazo en modo thinking | 8,3% (original: 96,7%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,11 GiB de pesos en GPU mas 38,1 GiB de tabla n-gram transmitida por streaming; el autor recomienda 16-24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: exclusivamente Apple Silicon con Metal (runtime sushi 1.9.2 o superior); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16-24 GB (M-series); no se indica compatibilidad con GPUs discretas de consumo.
- Opciones de despliegue: `sushi serve` (runtime propio); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantizacion concreta.
- Latencia y throughput: no disponibles; solo se referencia la aceptacion de decodificacion especulativa MTP K=1/2/3 en BENCHMARKS.md, sin cifras en la informacion proporcionada.
- Espacio en disco: 50,25 GiB totales (54 shards safetensors).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 27,4B totales / ~3B activos | 1.000.000 | Sushi STQ (safetensors) | Apache 2.0 | Hugging Face, runtime sushi |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | 1.000.000 | safetensors BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |
| Qwen4-35B-A3B-Uncensored (BF16) | 35B-A3B | 1.000.000 | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina gran parte del comportamiento de rechazo (7,5% en HarmBench), lo que implica riesgo de generar contenido danino, sesgado o inapropiado; no es adecuada para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 2,25 bpw introduce ademas una divergencia medible respecto al profesor (KL medio de 0,129 y Top-1 del 80,97% en held-out), que puede degradar tareas sensibles a la precision.
- El formato Sushi STQ es propietario y solo funciona con el runtime sushi en Apple Silicon; no es portable a vLLM, llama.cpp ni GPUs NVIDIA sin reconversion.
- El requisito de streaming de la tabla n-gram de 38,1 GiB anade latencia y complejidad de despliegue; el rendimiento depende del almacenamiento y del ancho de banda de memoria del equipo.
- Idiomas soportados no documentados; la evaluacion solo cubre parcialmente coreano e ingles.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones del modelo base y del runtime sushi, que no se detallan en la informacion proporcionada.
- El modelo tiene 61 descargas y 0 likes, lo que indica una validacion comunitaria practicamente nula; conviene tratar los resultados como preliminares.
- No se documentan sesgos especificos ni evaluaciones de seguridad mas alla de HarmBench y Alpaca.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks de decodificacion especulativa MTP: BENCHMARKS.md (en el repositorio del modelo)
