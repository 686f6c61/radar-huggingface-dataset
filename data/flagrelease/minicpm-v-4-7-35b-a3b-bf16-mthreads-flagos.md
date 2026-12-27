# FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-mthreads-FlagOS

## Resumen

MiniCPM-V-4.7-35B-A3B es un modelo multimodal de gran tamano con arquitectura Mixture of Experts (MoE) desarrollado por ModelBest junto con OpenBMB, distribuido en este repositorio por la comunidad FlagRelease como adaptacion al stack FlagOS-MThreads para硬件 Moore Threads. El modelo combina 35.212.875.824 parametros totales con aproximadamente 3B parametros activos por token, lo que reduce drasticamente el coste computacional por inferencia manteniendo la capacidad de reparametrizacion de un modelo de 35B.

Su relevancia principal radica en ser presentado por el autor como el primer modelo multimodal MoE open source capaz de operar en dispositivo (on-device) de forma sin perdida, y en su adaptacion day-0 a 12 plataformas de chip (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Tsingmicro, Iluvatar CoreX, Sunrise, Mac con M5 Pro y CIX P1) a traves del stack unificado FlagOS. Esta variante concreta integra la tecnologia Lookahead Expert Scheduling (LES) para precargar expertos y solapar lectura y computo, el pipeline de compresion temprana dentro del ViT con compresion de tokens visuales 4x/16x, y decodificacion especulativa DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision encoder ViT con compresion temprana + transformer MoE); tipo `minicpmv4_7` con `custom_code` |
| Parametros totales | 35.212.875.824 |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | 262.144 tokens (valor configurado en el servicio de inferencia del repositorio) |
| Tipos de cuantizacion | Repositorio publicado en BF16; no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code); tamano del repositorio 70,4 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema MoE con 35B parametros totales y unos 3B activos por token, disenado para inferencia de bajo coste en dispositivo. La rama de vision emplea un ViT con compresion temprana (early compression within ViT) y compresion de tokens visuales 4x/16x, lo que permite equilibrar detalle visual y eficiencia computacional. Sobre esa representacion opera el bloque MoE con enrutamiento de expertos; la innovacion tecnica clave de esta variante es Lookahead Expert Scheduling (LES), que precarga expertos y paraleliza computo con lectura, reduciendo la latencia de inferencia on-device.

Se incorpora tambien decodificacion especulativa DSpark para acelerar la generacion. En la model card no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card reporta que el 35B-A3B obtiene puntuaciones globales superiores a Qwen3.6-35B-A3B en modo Instruct en evaluaciones oficiales, con menor tiempo de inferencia, y una velocidad de generacion superior a 13 tokens por segundo en un iPhone 17 Pro Max con el esquema de optimizacion on-device. Esta adaptacion concreta (MThreads-FlagOS) se valida contra la linea base NVIDIA mediante FlagEval.

## Capacidades

- Comprension multimodal de imagen y texto (el repositorio incluye scripts de invocacion con imagenes en base64).
- Generacion de texto y razonamiento en chino e ingles.
- Comprension de documentos y escenas por la rama viT con compresion de tokens 4x/16x.
- Razonamiento matematico y de sentido comun verificables por los benchmarks reportados (Math_500, GPQA_Diamond, ERQA).
- Decodificacion especulativa DSpark para acelerar la generacion.
- Operacion on-device con Lookahead Expert Scheduling.
- Inferencia en servidor OpenAI-compatible mediante sglang (endpoint `/v1/chat/completions`).
- Soporte de contexto largo configurable hasta 262.144 tokens en el despliegue de referencia.

## Casos de uso

- Atencion al cliente multimodal: el modelo gestiona turnos de conversacion con imagenes adjuntas (capturas, facturas, productos) gracias a la ventana de 262.144 tokens y a la rama ViT con compresion de tokens, reduciendo el coste por turno al activar solo ~3B parametros.
- Asistencia on-device en movil: la variante MoE con LES y DSpark permite respuestas de mas de 13 tokens/s en un iPhone 17 Pro Max, adecuada para asistentes de galeria, lectura de capturas y accesibilidad sin conexion.
- Extraccion de informacion de documentos: la compresion visual 4x/16x mantiene detalle suficiente para OCR y extraccion de campos en facturas, recibos o formularios, integrable como endpoint `/v1/chat/completions`.
- Razonamiento matematico asistido en herramientas educativas: los resultados en Math_500 (95,4) y GPQA_Diamond (80,3) lo habilitan para tutoria de problemas y verificacion de pasos, en despliegues con presupuesto de VRAM moderado.
- Automatizacion de QA visual en CI/CD: analisis de capturas de interfaz y comparativa de regresiones mediante el servidor sglang, aprovechando el soporte de imagenes en base64 del endpoint.
- Despliegue sobre hardware heterogeneo: la adaptacion FlagOS permite ejecutar la misma instancia sobre MTT S5000, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Tsingmicro, Iluvatar CoreX, Sunrise, Mac M5 Pro y CIX P1, util para entornos con parque mixto.
- Analisis de imagenes medicas o tecnicas como asistencia de segundo nivel: ERQA de 54,5 indica capacidad de razonamiento visual medido, util para triage y clasificacion preliminar con revision humana.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluacion Instruct; linea base NVIDIA via FlagEval):

| Metrica | MiniCPM-V-4.7-35B-A3B-Nvidia-Origin | MiniCPM-V-4.7-35B-A3B-MThreads-FlagOS |
|---|---:|---:|
| Mmbench_en | 92,1 | 91,8 |
| MmStar | 77,13 | 75,27 |
| Math_500 | no disponible | 95,4 |
| GPQA_Diamond | no disponible | 80,3 |
| ERQA | no disponible | 54,5 |

La model card afirma que el 35B-A3B y el 1B superan a Qwen3.6-35B-A3B y Qwen3.5-0.8B respectivamente en puntuacion global en modo Instruct, con menor tiempo de inferencia, pero no se aportan cifras detalladas de esa comparativa.

## Requisitos de hardware

- VRAM estimada: pesos en BF16 ~70 GB (repositorio de 70,4 GB); despliegue de referencia en `--tp-size 2` con `--mem-fraction-static 0.75` sobre 2 GPUs, estimando ~53 GB de memoria estatica por inferencia agregada.
- GPU de referencia del repositorio: 8x Moore Threads MTT S5000 con `MUSA_VISIBLE_DEVICES=1,2` para el servidor (2 GPUs).
- Otras plataformas soportadas por la adaptacion FlagOS: NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Tsingmicro, Iluvatar CoreX, Sunrise, Mac con M5 Pro y CIX P1.
- En GPU consumer: BF16 de 35B no cabe en una RTX 4090 (24 GB); se requiere cuantizacion no detallada en esta ficha o despliegue multi-GPU.
- Frameworks de despliegue: sglang 0.5.12 (referencia), contenedor `harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-v-4.7-35b-a3b-mthreads-20261216`, stack FlagOS con FlagTree 0.7.0+mthreads3.6, FlagGems 5.4.0 y plugin-FL sglang_fl 0.1.0; descarga via ModelScope.
- Throughput reportado: mas de 13 tokens por segundo en iPhone 17 Pro Max con el esquema on-device.
- La model card no reporta throughput en servidor ni latencia por token para el despliegue MTT S5000, salvo las diferencias en metricas frente a la linea base NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B | 35B totales, ~3B activos | 262.144 tokens | Texto e imagen | Apache 2.0 | Hugging Face y ModelScope |
| MiniCPM-V-4.7-1B | 1B (no MoE) | no disponible | Texto e imagen | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos (segun referencia) | no disponible | Texto | no disponible | Disponible comercialmente |
| Qwen3.5-0.8B | 0,8B | no disponible | Texto | no disponible | Disponible comercialmente |

La model card indica que MiniCPM-V-4.7-35B-A3B supera a Qwen3.6-35B-A3B y que MiniCPM-V-4.7-1B supera a Qwen3.5-0.8B en puntuacion global en modo Instruct, con menor tiempo de inferencia. No se detallan cifras comparativas adicionales.

## Limitaciones y advertencias

- Idiomas soportados limitados a chino e ingles; no hay evidencia de calidad en castellano.
- Riesgo de alucinacion en tareas visuales complejas; los resultados de ERQA (54,5) sugieren margen de mejora en razonamiento visual, por lo que conviene revision humana en aplicaciones sensibles.
- El repositorio es una adaptacion de terceros (FlagRelease) sobre el modelo original de ModelBest/OpenBMB; la model card no detalla el proceso de entrenamiento ni si los pesos son identicos al release oficial.
- Se publica solo en BF16, lo que exige ~70 GB de almacenamiento y no permite despliegue en GPU consumer sin cuantizacion adicional no cubierta por este repositorio.
- `custom_code` en el repositorio: requiere `trust_remote_code`, con la superficie de seguridad que ello implica.
- Dependencia del stack FlagOS y de versiones concretas (FlagTree 0.7.0+mthreads3.6, FlagGems 5.4.0, sglang 0.5.12) en el despliegue de referencia; actualizaciones de versiones pueden romper la configuracion.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones adicionales declaradas en la model card.
- La informacion disponible no detalla el dataset de entrenamiento, posibles sesgos, ni datos de licencia y distribucion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-mthreads-FlagOS
- FlagEval (linea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3896
- Contenedor sglang-plugin-fl: `harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl:minicpm-v-4.7-35b-a3b-mthreads-20261216`
- ModelScope: distribucion via `modelscope download --model FlagRelease/MiniCPM-V-4.7-35B-A3B-BF16-mthreads-FlagOS`
