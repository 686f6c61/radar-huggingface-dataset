# MPGek/wav2vec2-xlsr-multilingual-56-int8-onnx

## Resumen

MPGek/wav2vec2-xlsr-multilingual-56-int8-onnx es una cuantizacion dinamica a int8 del export ONNX en fp32 de NewComer00/wav2vec2-xlsr-multilingual-56-ONNX, que a su vez deriva de voidful/wav2vec2-xlsr-multilingual-56. El modelo original es un wav2vec2 XLS-R multilingue (56 idiomas) empleado como reconocedor de voz CTC y, en este caso concreto, como alineador forzado (forced aligner) para generar marcas temporales a nivel de palabra. El autor publica el artefacto cuantizado para reducir el coste de inferencia en CPU sin perder practicamente precision en la alineacion.

La relevancia de esta ficha es practica: se trata de un modelo pequeno (repo de 0,4 GB, archivo ONNX int8 de 366 MB) pensado para ejecutarse en CPU con onnxruntime y obtener timestamps de palabras en audio multilingue. Frente al export fp16, el autor reporta una mejora de aproximadamente 2,8x en velocidad con 4 hilos y una reduccion de memoria privada de 3,04 GB a 2,18 GB tras procesar un segmento de 25 segundos.

La arquitectura subyacente es un wav2vec2 con cabecera CTC y vocabulario de 9912 tokens, con una salida de logits de forma [1, frames, 9912] y una resolucion temporal de 20 ms por frame.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder con feature encoder convolucional) + cabecera CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: audio mono 16 kHz, `input_values` [1, samples]) |
| Tipos de cuantizacion | int8 dinamico (QInt8, per channel, solo pesos MatMul; el encoder convolucional permanece en fp32) |
| Idiomas soportados | 56 idiomas (segun el nombre del modelo base; lista detallada no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, 366 MB) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de wav2vec2 XLS-R multilingue de voidful, orientada a reconocimiento de voz con CTC y alineacion forzada. La entrada es audio mono a 16 kHz normalizado con media cero y varianza unitaria (`input_values` de forma [1, samples]); la salida son logits de forma [1, frames, 9912] con un paso temporal de 20 ms por frame. El vocabulario de 9912 tokens corresponde al modelo base multilingue de 56 idiomas.

Sobre el export ONNX en fp32 de NewComer00 (revision `2d48b01b6429d9018f81914550565112d56f6ba7`), MPGek aplica cuantizacion dinamica con `onnxruntime.quantization.quantize_dynamic` (onnxruntime 1.32), cuantizando unicamente los pesos de las operaciones MatMul a QInt8 per channel y dejando el encoder convolucional en fp32. El tokenizer y los ficheros de configuracion son copias sin modificar del repositorio fuente. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo etapas de ajuste fino o RLHF en el modelo original.

## Capacidades

- Reconocimiento automatico de voz (ASR) con decodificacion CTC en 56 idiomas.
- Alineacion forzada (forced alignment) para obtener marcas temporales a nivel de palabra a partir de transcripciones.
- Generacion de logits por frame con resolucion temporal de 20 ms.
- Ejecucion en CPU mediante onnxruntime con cuantizacion int8.
- Entrada de audio mono a 16 kHz con normalizacion media cero y varianza unitaria.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado automatico con timestamps por palabra: el modelo actua como alineador forzado sobre una transcripcion existente y produce inicios y finales de palabra con precision de 20 ms, suficiente para generar subtitulos SRT/VTT sincronizados.
- Edicion de video basada en texto: al disponer de marcas temporales por palabra, permite localizar en la linea de tiempo fragmentos concretos a partir de la transcripcion y recortar o reordenar clips.
- Indexacion y busqueda de audio: la alineacion forzada permite mapear cada termino de la transcripcion a un instante del audio, habilitando busqueda por palabra clave con salto directo al momento exacto.
- Transcripcion de reuniones multilingues en CPU: con 56 idiomas y un archivo ONNX de 366 MB, puede desplegarse en servidores sin GPU para transcribir reuniones en varios idiomas, como los dos casos de reuniones en ruso reportados por el autor.
- Procesado por lotes en pipelines de datos: la reduccion de memoria (2,18 GB frente a 3,04 GB en fp16) y el aumento de velocidad (1,29 s frente a 3,63 s con 4 hilos para 25 s de audio) lo hacen adecuado para procesar grandes volumenes de audio en servidores CPU.
- Generacion de datasets de ASR: la alineacion de alta precision sobre transcripciones existentes sirve para construir corpus etiquetados a nivel de palabra para entrenar o evaluar otros sistemas de voz.
- Herramientas de accesibilidad: sincronizacion de transcripciones con audio para lectores y sistemas de apoyo a personas con discapacidad auditiva en entornos sin GPU.

## Benchmarks y rendimiento

El autor publica mediciones comparativas frente al export fp16 en CPU (Intel i7-13700K):

| Metrica | fp16 | int8 |
|---|---|---|
| Segmento de 25 s, 4 hilos | 3,63 s | 1,29 s |
| Segmento de 25 s, 24 hilos | 1,54 s | 0,72 s |
| Memoria privada tras segmento de 25 s | 3,04 GB | 2,18 GB |

Ademas, el autor reporta que en la alineacion forzada de 11.848 palabras (dos reuniones en ruso), el 99 % de los inicios de palabra quedan dentro de 20 ms del resultado en fp16. No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el archivo ONNX int8 ocupa 366 MB y el consumo de memoria privada medido es de 2,18 GB tras procesar un segmento de 25 s.
- GPU recomendadas: no disponible; el artefacto esta orientado a CPU con onnxruntime.
- Cabe en cualquier CPU moderna; el autor midio con un Intel i7-13700K.
- Opciones de despliegue: onnxruntime (version 1.32 usada en la cuantizacion); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR ONNX).
- Latencia y throughput: 1,29 s para 25 s de audio con 4 hilos y 0,72 s con 24 hilos (int8); 3,63 s y 1,54 s respectivamente en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MPGek/wav2vec2-xlsr-multilingual-56-int8-onnx | no disponible | audio 16 kHz, frames de 20 ms | 1,29 s / 25 s audio (4 hilos, CPU) | apache-2.0 | ONNX int8, 366 MB |
| NewComer00/wav2vec2-xlsr-multilingual-56-ONNX | no disponible | audio 16 kHz, frames de 20 ms | export fp32/fp16 de referencia | no disponible | ONNX |
| voidful/wav2vec2-xlsr-multilingual-56 | no disponible | audio 16 kHz | modelo base original | no disponible | pesos originales |

No se dispone de datos de benchmarks comparativos con otros modelos ASR (como Whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion dinamica int8 solo afecta a los pesos MatMul; el encoder convolucional permanece en fp32, por lo que el ahorro de memoria y latencia es parcial.
- La precision de alineacion reportada (99 % de inicios dentro de 20 ms) se midio en dos reuniones en ruso; no hay validacion publicada en el resto de los 56 idiomas.
- El modelo esta disenado para alineacion forzada y ASR CTC; no debe esperarse calidad de transcripcion libre equivalente a modelos generativos tipo Whisper sin evaluacion previa.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo CTC multilingue hereda los sesgos del corpus de entrenamiento del modelo base, no disponible en esta ficha.
- La entrada debe estar estrictamente normalizada (media cero, varianza unitaria) y a 16 kHz mono; audio fuera de esas condiciones degradara los resultados.
- Licencia apache-2.0 en este artefacto; conviene verificar la licencia del modelo base voidful/wav2vec2-xlsr-multilingual-56 antes de uso comercial, ya que no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MPGek/wav2vec2-xlsr-multilingual-56-int8-onnx
- Modelo base ONNX: https://huggingface.co/NewComer00/wav2vec2-xlsr-multilingual-56-ONNX
- Modelo base original: https://huggingface.co/voidful/wav2vec2-xlsr-multilingual-56
