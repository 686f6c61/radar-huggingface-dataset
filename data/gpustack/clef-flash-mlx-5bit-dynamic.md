# gpustack/Clef-Flash-MLX-5bit-dynamic

## Resumen

gpustack/Clef-Flash-MLX-5bit-dynamic es una cuantizacion mixta en formato MLX del modelo multimodal Cloudflare/clef-flash, orientada a Apple Silicon. El checkpoint emplea cuantizacion afin dinamica de 5 bits con `group_size = 64` y precision mixta por modulo (8, 6 y 5 bits) sobre el backbone, mientras preserva en BF16 la torre de vision y la cabeza de decision `joint_head.safetensors`. El resultado ocupa aproximadamente 7,77 GiB de pesos repartidos en 4 shards dentro de un repositorio de 8,4 GB.

El modelo base pertenece a la familia `qwen3_5` y se describe como un "decision-model" no autorregresivo de tipo SystemOne, con pipeline `image-text-to-text`. Su proposito es evaluar estados y responder preguntas estructuradas (por ejemplo, `is_ready` sobre un estado dado) mediante una cabeza de decision dedicada, en lugar de generar texto libre token a token. Se distribuye bajo licencia Apache 2.0.

Su relevancia actual es acotada pero especifica: permite ejecutar un modelo multimodal de decision en hardware Apple Silicon mediante MLX y el motor Genie, con un endpoint nativo `POST /v1/systemone`. No hay datos publicados de descargas, likes ni idiomas soportados, y el checkpoint es muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia `qwen3_5`, con torre de vision y cabeza de decision no autorregresiva (`JointSchemaHead`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX `affine`, `group_size = 64`, metodo `rtn`; precision mixta: 8 bits (`Q8G64`), 6 bits (`Q6G64`) y 5 bits (`Q5G64`); BF16 preservado en vision tower, normas, `A_log`, `dt_bias`, `conv1d` y `joint_head.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 shards, ~7,77 GiB de pesos, repositorio de 8,4 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Cloudflare/clef-flash, etiquetado con la arquitectura `qwen3_5`. La cuantizacion se aplica solo al backbone: las proyecciones restantes quedan en 5 bits (`Q5G64`), mientras que `lm_head`, `embed_tokens`, `in_proj_a`, `in_proj_b`, `k_proj`, `o_proj` y otros dos tipos de modulo se elevan a 8 bits (82 overrides), y `out_proj`, `down_proj`, `gate_proj` y `up_proj` a 6 bits (30 overrides). La torre de vision (`vision_tower.*`), las normas, `A_log`, `dt_bias` y `conv1d` se conservan en BF16, igual que `joint_head.safetensors` (~232,26 MiB), que se mantiene verbatim en BF16. Los tensores cuantizados usan empaquetado `affine` estandar de MLX con cabeceras alineadas a 64 bytes en safetensors, sin claves de relleno virtual, y los overrides de precision por modulo se declaran en `config.json`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable del checkpoint es la cuantizacion dinamica de precision mixta con overrides por modulo y la preservacion en BF16 de la cabeza de decision, que evita degradar la salida estructurada del modelo. El modelo base se describe como no autorregenerativo (SystemOne) para tareas de decision.

## Capacidades

- Evaluacion de decisiones estructuradas mediante la cabeza `joint_head.safetensors` y el endpoint `POST /v1/systemone`, con preguntas tipificadas (por ejemplo, `type: "noul"`) sobre un estado JSON de entrada.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), con torre de vision conservada en BF16.
- Generacion de texto conversacional segun el pipeline declarado (`conversational`).
- Razonamiento de un solo paso orientado a decision, no autorregresivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales: modo de decision SystemOne con esquema de preguntas y respuestas; no se mencionan modo thinking, audio ni otras modalidades.

## Casos de uso

- Enrutamiento y validacion de estados en pipelines de automatizacion: el modelo recibe un estado JSON (por ejemplo, `{"status": "ok"}`) y responde a preguntas tipificadas como `is_ready`, lo que permite usar la salida como condicion de continuacion en un flujo de trabajo sin parsear texto libre.
- Clasificacion multimodal en local sobre Apple Silicon: al conservar la torre de vision en BF16, puede evaluar pares imagen-texto en un Mac con MLX y Genie, sin depender de servicios en la nube.
- Asistentes de escritorio con verificacion de estado: integrado via `genie serve`, el endpoint `/v1/systemone` puede comprobar precondiciones (estado listo, campos completos) antes de ejecutar acciones del usuario.
- Control de calidad en pipelines de datos: la cabeza de decision puede usarse para responder preguntas booleanas o categoricas sobre registros estructurados, actuando como filtro previo a etapas mas costosas.
- Prototipado de agentes con puerta de decision: combinado con un LLM generativo, el modelo puede actuar como verificador de bajo coste que decide si una accion propuesta es valida antes de ejecutarla.
- Evaluacion de modelos de decision en investigacion: el checkpoint permite reproducir inferencia SystemOne en hardware de consumo Apple con un formato cuantizado y documentado, util para comparar precisiones y latencias frente al modelo base en BF16.
- Servicio conversacional multimodal ligero: el pipeline `conversational` y `image-text-to-text` permiten montar un chat local con imagenes en un Mac, siempre que el caso no exija contexto largo ni multilingueismo, datos no disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan aproximadamente 7,77 GiB en 4 shards; el repositorio completo son 8,4 GB. El consumo real de memoria unificada depende del contexto y de los buffers de inferencia, no disponibles.
- Hardware objetivo: Apple Silicon (macOS 14.0+ compatible, macOS 26.0+ recomendado segun la model card). No se indican GPU NVIDIA compatibles porque el formato es MLX.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente para ~8 GiB de pesos mas overhead; no se especifican modelos concretos de chip.
- Opciones de despliegue: Genie (`genie serve` o `genie start`), motor de inferencia de un solo binario para Apple Silicon con kernels Metal / Metal 4, dimensionado automatico de contexto UMA, cache de prefijo de 3 pistas y endpoint nativo `POST /v1/systemone`. Requiere Node.js 18+ para la instalacion via npm o pnpm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| gpustack/Clef-Flash-MLX-5bit-dynamic | no disponible | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | Cuantizacion mixta 5/6/8 bits, cabeza de decision en BF16 |
| Cloudflare/clef-flash | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar; misma familia `qwen3_5` |
| Otras cuantizaciones MLX de modelos `qwen3_5` | no disponible | no disponible | MLX safetensors | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinacion: no evaluado; al ser un modelo de decision no autorregresivo, el riesgo se concentra en respuestas estructuradas incorrectas ante estados ambiguos, pero no hay datos publicados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y no se declaran idiomas soportados; no debe asumirse cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clef-flash y de los componentes de terceros.
- Requiere Apple Silicon y el runtime MLX/Genie; no es desplegable directamente en vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La cuantizacion de 5 bits en las proyecciones base puede degradar la precision frente al modelo en BF16; no hay benchmarks que cuantifiquen esa perdida.
- El checkpoint es muy reciente (creado el 2026-12-17) y no tiene descargas ni likes registrados; no hay evidencia comunitaria de uso en produccion.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clef-Flash-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Motor Genie: https://github.com/gpustack/genie
