# j-karthic/indic-transcribe-core-CoreML

## Resumen

Indic-Transcribe-core CoreML es una conversión no oficial a Core ML de bodhan-ai/indic-transcribe-core, un modelo de reconocimiento automático del habla (ASR) de 1.200 millones de parámetros basado en FastConformer (codificador) más Transformer (decodificador), desarrollado originalmente por Bodhan AI / AI4Bharat. El modelo cubre 25 idiomas de la India y el inglés, e incluye identificación automática de idioma.

La conversión, publicada por j-karthic, empaqueta el codificador y el decodificador como paquetes `mlprogram` en FP16 para ejecutarse en macOS 14 o superior sobre Apple silicon. La extracción de características mel y la tokenización permanecen en Python. El repositorio ocupa 2,4 GB y se distribuye bajo la Indic Open Model License v1.0.

Su relevancia radica en que permite ejecutar localmente en Mac un ASR multilingüe para lenguas índicas sin depender de servicios en la nube, aunque con restricciones estrictas de ventana (30 segundos) y de idioma (solo transcripción, sin traducción).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + Transformer (decodificador), tipo Canary |
| Parámetros totales | 1,2 mil millones (según el modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 30 s de audio (mel 1 x 128 x 3001); búfer de tokens fijo de 256 en el decodificador |
| Tipos de cuantización | FP16 (paquetes `mlprogram` de Core ML Tools 9) |
| Idiomas soportados | 25: en, as, bn, brx, doi, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur, bho, bhb |
| Licencia | Indic Open Model License v1.0 (etiqueta `other`) |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`), FP16; el repositorio incluye scripts y tokenizadores en Python |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura híbrida tipo Canary: un codificador FastConformer procesa la entrada mel-espectrograma y un decodificador Transformer genera los tokens de texto. El codificador convertido tiene una entrada fija de 1 x 128 x 3001 (ventana mel de 30 s) y ocupa aproximadamente 1,5 GB en FP16; el decodificador, con un búfer de tokens de 256, ocupa unos 784 MB en FP16. El frontend mel y la tokenización (SentencePiece agregado con constructor de prompts) se ejecutan en Python, no en Core ML.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) pertenecen a los autores originales y no están incluidos en la información disponible de esta conversión. La conversión se realizó trazando el port a PyTorch original y convirtiendo con Core ML Tools 9; según la model card, las transcripciones en Core ML coincidieron con las de PyTorch en clips cortos de prueba en hindi, inglés y tamil.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas índicos e inglés.
- Identificación automática de idioma (LID) opcional: si se omite `--lang`, el modelo detecta el idioma y luego transcribe.
- Transcripción con salida en el alfabeto nativo del idioma detectado o seleccionado.
- Soporte de modo de idioma explícito (`--lang`) para forzar el idioma y mejorar la precisión.
- Ejecución local en macOS sobre Apple silicon mediante Core ML.
- No soporta traducción: solo transcribe; el script de inferencia mantiene origen y destino iguales.
- No se mencionan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción local de notas de voz en Mac: el modelo procesa clips de hasta 30 segundos en 16 kHz mono directamente en Apple silicon, sin enviar audio a la nube, adecuado para usuarios que requieren privacidad.
- Subtitulado de clips cortos en lenguas índicas: para vídeos o grabaciones segmentadas en tramos de 30 s, permite generar transcripciones en hindi, tamil, bengalí, etc., con salida en el alfabeto correcto.
- Archivado y búsqueda de grabaciones multilingües: combinando la identificación automática de idioma con la transcripción, se pueden indexar audios de hablantes de distintos idiomas índicos sin etiquetado previo.
- Aplicaciones de accesibilidad en macOS: integración en apps nativas para convertir voz en texto en tiempo casi real en entornos Apple, aprovechando la aceleración de Core ML.
- Prototipado de pipelines ASR sin GPU dedicada: investigadores que trabajan en Mac pueden evaluar el comportamiento del modelo base antes de desplegarlo en infraestructura con PyTorch.
- Procesamiento por lotes de audios cortos: el script `inference_coreml.py` permite automatizar la transcripción de colecciones de clips de hasta 30 s con selección de idioma por archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 2,3 GB de pesos en FP16 (1,5 GB codificador + 784 MB decodificador), más overhead de Core ML y del frontend Python.
- GPU recomendadas: Apple silicon (M1 o superior, según la model card "Apple silicon recommended"); no se mencionan GPU NVIDIA.
- Compatibilidad con GPU de consumo: sí, en equipos Apple silicon con macOS 14 o posterior.
- Opciones de despliegue: Core ML (`mlpackage`, `mlprogram`) mediante `coremltools` y el script `inference_coreml.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos de software: macOS 14+, Python 3.10+.
- Restricción de entrada: audio a 16 kHz mono, máximo 30 segundos por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indic-transcribe-core-CoreML | 1,2 B | 30 s fijos | 25 (índicos + inglés) | Indic Open Model License v1.0 | Core ML (macOS) |
| bodhan-ai/indic-transcribe-core (original) | 1,2 B | no disponible en la información | 25 (índicos + inglés) | Indic Open Model License v1.0 | PyTorch / safetensors |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La detección automática de idioma es más débil para hindi, bhojpuri, maithili y urdu; un idioma incorrecto produce un alfabeto incorrecto. Se recomienda pasar `--lang` cuando se conozca el idioma.
- El modelo solo transcribe, no traduce.
- Ventana de audio fija de 30 segundos: los audios más largos deben segmentarse.
- Requiere audio a 16 kHz mono.
- Solo funciona en macOS 14 o superior; no es portable a Linux o Windows sin reconversión.
- La conversión es no oficial y no está validada por los autores originales; la model card solo reporta coincidencia con PyTorch en clips cortos de prueba en hindi, inglés y tamil.
- La ruta `--compare` necesita el checkpoint original `model.safetensors`, que no está incluido en el repositorio.
- Licencia Indic Open Model License v1.0: es necesario revisar sus términos antes de uso comercial; la etiqueta de Hugging Face es `other`.
- No se dispone de datos de benchmarks ni de evaluación de sesgos en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j-karthic/indic-transcribe-core-CoreML
- Modelo original: https://huggingface.co/bodhan-ai/indic-transcribe-core
- README original: https://huggingface.co/bodhan-ai/indic-transcribe-core/blob/main/README.md
- Licencia Indic Open Model License v1.0: https://github.com/Bodhan-AI/bodhan-model-info/blob/main/licenses/indic-open-model-license/v1/Indic_Open_Model_License.md
