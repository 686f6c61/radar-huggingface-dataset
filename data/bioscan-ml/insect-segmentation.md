# bioscan-ml/insect-segmentation

## Resumen

insectseg 1.0.1 es un pipeline de segmentación y medición de insectos empaquetado como contenedor Apptainer (imagen `.sif` de 22,8 GB) por el grupo bioscan-ml, vinculado al repositorio uoguelph-mlrg/insect-segmentation. No es un modelo único entrenado de cero, sino un sistema compuesto que orquesta varios modelos preentrenados para una tarea muy concreta: a partir de una fotografía de un espécimen entomológico, generar una máscara de organismo completo (alas incluidas), una máscara solo de cuerpo (sin alas) y las áreas correspondientes en píxeles y en milímetros cuadrados.

El sistema combina Grounding DINO (tiny) para detección guiada por texto, SAM-HQ (ViT-L) y SAM 2.1 (Hiera-B+) para segmentación de alta calidad, SegGPT (ViT-L) para segmentación asistida por contexto, Qwen3-VL-8B como modelo visión-lenguaje, un detector de barras de escala basado en YOLOv8 y PaddleOCR (PP-OCRv5) para leer la escala impresa en la fotografía. Todo ello se ejecuta en un entorno reproducible con Python 3.12 y PyTorch 2.13 sobre CUDA 12.6.

La relevancia es práctica: la digitalización masiva de colecciones entomológicas requiere mediciones morfométricas consistentes y trazables, y este contenedor ofrece una salida estructurada (`results.csv`, `results.json`, máscaras PNG y superposiciones) con control de calidad (`qc_flag`, `warnings`) y una API HTTP opcional, sin dependencia de red una vez descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: Grounding DINO (tiny), SAM-HQ (ViT-L), SAM 2.1 (Hiera-B+), SegGPT (ViT-L), Qwen3-VL-8B, detector de barra de escala YOLOv8, PaddleOCR PP-OCRv5 |
| Parametros totales | no disponible (suma de varios modelos; Qwen3-VL-8B aporta 8 000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en la imagen; preset `no-sam3`) |
| Idiomas soportados | no disponible |
| Licencia | other (insectseg bajo MIT; cada componente conserva su propia licencia) |
| Formato de pesos | incluidos dentro de la imagen Apptainer `.sif`; no se distribuyen como safetensors o GGUF sueltos |

## Arquitectura y entrenamiento

El sistema no entrena un transformer único, sino que encadena etapas de detección, segmentación y lectura de escala. La detección inicial se apoya en Grounding DINO (variante tiny) para localizar el espécimen; la segmentación fina se realiza con SAM-HQ (ViT-L) y SAM 2.1 (Hiera-B+), y SegGPT (ViT-L) aporta segmentación por contexto. Qwen3-VL-8B actúa como modelo visión-lenguaje dentro del pipeline. La escala física se obtiene por tres vías en orden de prioridad: el parámetro `--mm-per-px`, la lectura de la barra de escala impresa en la foto (`--scale-bar`, con YOLOv8 más PP-OCRv5) y, como respaldo, la calibración predefinida `--preset-scale keyence` (2,95 µm por píxel a 2880×2160 para el Keyence VHX-7000).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que los modelos son componentes preentrenados de terceros reutilizados en el pipeline. La innovación destacable es de ingeniería: empaquetado reproducible con todas las dependencias y pesos, presets de configuración (`no-sam3`), lectura automática de escala con degradación controlada a la calibración por defecto, y salida con indicadores de calidad por imagen.

## Capacidades

- Segmentación de insectos en dos máscaras: organismo completo (alas conservadas) y solo cuerpo (alas eliminadas).
- Cálculo de áreas en píxeles y en milímetros cuadrados a partir de la escala detectada o calibrada.
- Lectura automática de barras de escala impresas en la fotografía mediante detector YOLOv8 y OCR PP-OCRv5.
- Procesamiento por lotes de carpetas de fotografías con salida `results.csv` y `results.json` (una entrada por foto).
- Exportación de máscaras como PNG y generación opcional de imágenes de superposición (`--overlays`) para revisión visual.
- Control de calidad por imagen: `qc_flag` (`ok`, `no_specimen`, `rejected_size`) y campo `warnings`.
- Servicio HTTP en el puerto 8000 mediante el subcomando `serve`, con soporte de `--scale-bar` y `--preset-scale`.
- Ejecución totalmente offline una vez descargada la imagen; no requiere conexión a internet.

## Casos de uso

- Digitalización de colecciones entomológicas: procesar lotes de fotografías de especímenes y obtener medidas morfométricas homogéneas en milímetros cuadrados, con trazabilidad de la escala usada y su origen.
- Morfometría comparativa entre especies o poblaciones: las dos máscaras (con y sin alas) permiten calcular ratios cuerpo/ala y áreas corporales de forma consistente en estudios de variación morfológica.
- Control de calidad de imágenes de microscopía: el `qc_flag` y los `warnings` permiten descartar automáticamente fotos sin espécimen, con fondo segmentado por error o con fallos de segmentación, revisando solo las superposiciones marcadas.
- Integración en pipelines de investigación: la salida JSON y CSV encaja en flujos de análisis estadístico o bases de datos, y la API HTTP permite enviar imágenes desde otras aplicaciones sin invocar la línea de comandos.
- Reproducibilidad en infraestructura HPC: al ser una imagen Apptainer con dependencias fijadas (PyTorch 2.13, CUDA 12.6), se puede desplegar en clústeres como los de Digital Research Alliance of Canada con `module load apptainer` y resultados idénticos.
- Medición con microscopía Keyence VHX-7000: el preset `keyence` aplica la calibración de 2,95 µm por píxel a 2880×2160 cuando no hay barra legible, adecuado para laboratorios que ya usan ese equipo de forma estandarizada.
- Servicio interno de medición: desplegar `serve` en un nodo con GPU para que distintos usuarios envíen fotos por HTTP y reciban áreas y máscaras sin instalar el entorno localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento proporcionado es operativo: en una NVIDIA L40S, cada fotografía tarda unos 13 segundos una vez cargados los modelos, y la carga inicial tarda varios minutos (hasta unos 7 si el archivo reside en almacenamiento en red).

## Requisitos de hardware

- GPU NVIDIA con al menos 32 GB de memoria; el pico de uso real es de aproximadamente 27 GB.
- Controlador compatible con CUDA 12.6 (versión 525 o superior).
- 16 GB de RAM y 25 GB de espacio en disco para el archivo de la imagen.
- Linux con Apptainer o SingularityCE; en clústeres de Digital Research Alliance of Canada, `module load apptainer`.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB queda por debajo del pico de 27 GB); se requiere hardware de clase profesional o de centro de datos como la L40S citada.
- Despliegue mediante la imagen `.sif`; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia estimada: unos 13 segundos por foto en L40S tras la carga; el throughput agregado no está documentado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación de insectos con medición física integrada; las alternativas habituales (SAM 2.1 o SegGPT por separado) no ofrecen el cálculo de áreas en mm² ni la lectura de escala que caracteriza a este pipeline.

## Limitaciones y advertencias

- Licencia `other`: insectseg es MIT, pero cada componente empaquetado (Grounding DINO, SAM-HQ, Qwen3-VL-8B, SAM 2.1, SegGPT, YOLOv8, PaddleOCR) conserva su propia licencia, lo que exige revisión individual antes de un uso comercial.
- Requisito de hardware elevado: 32 GB de VRAM y CUDA 12.6 limitan su ejecución a GPU profesionales o de centro de datos.
- Dependencia de la escala: si no se proporciona `--mm-per-px` ni hay barra legible, se aplica el preset Keyence (2,95 µm/px a 2880×2160); usar ese respaldo con imágenes de otra cámara o resolución produce áreas en mm² incorrectas.
- Riesgo de segmentación errónea: el propio autor advierte que `no_specimen` y `rejected_size` pueden indicar que se segmentó la placa o el fondo en lugar del espécimen, por lo que las áreas de 0 requieren revisión de las superposiciones.
- No es un modelo de propósito general: no genera texto libre ni responde a instrucciones; su ámbito es la segmentación y medición de insectos en fotografía.
- Idiomas soportados y sesgos: no disponible en la información proporcionada.
- Tiempo de carga significativo (varios minutos, hasta 7 en almacenamiento en red), relevante para despliegues con arranques frecuentes.
- Fecha de creación del repositorio indicada como 2026-12-11, posterior a la fecha habitual de consulta; conviene verificar la vigencia de la versión 1.0.1 antes de fijarla en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bioscan-ml/insect-segmentation
- Repositorio del proyecto: https://github.com/uoguelph-mlrg/insect-segmentation
- Lector de barras de escala: https://github.com/emmabhl/scale-detection
- Formato de salida: https://github.com/uoguelph-mlrg/insect-segmentation/blob/main/docs/output-format.md
- Documentación de la API: https://github.com/uoguelph-mlrg/insect-segmentation/blob/main/docs/api.md
