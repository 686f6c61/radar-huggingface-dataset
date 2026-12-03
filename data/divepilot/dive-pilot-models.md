# divepilot/dive-pilot-models

## Resumen

Dive Pilot models es un repositorio publicado por el usuario divepilot que contiene una exportación a ONNX del codificador de imágenes de BioCLIP 2, el modelo de visión-lenguaje desarrollado por el Imageomics Institute para clasificación biológica de imágenes. El artefacto principal, `namer-bioclip2-fp32.onnx`, conserva los pesos originales sin modificar y reescribe LayerNorm y GELU como operaciones básicas para que las NPU de dispositivos móviles puedan ejecutar el grafo completo. Está pensado para su uso en la aplicación Dive Pilot, orientada a la identificación de peces.

El modelo hereda la arquitectura y las capacidades de BioCLIP 2, un modelo de clasificación de imágenes zero-shot basado en el paradigma CLIP y entrenado sobre datos biológicos a gran escala. La exportación se realiza en opset 16 de ONNX, en precisión fp32, con un tamaño de 1.216.301.039 bytes (aproximadamente 1,13 GiB) y un hash sha256 documentado por el autor.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de despliegue de un modelo de visión en entornos con recursos limitados mediante ONNX; por otro, aclara que el repositorio no aporta pesos nuevos ni un modelo entrenado por divepilot, sino una conversión de formato del modelo base de Imageomics. No se dispone de información sobre el proceso de entrenamiento original más allá de la referencia a la publicación de Gu et al. (2025).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes de BioCLIP 2 (familia CLIP, transformer de visión) exportado a ONNX |
| Parametros totales | no disponible (el autor no publica el recuento; el fichero ONNX ocupa 1.216.301.039 bytes en fp32) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; no procesa texto en este artefacto) |
| Tipos de cuantizacion | no disponible en el repositorio; el artefacto publicado es fp32 |
| Idiomas soportados | no disponible (el codificador de imágenes no procesa lenguaje de forma directa) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 16), fp32 |

## Arquitectura y entrenamiento

El artefacto es una exportación ONNX del codificador de imágenes de BioCLIP 2, que sigue la arquitectura de visión de la familia CLIP: un transformer de visión que produce embeddings de imagen alineados con un espacio compartido con texto. La modificación introducida por divepilot no altera los pesos, sino que reescribe LayerNorm y GELU como operaciones básicas de ONNX para maximizar la compatibilidad con NPU móviles, manteniendo el grafo completo ejecutable en dichos aceleradores. El export se realizó con opset 16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base dentro de la información proporcionada. La model card remite a la publicación de Gu et al. (2025) sobre BioCLIP 2 para los detalles de entrenamiento, y solicita citar el trabajo original. El modelo base, imageomics/bioclip-2, está desarrollado por el Imageomics Institute y distribuido bajo licencia MIT.

## Capacidades

- Clasificación de imágenes zero-shot: el codificador genera embeddings de imagen que pueden compararse con embeddings de texto para asignar etiquetas sin entrenamiento específico por clase.
- Identificación de especies biológicas: el modelo base está entrenado sobre datos biológicos, con aplicación directa a la identificación de peces en la app Dive Pilot.
- Extracción de características visuales: los embeddings pueden reutilizarse para búsqueda por similitud, clustering o recuperación de imágenes.
- Ejecución en dispositivos móviles: la exportación ONNX con operaciones básicas permite inferencia en NPU de teléfonos y tablets.
- Integración en pipelines ONNX Runtime: el grafo puede ejecutarse con ONNX Runtime en CPU, GPU o aceleradores compatibles.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en este artefacto.

## Casos de uso

- Identificación de peces en aplicaciones de buceo: la app Dive Pilot puede capturar una imagen submarina, generar su embedding con el codificador ONNX y compararlo con etiquetas de especies para devolver la identificación en el dispositivo, sin conexión a red.
- Clasificación zero-shot de fauna en campo: investigadores pueden definir etiquetas textuales de especies y clasificar imágenes recogidas en campo sin reentrenar el modelo, gracias a la alineación imagen-texto heredada de BioCLIP 2.
- Etiquetado asistido de datasets biológicos: el modelo puede preetiquetar grandes colecciones de imágenes para revisión humana posterior, reduciendo el coste de anotación manual.
- Búsqueda visual por similitud: los embeddings de imagen permiten construir índices vectoriales para recuperar imágenes similares en catálogos de biodiversidad o bases de datos de museos.
- Monitorización de ecosistemas con cámaras trampa: el codificador puede integrarse en dispositivos de bajo consumo para filtrar y clasificar imágenes de fauna antes de enviarlas a un servidor.
- Despliegue en aplicaciones móviles sin backend: al estar exportado a ONNX con operaciones compatibles con NPU, el modelo puede ejecutarse íntegramente en el dispositivo, lo que reduce latencia y protege la privacidad de las imágenes capturadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput para la exportación ONNX.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto fp32 ocupa aproximadamente 1,13 GiB, por lo que se necesita al menos esa cantidad de memoria más el espacio de activaciones; en la práctica, entre 1,5 y 2,5 GiB según el tamaño de lote y la resolución de entrada.
- GPU recomendadas: no se especifican en la información disponible. Para servidor, cualquier GPU con al menos 4 GiB de VRAM podría ejecutar el grafo en fp32; para conversión a fp16, una GPU con soporte de precisión media es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GiB o más de VRAM, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, NNAPI), con posible conversión a otros formatos mediante herramientas estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dive Pilot models (este) | no disponible (ONNX fp32 de 1,13 GiB) | no aplica | Clasificación de imágenes zero-shot | MIT | Hugging Face, 0 descargas |
| imageomics/bioclip-2 | no disponible en la información | no aplica | Clasificación biológica zero-shot | MIT | Hugging Face (modelo base) |
| CLIP original (OpenAI) | ~150M (ViT-B/32) según versión | 77 tokens de texto | Clasificación imagen-texto general | MIT | Hugging Face, ampliamente usado |
| SigLIP (Google) | ~400M según variante | no aplica | Clasificación imagen-texto | Apache 2.0 en variantes publicadas | Hugging Face |

La comparación con CLIP y SigLIP se ofrece como referencia de categoría; no se dispone de métricas comparativas de rendimiento entre estos modelos y la exportación de Dive Pilot en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos nuevos ni un modelo entrenado por divepilot: es una conversión de formato del modelo base imageomics/bioclip-2, por lo que hereda sus sesgos y limitaciones.
- No se documentan sesgos conocidos del modelo base en la información disponible; al tratarse de un modelo biológico, puede tener un rendimiento desigual entre taxones y regiones geográficas.
- Riesgo de alucinación: en clasificación zero-shot, el modelo puede asignar etiquetas incorrectas con alta confianza, especialmente ante imágenes fuera de distribución o de baja calidad.
- El artefacto es solo el codificador de imágenes: no incluye el codificador de texto, por lo que la clasificación zero-shot requiere un codificador de texto compatible o etiquetas precalculadas.
- La licencia MIT permite uso comercial, pero la model card solicita citar el trabajo original de Gu et al. (2025).
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria; conviene verificar el hash sha256 antes de usarlo en producción.
- No se especifican requisitos de hardware ni métricas de latencia, por lo que el rendimiento en dispositivos concretos debe medirse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divepilot/dive-pilot-models
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Publicación de referencia: Gu et al., BioCLIP 2 (2025), citada en la model card; no se proporciona URL directa en la información disponible.
