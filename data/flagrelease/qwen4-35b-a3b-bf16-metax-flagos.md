# FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa aproximadamente 3B de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1M de tokens. La variante aquí documentada, FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS, es un paquete de despliegue publicado por la comunidad Zhongzhi FlagOS que adapta los pesos originales en BF16 al stack de software unificado multi-chip de FlagOS, en concreto para GPUs MetaX C550.

El interés de esta publicación no reside en un nuevo entrenamiento, sino en la portabilidad del modelo: FlagOS ha liberado 11 variantes de despliegue para 10 chips distintos, cubriendo desde cuantización de 16 bits hasta 4 bits, con soporte para T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar. Esta variante BF16 para MetaX incluye imagen de contenedor, script de inferencia preconfigurado y una validación de consistencia frente al stack nativo de NVIDIA.

La relevancia actual es doble: por un lado, el modelo base compite en tareas de agentes de largo horizonte e ingeniería de software (61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA según resultados oficiales de Qwen); por otro, la adaptación a chips no-NVIDIA reduce la dependencia de CUDA y facilita el despliegue en infraestructura alternativa, desde centros de datos hasta endpoints personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal y atención dispersa (sparse attention) |
| Parametros totales | 56.823.261.843 (≈56,8B, según safetensors) |
| Parametros activos | ≈3B por inferencia |
| Longitud de contexto | 1M tokens (nativo); el script de despliegue de referencia configura 65.536 tokens |
| Tipos de cuantizacion | BF16 en esta variante; el ecosistema FlagOS ofrece además W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal nativo con una arquitectura híbrida que combina mecanismos de atención lineal con atención dispersa. Esta combinación está orientada a mantener eficiencia computacional en secuencias muy largas, lo que habilita la ventana de 1M de tokens y los flujos de trabajo de agentes de largo horizonte. El modelo activa solo unos 3B de parámetros por token generado sobre un total de aproximadamente 56,8B, lo que reduce el coste de inferencia frente a un modelo denso de tamaño comparable.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa. Lo que sí se documenta es el trabajo de adaptación de FlagOS: empaquetado de pesos BF16, imagen de contenedor con vLLM 0.32.0 y un stack de plugins específicos para MetaX, además de una validación de consistencia comparando el rendimiento del stack FlagOS frente al stack nativo de NVIDIA en varios benchmarks públicos.

## Capacidades

- Generación de texto y razonamiento general en chino e inglés.
- Comprensión de imágenes y vídeo como entradas multimodales nativas.
- Razonamiento matemático y resolución de problemas (Math_500, GPQA Diamond en la evaluación publicada).
- Ingeniería de software y tareas de código (DeepSWE v1.1).
- Automatización de tareas y flujos de agentes (AutomationBench-AA).
- Procesamiento de contexto muy largo gracias a la ventana nativa de 1M tokens.
- Modo de razonamiento con parser dedicado (el script de referencia usa `--reasoning-parser qwen3`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto nativo, el modelo puede ingerir informes anuales, expedientes completos o bases de conocimiento extensas en una sola pasada, evitando pipelines de troceado y recuperación.
- Bases de conocimiento empresariales: la combinación de contexto largo y multimodalidad permite consultar documentación con tablas e imágenes integradas, respondiendo preguntas que cruzan texto y figuras.
- Agentes de automatización de tareas: los resultados en AutomationBench-AA (57,9) lo sitúan como candidato para orquestar flujos multi-paso con herramientas, útil en operaciones internas y RPA asistida.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1, es adecuado para revisión de código, generación de parches y navegación de repositorios grandes, donde el contexto largo evita perder referencias entre ficheros.
- Despliegue en infraestructura no-NVIDIA: la variante MetaX con contenedor preconfigurado permite ejecutar el modelo en GPUs C550 dentro de entornos donde CUDA no está disponible, reduciendo dependencia de proveedor.
- Procesamiento de vídeo e imagen en producción: la entrada multimodal nativa sirve para moderación de contenido, descripción automática de material audiovisual o extracción de información de capturas y fotogramas.
- Inferencia en el borde o en endpoints personales: las variantes cuantizadas del ecosistema FlagOS (W4A16, W8A8, W4A8) amplían el despliegue a hardware de menor capacidad, incluidas CPUs ARM de Mac.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el stack nativo de NVIDIA con la adaptación FlagOS sobre MetaX:

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Metax-FlagOS |
|---|---|---|
| Math_500 | 93,8 | 91,78 |
| GPQA_Diamond | 84,85 | 86,91 |
| Mmbench_en | 93,2 | 92,6 |
| MmStar | 79,93 | 80,67 |

Según la model card, el modelo obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoría de benchmarks evaluados, a Qwen3.8-27B e Inkling2 Mini. No se han publicado en la información disponible resultados desglosados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con pesos BF16 y ~56,8B parámetros, el modelo completo ocupa aproximadamente 113,7 GB, por lo que requiere al menos 2 GPUs de 80 GB o varias GPUs de menor capacidad en paralelo. El script de referencia usa tensor parallelism de 2 sobre MetaX C550.
- GPUs recomendadas: MetaX C550 (configuración validada), NVIDIA A100/H100 para el stack nativo, y otras alternativas cubiertas por FlagOS (Huawei Ascend, Hygon, Kunlunxin, Moore Threads, Iluvatar).
- GPU de consumo: BF16 no cabe en una GPU de consumo; las variantes cuantizadas W4A16, W8A8 y W4A8 del ecosistema FlagOS están pensadas para hardware más limitado, incluida CPU ARM de Mac en el caso W4A8.
- Opciones de despliegue: vLLM 0.32.0 con plugins FlagOS (configuración documentada), contenedor Docker preconfigurado `qwen4-35b-metax001-...`, descarga de pesos vía ModelScope. Soporte de llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles. El script fija `--max-num-seqs 64`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.89`, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | ~56,8B totales, ~3B activos | 1M | Sí (texto, imagen, vídeo) | Apache 2.0 | MoE híbrido con atención lineal y dispersa |
| Qwen3.8-27B | 27B (no confirmado el detalle) | No disponible | No disponible | No disponible | Superado por Qwen4-35B-A3B en la mayoría de benchmarks según la model card |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Superado en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Inkling2 Mini | No disponible | No disponible | No disponible | No disponible | Superado en la mayoría de benchmarks según la model card |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de especificaciones verificadas de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Alucinación: no se publican tasas ni evaluaciones específicas de fidelidad; como todo modelo generativo, requiere verificación en producción.
- Contexto: aunque el modelo soporta 1M tokens de forma nativa, la configuración de referencia limita `--max-model-len` a 65.536; usar la ventana completa exige ajustar memoria y puede degradar el rendimiento.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del stack FlagOS y de la imagen de contenedor, que pueden tener términos propios.
- Dependencia de hardware específico: esta variante está empaquetada para MetaX C550 con MACA 3.8.1.3 y vLLM 0.32.0; no es portable directamente a otros aceleradores sin usar la variante correspondiente.
- Madurez: el repositorio tiene 61 descargas y 0 likes, lo que sugiere una adopción aún muy temprana y poca validación comunitaria.
- Tool calling y agentes: no se confirma explícitamente el soporte de function calling en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS
- ModelScope (descarga de pesos): https://modelscope.cn/models/FlagRelease/Qwen4-35B-A3B-BF16-metax-FlagOS
- Imagen de contenedor: harbor.baai.ac.cn/flagrelease-public/qwen4-35b-metax001-gems0.0-tree0.7.0-cxnone-plugin0.3.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-maca39-x64-3.8.1:202612041337
- Repositorio del modelo base Qwen4-35B-A3B (Alibaba Qwen): no disponible en la información proporcionada
- Paper o blog oficial de Qwen4-35B-A3B: no disponible en la información proporcionada
