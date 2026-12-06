# kcsheang/khmerclipper-trocr-khmer

## Resumen

KhmerClipper TrOCR (Khmer + English) es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto en jemer, inglés y mezclas de ambos. Lo desarrolla kcsheang como parte de KhmerClipper, una aplicación de OCR de pantalla que funciona en local (on-device) para Windows, Linux y macOS. El modelo parte de microsoft/trocr-base-printed y se ha afinado de forma iterativa sobre una mezcla de datasets públicos de líneas de imagen en jemer y datos sintéticos renderizados con fuentes de Google y de Khmer OS.

La arquitectura es un vision-encoder-decoder clásico de TrOCR: un codificador de visión (ViT) que procesa una única línea de texto y un decodificador de lenguaje autorregresivo que emite la transcripción. Con 334 millones de parámetros, es un modelo compacto pensado para inferencia en CPU y en Apple Silicon mediante CoreML y ONNX, no para grandes clústeres de GPU.

Su relevancia actual reside en el rendimiento reportado: un CER agrupado del 2,6 % en el benchmark KHOB de líneas reales (frente al 3,1 % de Chakkhu-OCR-Khmer y el 3,3 % de la versión M2) y una mejora sustancial frente a Tesseract 5 en texto jemer. La licencia MIT y la disponibilidad de pesos en safetensors y ONNX lo hacen directamente utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): codificador ViT + decodificador transformer autorregresivo |
| Parametros totales | 334.074.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de contexto; las etiquetas de entrenamiento se limitaron a 128 tokens y la generación se hace con max_new_tokens=128 |
| Tipos de cuantizacion | Exportación int8 ONNX disponible en el repo hermano kcsheang/khmerclipper-trocr-khmer-onnx; no se documentan otras cuantizaciones |
| Idiomas soportados | jemer (km), inglés (en) y líneas mixtas jemer/inglés |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch); exportación ONNX en repo separado |

## Arquitectura y entrenamiento

El modelo es un VisionEncoderDecoderModel de TrOCR con un codificador de visión tipo ViT y un decodificador de texto transformer. El tokenizador parte del BPE byte-level del modelo base y se le añadió un token por cada carácter jemer (rangos U+1780–17FF, U+19E0–19FF y separadores de ancho cero), de modo que cada carácter jemer ocupa un token en lugar de tres bytes. Las etiquetas se truncaron a 128 tokens. El modelo procesa una sola línea de texto por imagen; para párrafos o capturas de pantalla hay que segmentar previamente en líneas.

El entrenamiento fue iterativo: cada versión se afinó desde la anterior con una tasa de aprendizaje menor (v1: 2e-5 durante 3 épocas; v2: 1e-5 durante 1 época; M2: 5e-6 durante 1 época desde v3; M3: 5e-6 con dos rondas de 1 época desde M2). Los datos combinan datasets públicos de líneas en jemer de Hugging Face con datos sintéticos renderizados localmente: 400k líneas multi-fuente jemer y mixtas, 150k líneas inglesas limpias (texto de Wikipedia en inglés), 204k tiras de texto de pantalla a 11–24 px, y en M2 100k líneas generales, 100k tiras de pantalla y 60k tiras con fuentes de escritura manual que añaden las familias Khmer OS. M3 incorpora 120k líneas de Wikipedia en jemer renderizadas a tamaño de escaneo con fragmentos de líneas vecinas y aspecto de escaneo o foto de móvil, más 14.901 líneas recortadas de escaneos legales de Open Development Cambodia etiquetadas por Chakkhu-OCR-Khmer con confianza ≥ 0,97. No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares imagen-texto.

## Capacidades

- Reconocimiento de texto impreso en jemer, inglés y líneas mixtas jemer/inglés.
- Lectura de texto de pantalla (UI) en capturas pequeñas, con tiras de 11–24 px en el entrenamiento.
- Lectura de documentos escaneados y fotografías de páginas, incluyendo ruido y fragmentos de líneas vecinas (entrenado explícitamente en M3).
- Reconocimiento de escritura manual en jemer con limitaciones: CER del 30,7 % en las páginas de prueba de Thareah, frente al 51,5 % de M2.
- Procesamiento de una línea de texto por inferencia; requiere segmentación previa para párrafos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión general más allá de OCR de líneas.
- No es un modelo conversacional ni generativo de texto libre: su salida es la transcripción de la imagen de entrada.

## Casos de uso

- Digitalización de documentos legales y administrativos en jemer: el modelo se entrenó con 14.901 líneas de escaneos legales de Open Development Cambodia, por lo que puede transcribir decretos y leyes escaneados línea a línea tras segmentar la página, con un CER del 2,6 % en líneas reales.
- OCR de pantalla en aplicaciones de escritorio: KhmerClipper lo usa para leer texto jemer en capturas de pantalla; el modelo está optimizado para tiras de 11–24 px y logra un CER del 0,30 % en el subconjunto de UI del conjunto congelado.
- Accesibilidad y traducción en tiempo real: integrado en una app de captura de pantalla, permite copiar texto jemer de imágenes y pegarlo en un traductor o lector de pantalla, con inferencia local sin enviar datos a la nube.
- Archivado de prensa y libros escaneados: para digitalizar colecciones de páginas jemer, se segmentan las líneas y se procesan en lote con el export ONNX int8, que reduce errores un 15 % frente a M2 en capturas ruidosas según la model card.
- Procesamiento de formularios y recibos bilingües: al soportar líneas mixtas jemer/inglés, puede extraer campos de documentos donde se alternan ambos idiomas, como facturas o formularios administrativos.
- Preprocesamiento para pipelines de NLP en jemer: la transcripción de líneas alimenta sistemas posteriores de búsqueda, indexación o análisis de texto donde no existen herramientas OCR comerciales fiables para jemer.
- Reconocimiento de notas manuscritas en jemer: con las limitaciones del 30,7 % de CER en escritura manual, es adecuado para digitalización asistida con revisión humana, no para extracción automática sin supervisión.

## Benchmarks y rendimiento

CER agrupado en KHOB (1.862 líneas reales de jemer recortadas de páginas escaneadas y fotografiadas, nunca usadas en entrenamiento; menor es mejor):

| Modelo | Todos | task 1 | task 2 | task 3 | task 4 |
|---|---:|---:|---:|---:|---:|
| M2 | 3,3 % | 2,4 | 3,3 | 3,7 | 3,7 |
| Este modelo (M3) | 2,6 % | 1,9 | 2,4 | 3,0 | 3,0 |
| Chakkhu-OCR-Khmer | 3,1 % | 2,1 | 2,7 | 3,6 | 3,7 |

CER en un conjunto congelado de 200 imágenes de línea, ejecuciones CoreML on-device en Apple Silicon:

| Motor | Todos | impreso | UI | mixto |
|---|---:|---:|---:|---:|
| Tesseract 5 khm+eng (estándar) | 0,2580 | 0,5370 | 0,0199 | 0,0894 |
| TrOCR sin afinar en datos nuevos (v0) | 0,0593 | 0,0433 | 0,0662 | 0,0950 |
| v3 (modelo M1) | 0,0035 | 0,0036 | 0,0030 | 0,0046 |
| M2 | 0,0034 | 0,0033 | 0,0030 | 0,0046 |
| Este modelo (M3) | 0,0043 | 0,0055 | 0,0030 | 0,0046 |

Según la model card, M3 sacrifica 3 caracteres en el conjunto congelado (un espacio, un signo escrito de forma distinta y un paréntesis) a cambio de menos errores en escaneos reales: en capturas ruidosas a través de la app reduce un 9 % los errores frente a M2 en Mac (CER de 5,94 % a 5,41 %) y un 15 % con el export ONNX int8; en capturas de pantalla queda igual (1,50 % a 1,49 %). En escritura manual de Thareah el CER baja del 51,5 % al 30,7 %, aunque en las líneas de escritura manual propias sube del 0,54 % al 0,98 % (14 de 307 líneas cambian). El número de texto impreso es optimista porque checkpoints anteriores vieron el split de test de SoyVitou, del que proceden las muestras impresas; los subconjuntos de UI y mixto nunca estuvieron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos; en fp16 unos 0,7 GB. Con el export ONNX int8 baja a unos 0,35 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve; A100, H100 o RTX 4090 no son necesarias y están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime con el export int8 del repo kcsheang/khmerclipper-trocr-khmer-onnx, CoreML en Apple Silicon. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos vision-encoder-decoder de este tipo.
- Latencia y throughput: no se publican cifras absolutas de latencia o throughput; la model card solo reporta CER comparativos en ejecuciones CoreML on-device.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER en KHOB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (M3) | 334 M | una línea de imagen, etiquetas de 128 tokens | 2,6 % | MIT | Hugging Face (safetensors) y ONNX |
| Chakkhu-OCR-Khmer | no disponible | no disponible | 3,1 % | Apache-2.0 | Hugging Face |
| Tesseract 5 khm+eng | no disponible (motor clásico) | página o línea | 25,8 % en conjunto congelado de 200 líneas | Apache-2.0 | Código abierto |
| microsoft/trocr-base-printed (base) | 334 M | una línea de imagen | 5,93 % en conjunto congelado antes de afinar | MIT | Hugging Face |

## Limitaciones y advertencias

- Procesa una sola línea de texto por imagen; para párrafos o capturas completas hay que segmentar previamente, lo que introduce errores de segmentación.
- El CER en escritura manual es alto (30,7 % en Thareah), por lo que no es fiable para digitalización automática de manuscritos sin revisión humana.
- El número de CER en texto impreso del conjunto congelado es optimista porque checkpoints anteriores vieron el split de test de SoyVitou, del que proceden esas muestras.
- Riesgo de alucinación en la transcripción: como modelo generativo autorregresivo, puede producir caracteres o palabras plausibles que no están en la imagen, especialmente en imágenes ruidosas o de baja resolución.
- Sesgos de dominio: entrenado principalmente con datos sintéticos renderizados y datasets públicos; puede degradarse en tipografías, layouts o calidades de escaneo no representados.
- Idiomas limitados a jemer e inglés; no soporta otros idiomas ni escrituras.
- La licencia del modelo es MIT, pero los datasets de entrenamiento tienen licencias heterogéneas (MIT, CC-BY-4.0, algunas sin licencia declarada), lo que conviene revisar para uso comercial.
- El modelo base microsoft/trocr-base-printed es de Microsoft; verificar los términos de la licencia base si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kcsheang/khmerclipper-trocr-khmer
- Export ONNX: https://huggingface.co/kcsheang/khmerclipper-trocr-khmer-onnx
- Modelo base: https://huggingface.co/microsoft/trocr-base-printed
- Repositorio KhmerClipper: https://github.com/KimChengSHEANG/khmerclipper
- Scripts de entrenamiento: https://github.com/KimChengSHEANG/khmerclipper/tree/main/training/trocr
- Documentación del proyecto: https://github.com/KimChengSHEANG/khmerclipper/blob/main/docs/PROJECT.md
- Resultados de evaluación: https://github.com/KimChengSHEANG/khmerclipper/tree/main/training/eval/results
- Tabla de datasets de entrenamiento: https://github.com/KimChengSHEANG/khmerclipper#training-data
- Benchmark KHOB: https://github.com/EKYCSolutions/khmer-ocr-benchmark-dataset
- Chakkhu-OCR-Khmer: https://huggingface.co/muyleanging/Chakkhu-OCR-Khmer
