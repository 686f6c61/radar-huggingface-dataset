# HeOCR/heocr-reader-handwriting-mobile

## Resumen

HeOCR handwriting reader mobile v1.0 es un modelo OCR compacto para el reconocimiento de escritura manuscrita hebrea sin puntuar (unpointed), desarrollado por HeOCR. Se trata de un modelo de destilación (student) derivado del modelo base HeOCR handwriting reader v1.2, pensado específicamente para inferencia en dispositivo (on-device), incluidos dispositivos Android. El modelo resuelve un problema acotado y bien definido: transcribir líneas de texto manuscrito hebreo a partir de recortes de línea, no páginas completas.

Técnicamente es un modelo convolucional con salida CTC (Connectionist Temporal Classification) de 55 clases (incluida la clase blank), exportado a ONNX y cuantizado a INT8 con calibración. El archivo de pesos ocupa 7,93 MB (7.933.178 bytes), lo que lo hace viable en hardware móvil de gama media. La entrada es un tensor float32 de forma `[1, 1, 64, width]` (imagen en escala de grises, altura 64, anchura divisible por cuatro y como máximo 2.048).

Su relevancia actual radica en que cubre un nicho poco atendido: OCR de manuscrito hebreo histórico y moderno con un modelo lo bastante pequeño para ejecutarse localmente, sin depender de servicios en la nube. La licencia Apache 2.0 y la disponibilidad en ONNX facilitan su integración en aplicaciones móviles y pipelines de digitalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucional con salida CTC (clasificador de 55 clases, incluida blank) |
| Parametros totales | no disponible (pesos ONNX de 7.933.178 bytes, 7,93 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-texto; entrada de línea de hasta 2.048 px de anchura) |
| Tipos de cuantizacion | INT8 con signo, calibrada (convoluciones y pesos lineales); entrada/salida en float32 |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-mobile-v1.0.onnx`) |

## Arquitectura y entrenamiento

El modelo es un lector de líneas convolucional con decodificación CTC. La entrada es una imagen en escala de grises redimensionada a altura 64 con anchura divisible por cuatro (máximo 2.048 píxeles), con normalización de píxeles según `1 - pixel/255`. La salida son log-probabilidades sobre 55 clases CTC. El modelo procesa un único recorte de línea, por lo que la segmentación de página completa debe realizarse aguas arriba.

El entrenamiento siguió un esquema de destilación: el student utilizó las mismas fuentes TRAIN que v1.2, con un subconjunto histórico filtrado. Concretamente, se emplearon 24.000 líneas generadas, 177 líneas TRAIN de Pinkas procedentes de cinco páginas elegibles y 261 líneas TRAIN modernas reales. El student aprendió de las posteriores de frame del teacher y de las etiquetas TRAIN. La calibración de cuantización utilizó 128 recortes TRAIN. El modelo incluye el alfabeto de v1.2 y priors de decodificación con un six-gram de caracteres y un prior de palabras.

## Capacidades

- Reconocimiento de escritura manuscrita hebrea sin puntuar a nivel de línea.
- Salida de texto mediante decodificación CTC con prior de caracteres (six-gram) y prior de palabras.
- Inferencia en dispositivo (on-device), incluido Android, gracias a su tamaño reducido y formato ONNX.
- Procesamiento de recortes de línea con anchura variable (múltiplo de cuatro, hasta 2.048 px).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales.
- Capacidad multilingüe limitada al hebreo.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo está entrenado con líneas del corpus Pinkas y puede transcribir líneas de documentos históricos tras una segmentación de página previa, lo que resulta adecuado para proyectos de archivo y humanidades digitales.
- Aplicaciones móviles de accesibilidad: al ejecutarse en ONNX con pesos INT8 de 7,93 MB, puede integrarse en apps Android para transcribir notas manuscritas en hebreo sin conexión.
- Toma de notas manuscritas en dispositivos: un pipeline que segmente líneas y llame al modelo permite convertir cuadernos escaneados en texto editable localmente.
- Procesamiento por lotes en el borde (edge computing): su reducido consumo permite desplegarlo en dispositivos con recursos limitados para preprocesar formularios o registros manuscritos antes de enviarlos a un servidor.
- Investigación en OCR de escrituras de bajo recurso: sirve como baseline ligero y reproducible (licencia Apache 2.0) para experimentos de destilación y cuantización en lenguas semíticas.
- Herramientas de transcripción asistida para historiadores: integrado en un editor que muestre la imagen de la línea y la transcripción del modelo, facilita la corrección manual de documentos hebreos.
- Filtrado y clasificación previa de documentos: la transcripción de líneas permite indexar y buscar contenido en colecciones manuscritas antes de una revisión humana.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan el modelo móvil con el teacher v1.2 usando el mismo decodificador y los mismos recortes dentro de cada panel. El CER (character error rate) se agrega sobre caracteres de referencia.

| Panel de desarrollo | Lineas | CER v1.2 INT8 | CER mobile INT8 | Cambio |
|---|---:|---:|---:|---:|
| Pinkas DEV | 156 | 22,79 % | 22,79 % | 0,00 puntos porcentuales |
| mdev (manuscrito moderno sintetico) | 1.773 | 12,84 % | 13,81 % | +0,96 puntos porcentuales |

Pinkas DEV cubre cinco clústeres de páginas; mdev es un panel sintético con tres estilos de escritor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 y en torno a 8-10 MB para los pesos INT8; el modelo es de 7,93 MB en disco.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En servidor, cualquier GPU moderna (A100, H100, RTX 4090) lo ejecuta con holgura, pero está sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles (Android) y sistemas embebidos.
- Opciones de despliegue: ONNX Runtime (incluida la variante móvil para Android), así como cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR handwriting reader mobile v1.0 | OCR CTC convolucional, ONNX INT8 | 7,93 MB | Hebreo | Apache 2.0 | Hugging Face |
| HeOCR handwriting reader v1.2 (teacher) | OCR CTC | no disponible | Hebreo | Apache 2.0 (según repo base) | Hugging Face |
| Otros modelos OCR de manuscrito | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa más amplia.

## Limitaciones y advertencias

- El modelo solo reconoce hebreo sin puntuar; no cubre otros idiomas ni texto vocalizado.
- Procesa únicamente recortes de línea; requiere segmentación de página aguas arriba, lo que introduce dependencia de un componente externo.
- El CER en el panel histórico Pinkas DEV es del 22,79 %, lo que implica una tasa de error considerable en manuscritos históricos; no es apto para transcripción automática sin revisión humana en ese dominio.
- En manuscrito moderno sintético el CER es del 13,81 %, con un empeoramiento de casi un punto porcentual respecto al teacher.
- Riesgo de alucinación y de errores sistemáticos en caracteres ambiguos o escrituras poco representadas en el entrenamiento.
- El conjunto de entrenamiento incluye datos sintéticos y un número reducido de líneas reales (261 modernas y 177 históricas), lo que puede limitar la generalización a escritores y estilos no vistos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones y licencias de las fuentes de datos indicadas en el archivo NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-mobile
- Modelo base (teacher v1.2): https://huggingface.co/HeOCR/heocr-reader-handwriting/tree/v1.2
- Repositorio del modelo base: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Archivo NOTICE con créditos y licencias de fuentes: incluido en el repositorio del modelo (ruta NOTICE)
