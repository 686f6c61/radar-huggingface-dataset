# foudryx/Qwen4-35B-A3B-Pulse-24GB-Pro

## Resumen

Qwen4-35B-A3B-Pulse-24GB-Pro (`v2.44.0`) es una cuantizacion de alta precision del modelo MoE multimodal Qwen4-35B-A3B, publicada por el desarrollador foudryx bajo el runtime propietario `pulse-runtime`. El paquete esta disenado para ejecutar el backbone completo en una unica GPU NVIDIA de 24 GB: ocupa `18.6986 GiB` (`20.08 GB`) en VRAM, con las 40 capas MoE a 4 bits y atencion y cabeza de salida a 8 bits, sin expertos en 2 o 3 bits. El repositorio completo pesa `32.46 GB` e incluye una tabla de embeddings externa de `9.835 GiB` y un modulo de vision de `451 MiB` que no consume VRAM persistente.

El modelo resuelve el problema de servir un MoE de 35B parametros con capacidades de vision, video y contexto largo en hardware consumer de gama alta (RTX 3090, RTX 4090 o RTX 5090, `sm_75`-`sm_120`). El autor reporta una similitud coseno funcional media de `0.98643` frente a BF16 en las 40 capas verificadas individualmente. Es relevante porque propone un compromiso agresivo de precision y memoria, pero tambien por su principal advertencia: la inferencia end-to-end en una GPU fisica de 24 GB aun no ha sido verificada, solo proyectada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE), multimodal image-text-to-text, con runtime propietario `pulse-runtime` |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 512k por defecto (`--max-context 512k`); hasta 1M segun configuracion de slots KV (`10,240` slots para `1m`); memoria rodante HMLM mas alla de `max_seq_len - 512` |
| Tipos de cuantizacion | 4 bits en expertos (100% de las 40 capas), 8 bits en atencion y cabeza de salida; sin expertos en 2 o 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 para los pesos (derivados de Qwen/Qwen4-35B-A3B); runtime `pulse-runtime` bajo PolyForm Noncommercial 1.0.0 |
| Formato de pesos | Formato propio de `pulse-runtime` (rueda `pulse_runtime-2.44.0` para Windows amd64 y Linux x86_64); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La publicacion de foudryx no reentrena los pesos: aplica un esquema de cuantizacion por capas que mantiene precision de 4 bits en todos los expertos MoE y 8 bits en los modulos de atencion y la cabeza de salida. La reconstruccion de capas y el enrutamiento se validaron individualmente con una prueba negativa de control (routing aleatorio) que arrojo una coseno media de `0.05025`, confirmando la integridad del proceso. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en el modelo base.

Las innovaciones tecnicas declaradas son la gestion paginada de memoria KV neuronal, un modulo de vision de `451 MiB` cargado bajo demanda con `0.00 MiB` de VRAM persistente, y la opcion `--ple-io ram` para delegar la tabla de embeddings a RAM del sistema. El runtime incluye soporte de contexto largo con memoria rodante HMLM y API `v1/memory/*` para documentos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto hasta 512k tokens (1M con configuracion ampliada).
- Procesamiento de imagen y video mediante `pipeline image-text-to-text` con vision bajo demanda (endpoint `/v1/vision`).
- Razonamiento, codigo y matematicas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- API compatible con OpenAI en `http://127.0.0.1:8089/v1` para chat completions.
- Interfaz CLI interactiva (`pulse-serve --cli`) y compatibilidad con Open WebUI, LM Studio y el SDK `openai` de Python.
- Gestion de memoria documental explicita mediante las API `/v1/memory/*`.
- No se indica soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se indica modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: gracias a los 512k tokens de ventana y la memoria KV paginada, el modelo puede mantener conversaciones extensas con historial documental sin reentrenamiento.
- Analisis de documentos largos en escritorio local: el endpoint `/v1/memory/*` y la memoria rodante HMLM permiten indexar y consultar documentos extensos en una estacion de trabajo con una unica RTX 4090 o 3090.
- Revision de imagenes y video en local: el modulo de vision de `451 MiB` bajo demanda (sin VRAM persistente) encaja en flujos de inspeccion visual sobre hardware consumer, por ejemplo moderacion de contenido o descripcion de capturas.
- Asistente de programacion offline: el modelo base Qwen4-35B-A3B tiene capacidad de generacion de codigo; el despliegue en `127.0.0.1:8089` es compatible con Open WebUI y clientes compatibles con OpenAI, util en entornos sin acceso a la nube.
- Evaluacion y prototipado de MoE cuantizados: los datos publicados de cosine por capa (`0.98643` media, `0.98391` minima) sirven para estudiar el compromiso entre precision y huella de VRAM en arquitecturas MoE.
- Laboratorios academicos con licencia no comercial: el runtime PolyForm Noncommercial 1.0.0 permite uso personal, academico y de evaluacion gratuito, adecuado para grupos de investigacion con GPUs de 24 GB.
- Despliegue portatil en Windows o Linux x64: las ruedas precompiladas y los comandos `pulse-doctor` y `pulse-selftest` facilitan la puesta en marcha reproducible en estaciones con CUDA `sm_75`-`sm_120`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos cuantitativos publicados son de verificacion interna:

| Metrica | Valor | Notas |
|---|---|---|
| Tamano del backbone en GPU | `18.6986 GiB` (`20.08 GB`) | VRAM proyectada: `~19.5 GiB`, no verificada en GPU fisica de 24 GB |
| Repositorio completo (texto / con vision) | `29.79` / `30.23 GiB` (`32.46 GB`) | Incluye tabla de embeddings externa de `9.835 GiB` y vision de `451 MiB` |
| Precision de expertos en 40 capas | 100% 4 bits / 8 bits | 0 expertos en 2 o 3 bits |
| Coseno funcional frente a BF16 (media) | `0.98643` | Verificado capa a capa en GPU |
| Coseno funcional frente a BF16 (minima) | `0.98391` | Sobre las 40 capas |
| Control negativo con routing aleatorio (media) | `0.05025` | Confirma integridad de reconstruccion |

## Requisitos de hardware

- VRAM estimada: `~19.5 GiB` proyectados (`18.6986 GiB` de backbone medidos individualmente), mas host RAM de `~11 GiB` con `--ple-io ram` y `30.23 GiB` de disco.
- GPU recomendadas: NVIDIA con CUDA `sm_75`-`sm_120`, en concreto RTX 3090, RTX 4090 y RTX 5090 (24-32 GB). Compatible con Windows y Linux x64. AMD ROCm y Apple Silicon no estan soportados en `v2.44.0`.
- No cabe en GPUs consumer de gama media (por ejemplo, RTX 4060 Ti 16 GB): el flujo de verificacion del autor se limita a validar las 40 capas por separado, no la ejecucion end-to-end.
- Opciones de despliegue: servidor propio `pulse-serve` con API compatible con OpenAI en el puerto `8089`; integrable con Open WebUI, LM Studio, `curl` y el SDK `openai` de Python. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. No se reportan metricas de velocidad ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pulse-24GB-Pro | 35B totales / 3B activos | 512k (1M configurable) | Pesos Apache 2.0; runtime PolyForm Noncommercial 1.0.0 | Hugging Face, `pulse-runtime` | Coseno `0.98643` frente a BF16 (no benchmarks estandar) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | No disponible en la informacion disponible | Apache 2.0 | Hugging Face | No disponible en la informacion disponible |
| Alternativas cuantizadas de la familia Qwen4 en 24 GB | No disponible | No disponible | Variable segun autor | No disponible | No disponible |

## Limitaciones y advertencias

- La ejecucion end-to-end de las 40 capas en una GPU fisica de 24 GB no esta verificada: solo se ha validado capa a capa en una RTX 4060 Ti de 16 GB; la huella de `~19.5 GiB` es una proyeccion.
- El runtime `pulse-runtime` tiene licencia PolyForm Noncommercial 1.0.0: el uso comercial exige licencia aparte (`contact@foudryx.com`), aunque los pesos derivados del modelo base son Apache 2.0.
- Las herramientas de compresion offline son propietarias y no se incluyen en el repositorio.
- No hay soporte de AMD ROCm ni Apple Silicon en `v2.44.0`.
- La cuantizacion 4-bit/8-bit introduce una desviacion respecto a BF16 (coseno minimo `0.98391` en la peor capa), con el riesgo previsible de mayor deriva en tareas de razonamiento o codigo sensible a la precision, aunque no se han publicado evaluaciones en esos dominios.
- La lista de idiomas soportados no esta disponible.
- No se indica soporte documentado de tool calling, function calling ni agentes; el uso agente debe validarse antes de produccion.
- El modulo de vision carga imagenes locales desactivadas por defecto (`--vision-allow-dir` necesario), lo que puede limitar flujos con rutas de archivo del servidor.
- Existen riesgos habituales de alucinacion, sesgo y deriva contextual no evaluados en la informacion publicada; no hay cartas de sesgo disponibles.
- El modelo es una cuantizacion y no un fine-tune con datos adicionales: las capacidades son las del modelo base Qwen4-35B-A3B y no deben atribuirse mejoras de calidad a la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foudryx/Qwen4-35B-A3B-Pulse-24GB-Pro
- Guia de contexto y memoria del runtime: https://huggingface.co/foudryx/pulse-runtime/blob/main/README.md#context--memory-guide-by-task
- Repositorio del runtime: https://huggingface.co/foudryx/pulse-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://foudryx.com
- Contacto para licencias comerciales: contact@foudryx.com
