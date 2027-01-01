# ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8

## Resumen

ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8 es una conversion a ONNX del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B V3, con cuantizacion selectiva dinamica INT8 de un subconjunto de matrices de pesos y el resto en float32. Lo publica ideaplexa (Voicetypr, IdeaPlexa) como parte de su coleccion de modelos ASR optimizados, orientados a inferencia en CPU con el loader TDT sin modificar de parakeet-rs.

El modelo hereda la arquitectura TDT (Token-and-Duration Transducer) de 0,6 mil millones de parametros del checkpoint original de NVIDIA y no ha recibido entrenamiento ni fine-tuning adicional: solo conversion de formato y cuantizacion. Su relevancia practica reside en el empaquetado en tres ficheros ONNX de 948.100.165 bytes en total, pensado para despliegue en CPU con ONNX Runtime y marcas de tiempo por palabra.

La informacion disponible es limitada: no se detalla la lista exacta de idiomas soportados ni hay benchmarks mas alla de una evaluacion propia sobre 100 clips de Google FLEURS en ingles, aleman, espanol y polaco, donde supera a un export INT8 publico de referencia en WER y en tiempo de procesamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) en formato ONNX; detalles internos de capas no disponibles |
| Parametros totales | 0,6 mil millones (segun el nombre del modelo base, nvidia/parakeet-tdt-0.6b-v3) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion dinamica selectiva INT8 de un subconjunto de matrices de pesos; el resto en float32; sin calibracion con audio |
| Idiomas soportados | no disponibles oficialmente; evaluacion propia con ingles, aleman, espanol y polaco |
| Licencia | CC-BY-4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | ONNX (tres ficheros, 948.100.165 bytes en total, con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo es una derivacion del checkpoint `parakeet-tdt-0.6b-v3.nemo` de NVIDIA (revision `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`, SHA-256 `3cbdc85877e668ca7b82d0d56770eb1fac76691f55d6b97545e8d61ca588d10d`). La arquitectura original es un transductor TDT, un esquema seq2seq no autorregresivo basado en transductores que predice conjuntamente tokens y duraciones, lo que permite emision de texto con marcas de tiempo por palabra. No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si NVIDIA empleo RLHF u otras tecnicas de alineacion.

La modificacion realizada por Voicetypr consiste en conversion a ONNX mediante NVIDIA NeMo y cuantizacion dinamica INT8 selectiva de determinadas matrices de pesos, manteniendo el resto en float32. No se uso audio de calibracion ni se reentreno el modelo. El tokenizer y el vocabulario se mantienen sin cambios respecto al original, y el paquete de tres ficheros carga con el loader TDT de parakeet-rs sin modificaciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en formato TDT, con deteccion de tokens y duraciones.
- Marcas de tiempo por palabra habilitadas en las pruebas reportadas.
- Inferencia en CPU mediante Microsoft ONNX Runtime (probado con ONNX Runtime 1.28.0 / API 28 y ort 2.0.0-rc.13).
- Compatibilidad con el loader TDT de parakeet-rs 0.3.8 sin cambios.
- Soporte multilingue inherente al modelo base, aunque los idiomas oficialmente listados no estan disponibles; se evaluo en ingles, aleman, espanol y polaco.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones en CPU: el empaquetado ONNX de 948 MB permite ejecutar ASR en servidores sin GPU, con marcas de tiempo por palabra utiles para alinear transcripciones con audio.
- Subtitulado automatico: la prediccion conjunta de tokens y duraciones del TDT facilita generar subtitulos sincronizados sin un modelo de alineacion adicional.
- Dictado y escritura por voz en aplicaciones de escritorio: la inferencia en CPU con ONNX Runtime encaja en portatiles, como muestra la medicion en un Ryzen 7 5825U.
- Procesamiento por lotes de grabaciones de atencion al cliente: el rendimiento medido (ratio de tiempo de procesamiento/audio de 0,072 a 0,076 en las pruebas) permite transcribir archive masivo en infraestructura CPU.
- Busqueda y analitica sobre audio: las marcas de tiempo por palabra permiten indexar transcripciones y localizar fragmentos concretos en grabaciones largas.
- Pipelines multilingues ligeros: para entornos con ingles, aleman, espanol y polaco, la evaluacion reportada sobre FLEURS muestra un WER del 5,7-5,9 % en crudo, adecuado para prototipos y aplicaciones internas.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 100 clips publicos de Google FLEURS (25 por idioma: ingles, aleman, espanol y polaco), con marcas de tiempo por palabra activadas y comparacion frente a un export INT8 publico de referencia ("control"). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

| Ejecucion | WER crudo candidato | WER crudo control | WER normalizado candidato | WER normalizado control | Tiempo de procesamiento |
|---|---:|---:|---:|---:|---|
| Linux AMD EPYC cloud, 2 hilos intra-op | 5,81 % | 8,94 % | 5,89 % | 8,61 % | Procesamiento/audio 0,07219 vs 0,08025; ratios repetidos 0,84-0,88 |
| Windows Ryzen 7 5825U, 8 hilos intra-op | 5,73 % | 8,77 % | 5,80 % | 8,48 % | Procesamiento/audio emparejado 0,0759 vs 0,0848; ratio 0,895 |

Notas metodologicas: el WER crudo aplica NFKC, minusculas, eliminacion de puntuacion y simbolos y distancia de edicion a nivel de palabra (2.270 palabras de referencia); el WER normalizado expande digitos enteros a palabras cardinales por idioma (2.310 palabras). Los tiempos son de procesamiento, no de extremo a extremo, y el texto candidato coincide en 100/100 clips entre una y dos hebras y antes y despues del empaquetado final.

## Requisitos de hardware

- VRAM: no aplica para ejecucion en CPU; el paquete ONNX ocupa 948.100.165 bytes en disco y en memoria ronda esa cifra mas los buffers de runtime.
- GPU: no se documenta ejecucion en GPU; las pruebas reportadas usan el execution provider de CPU de ONNX Runtime.
- Consumer: cabe holgadamente en cualquier equipo con ~1 GB de RAM disponible; se probo en un portatil con Ryzen 7 5825U.
- Despliegue: parakeet-rs 0.3.8 con ort 2.0.0-rc.13 y Microsoft ONNX Runtime 1.28.0 (API 28). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este formato.
- Latencia y throughput: tiempo de procesamiento por segundo de audio de 0,072-0,076 en las configuraciones probadas (aproximadamente 13-14x tiempo real en CPU); los ratios candidato/control fueron 0,84-0,88 en Linux EPYC con 2 hilos y 0,895 en Ryzen 7 5825U con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WER FLEURS 4 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8 | 0,6 B | no disponible | 5,73-5,89 % (crudo/normalizado) | CC-BY-4.0 | ONNX, 948 MB |
| Export INT8 publico de referencia ("control") | 0,6 B (mismo base) | no disponible | 8,48-8,94 % | no disponible | INT8 publico |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 0,6 B | no disponible | no disponible en esta ficha | no disponible | NeMo / checkpoint original |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se limita a 100 clips de cuatro idiomas; el autor advierte explicitamente de que los resultados no constituyen una garantia universal de precision ni de velocidad.
- La lista oficial de idiomas soportados no esta disponible; fuera de ingles, aleman, espanol y polaco el comportamiento es desconocido.
- La cuantizacion INT8 selectiva sin calibracion puede degradar la precision en dominios acusticos alejados de los clips de prueba.
- Los tiempos reportados son de procesamiento interno, no de extremo a extremo de aplicacion.
- Licencia CC-BY-4.0: obliga a preservar la atribucion a NVIDIA y a Voicetypr, el enlace a la licencia y la nota de modificaciones al redistribuir; no implica aval de NVIDIA.
- No se han realizado entrenamiento ni fine-tuning; cualquier sesgo o limitacion del modelo base de NVIDIA se hereda.
- El modelo solo realiza ASR; no debe esperarse razonamiento, traduccion ni generacion de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ideaplexa/parakeet-tdt-0.6b-v3-onnx-u8
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3 (revision `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`)
- Coleccion Voicetypr Optimized ASR Models: https://huggingface.co/collections/ideaplexa/voicetypr-optimized-asr-models-6b36e867852378cf860418fd
- Sitio del autor: https://voicetypr.com
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
