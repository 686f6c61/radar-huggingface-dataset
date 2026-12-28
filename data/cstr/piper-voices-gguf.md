# cstr/piper-voices-GGUF

## Resumen

Piper voices — GGUF bundle es un paquete de voces de sintesis de voz (TTS) del proyecto Piper convertidas al formato GGUF de ggml, mantenido por el usuario cstr y pensado para el runtime nativo CrispASR. Cada voz es un modelo VITS de un solo hablante, empaquetada en un unico archivo autocontenido que incrusta el mapa de identificadores de fonemas y la voz de espeak-ng, de modo que no necesita archivos auxiliares. La salida es mono a 22,05 kHz (CrispASR remuestrea a su convencion de reproduccion de 24 kHz).

El repo agrupa 10 voces en aleman e ingles, con ~5.007.419 parametros de pesos totales en los metadatos del Hub y un tamano de repositorio de 0,8 GB. Cada voz pesa entre ~15 y 60 MB y se ejecuta en CPU en el orden de unidades de milisegundos por frase, lo que lo hace adecuado para moviles (CrisperWeaver) y previsualizaciones rapidas. La relevancia actual esta en que solo se alojan voces con licencias permisivas (CC0, dominio publico, CC-BY 4.0 y BSD-style de M-AILABS), excluyendo deliberadamente las voces no redistribuibles de rhasspy/piper-voices.

La licencia del repo es CC-BY 4.0, pero la licencia efectiva es por voz: cada GGUF hereda la licencia del dataset de entrenamiento de la voz original, con obligaciones distintas de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, un solo hablante por voz), formato ggml GGUF con arch=piper |
| Parametros totales | 5.007.419 (metadatos del Hub, agregado del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | F16; conversion desde .onnx + .onnx.json mediante convert-piper-to-gguf.py |
| Idiomas soportados | aleman (de), ingles (en; variantes GB y US) |
| Licencia | CC-BY 4.0 a nivel de repo; por voz: CC0, dominio publico, CC-BY 4.0, BSD-style (M-AILABS) |
| Formato de pesos | GGUF (ggml), un archivo autocontenido por voz |

## Arquitectura y entrenamiento

Cada voz es un modelo VITS de sintesis de voz de un solo hablante, originalmente entrenado por el proyecto rhasspy/piper sobre grabaciones de un donante concreto. La conversion a GGUF se realiza con `models/convert-piper-to-gguf.py` en precision F16, leyendo el `.onnx` y el `.onnx.json` originales. El resultado incrusta el mapa de fonema-id y la voz de espeak-ng en el propio GGUF, por lo que la inferencia no requiere dependencias adicionales.

No hay datos disponibles sobre el numero de tokens o horas de audio de entrenamiento, composicion del dataset ni uso de RLHF/DPO; al ser un modelo TTS, esos conceptos no aplican del mismo modo. Las voces incluidas provienen de datasets permisivos: Thorsten-Voice (CC0), rhasspy/dataset-voice-kerstin (CC0), LibriVox (dominio publico), Multilingual LibriSpeech (CC-BY 4.0), LibriTTS-R (CC-BY 4.0) y M-AILABS (BSD-style). Las voces de licencia restrictiva como en_US-lessac (Blizzard 2013, investigacion/no comercial) y las CC BY-NC-SA (en_US-ryan, en_US-hfc_female/male, de_DE-pavoque) se excluyen deliberadamente.

## Capacidades

- Sintesis de voz (text-to-speech) en aleman e ingles a partir de texto.
- Salida de audio mono a 22,05 kHz; CrispASR remuestrea a 24 kHz.
- Voces masculinas y femeninas con distintos niveles de calidad (x-low, low, medium, high).
- Variante emocional: de_DE-thorsten_emotional-medium.
- Modelos autocontenidos: no requieren archivos auxiliares de fonemas ni voz de espeak-ng.
- Ejecucion en CPU con latencia de unidades de milisegundos por frase.
- Integracion nativa con el runtime CrispASR (backend piper) y con CrisperWeaver.
- Divulgacion hablada de IA por defecto (speaker_identity=real_person, EU AI Act Art. 50(4)), configurable con --speaker-identity o stamp-speaker-identity.py.

## Casos de uso

- Atencion al cliente automatizada por voz: sintetizar respuestas de un asistente en aleman o ingles con voces CC0 (thorsten, kerstin) sin obligaciones de atribucion, usando el backend piper de CrispASR.
- Lectura de notificaciones en movil: gracias al tamano de 15-60 MB por voz y la latencia en CPU, integrar TTS local en apps moviles sin conexion (CrisperWeaver).
- Accesibilidad y lectura en voz alta: convertir texto en audio para usuarios con discapacidad visual, con voces de calidad medium o high segun el dispositivo.
- Previsualizacion rapida en pipelines de desarrollo: generar audios de prueba en unidad de milisegundos por frase durante el desarrollo de interfaces o contenidos.
- Systhesize de anuncios internos o avisos en quioscos: ejecucion local en CPU sin GPU ni servicios en la nube.
- Generacion de contenido multilingue aleman/ingles: combinar voces de ambos idiomas en un mismo producto respetando las obligaciones de atribucion por voz (CC-BY 4.0 para mls y libritts_r).
- Evaluacion y benchmarking de motores TTS: comparar voces de calidades x-low a high en el mismo runtime para medir latencia y calidad subjetiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el runtime es CPU-first y cada voz ocupa 15-60 MB en disco y en memoria.
- GPU recomendadas: no se requieren; ejecutable en CPU. No disponible informacion de aceleracion GPU.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo cabe en cualquier dispositivo con decenas de MB de RAM.
- Opciones de despliegue: CrispASR (backend piper), CrisperWeaver (pantalla Synthesize). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: unidades de milisegundos por frase en CPU (dato cualitativo de la model card; sin cifras precisas disponibles).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cstr/piper-voices-GGUF | VITS TTS (GGUF) | 5.007.419 (agregado) | de, en | CC-BY 4.0 (por voz: CC0/dominio publico/CC-BY/BSD) | Hugging Face, formato GGUF para CrispASR |
| rhasspy/piper-voices (modelo base) | VITS TTS (ONNX) | no disponible | multi | por voz (incluye restringidas) | ONNX + JSON |
| Otros modelos TTS de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre aleman e ingles; no hay soporte para castellano ni otros idiomas en este bundle.
- Cada voz esta entrenada sobre un donante identificable; la model card advierte que el audio sintetico puede considerarse deep fake bajo el EU AI Act Art. 3(60) y que CrispASR emite divulgacion hablada de IA por defecto.
- La licencia efectiva varia por voz: CC-BY 4.0 (mls, libritts_r) exige atribucion del dataset; M-AILABS (eva_k, karlsson, ramona) exige retener el aviso de copyright y prohibe usar nombres de contribuidores para respaldar productos derivados.
- La etiqueta de licencia a nivel de repo (cc-by-4.0) no debe asumirse para todas las voces; hay que respetar los terminos de cada archivo.
- Calidad variable segun la voz (x-low a high); las voces low/x-low pueden sonar menos naturales.
- No se dispone de benchmarks formales de calidad (MOS ni similares) en la informacion proporcionada.
- La salida es 22,05 kHz mono; el remuestreo a 24 kHz lo realiza CrispASR y puede introducir ligeras diferencias.
- No se ha proporcionado informacion sobre sesgos de pronunciacion o vocabulario fuera de aleman/ingles.

## Enlaces

- Hugging Face: https://huggingface.co/cstr/piper-voices-GGUF
- Modelo base: https://huggingface.co/rhasspy/piper-voices
- Proyecto Piper: https://github.com/rhasspy/piper
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
- Script de conversion: https://github.com/CrispStrobe/CrispASR/blob/main/models/convert-piper-to-gguf.py
- Documentacion EU AI Act: https://github.com/CrispStrobe/CrispASR/blob/main/docs/eu-ai-act.md
- Thorsten-Voice: https://www.thorsten-voice.de/
- Dataset kerstin: https://github.com/rhasspy/dataset-voice-kerstin
- LibriVox: https://librivox.org
- Multilingual LibriSpeech: https://www.openslr.org/94/
- LibriTTS-R: https://www.openslr.org/141/
- M-AILABS Speech Dataset: https://github.com/i-celeste-aurora/m-ailabs-dataset
