# Maximilian228/Geode-STT-whisper-th

## Resumen

Geode-STT-whisper-th es un paquete de reconocimiento automatico del habla (ASR) en formato sherpa-onnx derivado de Whisper large-v3, afinado para tailandes por biodatlab y convertido por el proyecto Geode para su uso en la aplicacion Android Geode (inferencia local, sin conexion). El modelo base es `biodatlab/whisper-th-large-v3-combined`, una adaptacion de Whisper large-v3 de OpenAI con decodificador de 32 capas, y el paquete incluye los ficheros ONNX cuantizados en int8 para encoder y decoder junto al vocabulario de tokens.

Su relevancia practica radica en que es el unico modelo medido por el autor que alcanza el objetivo del 10 % de error en tailandes (CER del 6,14 % en FLEURS), a costa de un coste computacional muy alto: un clip de 10 segundos tarda unos 99 segundos y consume 3,7 GB de memoria en un Redmi Note 9 Pro, por lo que solo es viable en telefonos de gama alta. La licencia es Apache-2.0 y soporta tailandes e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 (transformer encoder-decoder, 32 capas en decoder) |
| Parametros totales | no disponible (repo de 1,8 GB en ONNX int8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | int8 (MatMul, QInt8) en encoder y decoder |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx): `large-v3-encoder.int8.onnx`, `large-v3-decoder.int8.onnx`, `large-v3-tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3 estandar: encoder-decoder transformer con decoder de 32 capas, adaptado al tailandes mediante el fine-tune de biodatlab sobre `whisper-th-large-v3-combined` (revision `ba7197f618`). La conversion a sherpa-onnx se realizo mapeando los pesos de Hugging Face al layout de openai-whisper y exportando con `scripts/whisper/export-onnx.py --model large-v3`, generando los ficheros ONNX cuantizados en int8 (MatMul, QInt8) que componen el paquete.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion relevante no es arquitectonica sino de empaquetado: la exportacion a ONNX int8 permite ejecutar un large-v3 completo en CPU de movil mediante sherpa-onnx, con el compromiso de latencia descrito en la seccion de hardware.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en tailandes e ingles.
- Ejecucion local y sin conexion en dispositivos Android a traves de sherpa-onnx.
- Soporte de audio de hasta 30 segundos por inferencia, caracteristico de Whisper.
- Inferencia en CPU con cuantizacion int8 (MatMul, QInt8).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.
- No se documenta traduccion explicita, aunque Whisper large-v3 soporta tareas de traduccion en su formulacion original; el paquete esta orientado a transcripcion.

## Casos de uso

- Dictado por voz en la aplicacion Geode: el paquete se usa como uno de los reconocedores de voz de Geode 0.10.11 o superior para entrada de voz en el chat, conversacion manos libres y lectura de respuestas, todo offline; es adecuado por su precision en tailandes (CER 6,14 % en FLEURS) aunque limitado a telefonos de gama alta.
- Transcripcion de notas de voz en tailandes en movil: clips cortos (hasta 30 s) procesados en CPU con sherpa-onnx; el modelo alcanza el objetivo del 10 % de error que ningun otro modelo medido por el autor logra en tailandes.
- Subtitulado offline de grabaciones cortas en tailandes o ingles: util en escenarios sin conectividad donde se requiere precision y no latencia, dado el RTF de 9,95 en el dispositivo de referencia.
- Procesamiento por lotes en servidor con sherpa-onnx: el formato ONNX int8 permite desplegar en CPU sin GPU para transcripcion de archivos en tailandes/ingles, aprovechando que el modelo es autocontenido (encoder, decoder y tokens).
- Integracion en aplicaciones Android mediante sherpa-onnx CLI o librerias: el paquete sigue el formato estandar de sherpa-onnx (`whisper` model type), lo que simplifica la carga desde codigo.
- Evaluacion comparativa de ASR en tailandes: el modelo sirve como referencia de precision (CER 6,14 % en FLEURS con 30 enunciados) frente a alternativas mas ligeras.
- Transcripcion en ingles en movil: WER del 5,4 % en FLEURS, adecuado para dictado en ingles aunque con el mismo coste de latencia del large-v3.

## Benchmarks y rendimiento

Datos medidos por el autor con sherpa-onnx, ficheros del paquete, CPU de portatil, FLEURS test normalizado (sin mayusculas ni puntuacion):

| Idioma | Metrica | Error % | Enunciados | Medido como |
|---|---|---|---|---|
| th | CER | 6,14 | 30 | sherpa-onnx, ficheros del paquete, CPU de portatil |
| en | WER | 5,4 | 30 | sherpa-onnx, ficheros del paquete, CPU de portatil |

Rendimiento en movil (Redmi Note 9 Pro, Snapdragon 720G, sherpa-onnx v2.0.1 CLI, 4 hilos):

| Carga (s) | RTF (clip de 10 s) | RSS pico (VmHWM) MB |
|---|---|---|
| 18,7 | 9,95 | 3701 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: en movil, pico de RSS de 3701 MB (3,7 GB) para un clip de 10 s; en CPU de portatil el modelo funciona con los ficheros ONNX int8.
- GPU recomendadas: no disponible; el paquete esta orientado a CPU via sherpa-onnx. En servidor, cualquier CPU moderna con al menos 4 GB de RAM libre para el proceso.
- Cabe en GPU consumer: no se documenta; el despliegue previsto es CPU (movil o portatil).
- Opciones de despliegue: sherpa-onnx (CLI v2.0.1 o librerias), formato `whisper` de sherpa-onnx. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 9,95 en Snapdragon 720G con 4 hilos (un clip de 10 s tarda ~99 s); carga inicial de 18,7 s. En CPU de portatil no se reporta latencia, solo los resultados de error.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-STT-whisper-th (este) | no disponible (large-v3, 32 capas decoder) | clips de hasta 30 s | CER th 6,14 %; WER en 5,4 % (FLEURS) | Apache-2.0 | Hugging Face, formato sherpa-onnx ONNX int8 |
| biodatlab/whisper-th-large-v3-combined | large-v3 | 30 s | no disponible en la informacion | Apache-2.0 | Hugging Face (modelo base) |
| Whisper large-v3 (OpenAI) | large-v3 | 30 s | no disponible en la informacion | Apache-2.0 | Hugging Face / openai-whisper |

El autor indica que este es el unico modelo medido que alcanza el objetivo del 10 % de error en tailandes; no se aportan cifras de los modelos comparados.

## Limitaciones y advertencias

- Coste computacional muy alto en movil: RTF de 9,95 y 3,7 GB de pico en un Snapdragon 720G; el autor lo califica de usable solo en telefonos de gama alta hasta que Whisper corra en el motor propio de Geode.
- Latencia incompatible con interaccion en tiempo real en dispositivos de gama media: un clip de 10 s tarda ~99 s.
- Evaluacion limitada: solo 30 enunciados por idioma en FLEURS, sin normalizacion de puntuacion ni mayusculas; no hay datos de dominios ruidosos, acentos o audio largo.
- Cobertura linguistica restringida a tailandes e ingles; no se documenta soporte de otros idiomas.
- Riesgo de alucinacion propio de Whisper en audio silencioso o ruidoso; no se documentan mecanismos de mitigacion en el paquete.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a OpenAI (Whisper large-v3), biodatlab (fine-tune tailandes) y al proyecto Geode (conversion).
- El paquete depende del formato y version de sherpa-onnx (probado con v2.0.1); cambios de version pueden afectar la compatibilidad.
- No se documentan opciones de cuantizacion distintas de int8 ni versiones en otros formatos (GGUF, safetensors).

## Enlaces

- Hugging Face: https://huggingface.co/Maximilian228/Geode-STT-whisper-th
- Modelo base: https://huggingface.co/biodatlab/whisper-th-large-v3-combined
- Aplicacion Geode: https://geode.tifu.xyz
- Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Repositorio sherpa-onnx (scripts de exportacion): https://github.com/k2-fsa/sherpa-onnx
