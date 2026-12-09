# kyonjova/WARMIND-1017-DUO-FLARE

## Resumen

WARMIND-1017-DUO-FLARE es un paquete de despliegue para el runtime de inferencia Flare que sirve, desde un unico nucleo TP4 residente, tanto el modelo base sin modificar `deepseek-ai/DeepSeek-V4.1-Flash-1017` como la variante con steering WARMIND-1017, seleccionable por peticion HTTP mediante el parametro `core_parameters.steering_scale`. Lo publica el usuario kyonjova y se apoya en el sidecar de steering de jcartu y en las recetas de NVIDIA hyperflare-inference. No se trata de un modelo nuevo con pesos reentrenados: reutiliza los pesos originales de DeepSeek-V4.1-Flash-1017 y anade un sidecar de 668 KiB que aplica una rotacion de subespacio (orth4c) sobre las activaciones.

La relevancia tecnica esta en el aislamiento de cache KV por parametro (parameter-salted KV prefix-cache), que permite ejecutar en el mismo lote peticiones con y sin steering sin contaminar los checkpoints de cache, y en el empaquetado para 4 nodos NVIDIA DGX Spark (GB10, SM121) con tensor-parallel 4. El repositorio ocupa 518,3 GB, coherente con el peso del modelo base en un formato propio del runtime Flare, que no puede cargarse con Transformers, vLLM, SGLang ni llama.cpp.

La ficha se limita a lo declarado en la model card y en los metadatos de Hugging Face; los datos de arquitectura interna del modelo base, composicion del dataset y resultados de benchmarks no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base DeepSeek-V4.1-Flash-1017 (arquitectura no detallada en la informacion disponible) con steering de subespacio orth4c aplicado en inferencia; runtime Flare en Rust con kernels CUDA precompilados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (revision `gb10`) |
| Tipos de cuantizacion | mxfp4 (etiqueta del repositorio); CSF expert scales; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato nativo Flare (kernels CUDA precompilados y grafos de ejecucion capturados); no compatible con safetensors, GGUF ni transformers |

## Arquitectura y entrenamiento

El paquete no entrena pesos nuevos: parte del checkpoint sin modificar `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`) y le superpone el sidecar `warmind-v1.1-orth4c-steering.safetensors` (668 KiB, SHA-256 `68551f9b8deca315d0c23f31519f69e240d0d4bf0459676add70762635d86a2d`) publicado por jcartu. El steering se implementa como una rotacion de subespacio orth4c fusionada en Triton y se activa por peticion con `steering_scale` en el rango [0.0, 1.0]; 0.0 reproduce el comportamiento stock y 1.0 aplica el steering completo de WARMIND-1017.

El runtime Flare ejecuta kernels CUDA precompilados y grafos de ejecucion capturados directamente en GPU, con soporte de tensor-parallel 4 sobre 4 nodos DGX Spark (GB10, SM121). La revision `gb10` declara concurrencia `C=32`, decodificacion especulativa MTP con profundidad adaptativa D=7, escalas CSF para expertos y aislamiento de cache KV por parametro (parameter-salted KV prefix-cache), de modo que peticiones con distinto `steering_scale` pueden convivir en el mismo lote sin compartir checkpoints de cache. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno sobre el modelo base DeepSeek-V4.1-Flash-1017.
- Entrada image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes ademas de texto (segun la model card de la revision `gb10`).
- Conmutacion por peticion entre comportamiento stock y comportamiento con steering WARMIND-1017 mediante `core_parameters.steering_scale`.
- Compatibilidad con endpoints OpenAI-style: `/v1/chat/completions`, `/v1/completions`, `/v1/responses` y `/v1/messages`.
- Contexto largo de hasta 1.048.576 tokens con cache de prefijo KV aislada por parametro.
- Decodificacion especulativa MTP adaptativa (D=7) para acelerar la generacion.
- Verificacion de firma Ed25519 del publicador (`publisher.json`) al descargar y cargar el modelo.
- No se documentan en la informacion disponible capacidades explicitas de tool calling, function calling, agentes, audio o modo thinking.

## Casos de uso

- Servicio dual en produccion: un unico despliegue Flare TP4 atiende tanto el modelo stock como la variante con steering, seleccionando el comportamiento por peticion con `steering_scale`, lo que evita mantener dos clusters separados.
- Experimentacion A/B de estilos o comportamientos: comparar respuestas con `steering_scale = 0.0` frente a `1.0` sobre las mismas entradas para evaluar el efecto del steering sin cambiar de modelo ni de infraestructura.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, resumir o extraer informacion de expedientes, contratos o repositorios completos en una sola llamada.
- Analisis de imagenes y texto combinados: al declarar pipeline `image-text-to-text`, sirve para tareas de descripcion, extraccion o respuesta sobre capturas, diagramas o documentos escaneados.
- Despliegue en laboratorio o edge con DGX Spark: el empaquetado para 4 nodos GB10 permite ejecutar el modelo en un cluster de sobremesa con tensor-parallel 4, sin depender de A100/H100.
- Evaluacion de tecnicas de steering en investigacion: el sidecar de 668 KiB y el aislamiento de cache KV facilitan reproducir experimentos de activacion controlada con trazabilidad criptografica de pesos.
- Integracion en pipelines con API compatible OpenAI: los endpoints `/v1/chat/completions` y `/v1/responses` permiten conectar el modelo a clientes existentes sin adaptadores especificos.

## Benchmarks y rendimiento

La model card menciona "measured 4× DGX Spark benchmarks" en la revision `gb10`, pero no se incluyen cifras en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo declarado: 4 nodos NVIDIA DGX Spark (GB10, SM121), con tensor-parallel 4.
- Tamano del repositorio: 518,3 GB, lo que da una idea del espacio en disco necesario para los pesos en formato Flare.
- VRAM estimada por nodo: no disponible; depende del reparto TP4 y de la cuantizacion mxfp4.
- GPU recomendadas: exclusivamente 4× DGX Spark GB10 segun la revision publicada; no se documenta soporte para A100, H100 ni RTX 4090.
- Consumer GPU: no se declara compatibilidad con GPUs de consumo convencionales.
- Opciones de despliegue: solo el runtime Flare (libreria `flare`); no es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017-DUO-FLARE | no disponible (base DeepSeek-V4.1-Flash-1017) | 1.048.576 | Flare nativo, TP4 en 4× DGX Spark | MIT | Hugging Face (repo de 518,3 GB) |
| DeepSeek-V4.1-Flash-1017 (stock) | no disponible | no disponible | transformers/vLLM/SGLang segun su propia card | MIT | Hugging Face |
| WARMIND-1017-DUO-FLARE-gb202 (jcartu) | no disponible | no disponible | Flare para GB202 | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (mismo tamano o misma tarea) no es posible con los datos disponibles: no se detallan parametros, benchmarks ni contextos de los modelos comparables. Se indica "no disponible" en los campos que la informacion no cubre.

## Limitaciones y advertencias

- El formato solo es cargable con el runtime Flare; no funciona con Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad.
- El despliegue esta atado a hardware muy especifico (4× DGX Spark GB10) en la unica revision publicada.
- El steering WARMIND-1017 modifica el comportamiento del modelo base; su efecto cualitativo y posibles sesgos introducidos no se documentan.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones de fidelidad en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue mas alla de lo que ofrezca el modelo base.
- Licencia MIT declarada, pero conviene revisar los terminos del modelo base y del sidecar de steering por separado antes de uso comercial.
- El repositorio incluye firma Ed25519 y requiere aceptar el namespace `kyonjova` en el primer uso; un cambio de firma o de hash del sidecar invalidaria la reproducibilidad.
- No hay descargas ni likes registrados y el modelo se creo el 2026-12-08, por lo que la validacion por parte de la comunidad es practicamente nula.
- No se documentan limites de concurrencia mas alla de `C=32` ni comportamiento bajo cargas sostenidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/WARMIND-1017-DUO-FLARE
- Revision `gb10` y su README: https://huggingface.co/kyonjova/WARMIND-1017-DUO-FLARE/tree/gb10 y https://huggingface.co/kyonjova/WARMIND-1017-DUO-FLARE/blob/gb10/README.md
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Variante gb202 de referencia: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Recetas: https://github.com/local-inference-lab/hyperflare-recipes
