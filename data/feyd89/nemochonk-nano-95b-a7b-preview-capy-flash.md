# Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano - NemoChonk 95B (Preview) de Mistral, convertido por el usuario Feyd89 para el motor de inferencia capy-flash (v0.18.0 o superior). Se trata de un modelo MoE de 95.000 millones de parametros totales con 7.000 millones activos, empaquetado en formato `.ninfer` con los expertos enrutados en MXFP4 y el resto de pesos en MXFP8, BF16 o FP32, sin recuantizacion adicional respecto a la release original.

Su relevancia practica es notable: permite ejecutar un modelo de 95B en dos GPU consumer de 16 GB (por ejemplo, dos RTX 5070 Ti) en paralelo tensorial, manteniendo los expertos en RAM del host con una cache en VRAM de los mas usados, decodificacion especulativa MTP y hasta 1.048.576 tokens de contexto con la KV cache en RAM. Requiere capy-flash v0.18.0+, Linux x86_64, driver CUDA 13.1 (R580+) y, desde v0.22.1, unos 38 GiB de RAM libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 28 capas MoE, capas Gated DeltaProduct, capa MTP y torre de vision (no incluida en este artefacto) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (KV cache en RAM); 131.072 tokens por defecto en el launcher |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (attention, shared expert, dense FFN, MTP input), BF16/FP32 (router, embeddings, norms, Gated DeltaProduct); activaciones en 16 bits con acumulacion FP32 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el shortlist de drafts menciona corpus en ingles e italiano) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | `.ninfer` (artefacto propietario de capy-flash, en dos ficheros), con `tekken.json` y `params.json` embebidos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 28 capas MoE, cada una con 512 expertos enrutados, mas una capa MTP (multi-token prediction) para decodificacion especulativa. Incorpora capas Gated DeltaProduct (un mecanismo de estado lineal/atencion hibrida) junto con atencion clasica, un indexer para seleccion de contexto, shared expert y dense FFN. La torre de vision existe en la release original pero no esta incluida en este artefacto (hay una variante Vision separada).

La conversion realizada por Feyd89 no modifica los valores numericos: los expertos enrutados se copian tal cual en MXFP4 (codigos E2M1 y una escala UE8M0 por cada 32 elementos), y las proyecciones que Mistral almacena en BF16 con `qscale_weight` se convierten a MXFP8 replicando bit a bit la cuantizacion que hace la implementacion de vLLM al cargar. La verificacion con `tools/ref_m5/check_conversion.py` reporta 0 diferencias en los 30.713 parametros del artefacto. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles e italiano (segun los corpus usados para el shortlist de drafts; no hay lista oficial de idiomas).
- Razonamiento y matematicas (la model card incluye un ejemplo de aritmetica: "What is 17*23?").
- Codigo y parches de software (los corpus del shortlist incluyen software issues y patches).
- Decodificacion especulativa mediante capa MTP con un draft token por ronda (hasta tres desde v0.19.1), verificado sobre todo el vocabulario.
- Contexto muy largo: hasta 1.048.576 tokens con KV cache en RAM.
- Endpoints compatibles con OpenAI y Anthropic en el launcher de capy-flash.
- Capacidades de vision solo en el artefacto hermano `NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash` (capy-flash v0.19.1+).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un modelo de 95B en hardware consumer: con dos RTX 5070 Ti de 16 GB y 38 GiB de RAM libre se puede servir el modelo en tensor parallel, lo que permite experimentar con un MoE de gran escala sin GPU de datacenter.
- Analisis de documentos largos: la ventana de hasta 1.048.576 tokens con KV cache en RAM permite procesar libros completos, repositorios o expedientes extensos en una sola pasada.
- Asistencia de programacion con contexto de repositorio: el modelo puede recibir grandes volcados de codigo y parches (los corpus del shortlist incluyen software issues y patches) y generar cambios coherentes con el contexto.
- Atencion al cliente multilingue (ingles/italiano): conversaciones multi-turno con estado en RAM (4 GiB mas 8 estados por conversacion inactiva) y endpoints compatibles con OpenAI/Anthropic para integrarse en backends existentes.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la ventana de 131.072 tokens por defecto en el launcher permite incluir muchos fragmentos recuperados sin trocear en exceso.
- Evaluacion e investigacion de decodificacion especulativa: la capa MTP y el shortlist de 81.920 tokens permiten medir el impacto de distintos esquemas de draft en throughput y latencia.
- Servicio local en estaciones de trabajo con AVX-512: el computo de expertos que no caben en VRAM se hace en CPU con un hilo por nucleo fisico, lo que habilita despliegues en equipos de escritorio potentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta datos de cobertura del shortlist de drafts (porcentaje de tokens fuera del shortlist en conjuntos de validacion): 1,5 % en The Pile, 2,6 % en software, 0,7 % en Wikipedia en italiano, 0,2 % en Italian Alpaca y 0,4 % en chats. Tambien menciona una tabla de rendimiento segun RAM libre al arranque (capas en VRAM sola) que aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM: dos GPU `sm_120` de 16 GB cada una (probado en dos RTX 5070 Ti; no se requiere peer-to-peer). Desde capy-flash v0.18.1 basta una GPU de 16 GB en una maquina con 64 GB de RAM.
- RAM del host: 38 GiB libres con capy-flash v0.22.1 o superior (unos 60 GiB antes); los expertos enrutados ocupan 46 GiB de RAM paginada y el launcher los ajusta a la RAM disponible, dejando las primeras capas solo en VRAM (1,6 GiB de RAM menos por capa).
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA.
- Disco: 62 GB.
- Driver: NVIDIA con soporte CUDA 13.1 (R580 o superior).
- Sistema: Linux x86_64.
- Opciones de despliegue: capy-flash v0.18.0+ (unico motor soportado por el formato `.ninfer`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; la model card referencia una tabla de 12 prompts con respuestas de 256 tokens en dos tarjetas y una sola peticion, pero los valores no aparecen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-capy-flash (este) | 95B totales / 7B activos | Hasta 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.ninfer` para capy-flash |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face, safetensors (release original) |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | 95B totales / 7B activos | No disponible en la informacion | mistral-5-ecosystem-open-weight-license | Hugging Face, incluye torre de vision |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Este artefacto no incluye la torre de vision; para imagenes hay que usar la variante Vision.
- Requiere un motor especifico (capy-flash) y un formato propietario (`.ninfer`); no es directamente usable en vLLM, llama.cpp u Ollama.
- Dependencia fuerte de hardware concreto: GPU `sm_120` (Blackwell), driver R580+, CPU con AVX-512 o AVX2+FMA y Linux x86_64.
- El shortlist de drafts omite entre el 0,2 % y el 2,6 % de los tokens segun el corpus; solo afecta a los drafts, nunca al texto generado, pero puede reducir la tasa de aceptacion de la decodificacion especulativa.
- El artefacto esta marcado como Preview; el modelo base tambien es una preview de Mistral 5 Nano.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- No hay informacion publicada sobre sesgos, tasa de alucinacion ni idiomas oficialmente soportados.
- El launcher sirve una peticion a la vez por defecto, lo que limita el despliegue en produccion con concurrencia alta.
- La RAM necesaria (38-60 GiB) y el disco (62 GB) son elevados para estaciones de trabajo modestas.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante con vision: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalacion: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
