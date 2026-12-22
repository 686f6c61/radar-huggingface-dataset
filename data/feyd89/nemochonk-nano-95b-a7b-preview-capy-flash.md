# Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash

## Resumen

NemoChonk-Nano-95B-A7B-Preview-capy-flash es un artefacto listo para servir del modelo Mistral 5 Nano (NemoChonk 95B, versión Preview) de Mistral, convertido por el usuario Feyd89 para el motor de inferencia capy-flash (v0.18.0 o superior). Se trata de un modelo MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, pensado para ejecutarse en dos GPU de 16 GB en paralelo tensorial (o una sola con 64 GB de RAM desde capy-flash v0.18.1), manteniendo los expertos enrutados en RAM del sistema con una caché en VRAM de los más calientes.

La conversión no aplica cuantización adicional: reproduce los pesos originales de Mistral con los expertos enrutados en MXFP4 (códigos E2M1 y una escala UE8M0 por cada 32 elementos) y el resto en MXFP8, BF16 o FP32. El modelo soporta decodificación especulativa MTP y hasta 1.048.576 tokens de contexto con la caché KV en RAM. Es relevante porque permite servir un MoE de 95B en hardware de consumo (dos RTX 5070 Ti) con endpoints compatibles con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE, 512 expertos enrutados por capa) con capas Gated DeltaProduct |
| Parametros totales | 95B (denominacion del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (KV cache en RAM); 131.072 tokens por defecto en el launcher |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atención, indexer, shared expert, FFN densa, proyecciones MTP), BF16/FP32 (resto); activaciones 16-bit |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | `.ninfer` (artefacto propietario de capy-flash en dos ficheros, 58.648.719.104 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 28 capas MoE, cada una con 512 expertos enrutados, más una capa MTP (multi-token prediction) que también incluye 512 expertos. Incorpora capas Gated DeltaProduct, un router, proyecciones latentes, claves del indexer, token embedding, output head y normas. Los expertos enrutados estaban originalmente en MXFP4 con escalas UE8M0 por bloque de 32 elementos; las proyecciones de atención, query del indexer, shared expert, FFN densa y entrada MTP se almacenan en BF16 con `qscale_weight` y se convierten a MXFP8 con los mismos valores que calcula la implementación de Mistral en vLLM al cargar. El resto de pesos permanece en BF16 o FP32.

La conversión se verificó comparando los 30.713 parámetros del artefacto con el checkpoint original, con 0 diferencias. El artefacto incluye el tokenizer `tekken.json` y `params.json` embebidos, y el chat template (v15) está integrado en capy-flash. Para la decodificación especulativa MTP se incluye una shortlist de 81.920 tokens candidatos (tokens de control, prefijo de IDs hasta 40.960 y los 40.960 tokens más frecuentes en cinco corpus: The Pile, issues y parches de software, Wikipedia en italiano, Alpaca en italiano y chats WildGuard). No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto en modo chat con template v15 integrado en capy-flash.
- Razonamiento y matemáticas (el ejemplo de la model card consulta `17*23`).
- Decodificación especulativa MTP con uno a tres tokens de borrador por ronda (desde capy-flash v0.19.1).
- Contexto largo de hasta 1.048.576 tokens con KV cache en RAM.
- Endpoints compatibles con OpenAI y Anthropic en el puerto 8080.
- Concurrencia de hasta 8 peticiones simultáneas.
- Capacidad de visión no incluida en este artefacto; existe un artefacto separado con torre de visión (`NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash`, capy-flash v0.19.1 o superior).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en hardware de consumo: con dos RTX 5070 Ti de 16 GB y 60 GiB de RAM libre se puede servir un MoE de 95B con endpoints OpenAI/Anthropic, adecuado para prototipos y despliegues locales sin clúster.
- Procesamiento de documentos largos: la ventana de hasta 1.048.576 tokens con KV cache en RAM permite analizar libros, expedientes o repositorios completos en una sola petición.
- Asistente de código en local: el modelo base Mistral 5 Nano está orientado a generación de texto y el artefacto expone API compatible con OpenAI, lo que facilita integrarlo en extensiones de editor o pipelines internos.
- Evaluación de modelos MoE en investigación: al reproducir bit a bit los pesos de Mistral con 0 diferencias verificadas, sirve para comparar el rendimiento de MXFP4/MXFP8 frente a otras implementaciones (por ejemplo, vLLM).
- Despliegue con concurrencia moderada: hasta 8 peticiones simultáneas con 4 GiB más 8 estados de RAM por conversación inactiva, útil para equipos pequeños o entornos de staging.
- Razonamiento matemático y consultas puntuales: el ejemplo de la model card muestra uso interactivo con `max_tokens` de 1024, adecuado para asistentes de cálculo y consultas técnicas.
- Servicio en una sola GPU: desde capy-flash v0.18.1, con una GPU de 16 GB y 64 GB de RAM se puede servir el modelo a aproximadamente la mitad de velocidad de decodificación, útil para desarrollo individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: dos GPU `sm_120` de 16 GB cada una en tensor parallel (probado en dos RTX 5070 Ti; no se requiere peer-to-peer). Desde capy-flash v0.18.1, una sola GPU de 16 GB es suficiente con 64 GB de RAM.
- RAM del sistema: aproximadamente 60 GiB libres (los expertos enrutados ocupan una asignación page-locked de 46 GiB); 4 GiB más 8 estados de RAM por conversación inactiva en modo TP=2; 1 GiB más 2 estados en modo TP=1.
- Disco: 62 GB.
- CPU: AVX-512 (F/BW/VL, BF16) o AVX2 + FMA; un hilo por núcleo físico para el cálculo de expertos en CPU (configurable con `--expert-cpu-threads N`).
- Sistema operativo y driver: Linux x86_64, driver NVIDIA con soporte CUDA 13.1 (R580 o superior).
- Latencia y throughput: no disponibles en cifras absolutas; la model card indica que en modo de una sola GPU la decodificación es aproximadamente la mitad de rápida que con dos GPU.
- Opciones de despliegue: capy-flash v0.18.0 o superior (launcher `serve-nemochonk-nano.sh`, endpoints OpenAI y Anthropic en el puerto 8080). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash | 95B totales / 7B activos | Hasta 1.048.576 tokens | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.ninfer` para capy-flash |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, checkpoint original de Mistral |
| Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, incluye torre de visión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Artefacto ligado a capy-flash v0.18.0 o superior: el formato `.ninfer` no es compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Requiere hardware específico: GPU `sm_120` (serie RTX 50), driver con CUDA 13.1 (R580+) y CPU con AVX-512 o AVX2+FMA; no funciona en GPU anteriores.
- La torre de visión no está incluida en este artefacto; hay que usar el artefacto Vision separado.
- La shortlist de borradores MTP omite entre el 0,2 % y el 2,6 % de los tokens según el corpus; solo afecta a los borradores, nunca al texto generado.
- Concurrencia máxima de 8 peticiones simultáneas; el launcher sirve una petición a la vez por defecto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la shortlist MTP incluye corpus en italiano e inglés, pero no se confirma el conjunto completo de idiomas del modelo.
- Es una versión Preview del modelo base, por lo que puede haber cambios en versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-capy-flash
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Artefacto con visión: https://huggingface.co/Feyd89/NemoChonk-Nano-95B-A7B-Preview-Vision-capy-flash
- Repositorio capy-flash: https://github.com/ValerioDolci/capy-flash
- Script de instalación: https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
