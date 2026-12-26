# kyonjova/WARMIND-1214-DUO-FLARE

## Resumen

WARMIND-1214-DUO-FLARE es un paquete de inferencia precompilado publicado por kyonjova para el runtime nativo en Rust Flare. No es un modelo entrenado desde cero: reconstruye los pesos sin modificar de deepseek-ai/DeepSeek-V4.1-Flash-1214 y los acompaña de un sidecar de steering de 668,1 KiB procedente de jcartu/WARMIND-1214-Steering-Sidecar, con lo que sirve en un único núcleo unificado dos comportamientos: el modelo base y la variante WARMIND-1214.

Su principal novedad técnica es el cambio DUO por petición HTTP: mediante el parámetro core_parameters.steering_scale (valor continuo en [0.0, 1.0], por defecto 0.0) se alterna entre el comportamiento de DeepSeek-V4.1-Flash-1214 y el steering de subespacio WARMIND sin recargar pesos, con aislamiento de la caché de prefijos KV mediante salado por parámetros para que peticiones con y sin steering convivan en el mismo lote.

La revisión gb10 está empaquetada para 3 o 4 NVIDIA DGX Spark (SM121/GB10) con paralelismo tensorial TP3 y TP4 (LCM=12) en un paquete de 481,17 GiB, con 73,98 GiB por rango en TP4 y 96,54-96,63 GiB por rango en TP3. Es relevante ahora porque demuestra despliegue multimodales de gran tamaño (texto e imagen) en hardware de escritorio GB10 con colectivos RoCEv2 universales, sin Python ni conversión de modelo. El repositorio suma 1.056,3 GB y 101 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de DeepSeek-V4.1-Flash-1214 (no se detalla en la información disponible); runtime nativo Rust Flare con kernels CUDA precompilados y grafos de ejecución capturados |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (el modelo base no se describe como MoE en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 (tag mxfp4); escalas de experto CSF (csf-expert-scales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquete específico de Flare (revisión gb10), 481,17 GiB; sidecar de steering en safetensors (warmind-1214-steering.safetensors, 668,1 KiB) |

## Arquitectura y entrenamiento

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, identificado por el commit 1589ebaad349c28fa53ee02584ff0b48c1728522. Sobre esos pesos sin modificar se añade un sidecar de steering de jcartu/WARMIND-1214-Steering-Sidecar (SHA-256 eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f) que implementa un steering de subespacio escalado por steering_scale. El stack de inferencia es Flare, un runtime Rust que ejecuta kernels CUDA precompilados y grafos capturados directamente en GPU: no usa Python, no convierte el modelo y no compila en tiempo de ejecución.

La revisión gb10 incorpora optimizaciones específicas para SM121/GB10: uso de 48/48 SM activos con --no-gpu-kv-codec, soporte de texto y visión, --prompt-logprobs, --shard-embed-tokens, MTP D=7 adaptativo, escalas CSF, Split-SWA H24 para SM121, fused_feedback en TP3, prefill y atención con partición por filas asimétrica sobre RoCEv2, packed prefill y steering DUO fusionado en Triton. Los colectivos son compatibles con malla, de modo que el mismo paquete firmado funciona en clústeres RoCEv2 conmutados a 200 Gb/s, anillos de 4 Spark sin conmutador (--roce-ring --roce-proxy) y cadenas abiertas de 3 Spark (--roce-chain --roce-proxy). No se publican en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto e interacción multimodal imagen-texto (pipeline image-text-to-text).
- Cambio de comportamiento por petición (steering_scale en [0.0, 1.0]) entre el modelo base y WARMIND-1214.
- Exposición de logprobs del prompt mediante --prompt-logprobs.
- Decodificación especulativa con MTP D=7 adaptativo.
- Inferencia distribuida con paralelismo tensorial TP3 y TP4 sobre DGX Spark, con colectivos RoCEv2 (malla conmutada, anillo y cadena).
- Compatibilidad con las rutas de servidor /v1/chat/completions, /v1/completions, /v1/responses y /v1/messages para pasar core_parameters.
- Aislamiento de caché KV por salado de parámetros, que permite lotes mixtos con y sin steering.
- No se documentan en la información disponible capacidades de tool calling, agentes o multilingüismo específicas.

## Casos de uso

- Servicio dual en un mismo clúster: atender en una sola instancia tanto consultas con el comportamiento de DeepSeek-V4.1-Flash-1214 como con WARMIND-1214 seleccionando steering_scale por petición, evitando desplegar dos cargas completas de 481,17 GiB.
- Evaluación A/B controlada de steering: comparar el modelo base (0.0) y la variante (1.0) sobre las mismas peticiones en producción o en pruebas, aprovechando que la caché KV está aislada y no hay contaminación cruzada.
- Despliegue de un modelo multimodal de gran tamaño en hardware de escritorio: usar 3 o 4 DGX Spark (GB10) para servir texto e imagen sin servidores con GPU de centro de datos, gracias al empaquetado TP3/TP4 con 73,98 GiB o 96,54-96,63 GiB por rango.
- Razonamiento con inspección de probabilidades: emplear --prompt-logprobs para análisis de confianza, filtrado o sistemas de validación que necesiten las probabilidades del prompt.
- Clúster local con RoCEv2: montar cadenas de 3 Spark (--roce-chain) o anillos de 4 (--roce-ring) sin conmutador, o integrar los mismos nodos en una malla conmutada a 200 Gb/s sin cambiar el paquete firmado, útil para laboratorios y prototipos.
- Generación de texto a baja latencia por lote: aprovechar packed prefill, MTP D=7 adaptativo y el steering fusionado en Triton para lotes de peticiones mixtas con distintos valores de steering_scale.
- Pipelines internos con verificación de integridad: Flare comprueba la firma Ed25519 de publisher.json en la descarga y en la carga, lo que permite exigir auditoría de origen en despliegues corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona benchmarks medidos en DGX Spark en la revisión gb10, pero no incluye cifras en el contenido proporcionado.

## Requisitos de hardware

- VRAM por rango: 73,98 GiB en TP4 (4× DGX Spark) y 96,54-96,63 GiB en TP3 (3× DGX Spark), sobre un paquete unificado de 481,17 GiB.
- GPU objetivo: exclusivamente NVIDIA DGX Spark con SM121/GB10, en configuraciones de 3 o 4 nodos.
- No cabe en GPU de consumo ni en tarjetas A100, H100 o RTX 4090: el formato Flare ejecuta kernels CUDA precompilados para SM121 y el paquete no está pensado para otros destinos.
- Red: colectivos RoCEv2 compatibles con malla conmutada a 200 Gb/s, anillo de 4 Spark (--roce-ring --roce-proxy) o cadena abierta de 3 Spark (--roce-chain --roce-proxy).
- Opciones de despliegue: solo Flare (flare orbit run o flare run, con --core-parameter steering_scale=1.0 para fijar WARMIND por defecto). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de memoria: se recomienda --no-gpu-kv-codec para usar 48/48 SM activos, con el impacto correspondiente en el uso de memoria KV.

## Comparativa con modelos similares

No hay en la información proporcionada datos de parámetros, contexto ni benchmarks de este paquete, por lo que la comparación numérica no está disponible. Se comparan a continuación las características documentadas de las alternativas presentes en el ecosistema del propio modelo:

| Modelo o variante | Hardware objetivo | Paralelismo | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-1214-DUO-FLARE (este) | 3-4× DGX Spark (GB10) | TP3 y TP4 (LCM=12) | MIT | Hugging Face, revisión gb10, 101 descargas |
| jcartu/WARMIND-1214-DUO-FLARE-gb202 | DGX Spark (GB202) | No disponible | No disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MIT | Hugging Face |
| jcartu/WARMIND-1214-Steering-Sidecar | No aplica (sidecar de steering) | No aplica | No disponible | Hugging Face |

La diferencia principal frente al modelo base es que este paquete añade el sidecar de steering y el cambio DUO por petición; frente a la variante gb202 de jcartu, el destino de hardware es GB10 en lugar de GB202.

## Limitaciones y advertencias

- Bloqueo de ecosistema: el formato Flare no lo cargan Transformers, vLLM, SGLang ni llama.cpp; solo funciona con el runtime Flare, lo que descarta integraciones estándar.
- Hardware muy restringido: requiere 3 o 4 NVIDIA DGX Spark (SM121/GB10). No es desplegable en GPU de consumo ni en A100, H100 o RTX 4090.
- Firma y espacio de nombres: al descargar o cargar, Flare verifica la firma Ed25519 de publisher.json y exige aceptar el espacio de nombres kyonjova y la licencia MIT; conviene revisar ese paso en entornos automatizados.
- Riesgo de alucinación: no se documentan evaluaciones de calidad, sesgos ni tasas de alucinación en la información disponible.
- Idiomas: no disponibles; no se puede confirmar el soporte ni la calidad multilingüe.
- Contexto: no disponible la longitud máxima de contexto.
- Steering: con steering_scale distinto de 0.0 se modifica el comportamiento del modelo base; los valores intermedios (0.0-1.0) no están calibrados ni documentados.
- Datos de memoria y rendimiento: no se publican latencias, throughput ni cifras de benchmarks en el material proporcionado.
- Carga mixta: aunque la caché KV se aísla por parámetros, no se documentan límites de concurrencia Ni comportamiento bajo saturación con valores distintos de steering_scale.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE
- Model card de la revisión gb10: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE/blob/gb10/README.md
- Árbol de la revisión gb10: https://huggingface.co/kyonjova/WARMIND-1214-DUO-FLARE/tree/gb10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Variante DUO de jcartu: https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202
- Runtime y recetas: https://github.com/NVIDIA/hyperflare-inference
- Recetas de Flare: https://github.com/local-inference-lab/hyperflare-recipes
