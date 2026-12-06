# Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO

## Resumen

Ultimate-OCR-v3-OpenVINO es la exportación a formato OpenVINO IR del modelo Ultimate-OCR-v3, un modelo de imagen-a-texto especializado en reconocimiento óptico de caracteres (OCR) desarrollado por Lucasgitguy-co. La conversión se ha realizado con optimum-intel para la tarea `image-text-to-text` y se ha comprimido con NNCF, lo que permite ejecutar el modelo en CPUs, GPUs y NPUs de Intel, así como en CPUs de Apple silicon. El repositorio ocupa 1,7 GB e incluye dos variantes cuantizadas: int4 (867 MiB) e int8 (1096 MiB).

El modelo base está etiquetado como qwen3.5, lo que sugiere que parte de la familia Qwen 3.5 como backbone multimodal, y se ha afinado sobre el dataset FUNSD (formularios escaneados). La relevancia de esta versión radica en que ofrece inferencia de OCR de alta precisión en hardware de consumo Intel sin necesidad de GPU dedicada, con una tasa de error de caracteres (CER) del 3,93 % en int4 y del 4,01 % en int8 sobre 200 campos reservados de FUNSD, frente al 3,71 % del modelo original en BF16.

La ficha se centra en la variante OpenVINO; los detalles de arquitectura y entrenamiento del modelo base no se detallan en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-a-texto (backbone etiquetado qwen3.5); detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (pesos, data-free), int8 (pesos); original en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel, comprimido con NNCF) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo de imagen-a-texto etiquetado con qwen3.5 y afinado para OCR sobre el dataset nielsr/funsd. El checkpoint original incluye en su configuración una capa de predicción multi-token (MTP), pero los pesos entrenados no la contienen; para la exportación se usó una copia de la configuración con `mtp_num_hidden_layers: 0` para evitar que optimum-intel exportara esa cabeza con pesos aleatorios. El resto de pesos y ajustes se mantienen sin cambios.

En cuanto a la compresión, la variante int4 se generó con cuantización de pesos data-free, ya que las técnicas de calibración AWQ y estimación de escala de NNCF fallaron en este modelo. La variante int8 usa cuantización de pesos estándar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y formularios escaneados.
- Extracción de campos de texto en formato clave-valor, evaluada sobre el dataset FUNSD.
- Generación de texto condicionada a imagen mediante pipeline `image-text-to-text`.
- Ejecución en CPU, GPU y NPU de Intel, y en CPU de Apple silicon, gracias al formato OpenVINO IR.
- Decodificación greedy determinista (sin muestreo) para resultados reproducibles.
- Soporte de prompts mediante el módulo `mirage_ocr` incluido en el repositorio (`PROMPTS`, `prepare_image`, `raw_prompt`).
- No se dispone de información sobre tool calling, capacidades de agente, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de formularios escaneados: el modelo extrae pares clave-valor de documentos tipo FUNSD con una CER inferior al 4 %, adecuado para pipelines de ingestión documental en entornos con hardware Intel.
- Procesamiento en equipos sin GPU dedicada: al ejecutarse en CPU, GPU integrada o NPU Intel, permite desplegar OCR en portátiles y estaciones de trabajo convencionales.
- Automatización de back-office: integración en flujos de contabilidad o gestión de expedientes donde se digitalizan facturas y formularios en lote sobre servidores con CPU Intel.
- Despliegue en el borde (edge): la variante int4 de 867 MiB cabe en dispositivos con recursos limitados y NPU Intel, útil para captura de documentos en campo.
- Preprocesado para sistemas RAG documentales: convertir imágenes de documentos en texto estructurado antes de indexarlo en un motor de búsqueda o base vectorial.
- Prototipado rápido con optimum-intel: el snippet de la model card permite validar el modelo en pocas líneas sobre CPU, útil para pruebas de concepto de OCR sin infraestructura GPU.
- Ejecución en Apple silicon: la exportación OpenVINO permite inferencia en CPUs de Mac para desarrolladores que trabajan en local.

## Benchmarks y rendimiento

Resultados sobre 200 campos reservados de FUNSD, decodificación greedy en CPU:

| Variante | Tamaño | Compresión | CER | Exact match | Errores de carácter |
|---|---:|---|---:|---:|---:|
| int4 | 867 MiB | pesos int4, data-free | 3,93 % | 72,0 % | 107 |
| int8 | 1096 MiB | pesos int8 | 4,01 % | 72,0 % | 109 |
| BF16 original (referencia) | no disponible | sin comprimir | 3,71 % | 74,0 % | 101 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso de ejecución en CPU o NPU; para GPU Intel se requiere memoria suficiente para el modelo (867 MiB en int4, 1096 MiB en int8, más overhead de runtime).
- GPU recomendadas: GPUs integradas o dedicadas de Intel compatibles con OpenVINO; no se especifican modelos concretos.
- CPU: procesadores Intel con soporte OpenVINO; también CPUs de Apple silicon.
- NPU: soportada según la model card (NPU Intel).
- ¿Cabe en GPU de consumo? No se dispone de datos específicos; el tamaño reducido (menos de 1,1 GB) sugiere que sí en GPUs Intel de consumo, pero no está confirmado en la información.
- Opciones de despliegue: OpenVINO Runtime a través de optimum-intel (`OVModelForVisualCausalLM`); también existen formatos GGUF y MLX del modelo base en repositorios separados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | CER (FUNSD, 200 campos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ultimate-OCR-v3-OpenVINO int4 | OpenVINO IR | 867 MiB | 3,93 % | Apache 2.0 | Hugging Face |
| Ultimate-OCR-v3-OpenVINO int8 | OpenVINO IR | 1096 MiB | 4,01 % | Apache 2.0 | Hugging Face |
| Ultimate-OCR-v3 (BF16) | safetensors (original) | no disponible | 3,71 % | Apache 2.0 | Hugging Face |
| Ultimate-OCR-v3-GGUF | GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Ultimate-OCR-v3-MLX | MLX | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos OCR comparables externos a esta familia en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de precisión medible: el CER sube del 3,71 % (BF16) al 3,93 % (int4) y al 4,01 % (int8), y el exact match baja del 74,0 % al 72,0 %.
- La variante int4 se generó sin calibración AWQ ni estimación de escala (fallaron en NNCF), por lo que la compresión es data-free y puede no ser óptima en dominios distintos de FUNSD.
- La evaluación se limita a 200 campos de FUNSD; no hay datos sobre robustez en otros tipos de documentos, idiomas o calidades de escaneo.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- La configuración original declara una capa MTP ausente en los pesos entrenados; la exportación la elimina mediante `mtp_num_hidden_layers: 0`, un ajuste que conviene tener en cuenta si se reexporta el modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset FUNSD.
- El autor y el repositorio son de carácter individual; no hay garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-GGUF
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-v3-MLX
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/ultimate-ocr-v3
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
