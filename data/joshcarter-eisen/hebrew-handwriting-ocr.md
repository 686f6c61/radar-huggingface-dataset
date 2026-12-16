# joshcarter-eisen/hebrew-handwriting-ocr

## Resumen

`joshcarter-eisen/hebrew-handwriting-ocr` es un repositorio de modelos ONNX orientado a OCR de escritura manual en hebreo, empaquetado para su uso en una página privada de OCR que se ejecuta íntegramente en el navegador. No es un modelo entrenado por el autor: se trata de una colección de pesos de terceros redistribuidos sin modificar, con licencias MIT y Apache-2.0, que combina un detector de líneas de texto, un reconocedor de caracteres hebreos con un modelo de lenguaje de caracteres y un par encoder/decoder para texto manuscrito en inglés.

El paquete reúne `line_int8.onnx` y `charset.json` (procedentes de `cyttic/hebrew-ocr-android`), el modelo de lenguaje de caracteres `heb_char6_kn.bin.gz`, el detector `det_mobile.onnx` de PP-OCRv5 y el par `en_encoder_q.onnx`/`en_decoder_q.onnx` de TrOCR small cuantizado, junto con su vocabulario. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

Su relevancia es práctica: permite desplegar un pipeline de OCR manuscrito multilingüe (hebreo e inglés) en el cliente, sin servidor ni envío de imágenes a la nube, algo útil para documentos sensibles o aplicaciones offline. No obstante, no hay documentación de entrenamiento, benchmarks ni métricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline ONNX: detector de texto PP-OCRv5 mobile + reconocedor de líneas hebreo (ONNX int8) + LM de caracteres + encoder/decoder TrOCR small cuantizado para inglés |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`line_int8.onnx`), cuantización de los modelos TrOCR (`*_q.onnx`) |
| Idiomas soportados | hebreo (reconocimiento) e inglés (TrOCR); no se documentan más idiomas |
| Licencia | MIT (repositorio); componentes Apache-2.0 (PP-OCRv5) y MIT (resto) |
| Formato de pesos | ONNX (`.onnx`), LM binario comprimido (`.bin.gz`), vocabulario JSON |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que ensambla componentes de terceros. El detector `det_mobile.onnx` corresponde a la variante mobile de PP-OCRv5 de PaddlePaddle, empleada para localizar líneas de texto. El reconocimiento de hebreo se apoya en `line_int8.onnx` con su `charset.json` y en un modelo de lenguaje de caracteres (`heb_char6_kn.bin`, comprimido con gzip) que actúa como corrección o decodificación léxica. Para inglés se incluye TrOCR small (`microsoft/trocr-small-handwritten`) exportado a ONNX y cuantizado en encoder y decoder, con su vocabulario `en_vocab.json`.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, procesos de ajuste (RLHF, DPO) ni innovaciones técnicas propias. Todos los pesos se redistribuyen sin cambios respecto a sus fuentes originales, según indica la model card.

## Capacidades

- Detección de líneas de texto en imágenes mediante PP-OCRv5 mobile.
- Reconocimiento de escritura manual en hebreo con modelo de lenguaje de caracteres para desambiguación.
- Reconocimiento de escritura manual en inglés mediante TrOCR small cuantizado.
- Ejecución en navegador mediante ONNX Runtime Web (el autor indica que se usa en una página privada de OCR in-browser).
- Procesamiento local sin envío de imágenes a servidores externos.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general ni modo de pensamiento.

## Casos de uso

- Digitalización de documentos hebreos manuscritos en el navegador: el pipeline detecta líneas con PP-OCRv5 y las reconoce con el modelo hebreo, sin salida de datos del cliente, adecuado para formularios o notas personales.
- Procesamiento de documentos sensibles con requisito de privacidad: al ejecutarse en ONNX Runtime Web, las imágenes no abandonan el dispositivo, lo que encaja en entornos sanitarios, legales o administrativos.
- Aplicaciones offline o de baja conectividad: los pesos (0,2 GB) pueden cachearse en el navegador y usarse sin red, útil en kioscos o dispositivos de campo.
- Digitalización de notas y formularios en inglés manuscrito: el par TrOCR small cuantizado reconoce texto manuscrito en inglés para extracción posterior.
- Preprocesado en pipelines de OCR documental: el detector `det_mobile.onnx` puede reutilizarse para segmentar líneas antes de pasar a otros reconocedores.
- Prototipado rápido de OCR multilingüe: al estar todo en ONNX, se integra en demos web o extensiones sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,2 GB en disco y los modelos están cuantizados (INT8 en el reconocedor hebreo y en TrOCR), por lo que la huella en memoria es reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. Al estar pensado para ONNX Runtime Web, el objetivo principal es CPU o aceleración WebGPU/WASM en el navegador.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño reducido de los modelos, aunque no se documenta.
- Opciones de despliegue: ONNX Runtime (web, WASM/WebGPU) y, en servidor, ONNX Runtime, vLLM no aplica (no es un LLM), llama.cpp no aplica. Ollama y TGI no son compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `joshcarter-eisen/hebrew-handwriting-ocr` | Pipeline ONNX (PP-OCRv5 + hebreo + TrOCR) | hebreo, inglés | MIT (componentes Apache-2.0/MIT) | Hugging Face, 0 descargas |
| `cyttic/hebrew-ocr-android` | OCR hebreo para Android (fuente de `line_int8.onnx` y LM) | hebreo | MIT | Hugging Face |
| `Xenova/trocr-small-handwritten` | TrOCR small ONNX cuantizado | inglés | MIT | Hugging Face |
| `PaddlePaddle/PP-OCRv5_mobile_det_onnx` | Detector de texto PP-OCRv5 mobile | multilingüe (detección) | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un empaquetado de pesos de terceros; los problemas de calidad heredan de las fuentes originales.
- No hay benchmarks, métricas de precisión ni evaluación publicada; el rendimiento real en hebreo manuscrito es desconocido.
- La model card es mínima y no documenta limitaciones, sesgos ni condiciones de uso.
- El reconocimiento se limita a hebreo e inglés; no se documentan otros idiomas.
- La licencia MIT del repositorio convive con componentes Apache-2.0 (PP-OCRv5); conviene revisar las obligaciones de atribución de cada componente.
- El repositorio tiene 0 descargas y 0 likes, sin señales de mantenimiento ni soporte comunitario.
- El uso en producción requeriría validación propia de precisión, latencia y robustez ante distintos estilos de escritura.

## Enlaces

- Hugging Face: https://huggingface.co/joshcarter-eisen/hebrew-handwriting-ocr
- Fuente del reconocedor hebreo y LM: https://huggingface.co/cyttic/hebrew-ocr-android
- Fuente del detector: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- Fuente de TrOCR ONNX: https://huggingface.co/Xenova/trocr-small-handwritten
- Modelo original TrOCR: https://huggingface.co/microsoft/trocr-small-handwritten
