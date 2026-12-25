# edvv1n/pp-ocrv6-tiny

## Resumen

`edvv1n/pp-ocrv6-tiny` es un paquete de modelos de OCR derivado de PaddleOCR, publicado por el usuario `edvv1n` en Hugging Face. Concretamente, reúne un detector de texto PP-OCRv6 en variante tiny, un clasificador de orientación de líneas de texto basado en PP-LCNet y cuatro variantes de reconocedor "de anchura" (widths) distintas, todo ello compilado con IREE para el runtime Lumi. El problema que resuelve es el de disponer de un pipeline OCR completo (detección, corrección de orientación y reconocimiento) empaquetado en artefactos portables y precompilados.

El repositorio tiene un tamaño aproximado de 0,2 GB y se organiza en revisiones inmutables con etiquetas (`v1` y `v2`), cada una con un manifiesto en formato TOML, un diccionario, avisos de licencias y los binarios de los modelos para cuatro backends: CPU, Metal, Vulkan y CUDA. La revisión `v2` se corresponde con Lumi 0.1.4 y reconstruye los cuatro reconocedores CUDA aplicando una configuración de comparación por filas de ArgCompare de IREE; el resto de ficheros no cambia respecto a `v1`.

La relevancia del paquete radica en que, en lugar de un modelo único en safetensors o GGUF, ofrece un conjunto de artefactos compilados listos para ejecutarse en distintos aceleradores mediante IREE, lo que lo hace interesante para despliegues de OCR embebidos en aplicaciones locales o en entornos sin GPU NVIDIA. No obstante, la información pública del repositorio es escasa: no se declarann licencia, idiomas, ni métricas de rendimiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detección PP-OCRv6 tiny, clasificador de orientación PP-LCNet y reconocedores PP-OCRv6 (cuatro anchuras); compilado con IREE para Lumi |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el repositorio incluye avisos de licencias en el manifiesto, no detallados en la información disponible) |
| Formato de pesos | Artefactos compilados con IREE organizados por revisión y backend (CPU, Metal, Vulkan, CUDA), con manifiesto TOML y diccionario |

## Arquitectura y entrenamiento

El paquete agrupa tres componentes de la familia PaddleOCR: un detector de texto PP-OCRv6 en tamaño tiny, un clasificador de orientación de líneas PP-LCNet y cuatro reconocedores PP-OCRv6 distintos en anchura. No es un modelo de lenguaje, sino un pipeline OCR clásico de detección y reconocimiento. Los modelos originales provienen de PaddleOCR y se compilan mediante IREE para el runtime Lumi, lo que permite ejecutarlos en CPU, Metal, Vulkan y CUDA desde los mismos artefactos organizados por revisión.

No se dispone de información sobre composición del dataset de entrenamiento, número de tokens o imágenes procesadas, ni sobre uso de técnicas de alineación (RLHF/DPO). La única innovación técnica descrita es la recompilación de los reconocedores CUDA en la revisión `v2` con una configuración de comparación por filas de ArgCompare de IREE, sin cambios en el resto de ficheros.

## Capacidades

- Detección de regiones de texto en imágenes mediante el detector PP-OCRv6 tiny.
- Clasificación de orientación de líneas de texto mediante PP-LCNet, útil para corregir texto rotado antes del reconocimiento.
- Reconocimiento de texto impreso con cuatro variantes de anchura del reconocedor PP-OCRv6, lo que permite ajustar coste computacional frente a precisión.
- Ejecución en cuatro backends compilados: CPU, Metal (Apple), Vulkan y CUDA (NVIDIA).
- Gestión de versiones inmutables mediante etiquetas (`v1`, `v2`) y manifiesto TOML con rutas de fichero y avisos de licencia.
- No se describe soporte de tool calling, agentes, visión general, audio ni modo de razonamiento, al no ser un modelo generativo de lenguaje.

## Casos de uso

- Digitalización de documentos escaneados: el pipeline detecta regiones de texto, corrige su orientación con PP-LCNet y reconoce el contenido con uno de los cuatro reconocedores según el presupuesto de precisión.
- Extracción de texto en aplicaciones de escritorio para macOS: los artefactos compilados para Metal permiten ejecutar OCR local sin GPU dedicada ni servicios en la nube.
- Procesado de tickets y facturas en dispositivos con GPU discreta: la variante CUDA ofrece ejecución acelerada sobre NVIDIA, útil para lotes de imágenes.
- Ejecución multiplataforma en entornos embebidos o portátiles Linux/Windows con tarjeta no NVIDIA: los backends Vulkan y CPU cubren estos casos con el mismo manifiesto.
- Pipelines de OCR en servidores heterogéneos: al empaquetar los cuatro backends en revisiones inmutables, un orquestador puede seleccionar el artefacto adecuado según el hardware disponible.
- Ajuste de coste/latencia en producción: disponer de cuatro anchuras de reconocedor permite elegir un modelo más ligero para aplicaciones en tiempo real y uno más ancho para escaneos de alta calidad.
- Pruebas reproducibles en CI: las revisiones `v1` y `v2` y el manifiesto TOML permiten fijar exactamente los mismos ficheros y comprobar regresiones en apartados de OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,2 GB en total, lo que sugiere que cada artefacto individual es muy pequeño y apto para ejecución en memoria compartida o VRAM reducida.
- GPU recomendadas: no se especifican; los backends compilados cubren CUDA (NVIDIA), Metal (Apple) y Vulkan (amplio rango de GPUs), además de CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los artefactos y la naturaleza tiny de los modelos, pero no se aportan cifras concretas.
- Opciones de despliegue: runtime Lumi con artefactos IREE; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño repo | Backends | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `edvv1n/pp-ocrv6-tiny` | Pipeline OCR (detección + orientación + 4 reconocedores) | ~0,2 GB | CPU, Metal, Vulkan, CUDA (IREE) | no disponible | Hugging Face (autor `edvv1n`) |
| PaddleOCR (original) | Pipeline OCR de referencia | no disponible | PaddlePaddle, con exportaciones a otros runtimes | Apache 2.0 según el proyecto PaddleOCR | GitHub y Hugging Face |
| PP-OCRv6 tiny (original) | Componentes de detección y reconocimiento | no disponible | PaddlePaddle | no disponible en esta ficha | Repositorio PaddleOCR |

## Limitaciones y advertencias

- No se declara licencia en la ficha del repositorio; los avisos de licencia están incluidos en el manifiesto TOML, pero su contenido no se detalla, por lo que el uso comercial requiere verificar dichos avisos y la licencia de PaddleOCR.
- No se indican idiomas ni alfabetos soportados; no debe asumirse cobertura multilingüe sin comprobación.
- Al ser un pipeline OCR y no un modelo de lenguaje, no dispone de capacidades de razonamiento, tool calling ni generación de texto más allá del reconocimiento.
- El paquete está orientado al runtime Lumi con IREE; usarlo fuera de ese runtime o con otros frameworks requiere exportar los modelos originales de PaddleOCR.
- Los reconocedores CUDA de la revisión `v2` se compilaron con una configuración específica de IREE (ArgCompare por filas); conviene validar la precisión en ese backend antes de producción.
- No hay métricas publicadas de precisión, recall, CER o WER, ni de latencia, que permitan fijar expectativas de calidad en producción.
- El repositorio tiene pocas referencias públicas (0 descargas y 0 likes en la información disponible), por lo que la madurez y el mantenimiento del paquete no están avalados por una comunidad amplia.

## Enlaces

- Hugging Face: https://huggingface.co/edvv1n/pp-ocrv6-tiny
- PaddleOCR (proyecto original): https://github.com/PaddlePaddle/PaddleOCR
- Commit de configuración de IREE para los reconocedores CUDA de v2: https://github.com/EdwinZhanCN/iree/commit/c89eed3cc1727cf5602177bc45c22aa5ecc137c9
