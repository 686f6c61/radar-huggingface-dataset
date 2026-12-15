# carpelan/swedish-lion-trocr-large-char-onnx

## Resumen

`carpelan/swedish-lion-trocr-large-char-onnx` es una exportación a ONNX del modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) `Riksarkivet/swedish-lion-trocr-large-handwritten-char`, desarrollado por los Archivos Nacionales de Suecia (Riksarkivet). El modelo original es un TrOCR-large fine-tuneado desde `microsoft/trocr-large-handwritten` para transcribir líneas de escritura manuscrita en sueco a nivel de carácter.

La aportación de este repositorio no es un nuevo entrenamiento, sino el empaquetado del modelo en dos grafos ONNX separados (encoder y decoder, con la caché de auto-atención expuesta como entradas y salidas) más un `tokenizer.json` reducido, pensado para ejecutarse en el navegador mediante `onnxruntime-web`. Lo consume la herramienta `ra-atr` (AI-Riksarkivet), y los pesos se mantienen en precisión completa sin cuantizar.

Su relevancia práctica radica en que permite desplegar HTR sueco directamente en cliente, sin GPU ni servidor de inferencia, lo que facilita la transcripción de documentos históricos digitalizados por parte de archivos, investigadores y proyectos de humanidades digitales con requisitos de soberanía del dato.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR-large (encoder ViT + decoder Transformer encoder-decoder) exportado a ONNX |
| Parámetros totales | no disponible (repo de 2,0 GB en precisión completa) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; entrada de imagen de línea fija de 1024 x 192 píxeles |
| Tipos de cuantización | no cuantizado (pesos en precisión completa, según la model card) |
| Idiomas soportados | sueco (escritura manuscrita); no se detallan otros idiomas |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + `tokenizer.json` (formato reducido de `ra-atr`) |

## Arquitectura y entrenamiento

El modelo subyacente es un TrOCR-large de tipo encoder-decoder: un encoder de visión tipo ViT procesa una imagen de línea manuscrita de 1024 x 192 píxeles y produce estados ocultos, y un decoder Transformer autorregresivo genera tokens de carácter uno a uno. En esta exportación, el encoder y el decoder son grafos ONNX independientes, y el decoder expone su caché de auto-atención como entradas y salidas (`past.<i>.key` / `past.<i>.value`), lo que permite decodificación incremental token a token sin recomputar el prefijo.

El modelo original fue fine-tuneado por Riksarkivet a partir de `microsoft/trocr-large-handwritten` (v1.0.0, revisión `a5f517856f02afed704db52420aab41a6d3528a9`). En esta exportación no se ha entrenado nada: los pesos son los del modelo fuente, sin cambios y en precisión completa. La conversión se realizó con la herramienta `tools/export-trocr` del proyecto `ra-atr`, y el tokenizador es el tokenizador de caracteres (ByT5) del modelo original, reescrito en el formato compacto que lee `ra-atr` (token de inicio e identificadores especiales). Durante la exportación se verificó que 8 de 8 imágenes de línea se leían token a token igual que con el `generate` greedy de PyTorch.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de carácter sobre imágenes de línea.
- Transcripción de documentos históricos en sueco, orientada a fondos de archivo.
- Ejecución en navegador mediante `onnxruntime-web`, sin dependencia de GPU en servidor.
- Decodificación incremental con caché de auto-atención en el decoder ONNX.
- Tokenizador de caracteres (ByT5) incluido en el repositorio.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni capacidades de agente: es un modelo especializado exclusivamente en OCR/HTR de líneas.

## Casos de uso

- Transcripción de manuscritos en archivos históricos: el modelo convierte imágenes de línea de documentos suecos digitalizados en texto carácter a carácter, adecuado para fondos de actas, cartas y registros parroquiales.
- Visor web de archivos con transcripción en el cliente: al ejecutarse con `onnxruntime-web` en el navegador, permite que el usuario transcriba páginas localmente sin subir imágenes a un servidor, lo que reduce costes y facilita el cumplimiento de requisitos de privacidad.
- Integración en pipelines de humanidades digitales: la salida token a token y el tokenizador de caracteres facilitan el alineamiento con transcripciones de referencia y la generación de corpus anotados.
- Corrección y revisión asistida de transcripciones: al producir texto por carácter, los equipos pueden comparar la salida del modelo con transcripciones humanas existentes para detectar discrepancias línea a línea.
- Procesamiento por lotes de colecciones digitalizadas: el par encoder/decoder ONNX se puede servir con `onnxruntime` en CPU en entornos sin GPU, útil para digitalizar grandes volúmenes de imágenes de línea.
- Investigación en HTR sueco: sirve como línea base reproducible (licencia CC BY 4.0) para comparar modelos de reconocimiento de escritura manuscrita en sueco.
- Aplicaciones de accesibilidad y edición: permite convertir notas manuscritas en sueco a texto editable en herramientas de escritorio o web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única comprobación reportada por el autor es la equivalencia funcional de la exportación: 8 de 8 imágenes de línea leídas token a token igual que el `generate` greedy de PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,0 GB en precisión completa, por lo que la inferencia en GPU requiere espacio para ambos grafos ONNX (encoder y decoder) más la caché de atención.
- GPU recomendadas: no disponible; al tratarse de una exportación para `onnxruntime-web`, el escenario objetivo es ejecución en cliente (CPU del navegador) o CPU de servidor.
- Cabe en GPU de consumo: no disponible como dato confirmado; por tamaño de pesos (2,0 GB) es plausible en GPUs de consumo con suficiente memoria, pero no se especifica.
- Opciones de despliegue: `onnxruntime-web` (navegador, vía `ra-atr`), `onnxruntime` en CPU/GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo OCR encoder-decoder).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `carpelan/swedish-lion-trocr-large-char-onnx` (este) | TrOCR-large ONNX para HTR sueco | no disponible (repo 2,0 GB) | imagen de línea 1024 x 192 | CC BY 4.0 | Hugging Face, formato ONNX |
| `Riksarkivet/swedish-lion-trocr-large-handwritten-char` | TrOCR-large para HTR sueco (modelo fuente) | no disponible | imagen de línea 1024 x 192 | CC BY 4.0 | Hugging Face, pesos PyTorch |
| `microsoft/trocr-large-handwritten` | TrOCR-large para HTR en inglés (modelo base) | no disponible | imagen de línea | sin licencia indicada en su model card | Hugging Face |

La diferencia principal frente al modelo fuente es el formato (ONNX con encoder y decoder separados y caché expuesta) y el tokenizador reducido para `ra-atr`; los pesos son idénticos. Frente a `microsoft/trocr-large-handwritten`, este modelo está especializado en sueco y su licencia está explicitada (CC BY 4.0), mientras que el modelo de Microsoft no declara licencia en su model card.

## Limitaciones y advertencias

- Es un modelo especializado en HTR de líneas en sueco; no es un modelo de propósito general y no debe usarse para generación de texto, razonamiento ni otras tareas.
- La entrada está fijada a imágenes de línea de 1024 x 192 píxeles; el rendimiento fuera de ese formato o con documentos muy degradados no está documentado.
- Riesgo de errores de transcripción carácter a carácter en escrituras cursivas, abreviaturas históricas o tinta desvanecida; no se han publicado métricas de error (CER/WER).
- Solo se declara soporte de sueco; el comportamiento con otros idiomas o alfabetos no está documentado.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el modelo base de Microsoft (`microsoft/trocr-large-handwritten`) no declara licencia en su model card, lo que introduce una incertidumbre legal en la cadena de derivación que conviene revisar antes de un uso comercial.
- El repositorio no incluye cuantización; el despliegue en dispositivos con poca memoria puede requerir cuantizar los grafos ONNX por cuenta propia.
- No se han publicado benchmarks ni datos de latencia, por lo que las estimaciones de rendimiento en producción deben medirse directamente.

## Enlaces

- Hugging Face: https://huggingface.co/carpelan/swedish-lion-trocr-large-char-onnx
- Modelo fuente (Riksarkivet): https://huggingface.co/Riksarkivet/swedish-lion-trocr-large-handwritten-char
- Modelo base (Microsoft): https://huggingface.co/microsoft/trocr-large-handwritten
- Repositorio `ra-atr` (AI-Riksarkivet): https://github.com/AI-Riksarkivet/ra-atr
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
