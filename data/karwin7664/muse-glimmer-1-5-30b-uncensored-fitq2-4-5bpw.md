# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw es una cuantización en formato FITQ 2.0 del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por karwin7664 el 27 de diciembre de 2026. Se trata de un checkpoint de pesos cuantizados (rede de celosía o trellis) con una tasa media de 4,50 bits por peso, pensado para ejecutar un modelo de 30 000 millones de parámetros en GPUs con 24 GB de VRAM sin renunciar a una ventana de contexto amplia.

La versión original es un ajuste fino «uncensored» de Muse-Glimmer-1.5-30B, un modelo de imagen-texto a texto (pipeline image-text-to-text) que acepta entradas visuales y conversacionales. La cuantización conserva la licencia Apache-2.0 del modelo base y se distribuye en formato safetensors bajo la librería trellis.

Su relevancia inmediata es doble: por un lado, permite inferencia multimodal de gran tamaño en hardware de consumo de gama alta; por otro, forma parte del ecosistema CUDAXceed, cuyos motores de inferencia (CUDAXceed, VoltaXceed, AmpereXceed, AdaXceed, BlackwellXceed, etc.) tienen previsto soporte nativo de FITQ 2.0 en la versión 1.1. En el momento de la publicación, el soporte de ejecución completa es futuro, aunque las herramientas de conversión y verificación (Morrowmake/fitq v2.0.1) ya están disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto a texto; cuantización trellis FITQ 2.0) |
| Parametros totales | 5.504.723.856 (metadatos del Hub para los pesos del checkpoint); el modelo base se denomina «30B» |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona configuración de caché KV para 128k, pero no confirma el contexto máximo oficial) |
| Tipos de cuantizacion | FITQ 2.0, 4,50 bpw (variante «24 GB Balanced High-Precision», redondeo trellis de dos caras con H_out) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería trellis) |

Notas de cuantización: la model card indica 15,39 GiB de pesos de texto en GPU más 1,35 GiB de visión en fq6, para un total de 16,74 GiB de pesos en GPU. La caché KV de 128k ocupa 1,701 GiB en FP16 o 0,851 GiB en INT8.

## Arquitectura y entrenamiento

No se han publicado en la información disponible detalles de la arquitectura del modelo base. La model card del checkpoint cuantizado describe únicamente el proceso de cuantización: conversión a FITQ 2.0 (v2.0.1) mediante el cuantizador trellis abierto Morrowmake/fitq, con redondeo trellis de dos caras (`H_out`), evaluado directamente frente al modelo BF16 original con la herramienta `fitq eval`.

El modelo base es OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un ajuste fino «uncensored» de Muse-Glimmer-1.5-30B. La model card no proporciona datos sobre el número de tokens de entrenamiento, composición del dataset, métodos de alineación (RLHF, DPO) ni innovaciones técnicas del modelo original. El repositorio cuantizado conserva la licencia Apache-2.0 del modelo base (LICENSE preservada literalmente).

## Capacidades

- Entrada multimodal imagen-texto a texto (pipeline `image-text-to-text`): el modelo aceita texto e imágenes y genera respuestas de texto.
- Conversación multi-turno en modalidad conversacional.
- Capacidades de modelo de 30B sin filtrar (variante «uncensored»): se espera mayor apertura y menor rechazo en dominios sensibles, aunque no se detallan evaluaciones al respecto.
- Capacidades de razonamiento, código, matemáticas y tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de pensamiento u otras capacidades especiales: no disponible.

## Casos de uso

- Atención al cliente con imágenes: el modelo acepta entradas visuales y texto, lo que permite gestionar peticiones como análisis de capturas de pantalla o incidencias con imágenes dentro de un flujo conversacional; el checkpoint cuantizado facilita su despliegue en equipos con 24 GB de VRAM.
- Accesibilidad y descripción de contenido visual: generación de descripciones de imágenes o transcripciones de contexto visual para bases de conocimiento, usando el pipeline image-text-to-text.
- Prototipado de asistentes multimodales en estación local: el formato FITQ 2.0 de 4,50 bpw reduce el peso a aproximadamente 16,74 GiB en GPU, lo que permite probar un modelo de 30B multimodal en una RTX 4090 o similar sin servicios en la nube.
- Investigación sobre seguridad y alineación: el carácter «uncensored» del ajuste base lo hace útil como objeto de estudio de respuestas en dominios sensibles frente a modelos alineados.
- Evaluación de la cuantización FITQ 2.0: la model card documenta evaluación directa contra BF16 (`fitq eval`), por lo que sirve como punto de referencia para medir degradación de calidad en trellis a 4,5 bpw.
- Flujos de trabajo en CUDAXceed: al ser compatible con el conjunto de herramientas de Morrowmake/fitq (verificación de integridad y evaluación de referencia), el checkpoint puede usarse hoy para validar formatos mientras se espera el soporte de inferencia nativo en v1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación directa frente al modelo BF16 con `fitq eval` y un enlace a discusiones con benchmarks en el repositorio de GitHub CUDAXceed, pero no se incluyen tablas numéricas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: los pesos en GPU suman 16,74 GiB (15,39 GiB texto + 1,35 GiB visión fq6). Con contexto largo de 128k, la caché KV añade 1,701 GiB en FP16 o 0,851 GiB en INT8.
- GPU objetivo: el checkpoint está orientado expresamente a GPUs de 24 GB de VRAM.
- GPUs recomendadas por Nvidia: RTX 4090, L40S, RTX 6000 Ada (AdaXceed), A100 (AmpereXceed), V100 (VoltaXceed), RTX 2080 Ti/T4 (TuringXceed) o RTX 50 / RTX PRO 6000 (BlackwellXceed), según los forks del ecosistema de inferencia.
- GPUs de consumo: cabe en GPUs de 24 GB como la RTX 4090; no se garantiza en tarjetas de 16 GB por el tamaño de pesos (16,74 GiB) más la caché KV.
- Opciones de despliegue: motores CUDAXceed y sus forks de arquitectura (`VoltaXceed`, `TuringXceed`, `AmpereXceed`, `AdaXceed`, `BlackwellXceed`, `BlackwellXceed-Dense`, etc.); soporte nativo de FITQ 2.0 previsto para la versión v1.1. No hay disponibilidad de librería estándar como llama.cpp o vLLM mencionada en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw (este) | 5,50B en checkpoint cuantizado (nombre: 30B) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (repo cuantizado) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | denominación 30B | no disponible | sin datos en esta ficha | Apache-2.0 | Hugging Face |
| Otros modelos de 30B multimodales cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un ajuste «uncensored», el modelo puede generar contenido sensible o inapropiado con mayor facilidad; se recomienda aplicar filtros propios si se despliega en producción.
- Riesgo de alucinación propio de modelos generativos: no hay evaluación de fidelidad publicada en la información disponible.
- Idiomas y longitud de contexto oficial no especificados; la referencia a 128k aparece solo en el cálculo de caché KV, no como contexto máximo confirmado.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored.
- El soporte de inferencia nativo de FITQ 2.0 en los motores CUDAXceed está planificado para v1.1 y no está disponible en el momento de la publicación; solo las herramientas de conversión y verificación (Morrowmake/fitq v2.0.1) están operativas.
- El número de parámetros del checkpoint (5.504.723.856) no coincide con el nombre comercial «30B»; conviene verificar el tamaño real antes de planificar recursos.
- Repositorio de autor individual (0 descargas, 0 likes en el momento de la ficha): la reproducibilidad y soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed (hub de motores): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Fork Volta: https://github.com/wjsghk7664/VoltaXceed
- Fork Turing: https://github.com/wjsghk7664/TuringXceed
- Fork Ampere: https://github.com/wjsghk7664/AmpereXceed
- Fork Ada: https://github.com/wjsghk7664/AdaXceed
- Fork Blackwell: https://github.com/wjsghk7664/BlackwellXceed
- Fork Volta Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork Turing Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork Ampere Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork Ada Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork Blackwell Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
