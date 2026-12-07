# FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo publicado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa aproximadamente 3.000 millones de parámetros por token y soporta una ventana de contexto de 1 millón de tokens. Emplea una arquitectura híbrida que combina atención lineal con atención dispersa, orientada a flujos de trabajo de agentes de largo horizonte y tareas especializadas. La versión aquí descrita (FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS) es un empaquetado de despliegue en BF16 preparado por la comunidad Zhongzhi FlagOS para GPUs NVIDIA, con scripts de inferencia preconfigurados y una imagen de contenedor lista para usar.

El repositorio no contiene un modelo nuevo: es una adaptación del checkpoint original de Qwen a la pila software FlagOS, que unifica las capas de modelo, sistema y chip. FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos, desde cuantización de 16 bits hasta 4 bits, cubriendo T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar, además de builds W4A16, W8A8 y W4A8 para plataformas específicas.

La relevancia de este paquete es doble: por un lado, valida la portabilidad del modelo sobre distintas aceleradoras con resultados de benchmark próximos al original (por ejemplo, 85,86 en GPQA Diamond frente a 84,85 del checkpoint nativo); por otro, ofrece una vía de despliegue reproducible en producción mediante vLLM con el plugin `vllm-plugin-FL` y una imagen Docker pública. La licencia Apache 2.0 y los pesos abiertos lo hacen apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (atención lineal + atención dispersa) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 (este repo); variantes W4A16, W8A8, W4A8 en otros repos FlagRelease |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) que activa alrededor de 3.000 millones de parámetros por inferencia sobre un total de 56.823 millones. La innovación arquitectónica principal es la combinación de atención lineal con atención dispersa, un esquema híbrido diseñado para sostener ventanas de contexto de hasta 1 millón de tokens sin que el coste cuadrático de la atención estándar lo haga inviable. Es multimodal nativo: procesa texto, imagen y vídeo dentro del mismo modelo, no mediante adaptadores externos.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco especifica el número de expertos, el mecanismo de enrutamiento ni la proporción de capas lineales frente a dispersas. Estos datos figuran como no disponibles en la información proporcionada. El empaquetado FlagOS añade una capa de validación de consistencia: los resultados de la pila FlagOS se comparan contra una referencia nativa vLLM 0.32 sobre los mismos pesos, lo que permite aislar el efecto del stack de despliegue del comportamiento del modelo.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con soporte de flujos de agente de largo horizonte gracias al contexto de 1M tokens.
- Comprensión de imágenes y vídeo de forma nativa, evaluada en MMBench-EN (93,2 en el original) y MMStar (79,93 en el original).
- Razonamiento matemático y científico, con resultados de 93,8 en Math_500 y 84,85 en GPQA Diamond en el checkpoint nativo.
- Ingeniería de software y automatización de tareas: 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA según resultados oficiales de Qwen.
- Soporte multilingüe limitado a chino e inglés según los metadatos del repo.
- Capacidad de despliegue en arquitecturas de hardware muy diversas gracias a las variantes FlagOS (NVIDIA, Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar, T-Head, AMD, Mac ARM).
- Integración con clientes compatibles con la API OpenAI, como AnythingLLM, mediante el endpoint `/v1/chat/completions`.

No se especifica en la información disponible si el modelo soporta tool calling o function calling de forma explícita, ni si dispone de un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Análisis de documentos largos: informes anuales, expedientes legales o corpus de investigación de cientos de miles de tokens caben en la ventana de 1M, permitiendo preguntas sobre el documento completo sin fragmentación ni recuperación previa.
- Bases de conocimiento empresariales: el modelo puede indexar y razonar sobre manuales internos, políticas y documentación técnica, combinando texto e imágenes de diagramas en una sola consulta.
- Automatización de tareas administrativas: con 57,9 en AutomationBench-AA, es adecuado para pipelines que encadenan acciones sobre sistemas corporativos, como extracción de datos de formularios escaneados y su volcado a ERP.
- Asistencia en ingeniería de software: los 61,8 en DeepSWE v1.1 lo sitúan como candidato para revisión de código, generación de parches y resolución de incidencias en repositorios grandes, donde el contexto largo evita perder referencias entre ficheros.
- Despliegue en el borde: las variantes W4A16 y W4A8 para Iluvatar MR100 y Mac ARM permiten ejecutar el modelo en equipos personales o estaciones de trabajo sin GPU de centro de datos, útil para prototipado y demos offline.
- Procesamiento de vídeo para monitorización o análisis de contenido: la entrada nativa de vídeo permite resumir grabaciones, detectar eventos o generar descripciones indexables sin un pipeline separado de visión.
- Atención al cliente multimodal: un usuario puede enviar una captura de pantalla de un error y el modelo interpreta la imagen junto con el historial de conversación, manteniendo coherencia en diálogos de muchos turnos.

## Benchmarks y rendimiento

Resultados de evaluación comparando el checkpoint nativo con el empaquetado FlagOS (Zhenwu):

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | 93,8 | 92,6 |
| GPQA_Diamond | 84,85 | 85,86 |
| MMBench_EN | 93,2 | 92,1 |
| MMStar | 79,93 | 80,93 |

Resultados oficiales de Qwen citados en la model card: DeepSWE v1.1 = 61,8 y AutomationBench-AA = 57,9, ambos por encima de Qwen3.8-Flash-Next; el modelo supera a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados.

Rendimiento de servicio medido con vLLM sobre 1 × NVIDIA H100 (80 GB), utilización de memoria 0,972, 128 peticiones por ronda, concurrencia de cliente 64:

| Entrada / salida | Entrada (tok/s) | Salida (tok/s) | Total (tok/s) | P95 TTFT (s) | P95 TPOT (ms) |
|---|---:|---:|---:|---:|---:|
| 4K / 1K | 7.743 | 1.936 | 9.679 | 24,13 | 35,62 |
| 16K / 1K | 16.407 | 1.025 | 17.433 | 50,15 | 22,79 |
| 32K / 1K | 22.689 | 709 | 23.398 | 76,36 | 22,05 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 113,7 GB, por lo que se necesita al menos una GPU de 141 GB (H200) o varias GPUs de 80 GB en tensor parallel. La referencia oficial usa 1 × H100 de 80 GB con cuantización FP8 en la imagen de contenedor.
- GPU recomendadas: NVIDIA H100/H200 para BF16 y FP8; A100 80 GB como mínimo viable con cuantización; el resto de variantes FlagOS cubren Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar y T-Head.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB. Las variantes W4A16 y W4A8 (Iluvatar MR100, Mac ARM) están pensadas para entornos de menor memoria, aunque la información disponible no detalla requisitos exactos para esas builds.
- Opciones de despliegue: vLLM 0.34.0 o superior con el plugin `vllm-plugin-FL`, mediante la imagen Docker `harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-1202-fp8-nvidia004-vllm0.34.0:20261204-r1`. Los pesos se montan como volumen de solo lectura; no van incluidos en la imagen.
- Throughput medido en H100: hasta 23.398 tok/s totales con entradas de 32K y salidas de 1K, con TTFT P95 de 76,36 s en ese escenario; en 4K/1K el throughput total baja a 9.679 tok/s pero el TTFT P95 se reduce a 24,13 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 56,8B totales / ~3B activos | 1M | Apache 2.0 | Multimodal nativo, MoE híbrida |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | 27B (aproximado por nombre) | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |
| Inkling2 Mini | no disponible | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones completas ni de sus resultados numéricos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran chino e inglés; el rendimiento en castellano u otras lenguas no está evaluado y probablemente sea inferior.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o alineación en la información disponible.
- Alucinación: no se han publicado tasas de alucinación ni pruebas de veracidad; en tareas de contexto muy largo el riesgo de citas incorrectas o de perder información intermedia es relevante y requiere validación en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del checkpoint original de Qwen por si el empaquetado FlagOS añade condiciones adicionales.
- Dependencia del stack FlagOS: el despliegue con esta imagen requiere vLLM 0.34.0 con `vllm-plugin-FL`; no es un entorno vLLM estándar y puede complicar la integración con orquestadores existentes.
- Los pesos no están incluidos en la imagen Docker; hay que descargarlos por separado con ModelScope y montarlos como volumen, lo que añade un paso operativo.
- El repo tiene muy pocas descargas (57) y ningún like, señal de adopción temprana; la madurez del empaquetado y el soporte de la comunidad están por confirmar.
- No se detalla el número de expertos, el mecanismo de enrutamiento ni la composición del dataset de entrenamiento, lo que limita la evaluación técnica independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS
- AnythingLLM: https://anythingllm.com/
- Imagen Docker FlagOS: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-1202-fp8-nvidia004-vllm0.34.0:20261204-r1
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-nvidia-FlagOS`
- Paper, blog o repositorio del modelo original de Qwen: no disponible en la información proporcionada.
