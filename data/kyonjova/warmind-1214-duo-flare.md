# kyonjova/WARMIND-1214-DUO-FLARE

## Resumen

WARMIND-1214-DUO-FLARE es un paquete de inferencia empaquetado para el runtime nativo en Rust Flare, construido sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT) y el sidecar de steering `jcartu/WARMIND-1214-Steering-Sidecar`. No modifica los pesos base: combina el checkpoint original con un sidecar de 668,1 KiB que permite activar o desactivar un subspace steering (WARMIND-1214) por peticion HTTP mediante el parametro `core_parameters.steering_scale` (0.0 = comportamiento stock, 1.0 = steering completo).

El paquete esta orientado a hardware NVIDIA DGX Spark (`GB10` / `SM121`) en configuraciones de 3 o 4 nodos con tensor-parallel (TP3 y TP4, `LCM=12`), con un tamano unificado de 481,22 GiB (74,01 GiB por rank en TP4; 96,6-96,7 GiB por rank en TP3). Incluye soporte de texto y vision, prefill empaquetado, escalas CSF por experto, decodificacion especulativa MTP con `D=7` adaptativo y aislamiento de cache KV por parametros para que peticiones con y sin steering convivan en el mismo batch sin contaminarse.

Su relevancia radica en que demuestra un patron de despliegue reproducible para modelos de gran escala en clusters pequenos de DGX Spark, con colectivos compatibles con RoCEv2 conmutado, anillos sin switch y cadenas abiertas de 3 nodos, y verificacion criptografica del publicador (Ed25519) en la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base DeepSeek-V4.1-Flash-1214; el paquete usa escalas CSF por experto, lo que sugiere arquitectura MoE) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (tag `mxfp4`); no se detallan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Formato propietario de Flare (runtime Rust con kernels CUDA precompilados); no compatible con safetensors/GGUF estandar en Transformers, vLLM, SGLang ni llama.cpp |
| Tamano del paquete | 481,22 GiB unificado (74,01 GiB/rank en TP4; 96,6-96,7 GiB/rank en TP3) |
| Hardware objetivo | 3 o 4 nodos NVIDIA DGX Spark (GB10 / SM121) |
| Tensor parallel | TP3 y TP4 (`LCM=12`) |
| Sidecar de steering | 668,1 KiB (`warmind-1214-steering.safetensors`, SHA-256 `eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f`) |
| Commit del modelo base | `1589ebaad349c28fa53ee02584ff0b48c1728522` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: reutiliza integramente los pesos de `DeepSeek-V4.1-Flash-1214` y anade un sidecar de steering de 668,1 KiB que define un subespacio de activacion aplicable en tiempo de inferencia. El runtime Flare ejecuta kernels CUDA precompilados y grafos de ejecucion capturados directamente en GPU, sin Python, sin conversion de modelo y sin compilacion en tiempo de ejecucion. El formato resultante es propio de Flare y no es cargable por Transformers, vLLM, SGLang ni llama.cpp.

Tecnicamente destacan varios elementos: decodificacion especulativa MTP con profundidad adaptativa `D=7`; escalas CSF por experto; prefill empaquetado; aislamiento de cache KV con sal por parametros para separar checkpoints de peticiones con y sin steering; colectivos RoCEv2 asimetricos con row-sharding para prefill y atencion; y steering DUO fusionado en Triton. El conmutado por peticion se expone como `core_parameters.steering_scale` en `[0.0, 1.0]` sobre los endpoints `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/responses`, `/v1/messages`).
- Soporte multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Steering por peticion: activacion de WARMIND-1214 (`steering_scale=1.0`) o comportamiento stock (`0.0`) en la misma instancia y en el mismo batch.
- Aislamiento de cache KV por parametros de steering para evitar contaminacion entre peticiones.
- Log-probabilidades de prompt (`--prompt-logprobs`) y verificacion DUO.
- Sharding de tokens de embedding (`--shard-embed-tokens`).
- Decodificacion especulativa MTP adaptativa (`D=7`).
- Colectivos RoCEv2 universales: cluster conmutado a 200 Gb/s, anillo sin switch de 4 Sparks (`--roce-ring --roce-proxy`) y cadena abierta de 3 Sparks (`--roce-chain --roce-proxy`).
- Verificacion de firma Ed25519 del publicador (`publisher.json`) en descarga y carga.
- No se documentan en la informacion disponible capacidades especificas de tool calling, uso de agentes, matemeticas, codigo ni thinking mode.

## Casos de uso

- Despliegue on-premise de un modelo de gran escala en 3 o 4 DGX Spark: el paquete unificado TP3/TP4 permite levantar el modelo sin conversion previa ni dependencias Python, con colectivos RoCEv2 adaptados a clusters pequenos.
- Evaluacion A/B de steering en produccion: usando `steering_scale=0.0` y `1.0` en peticiones concurrentes sobre la misma instancia, se puede medir el efecto del steering WARMIND-1214 sin levantar dos despliegues ni duplicar VRAM.
- Servicio multimodal interno: el pipeline `image-text-to-text` habilita tareas de descripcion y analisis de imagenes junto a texto en un unico endpoint compatible con OpenAI.
- Investigacion de interpretabilidad y control de comportamiento: el sidecar de 668,1 KiB y el aislamiento de cache KV por parametros permiten reproducir experimentos de subspace steering sin modificar pesos base.
- Inferencia en entornos sin Python: al ejecutarse sobre un runtime Rust con kernels CUDA precompilados, encaja en despliegues con superficies minimas de dependencias y requisitos de reproducibilidad.
- Verificacion de integridad de cadena de suministro: la firma Ed25519 de `publisher.json` permite validar autoria y licencia antes de cargar el paquete en un cluster compartido.
- Experimentacion con decodificacion especulativa MTP: el parametro adaptativo `D=7` permite medir ganancias de throughput frente a decodificacion autoregresiva clasica en hardware GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona benchmarks medidos en DGX Spark en el README de la revision `gb10`, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM por rank en TP4: 74,01 GiB. VRAM por rank en TP3: 96,6-96,7 GiB. Tamano unificado del paquete: 481,22 GiB.
- Hardware objetivo declarado: 3 o 4 nodos NVIDIA DGX Spark (`GB10` / `SM121`). No se declara compatibilidad con A100, H100 ni RTX 4090.
- No cabe en GPU de consumo: el requisito minimo documentado es un cluster de 3 DGX Spark.
- Red: RoCEv2 a 200 Gb/s en cluster conmutado, o anillos/cadenas sin switch entre Sparks (`--roce-ring`, `--roce-chain`, con `--roce-proxy`).
- Opciones de despliegue: exclusivamente el runtime Flare; Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Hardware objetivo |
|---|---|---|---|---|---|
| WARMIND-1214-DUO-FLARE (este) | No disponible (base DeepSeek-V4.1-Flash-1214) | No disponible | MIT | Flare (Rust, CUDA precompilado) | 3-4 DGX Spark (GB10) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | MIT | Ecosistema estandar (Transformers, vLLM, etc.) | No disponible |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 | No disponible | No disponible | MIT (segun autor citado) | Flare | No disponible |

La comparativa se limita a los modelos referenciados en la propia model card; no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y hermano para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: el formato no es portable a Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y el reuso fuera del stack Flare.
- Requisito de hardware muy especifico: solo se documenta soporte para 3 o 4 DGX Spark (`GB10` / `SM121`); no hay evidencia de funcionamiento en A100, H100 u otras GPU.
- El paquete ocupa 481,22 GiB, lo que implica un coste de almacenamiento y de red considerable para descarga y despliegue.
- La verificacion Ed25519 de `publisher.json` exige aceptar explicitamente el namespace `kyonjova` y la licencia MIT en el primer uso, lo que anade un paso operativo.
- No se documentan sesgos conocidos, tasas de alucinacion, idiomas soportados ni comportamiento fuera de los casos cubiertos por el modelo base.
- La licencia MIT del paquete no altera las condiciones del modelo base ni del sidecar; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` y de `jcartu/WARMIND-1214-Steering-Sidecar` antes de uso comercial.
- No se dispone de informacion sobre el impacto del steering WARMIND-1214 en calidad, seguridad o sesgos; el conmutado por peticion no exime de evaluar ambos modos antes de produccion.
- El proyecto tiene muy poca traccion publica (85 descargas, 1 like en el momento de la consulta), lo que reduce la base de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE
- README de la revision `gb10`: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE/blob/gb10/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Variante DUO hermana: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas de despliegue: https://github.com/local-inference-lab/hyperflare-recipes
