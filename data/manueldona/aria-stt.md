# manueldona/aria-stt

## Resumen

Aria-STT es un modelo de reconocimiento automático del habla (ASR) en italiano, disenado desde cero para ejecutarse integramente en dispositivo. Lo desarrolla manueldona y se distribuye con licencia MIT. Su propuesta central es la eficiencia extrema: 11,5 millones de parametros, 12 MB en formato ONNX int8 y mas de 100 veces mas rapido que el tiempo real en un solo hilo de CPU, con una latencia en modo en vivo de 0,64 s. Resuelve el problema de la transcripcion de voz en entornos con recursos limitados (navegador, movil, terminal) sin depender de la nube.

Tecnicamente es un FastConformer de 12 bloques con atencion causal y convoluciones causales, entrenado con CTC y decodificacion por busqueda de prefijos sobre tres modelos de lenguaje opcionales de distinto tamano (2-gram, 4-gram ligero y 4-gram completo). Incorpora una innovacion poco habitual: CTC intermedio autocondicionado, que genera borradores en fonemas y en piezas de palabra que se realimentan en los bloques siguientes.

El modelo esta entrenado exclusivamente con 1.143 horas de audio italiano con licencias abiertas y soporta tanto transcripcion de grabaciones completas como streaming por trozos de 480 ms. Es relevante ahora porque demuestra que un ASR de calidad competitiva con Whisper-small en italiano cabe en 12 MB y funciona offline en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (12 bloques, d_model 192, 4 cabezas, convoluciones causales, posiciones rotatorias), CTC |
| Parametros totales | 11,5 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa utterances completas o trozos de 480 ms en streaming) |
| Tipos de cuantizacion | int8 (ONNX); pesos PyTorch en fp32 |
| Idiomas soportados | italiano (it) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo es un FastConformer con 12 bloques. Los cuatro primeros operan cada 40 ms y los ocho restantes cada 80 ms. Emplea convoluciones causales y posiciones rotatorias. La innovacion principal es el CTC intermedio autocondicionado: tras el bloque 4 la red genera un borrador en 53 fonemas italianos (procedentes del fonemizador de Aria) y tras el bloque 8 un borrador en piezas de palabra; ambos se realimentan en los bloques posteriores. Para streaming usa atencion por trozos con clonacion de contexto derecho al estilo Emformer, entrenada con tamanos de trozo aleatorios (480, 640 y 960 ms) y memorias de 2 a 6 trozos, ademas de lotes de contexto completo. Los mismos pesos sirven para los dos grafos ONNX (grabacion y streaming).

El entrenamiento se realizo desde cero sobre 1.143 horas de italiano con licencias abiertas, incluyendo Mozilla Common Voice 17, Multilingual LibriSpeech, VoxPopuli y YODAS-Granary. La decodificacion es CTC voraz o busqueda de prefijos con uno de tres modelos de lenguaje: 2-gram (180.000 palabras, 220.000 pares), KenLM 4-gram ligero (53,6 MB) o KenLM 4-gram completo (337,8 MB). Los pesos finales son un promedio EMA tras 22 pasadas.

## Capacidades

- Transcripcion de voz a texto en italiano, tanto de grabaciones completas como en streaming.
- Modo en vivo con microfono, con latencia de 0,64 s y trozos de 480 ms con 160 ms de lookahead.
- Decodificacion CTC con busqueda voraz o busqueda de prefijos con modelo de lenguaje (cuatro opciones: sin LM, 2-gram, light, max).
- Salida con marcas de tiempo por segmento y exportacion a SRT, VTT, TXT y JSON.
- Ejecucion en dispositivo: terminal, Python, navegador (ONNX Runtime y motor JavaScript propio).
- Funcionamiento offline tras la primera descarga de artefactos.
- Interfaz de linea de comandos con menu interactivo, dictado y transcripcion por lotes.
- Pesos PyTorch en safetensors para reentrenamiento o reexportacion.

## Casos de uso

- Dictado en terminal: la CLI `aria-stt live` permite dictar directamente en el escritorio sin conexion, adecuado por su latencia baja y su consumo minimo de CPU.
- Transcripcion de reuniones y llamadas: con el modelo 4-gram ligero alcanza un WER del 16,2 % en MInDS-14 (audio telefonico), suficiente para actas automaticas y busqueda sobre el texto generado.
- Subtitulado de video: la exportacion a SRT y VTT con marcas de tiempo permite generar subtitulos en italiano en pipelines de postproduccion sin depender de servicios en la nube.
- Asistentes de voz en navegador: el motor JavaScript y el grafo de streaming permiten integrar reconocimiento en vivo en una pagina web sin backend, con 12 MB de descarga.
- Aplicaciones moviles y de borde: con 12 MB en int8 y mas de 100 veces tiempo real en un hilo de CPU, cabe en dispositivos con recursos muy limitados donde Whisper no es viable.
- Transcripcion por lotes de archivos y carpetas: la CLI procesa directorios completos y genera ficheros de salida junto a cada audio, util para digitalizar archivos de audio italianos.
- Prototipado e investigacion en ASR: los pesos fp32 y el recetario de entrenamiento publicado permiten ajustar el modelo a dominios especificos o estudiar el CTC intermedio autocondicionado.

## Benchmarks y rendimiento

WER (menor es mejor) sobre conjuntos de test no usados en entrenamiento, con el mismo protocolo (minusculas, sin puntuacion, frases con digitos excluidas). Velocidad medida en un hilo de CPU Apple Silicon.

| Sistema | Descarga | En vivo | FLEURS | MInDS-14 (telefono) | Velocidad |
|---|---:|---:|---:|---:|---:|
| whisper-tiny | ~40 MB | no | 26,3 % | 43,0 % | 22x |
| whisper-base | ~75 MB | no | 15,3 % | 28,7 % | 13x |
| Vosk small 0.22 | 91 MB | si | 9,8 % | 20,7 % | 13x |
| whisper-small | ~245 MB | no | 7,2 % | 19,4 % | 5x |
| Aria-STT sin LM | 12 MB | si | 13,0 % | 20,2 % | 167x |
| Aria-STT + 2gram | 15 MB | si | 9,3 % (vivo 10,8 %) | 17,9 % (vivo 21,5 %) | 102-160x |
| Aria-STT + light | 68 MB | si | 7,3 % (vivo 8,4 %) | 16,2 % (vivo 19,3 %) | 109-168x |
| Aria-STT + max | 352 MB | si | 6,9 % (vivo 7,9 %) | 16,2 % (vivo 19,0 %) | 103-155x |

El autor advierte que los modelos de lenguaje han visto Wikipedia italiana y las frases de FLEURS provienen de sitios Wikimedia, por lo que en FLEURS existe ventaja de dominio; en MInDS-14, sin esa ventaja, el ranking se mantiene.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 12 MB y funciona en CPU.
- GPU recomendadas: no necesarias. Cualquier GPU moderna puede acelerar la inferencia via ONNX Runtime, pero el diseno apunta a CPU.
- Cabe en cualquier GPU de consumo y en dispositivos de borde; el requisito real es CPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python y JavaScript), CLI `aria-stt` instalable con `uv tool install`, y el motor web propio (`web/engine.js`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo CTC de ASR).
- Latencia: 0,64 s en modo en vivo. Throughput: 102-168 veces tiempo real en un solo hilo de CPU Apple Silicon (segun modelo de lenguaje).
- Los modelos de lenguaje opcionales anaden 2,9 MB (2-gram), 53,6 MB (light) o 337,8 MB (max) al despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | FLEURS (it) | MInDS-14 | Licencia | En dispositivo |
|---|---|---|---|---|---|---|
| Aria-STT + light | 11,5 M | streaming, 480 ms | 7,3 % | 16,2 % | MIT | si (12 MB + 53,6 MB LM) |
| whisper-small | ~244 M | offline | 7,2 % | 19,4 % | MIT | si (~245 MB) |
| whisper-base | ~74 M | offline | 15,3 % | 28,7 % | MIT | si (~75 MB) |
| Vosk small 0.22 | no disponible | streaming | 9,8 % | 20,7 % | Apache 2.0 | si (91 MB) |

Aria-STT compite en calidad con whisper-small en FLEURS usando dos ordenes de magnitud menos de parametros, y supera a whisper-small en audio telefonico (MInDS-14). Frente a Vosk, ofrece mejor WER con una fraccion del tamano y soporte de streaming nativo.

## Limitaciones y advertencias

- Solo soporta italiano; no hay capacidades multilingues.
- Entrenado con 1.143 horas, un volumen modesto frente a modelos multilingues masivos; puede degradarse en dominios acusticos poco representados (acentos regionales fuertes, jerga, ruido extremo).
- Riesgo de alucinacion y de errores sistematicos en nombres propios, siglas y terminos tecnicos, especialmente sin modelo de lenguaje.
- La ventaja en FLEURS puede estar inflada por solapamiento de dominio con Wikipedia; el propio autor lo advierte.
- El modelo de lenguaje `max` ocupa 337,8 MB y reduce la ventaja de tamano del modelo acustico.
- El modo en vivo introduce penalizacion de WER (por ejemplo, 7,3 % a 8,4 % en FLEURS con `light`).
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar las licencias de los datasets de entrenamiento subyacentes para usos derivados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; ecosistema y comunidad aun incipientes.
- No se documentan resultados en benchmarks estandar de ASR mas alla de FLEURS y MInDS-14.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manueldona/aria-stt
- Repositorio de codigo y recetario: https://github.com/manuel-ds/aria-stt
- Demo en el navegador: https://huggingface.co/spaces/manueldona/aria-stt
- Proyecto Aria (fonemizador italiano): https://github.com/manuel-ds/aria-tts
- Dataset Common Voice 17: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
