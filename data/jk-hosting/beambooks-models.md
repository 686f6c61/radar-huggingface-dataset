# jk-hosting/beambooks-models

## Resumen

`jk-hosting/beambooks-models` no es un modelo único, sino un repositorio agregador de 0,4 GB que reúne todos los artefactos que la aplicación BeamBooks descarga en tiempo de ejecución: modelos de síntesis de voz (Kokoro 82M en ONNX cuantizado y Supertonic 3 int8), modelos OCR de PaddlePaddle (PP-OCRv6 small det/rec y medium rec), un detector de bocadillos de cómic y diccionarios de frecuencias para corrección ortográfica. Cada archivo es una copia byte a byte de su fuente original, con los tamaños verificados contra la aplicación.

El propósito es operativo: servir como espejo único y reproducible de dependencias externas, evitando que la app tenga que resolver decenas de descargas desde repositorios de terceros. La licencia declarada es "mixed", porque cada componente conserva su licencia upstream (Apache-2.0, MIT, CC-BY-4.0, OpenRAIL-M), detallada en el archivo `LICENSE.md` y en el directorio `licenses/`.

Su relevancia es acotada: no aporta innovación en arquitectura ni entrenamiento, sino empaquetado y trazabilidad de licencias. Es útil para desarrolladores que quieran auditar o replicar el stack de BeamBooks, no como modelo para evaluar capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregador; contiene Kokoro (TTS, ONNX), Supertonic 3 (TTS, ONNX int8), PP-OCRv6 (deteccion y reconocimiento OCR, ONNX), detector de bocadillos de comic (ONNX int8) |
| Parametros totales | Kokoro: 82M (segun nombre del modelo upstream). Resto: no disponible |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX cuantizado (Kokoro `model_quantized.onnx`), int8 (Supertonic 3, detector de bocadillos), modelos ONNX sin cuantizar en OCR |
| Idiomas soportados | No disponible; los diccionarios de frecuencias incluidos son de inglés (`en_50k.txt`, `frequency_dictionary_en_82_765.txt`) |
| Licencia | Mixta: Apache-2.0, MIT, CC-BY-4.0, OpenRAIL-M (ver `LICENSE.md`) |
| Formato de pesos | ONNX (`.onnx`), JSON (tokenizadores, configuraciones, estilos de voz), binarios de voces (`.bin`), TXT (diccionarios) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Cada componente proviene de un proyecto upstream distinto y se incluye sin modificación:

- **Kokoro-82M-v1.0-ONNX** (`onnx-community/Kokoro-82M-v1.0-ONNX`): modelo de text-to-speech de 82M parámetros en formato ONNX cuantizado, con tokenizador JSON y voces en `.bin`. Licencia Apache-2.0.
- **Supertonic 3 int8** (`sherpa-onnx` / `Supertone/supertonic-3`): TTS en ONNX int8, con `unicode_indexer.json` y estilos de voz JSON. Código MIT, modelo OpenRAIL-M.
- **PP-OCRv6** (`PaddlePaddle/PP-OCRv6_small_det_onnx`, `PP-OCRv6_small_rec_onnx`, `PP-OCRv6_medium_rec_onnx`): detección y reconocimiento de texto en imágenes, Apache-2.0.
- **Detector de texto y bocadillos de cómic** (`ogkalu/comic-text-and-bubble-detector`): ONNX int8, Apache-2.0.
- **Diccionarios de frecuencias** (`wolfgarbe/SymSpell`, `hermitdave/FrequencyWords`): listas de palabras en inglés para corrección ortográfica (SymSpell, MIT; FrequencyWords, contenido CC BY-SA 4.0).

No hay información sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones técnicas propias, porque el repositorio no entrena nada.

## Capacidades

- Síntesis de voz (text-to-speech) mediante Kokoro 82M y Supertonic 3, ambos en ONNX.
- Reconocimiento óptico de caracteres (OCR) con detección y reconocimiento de texto mediante PP-OCRv6.
- Detección de texto y bocadillos en cómics mediante un detector ONNX int8.
- Corrección ortográfica y sugerencias de palabras en inglés mediante diccionarios de frecuencias (SymSpell y FrequencyWords).
- Conversión grafema-fonema (G2P) para TTS mediante `leokani-g2p` (CC-BY-4.0 / MIT).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni visión general.

## Casos de uso

- **Lectura en voz alta de libros electrónicos**: la app BeamBooks usa Kokoro o Supertonic para convertir el texto de un EPUB en audio; el modelo ONNX cuantizado permite ejecución local con baja latencia en CPU.
- **Digitalización de páginas escaneadas**: PP-OCRv6 small/medium detecta y reconoce texto en imágenes de documentos o libros, integrable en un pipeline de OCR offline.
- **Extracción de diálogos en cómics**: el detector de bocadillos localiza regiones de texto y el OCR las transcribe, habilitando traducción o accesibilidad de cómics.
- **Corrección ortográfica en inglés**: los diccionarios de frecuencias alimentan un corrector tipo SymSpell para sugerir palabras en editores de texto o en la propia app.
- **Generación de voz para audiolibros**: Supertonic 3 int8 ofrece estilos de voz configurables vía JSON, útil para narración con voces distintas.
- **Despliegue offline en dispositivos**: al ser todo ONNX, el conjunto puede ejecutarse con `onnxruntime` en CPU sin GPU, adecuado para aplicaciones de escritorio o móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para los modelos TTS y OCR, que son ONNX y pueden ejecutarse en CPU; Kokoro 82M cuantizado ocupa del orden de decenas de MB y Supertonic 3 int8 es igualmente ligero.
- GPU recomendadas: no se especifican; el repositorio está orientado a inferencia ONNX en CPU.
- Cabe en GPU consumer: sí, con `onnxruntime-gpu` en cualquier GPU con soporte CUDA; también en CPU sin GPU.
- Opciones de despliegue: `onnxruntime` (Python, C++, JS), `sherpa-onnx` para Supertonic, y los runners de PaddleOCR para PP-OCRv6.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | beambooks-models | Kokoro-82M-v1.0-ONNX | Supertonic 3 | PP-OCRv6 |
|---|---|---|---|---|
| Tipo | Agregador | TTS | TTS | OCR |
| Parametros | 82M (Kokoro) + resto | 82M | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | Mixta | Apache-2.0 | OpenRAIL-M | Apache-2.0 |
| Disponibilidad | HF (espejo) | HF | HF | HF |

No hay modelos comparables directos porque el repositorio no es un modelo entrenado, sino un paquete de dependencias.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse por capacidades de razonamiento o generación de texto.
- La licencia es mixta y cada componente tiene condiciones distintas; el uso comercial de Supertonic 3 está sujeto a las restricciones OpenRAIL-M, y los diccionarios de FrequencyWords tienen contenido CC BY-SA 4.0.
- Los diccionarios de frecuencias son solo en inglés; no hay soporte multilingüe documentado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026; no hay evidencia de mantenimiento ni de pruebas de la comunidad.
- Los tamaños y la integridad de los archivos dependen de la app BeamBooks; no hay verificación independiente publicada.
- Riesgo de alucinación no aplica a TTS/OCR, pero el OCR puede producir errores en imágenes de baja calidad o tipografías inusuales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jk-hosting/beambooks-models
- Kokoro-82M-v1.0-ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- PP-OCRv6 small det: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 small rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- PP-OCRv6 medium rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Detector de cómic: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- SymSpell: https://github.com/wolfgarbe/SymSpell
- FrequencyWords: https://github.com/hermitdave/FrequencyWords
- leokani-g2p: https://huggingface.co/jk-hosting/leokani-g2p
