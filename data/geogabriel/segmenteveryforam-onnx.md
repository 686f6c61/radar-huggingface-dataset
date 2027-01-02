# Geogabriel/SegmentEveryForam-onnx

## Resumen

SegmentEveryForam-onnx es un paquete de tres modelos ONNX que implementa en navegador la segmentación de foraminíferos, un tipo de microfósil utilizado en micropaleontología. Lo publica el usuario Geogabriel como artefacto ejecutable con ONNX Runtime Web: una U-Net propia de SegmentEveryForam (SEF) para clasificar píxeles de interior, borde y fondo sobre teselas de 256 px, y el encoder y el decoder de SAM 2.1 Tiny de Meta AI para segmentación guiada por cajas o puntos. El repositorio ocupa 0,2 GB y está bajo licencia Apache-2.0.

Su relevancia es práctica más que de investigación: permite que un laboratorio o un geólogo procese imágenes de muestras sin enviar datos a ningún servidor, ya que todo el cómputo ocurre localmente en el navegador. El proyecto upstream, SegmentEveryForam, deriva de Segmenteverygrain de Zoltán Sylvester y aplica la misma lógica de segmentación de granos a fósiles. No es un modelo de lenguaje ni un modelo multimodal general: es un pipeline de visión por computador especializado y con un dominio de aplicación muy acotado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net convolucional (modelo principal de SEF) más encoder y decoder de SAM 2.1 Tiny (Hiera-Tiny) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 256 × 256 px (U-Net) y 1024 × 1024 px (SAM 2.1 Tiny) |
| Tipos de cuantización | No disponible (se distribuyen pesos ONNX sin cuantización declarada) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (tres ficheros: `unet.onnx`, `sam_encoder.onnx`, `sam_decoder.onnx`; opset 17 para SAM) |

Tamaños de los ficheros: `unet.onnx` 8,7 MB; `sam_encoder.onnx` 134 MB; `sam_decoder.onnx` 21 MB.

## Arquitectura y entrenamiento

La U-Net de SEF genera tres mapas de probabilidad (interior, borde y fondo) sobre teselas de 256 px y fue entrenada específicamente para foraminíferos por el autor del proyecto. Se exportó a ONNX desde `best_val_loss.keras` con el backend Keras de TensorFlow mediante `model.export(format="onnx")`. Según la model card, reproduce la clase de salida del modelo Keras en los 12,3 millones de píxeles de las imágenes de ejemplo, con una diferencia máxima de probabilidad de 3,7e-6.

SAM 2.1 Tiny procede de `facebook/sam2.1-hiera-tiny` y se dividió en dos grafos: el encoder de imagen (entrada 1024 × 1024 y 134 MB) y el bloque de prompt encoder más mask decoder (21 MB), con `multimask_output=True` y simplificación posterior con `onnxslim`. Con 36 prompts de tipo caja, la model card indica que devuelve las mismas máscaras píxel a píxel que la implementación en PyTorch. No se disponen de datos sobre volumen de entrenamiento, composición del dataset ni técnicas de ajuste adicionales.

## Capacidades

- Segmentación de instancias en imágenes de foraminíferos mediante U-Net de tres clases.
- Segmentación interactiva con prompts de caja o de punto mediante SAM 2.1 Tiny, con tres máscaras candidatas por prompt.
- Separación de objetos con etiquetas multi-clase (interior, borde, fondo) a nivel de píxel.
- Ejecución íntegramente local en navegador con ONNX Runtime Web, sin envío de imágenes a servidores.
- Integración en un flujo de trabajo existente de SegmentEveryForam (SEF) para segmentación de microfósiles.
- No dispone de generación de texto, capacidad conversacional, tool calling, razonamiento multi-paso ni soporte multilingüe.

## Casos de uso

- Análisis micropaleontológico en laboratorio: el investigador carga imágenes de muestras sedimentarias en una página web y obtiene máscaras de los foraminíferos con la U-Net sin salida de datos fuera del equipo.
- Segmentación asistida en campo o con equipos modestos: el encoder de SAM 2.1 Tiny permite añadir prompts de caja o punto para corregir o refinar las detecciones de la U-Net con 1024 px de resolución.
- Clasificación de fondo frente a interior y borde: las tres probabilidades por píxel de la U-Net permiten calcular áreas o perímetros de cada foraminífero a partir de la máscara de interior y de borde.
- Automatización de catálogos de muestras: procesado por lotes de imágenes de láminas o preparaciones ya escaneadas, aprovechando que la inferencia ocurre localmente y no depende de cuotas de API.
- Aplicación educativa o de divulgación en micropaleontología: el sitio web de demostración permite a estudiantes segmentar imágenes de foraminíferos en el navegador sin instalación de software.
- Integración en un CMS o herramienta web propia: los ficheros ONNX se cargan directamente desde una página con ONNX Runtime Web, de modo que cualquier aplicación web interna puede incorporar segmentación de foraminíferos sin servidor de visión.
- Reproducibilidad de la segmentación: el repositorio incluye los scripts de conversión y exportación (`web/convert/convert_unet_onnx.py` y `web/convert/export_sam_onnx.py`), lo que permite regenerar y validar los artefactos con la misma tubería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única referencia de validación es cualitativa y cuantitativa sobre muestras concretas: la U-Net coincide en clase con el modelo Keras en los 12,3 millones de píxeles de las imágenes de ejemplo (diferencia máxima de probabilidad de 3,7e-6) y SAM 2.1 Tiny reproduce píxel a píxel las máscaras de PyTorch en 36 prompts de caja. No hay métricas de precisión o IoU del modelo, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos descargados suman aproximadamente 164 MB (8,7 MB + 134 MB + 21 MB), por lo que el consumo de memoria es compatible con equipos de entrada y, en principio, con equipos de entrada y navegadores con ONNX Runtime Web.
- GPU recomendadas: no se especifican. Las pruebas de validación se hicieron frente a la implementación en PyTorch de SAM 2.1 Tiny, no hay datos de GPU concretas.
- Cabe en GPU consumer: sí, es la propuesta principal; también puede ejecutarse en CPU mediante ONNX Runtime Web y, previsiblemente, con ONNX Runtime estándar, aunque la aceleración dependerá del soporte WebGPU/WebNN del navegador.
- Opciones de despliegue: ONNX Runtime Web (caso de uso principal, en el sitio oficial `https://geogabriel.github.io/SegmentEveryForam/`) y ONNX Runtime estándar (CPU, CUDA o DirectML); el proyecto upstream SEF proporciona scripts de conversión y exportación para regenerar los modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SegmentEveryForam-onnx | U-Net + SAM 2.1 Tiny en ONNX | 256 px (U-Net) y 1024 px (SAM) | Apache-2.0 | Hugging Face, web app | Enfocado exclusivamente en foraminíferos, ejecutable en navegador |
| Segmenteverygrain | Pipeline de segmentación de granos (base de SEF) | No disponible | Apache-2.0 | GitHub | Aplicado a granos en secciones de rocas, no a foraminíferos |
| SAM 2.1 (PyTorch, Meta AI) | Modelo de segmentación genérica | 1024 px | Apache-2.0 | GitHub / Meta AI | Genérico, no especializado en micropaleontología, requiere adaptación y no está en formato ONNX de navegador |
| SAM 2.1 Tiny (facebook/sam2.1-hiera-tiny) | Modelo de segmentación genérica | 1024 px | Apache-2.0 | Hugging Face / Meta AI | Origen de los ficheros `sam_encoder` y `sam_decoder` de este repositorio |

No hay modelos de segmentación específicos para foraminíferos ni cifras de rendimiento comparadas en la información disponible.

## Limitaciones y advertencias

- Modelo puramente de visión y especializado en foraminíferos: no sirve para segmentación genérica ni para otras tareas como texto, audio o vídeo.
- No hay datos publicados de calidad de segmentación (IoU, precisión, cobertura del dominio) ni de sesgos en los datos de entrenamiento.
- La validación descrita se limita a ejemplos concretos (12,3 millones de píxeles para la U-Net y 36 prompts de caja para SAM 2.1 Tiny); no es una evaluación general.
- La U-Net espera teselas de 256 px, lo que implica recortar o reescalar las imágenes de entrada; las imágenes de mayor tamaño deben procesarse por teselas, con el preprocesado adecuado.
- SAM 2.1 Tiny requiere entradas de 1024 × 1024 px y está disponible como encoder y decoder separados; no hay pipeline ONNX combinado que automatice el flujo.
- La ejecución en navegador depende de ONNX Runtime Web y de sus backends (WebGPU/WebNN); sin soporte de aceleración, el rendimiento puede ser muy inferior.
- Licencia Apache-2.0 aplicable a los dos componentes (SEF y SAM 2.1), con la atribución correspondiente a Segmenteverygrain (Zoltán Sylvester) y a Meta AI.
- Fecha de creación muy reciente (30 de diciembre de 2026) y apenas 1 like, 0 descargas: no hay evidencia externa de uso en producción ni comunidad que lo respalde.
- No se incluye información sobre mantenimiento, actualizaciones venideras ni soporte del autor.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/Geogabriel/SegmentEveryForam-onnx
- Repositorio SegmentEveryForam: https://github.com/Geogabriel/SegmentEveryForam
- Aplicación web de demostración: https://geogabriel.github.io/SegmentEveryForam/
- README de la parte web del repositorio: https://github.com/Geogabriel/SegmentEveryForam/blob/main/web/README.md
- Repositorio Segmenteverygrain (base de SEF): https://github.com/zsylvester/segmenteverygrain
- Repositorio SAM 2 de Meta AI: https://github.com/facebookresearch/sam2
- DOI de Zenodo para citación de SEF: https://doi.org/10.5281/zenodo.24554300
