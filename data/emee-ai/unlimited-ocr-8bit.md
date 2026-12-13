# emee-ai/Unlimited-OCR-8bit

## Resumen

Unlimited-OCR es un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y parseo de documentos, desarrollado originalmente por Baidu. Esta ficha describe la conversión cuantizada a 8 bits en formato MLX publicada por el usuario emee-ai, pensada para ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo resuelve el problema de extraer texto estructurado de imágenes de documentos, páginas escaneadas y capturas, manteniendo el layout y el orden de lectura.

La arquitectura y el tokenizador proceden del checkpoint oficial `baidu/Unlimited-OCR`, que se distribuye bajo licencia MIT. La conversión aplica cuantización afín uniforme de 8 bits con tamaño de grupo 64 sobre los pesos del modelo de lenguaje, dejando los módulos multimodales en mayor precisión para preservar la calidad. El resultado es un repositorio de 3,66 GiB (3,9 GB en total) con 3.336.106.240 parámetros, adecuado para equipos con memoria unificada moderada.

Su relevancia actual radica en que permite ejecutar OCR de documentos de forma local en Macs con chip Apple Silicon, sin depender de servicios en la nube, y con una integración directa en flujos de trabajo como la herramienta AIMD para escaneo de PDFs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (según checkpoint base baidu/Unlimited-OCR; detalles no disponibles) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín, group size 64 (MLX); existen variantes 4-bit, 6-bit y bf16 en mlx-community |
| Idiomas soportados | Multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), custom_code |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint base más allá de su naturaleza vision-language para OCR. Se sabe que el modelo procesa una imagen junto con un prompt de texto (por ejemplo, `document parsing.`) y genera una secuencia de texto estructurado. La conversión MLX mantiene intactos la arquitectura, el tokenizador y la configuración del procesador del modelo original; solo se altera la precisión de los pesos del modelo de lenguaje mediante cuantización afín de 8 bits con grupo de 64.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión se realizó con `mlx-vlm 0.6.8` sobre `mlx 0.32.0`. Una innovación práctica relevante es el modo de inferencia "gundam" de una sola imagen que emplea AIMD, con `cropping=True`, `base_size=1024`, `image_size=640` y una ventana deslizante con guarda de n-gramas sin repetición para evitar bucles en la generación.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos y páginas escaneadas.
- Parseo de documentos con preservación del layout y del orden de lectura.
- Generación de texto estructurado a partir de imágenes (pipeline image-text-to-text).
- Procesamiento multilingüe.
- Inferencia conversacional de un solo turno por imagen con prompt de tarea.
- Integración con la herramienta AIMD para escaneo de PDFs página a página.
- Ejecución local en Apple Silicon mediante `mlx-vlm`.

## Casos de uso

- Digitalización de PDFs escaneados: mediante AIMD, el modelo procesa cada página en modo de imagen única y extrae el texto estructurado, lo que permite convertir archivos escaneados en texto editable localmente en un Mac.
- Extracción de texto de facturas y recibos: el modelo puede recibir la imagen de un documento comercial y devolver su contenido textual ordenado, útil para pipelines de contabilidad automatizada.
- Procesamiento de documentación técnica: digitalización de manuales y hojas de especificaciones con layout complejo, aprovechando el parseo de documentos para mantener la estructura.
- Archivado y búsqueda de documentos: conversión masiva de imágenes de archivo a texto indexable, ejecutada en local para evitar enviar documentación sensible a servicios externos.
- OCR en flujos de accesibilidad: extracción de texto de capturas e imágenes para generar descripciones o transcripciones en aplicaciones de escritorio para macOS.
- Automatización de entrada de datos: integración en scripts que reciben imágenes de formularios y necesitan el texto para volcarlo a bases de datos, con la ventaja de la inferencia local y la licencia MIT para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,66 GiB en 8 bits; se recomienda al menos 6-8 GB de memoria unificada libre para la inferencia con overhead.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; no está pensado para GPUs NVIDIA en este formato MLX.
- Cabe en equipos consumer Apple Silicon con 8 GB o más de memoria unificada; las variantes 4-bit (2,29 GiB) y 6-bit (2,98 GiB) reducen aún más el requisito.
- Opciones de despliegue: `mlx-vlm` (>= 0.6.8 recomendado) y la herramienta AIMD (`aimd-tool`); no aplica vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| emee-ai/Unlimited-OCR-8bit | 3.336.106.240 | no disponible | MIT | safetensors MLX | Hugging Face |
| mlx-community/Unlimited-OCR-4bit | mismo checkpoint base | no disponible | MIT | safetensors MLX | Hugging Face |
| mlx-community/Unlimited-OCR-bf16 | mismo checkpoint base | no disponible | MIT | safetensors MLX | Hugging Face |
| baidu/Unlimited-OCR | mismo checkpoint base | no disponible | MIT | no disponible | Hugging Face |

Las alternativas listadas son variantes de precisión del mismo modelo base, no modelos distintos; no se dispone de información sobre otros modelos OCR comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todas las limitaciones del checkpoint base `baidu/Unlimited-OCR`, cuyos detalles no se recogen en la información disponible.
- Riesgo de alucinación y de bucles en la generación; el flujo de AIMD mitiga los bucles con una guarda de n-gramas sin repetición, lo que sugiere que el problema existe.
- Solo está pensado para inferencia en Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA sin reconversión.
- El rendimiento en OCR de documentos densos o con layouts muy complejos no está cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero se recomienda verificar la atribución a Baidu como autor original del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/Unlimited-OCR-8bit
- Modelo base oficial: https://huggingface.co/baidu/Unlimited-OCR
- Repositorio GitHub de Unlimited-OCR: https://github.com/baidu/Unlimited-OCR
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Herramienta AIMD: https://github.com/shuuul/aimd
- Variante 4-bit: https://huggingface.co/mlx-community/Unlimited-OCR-4bit
- Variante 6-bit: https://huggingface.co/mlx-community/Unlimited-OCR-6bit
- Variante 8-bit (mlx-community): https://huggingface.co/mlx-community/Unlimited-OCR-8bit
- Variante bf16: https://huggingface.co/mlx-community/Unlimited-OCR-bf16
