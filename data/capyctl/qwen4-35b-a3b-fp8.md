# capyctl/Qwen4-35B-A3B-FP8

## Resumen

capyctl/Qwen4-35B-A3B-FP8 es un reempaquetado de compatibilidad del modelo Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario capyctl. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son una copia byte a byte de los 33 shards safetensors del repositorio original, sin ninguna modificacion. El unico cambio real esta en los metadatos de configuracion y en la tokenizacion.

El objetivo del reempaquetado es que el modelo pueda cargarse en versiones estandar de vLLM 0.35.0 y SGLang 1.0.0 sin necesidad de ejecutar codigo remoto (trust_remote_code=False). Para ello se renombran los campos model_type y architectures en config.json (de qwen4_moe a qwen4_exp) y se promocionan los ficheros de tokenizer-compat/ a la raiz del repositorio, eliminando los ficheros .py personalizados.

Por su naturaleza, es relevante para equipos de infraestructura que despliegan Qwen4-35B-A3B en entornos con politicas estrictas de seguridad (sin ejecucion de codigo arbitrario) o que necesitan compatibilidad con versiones concretas de motores de inferencia. El modelo subyacente es un MoE de 35B parametros totales y 3B activos, cuantizado en FP8, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun model_type qwen4_exp / arquitectura Qwen4ExpForConditionalGeneration); incluye vision_config, por lo que es multimodal |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre indica 35B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | 3B (segun el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos en FP8; no se detallan otros formatos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards + model.safetensors.index.json), tamano de repo 60.2 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (MoE), con 35B parametros totales y 3B activos segun la nomenclatura A3B. La configuracion incluye un text_config y un vision_config, lo que indica soporte multimodal (texto e imagen). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este repositorio no es arquitectonica sino de empaquetado: renombra model_type, architectures, text_config.model_type y vision_config.model_type para que coincidan con el registro nativo de vLLM 0.35.0 y SGLang 1.0.0, y promociona los ficheros de tokenizer-compat/ (tokenizer.json, tokenizer_config.json, vocab.json, merges.txt, chat_template.jinja) a la raiz. Los pesos no se modifican (cero cambios en los 33 shards).

## Capacidades

- Generacion de texto y razonamiento (capacidad inferida del modelo base Qwen4-35B-A3B; no detallada en la informacion disponible).
- Capacidades multimodales: la presencia de vision_config sugiere soporte de entrada de imagen, aunque no se detallan tareas concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.
- Carga sin codigo remoto: compatible con trust_remote_code=False en vLLM 0.35.0 y SGLang 1.0.0.

## Casos de uso

- Despliegue en entornos con politica de no ejecucion de codigo remoto: el reempaquetado permite cargar el modelo en vLLM 0.35.0 o SGLang 1.0.0 con trust_remote_code=False, lo que encaja en infraestructuras con restricciones de seguridad que prohiben ejecutar ficheros .py del repositorio.
- Servicio de inferencia multimodal en produccion: al incluir vision_config y pesos FP8, el modelo puede servir peticiones de texto e imagen en GPUs con soporte FP8 (H100, L40S, etc.) usando los motores citados.
- Estandarizacion de versiones de motor: equipos que fijan vLLM 0.35.0 o SGLang 1.0.0 como version corporativa pueden usar este repo para evitar parches locales de registro de arquitectura.
- Pipelines de evaluacion reproducibles: al fijar una revision concreta del modelo base (96ea0a8503cae69ab63ba4710bce595e50d2998e) y pesos identicos, sirve como artefacto estable para benchmarks internos.
- Integracion en plataformas de model serving gestionadas: repos con tokenizer en raiz y sin codigo remoto simplifican la carga en plataformas que validan el contenido del repositorio antes de desplegar.
- Base para cuantizaciones posteriores: los pesos safetensors byte-identicos al original permiten generar versiones GGUF o AWQ a partir de este repo sin diferencias respecto al upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 y un repositorio de 60.2 GB, se necesita al menos ~60 GB de VRAM solo para pesos, mas memoria para KV cache y activaciones; no se dispone de cifras oficiales.
- GPU recomendadas: GPUs con soporte nativo FP8, como NVIDIA H100 o L40S; no se detallan recomendaciones oficiales.
- Compatibilidad con GPU de consumo: no es viable en GPUs de consumo de 24 GB en FP8 sin cuantizacion adicional; no hay datos de versiones GGUF en este repo.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 (explicitamente soportados con trust_remote_code=False); otros motores no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| capyctl/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos (nombre); 56.8B en metadatos | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B-FP8 (upstream) | mismos pesos | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (version no FP8) | 35B / 3B activos | no disponible | no disponible | no disponible en la informacion proporcionada |

La unica diferencia verificable frente al upstream es el empaquetado (config.json renombrado y tokenizer en raiz); los pesos son identicos. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Repositorio comunitario con 0 descargas y 0 likes: no hay validacion externa ni mantenimiento garantizado.
- Los pesos son byte-identicos al upstream; cualquier limitacion, sesgo o riesgo de alucinacion del modelo Qwen4-35B-A3B original aplica igualmente aqui.
- Discrepancia entre el nombre (35B) y los parametros totales reportados por el Hub (56.8B): conviene verificar antes de planificar capacidad.
- El renombrado de model_type a qwen4_exp solo funciona en las versiones citadas (vLLM 0.35.0, SGLang 1.0.0); en otras versiones puede fallar la carga.
- No se detallan idiomas soportados, contexto maximo ni capacidades de tool calling, lo que dificulta evaluar su idoneidad para produccion.
- Licencia Apache 2.0 permite uso comercial, pero al ser un reempaquetado conviene revisar tambien las condiciones del modelo base upstream.
- El modelo esta cuantizado en FP8: requiere hardware con soporte FP8 para rendimiento optimo; en GPUs sin soporte nativo puede degradarse o no cargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/capyctl/Qwen4-35B-A3B-FP8
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revision fijada del upstream: 96ea0a8503cae69ab63ba4710bce595e50d2998e
