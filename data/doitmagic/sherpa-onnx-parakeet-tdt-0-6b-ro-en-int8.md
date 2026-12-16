# doitmagic/sherpa-onnx-parakeet-tdt-0.6b-ro-en-int8

## Resumen

sherpa-onnx-parakeet-tdt-0.6b-ro-en-int8 es una version cuantizada a int8 y exportada a ONNX del modelo de reconocimiento automatico del habla eek/parakeet-tdt-0.6b-ro-en, un fine-tune de NVIDIA parakeet-tdt-0.6b-v3 especializado en rumano, ingles y habla mixta rumano-ingles. Lo publica el usuario doitmagic y esta pensado para su uso con la libreria sherpa-onnx, que permite inferencia offline en CPU sin dependencias de Python pesadas.

El modelo emplea arquitectura TDT (Token-and-Duration Transducer) con unos 0,6 mil millones de parametros y se distribuye en tres ficheros ONNX (encoder, decoder y joiner) mas el vocabulario tokens.txt. Su relevancia practica radica en que ofrece una alternativa ligera y portable para transcripcion en tiempo real en aplicaciones de escritorio o moviles, como la app de dictado Speak2Me que lo utiliza, con un pico de memoria de aproximadamente 1,4 GB en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6 mil millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (QUInt8 encoder, QInt8 decoder y joiner; 24 convoluciones depthwise y 5 de subsampling en float32) |
| Idiomas soportados | rumano (ro), ingles (en), habla mixta rumano-ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transducer TDT derivado de NVIDIA parakeet-tdt-0.6b-v3, una arquitectura que combina encoder acustico, decoder de prediccion y joiner para emitir tokens junto con predicciones de duracion. La version publicada aqui no modifica los pesos: solo cambia el formato, exportando el checkpoint .nemo a ONNX mediante el script oficial de sherpa-onnx para parakeet-tdt-0.6b-v3 (scripts/nemo/parakeet-tdt-0.6b-v3/export_onnx.py).

La cuantizacion es int8 dinamica, siguiendo el script oficial: QUInt8 para el encoder y QInt8 para decoder y joiner, manteniendo en float32 las 24 convoluciones depthwise y las 5 convoluciones de subsampling para preservar precision. El fine-tune original de eek se realizo sobre rumano, ingles y habla mixta rumano-ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento o RLHF aplicadas.

## Capacidades

- Reconocimiento automatico del habla offline (ASR) sobre audio de 16 kHz mono con 128 caracteristicas mel.
- Transcripcion en rumano e ingles, incluyendo habla mixta entre ambos idiomas.
- Decodificacion greedy mediante sherpa-onnx OfflineRecognizer con model_type nemo_transducer.
- Ejecucion en CPU con pico de memoria aproximado de 1,4 GB.
- Integracion directa en aplicaciones nativas mediante la libreria sherpa-onnx (C++, Python, etc.).
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo exclusivamente de ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo transcribe audio de 16 kHz en CPU con ~1,4 GB de RAM, lo que permite integrarlo en apps como Speak2Me sin GPU ni servicios en la nube.
- Subtitulado y transcripcion de reuniones en rumano e ingles: su soporte de habla mixta rumano-ingles lo hace adecuado para entornos bilingues donde los hablantes alternan idiomas en la misma frase.
- Atencion al cliente en centros de llamadas rumanos: permite transcribir grabaciones o llamadas en tiempo real en servidores sin GPU, reduciendo costes de infraestructura.
- Sistemas de notas clinicas o legales dictadas: la inferencia offline evita enviar audio sensible a terceros, cumpliendo requisitos de privacidad.
- Integracion en dispositivos embebidos o edge: al ser ONNX int8 y ejecutarse con sherpa-onnx, puede desplegarse en equipos con CPU modesta sin stack de Python completo.
- Pipeline de analisis de audio en lote: la exportacion ONNX permite procesar grandes volumenes de grabaciones en servidores CPU con throughput razonable usando 4 hilos (segun la medicion del autor en un Intel i9-12900H).
- Accesibilidad: transcripcion de voz a texto para usuarios con discapacidad motriz en aplicaciones rumanas o bilingues.

## Benchmarks y rendimiento

El autor publica resultados de WER en FLEURS test (40 enunciados en rumano y 40 en ingles), con sherpa-onnx 1.12.40, greedy search y 4 hilos en un Intel i9-12900H, comparando con el paquete int8 Parakeet Ultra (csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8) en la misma maquina. El WER se calcula sobre texto en minusculas y sin puntuacion.

| Modelo | WER ro | WER en |
|---|---|---|
| Parakeet Ultra int8 | 16,8 % | 6,8 % |
| Este modelo | 8,7 % | 6,1 % |

El pico de RAM es de aproximadamente 1,4 GB para ambos modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU. En GPU no se han publicado requisitos.
- RAM: pico aproximado de 1,4 GB en CPU con la cuantizacion int8.
- GPU recomendadas: no disponible; el despliegue objetivo es CPU.
- Cabe en equipos consumer: si, en cualquier CPU moderna con al menos 2 GB de RAM libre.
- Opciones de despliegue: sherpa-onnx (OfflineRecognizer.from_transducer con model_type nemo_transducer). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo ASR.
- Latencia y throughput: no se publican cifras explicitas; las mediciones se hicieron con 4 hilos en un Intel i9-12900H.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER ro (FLEURS) | WER en (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|---|
| doitmagic/sherpa-onnx-parakeet-tdt-0.6b-ro-en-int8 | ~0,6 B | ro, en | 8,7 % | 6,1 % | CC-BY-4.0 | ONNX int8 |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8 | ~0,6 B | en (principalmente) | 16,8 % | 6,8 % | no disponible en la informacion | ONNX int8 |
| eek/parakeet-tdt-0.6b-ro-en (modelo base sin cuantizar) | ~0,6 B | ro, en | no disponible | no disponible | CC-BY-4.0 | NeMo (.nemo) |

## Limitaciones y advertencias

- Solo cubre rumano e ingles; no se ha evaluado en otros idiomas y el rendimiento fuera de ese par no esta garantizado.
- El WER en rumano (8,7 %) sigue siendo notablemente superior al de ingles (6,1 %), por lo que en produccion conviene validar con datos propios del dominio.
- Al ser una cuantizacion int8 dinamica, puede haber una ligera perdida de precision frente al modelo original en float, aunque el autor no publica la comparacion directa.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribucion a los autores originales (eek y NVIDIA) y al recetario de exportacion de sherpa-onnx.
- El modelo es exclusivamente ASR; no genera texto libre ni admite instrucciones, por lo que no debe usarse como LLM.
- La entrada debe ser audio de 16 kHz mono con 128 caracteristicas mel; audio con otra frecuencia o multicanal requiere preprocesado.
- No se han publicado evaluaciones independientes ni sobre dominios ruidosos, acentos o audio telefónico.

## Enlaces

- Hugging Face: https://huggingface.co/doitmagic/sherpa-onnx-parakeet-tdt-0.6b-ro-en-int8
- Modelo base fine-tuneado: https://huggingface.co/eek/parakeet-tdt-0.6b-ro-en
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo de comparacion: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-ultra-int8
