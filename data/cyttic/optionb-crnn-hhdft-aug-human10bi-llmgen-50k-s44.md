# cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44

## Resumen

El modelo `optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44`, desarrollado por cyttic, es un sistema de reconocimiento óptico de caracteres (OCR) para lectura de líneas de texto manuscrito. Se trata de una red neuronal convolucional recurrente (CRNN) con salida CTC, compuesta por cinco bloques convolucionales seguidos de una BiLSTM de tres capas, siguiendo el estilo de la librería PyLaia. Con 5.329.926 parámetros, es un modelo compacto orientado a la transcripción de líneas manuscritas, no un modelo de lenguaje generativo.

El modelo se entrena sobre la partición HHD Option-B (referenciada como `cyttic/hhd-optionb-split`) y parte de un modelo preentrenado del mismo autor (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`). El entrenamiento se realiza en dos fases: una primera sobre el 80 % de los escritores del conjunto de entrenamiento, y una segunda sobre la totalidad de las 4821 líneas de entrenamiento durante 74 épocas. Los resultados reportados en test (955 líneas, decodificación greedy con entrada con contraste estirado) son un CER de 0,0671 y un WER de 0,2913.

Su relevancia radica en ser un componente especializado para pipelines de digitalización de documentos históricos o manuscritos, con un tamaño reducido que permite despliegue en hardware modesto. La licencia MIT facilita su uso comercial e integración en sistemas de transcripción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con salida CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de texto en imágenes: cinco bloques convolucionales que extraen características visuales de la imagen de la línea, seguidos de una BiLSTM de tres capas que modela la secuencia y una capa de salida CTC para alinear la secuencia de caracteres sin necesidad de segmentación explícita. Este diseño es característico de PyLaia y está optimizado para líneas de texto manuscrito.

El entrenamiento se estructura en dos fases. La fase 1 utiliza el 80 % de los escritores del conjunto de entrenamiento, seleccionando la mejor época (74) evaluada sobre el 20 % restante de escritores, lo que introduce una validación orientada a la generalización entre escritores. La fase 2 entrena durante 74 épocas sobre las 4821 líneas de entrenamiento completas. El modelo parte del preentrenamiento `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`. Se aplica aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`. La decodificación en test es greedy y la entrada se somete a un estiramiento de contraste (contrast-stretched).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción de imagen a secuencia de caracteres).
- Modelado de secuencias mediante BiLSTM de tres capas para capturar dependencias contextuales dentro de la línea.
- Alineación CTC que evita la necesidad de segmentación previa a nivel de carácter.
- Robustez entre escritores gracias al esquema de validación por escritores en la fase 1.
- Aumento de datos integrado durante el entrenamiento para mejorar la generalización.
- Salida de transcripción con métricas CER y WER evaluables.
- No soporta tool calling, function calling, agentes, visión general ni modo thinking; es un modelo puramente de OCR.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas escaneadas, adecuado por su entrenamiento sobre escritura manuscrita y su CER de 0,0671 en test.
- Automatización de formularios manuscritos: integrado en un pipeline que segmenta líneas y las pasa al modelo para extraer texto estructurado, gracias a su salida CTC por línea.
- Procesamiento de correspondencia y legajos: permite convertir grandes volúmenes de documentos en texto buscable con un modelo de solo 5,3 M de parámetros, desplegable en CPU o GPU modesta.
- Enriquecimiento de repositorios documentales: alimenta índices de búsqueda full-text sobre colecciones manuscritas previamente inaccesibles.
- Asistencia a paleógrafos e investigadores: proporciona transcripciones preliminares que el humano revisa, reduciendo el tiempo de transcripción manual.
- Integración en herramientas de edición documental: al ser MIT y safetensors, puede embeberse en aplicaciones de escritorio o servicios web de transcripción sin restricciones de licencia.
- Evaluación comparativa de sistemas OCR: sirve como línea base reproducible (semilla 44, split documentado) para comparar nuevos modelos de lectura de líneas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado):

| Métrica | Valor |
|---|---|
| CER | 0,0671 |
| WER | 0,2913 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros, el modelo ocupa del orden de decenas de MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 3060, RTX 4090) es más que suficiente; también A100/H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: inferencia directa con PyTorch y safetensors; integración en pipelines PyLaia; exportación a ONNX para servir en CPU; no se documentan soportes específicos de vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | CER test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44 | 5,3 M | CRNN + BiLSTM + CTC | 0,0671 | MIT | Hugging Face |
| cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k (preentrenamiento base) | no disponible | CRNN + BiLSTM + CTC | no disponible | no disponible | Hugging Face |
| Otros modelos OCR de línea (p. ej. familia PyLaia) | variable | CRNN + CTC | no disponible | variable | variable |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en OCR de líneas manuscritas; no es un modelo de lenguaje y no genera texto libre ni responde a instrucciones.
- El rendimiento está medido sobre un único split (HHD Option-B) y una semilla (44); la generalización a otros dominios, idiomas o estilos de escritura no está documentada.
- El WER de 0,2913 indica que aproximadamente una de cada tres palabras contiene algún error, lo que exige revisión humana en aplicaciones de alta exigencia.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, lo que limita la evaluación de sesgos lingüísticos.
- Riesgo de errores en caracteres ambiguos, caligrafías atípicas o imágenes de baja calidad; el uso de contraste estirado en test sugiere sensibilidad al preprocesado de la imagen.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar las condiciones de los datos de entrenamiento originales (HHD) si se redistribuye el modelo.
- No se han publicado resultados de benchmarks comparativos ni curvas de entrenamiento más allá de los logs incluidos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-aug-human10bi-llmgen-50k-s44
- Modelo preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Split de datos: https://huggingface.co/cyttic/hhd-optionb-split
