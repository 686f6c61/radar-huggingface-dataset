# alexanderbarracuda/parakeet-tdt-0.6b-v2-onnx-fp16

## Resumen

`alexanderbarracuda/parakeet-tdt-0.6b-v2-onnx-fp16` es una conversion no oficial a precision media (fp16) del modelo de reconocimiento automatico del habla en ingles Parakeet TDT 0.6B v2 de NVIDIA, exportada a ONNX para ejecutarse en tarjetas graficas NVIDIA con menos memoria. La publica el usuario de Hugging Face alexanderbarracuda, no esta avalada ni revisada por NVIDIA ni por el autor de la exportacion ONNX original (Ilya Stupakov) y deriva de la version `onnx-asr-v0.13` de `istupakov/parakeet-tdt-0.6b-v2-onnx`.

El modelo resuelve transcripcion de audio a texto en ingles con una arquitectura NeMo Conformer TDT (Token-and-Duration Transducer) de aproximadamente 0,6 mil millones de parametros. Su relevancia practica es que reduce el fichero de pesos del encoder de 2,44 GB a 1,22 GB, manteniendo la misma salida de texto que la exportacion a precision completa en una prueba de 200 grabaciones, lo que facilita desplegar ASR en GPUs de gama media o consumer.

No se ha reentrenado nada: el cambio afecta solo a la precision numerica de los pesos y operaciones del encoder, y la exactitud de referencia, los datos de entrenamiento y los limites deben consultarse en la model card de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer TDT (Token-and-Duration Transducer), exportada a ONNX |
| Parametros totales | aproximadamente 0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (encoder en 16 bits; capas de longitud/mascara y dos convoluciones iniciales en 32 bits); existen variantes int8 y fp32 en el repositorio base |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder-model.onnx` + `encoder-model.onnx.data`, `decoder_joint-model.onnx`, `nemo128.onnx`, `vocab.txt`, `config.json`) |

## Arquitectura y entrenamiento

La arquitectura es un NeMo Conformer TDT, un modelo de tipo transducer (RNN-T) con encoder Conformer y decodificacion conjunta que predice tokens y duraciones, orientado a reconocimiento automatico del habla. El modelo original fue desarrollado por NVIDIA y liberado bajo CC BY 4.0. Esta variante es una exportacion ONNX con el encoder convertido a 16 bits mediante `onnxconverter-common`; las entradas y salidas del encoder siguen en 32 bits, por lo que se usa exactamente igual que la exportacion original. Las capas que solo calculan longitudes y mascaras se mantienen en 32 bits, y dos convoluciones cercanas al inicio del encoder tambien quedan en 32 bits porque a 16 bits cuDNN resultaba muy lento en ellas (el modelo completo tardaba unas siete veces mas que a precision completa). `decoder_joint-model.onnx`, `nemo128.onnx`, `vocab.txt` y `config.json` son copias sin cambios.

No hubo reentrenamiento ni ajuste fino. El numero de tokens de entrenamiento, la composicion del dataset y si se empleo RLHF/DPO no se detallan en la informacion disponible; deben consultarse en la model card de `nvidia/parakeet-tdt-0.6b-v2`. El script `convert_fp16.py` incluido en el repositorio documenta la conversion y permite reproducir los ficheros byte a byte con las versiones indicadas.

## Capacidades

- Transcripcion de voz a texto en ingles (pipeline `automatic-speech-recognition`).
- Inferencia en GPU NVIDIA mediante `onnxruntime-gpu` y la libreria `onnx-asr` con `CUDAExecutionProvider`.
- Salida de texto equivalente a la exportacion a precision completa en la prueba realizada por el autor (200 grabaciones cortas de ingles conversacional, 1.822 palabras).
- Reduccion del consumo de memoria de los pesos del encoder a la mitad (1,22 GB frente a 2,44 GB).
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multimodales: no disponible (es un modelo exclusivamente ASR).
- Capacidades multilingues: no, solo ingles.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo convierte audio corto en texto con un coste de memoria reducido, adecuado para servidores con GPUs de gama media.
- Subtitulado y transcripcion de contenido audiovisual en ingles: al ser un modelo de 0,6B en fp16, se puede desplegar en paralelo con otras tareas en la misma GPU.
- Dictado por voz en aplicaciones de escritorio con GPU NVIDIA consumer: el encoder de 1,22 GB cabe en GPUs como la RTX 3060 del autor.
- Pipelines de atencion al cliente con transcripcion previa: se integra como etapa ASR antes de un LLM de texto, gracias a la API de `onnx-asr`.
- Procesado por lotes de grabaciones cortas: el autor midio unos 0,19 s por clip en una RTX 3060, lo que permite throughput alto en cargas de audio breve.
- Evaluacion comparativa de exportaciones ONNX frente a fp32 o int8: sirve como referencia para medir el impacto de la cuantizacion en precision y latencia.
- Prototipado en investigacion de ASR: al ser ONNX y CC BY 4.0, se puede integrar y modificar libremente citando la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida aportada es una comparacion de equivalencia realizada por el autor: sobre 200 grabaciones cortas de ingles conversacional (1.822 palabras) produjo las mismas palabras que la exportacion a precision completa en todas ellas; en una RTX 3060 tardo unos 0,19 s por clip frente a 0,13 s a precision completa, con la mitad de memoria para los pesos. El propio autor indica que es una comprobacion de que la conversion no introdujo daño, no un benchmark.

## Requisitos de hardware

- VRAM estimada: los pesos del encoder ocupan 1,22 GB en fp16; el resto de componentes (decoder joint, preprocesador `nemo128`) son pequenos. La VRAM total depende de la longitud del audio y del tamano de lote.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y cuDNN. El autor midio en una RTX 3060; tambien es adecuado para GPUs de gama media con al menos 4 GB de VRAM libre.
- Consumer GPU: si, cabe en RTX 3060 y superiores; el autor indica que esta pensado para GPU y que en CPU conviene usar los ficheros int8 o fp32 del repositorio original.
- Opciones de despliegue: `onnx-asr` con `onnxruntime-gpu` (proveedor `CUDAExecutionProvider`); no es compatible con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: aproximadamente 0,19 s por clip corto en RTX 3060 (frente a 0,13 s en fp32); throughput exacto para audios largos no disponible.
- Advertencia de rendimiento: las dos convoluciones iniciales se dejaron en 32 bits porque en fp16 cuDNN era unas siete veces mas lento.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alexanderbarracuda/parakeet-tdt-0.6b-v2-onnx-fp16` | ASR ONNX fp16 | ~0,6B | ingles | CC BY 4.0 | Conversion no oficial del encoder; ~1,22 GB de pesos |
| `istupakov/parakeet-tdt-0.6b-v2-onnx` | ASR ONNX (fp32/int8) | ~0,6B | ingles | CC BY 4.0 | Exportacion ONNX de referencia; incluye versiones de precision completa e int8 y una exportacion mas reciente con su propia fp16 |
| `nvidia/parakeet-tdt-0.6b-v2` | ASR NeMo original | ~0,6B | ingles | CC BY 4.0 | Modelo original de NVIDIA; admite fp32, fp16 e int8 |

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, revisada ni avalada por NVIDIA ni por Ilya Stupakov; para produccion conviene evaluar tambien la exportacion oficial mas reciente.
- Solo ingles: no soporta otros idiomas.
- Orientada a GPU NVIDIA: en CPU es lenta y el autor recomienda usar las variantes int8 o fp32 del repositorio original.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso, acentos no estandar o vocabulario especifico: las cifras de error de referencia no estan en la informacion disponible y deben consultarse en la model card de NVIDIA.
- La conversión fp16 del encoder no se probo mas alla de la comparacion de equivalencia de 200 grabaciones; puede haber diferencias sutiles en entradas atipicas.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el texto esta en `LICENSE.txt` y se distribuye sin garantias.
- La version usada como base (`onnx-asr-v0.13`) puede requerir una version concreta de `onnx-asr`; el repositorio original ya ofrece una exportacion mas nueva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexanderbarracuda/parakeet-tdt-0.6b-v2-onnx-fp16
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Exportacion ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Rama onnx-asr-v0.13 de la exportacion base: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx/tree/onnx-asr-v0.13
- Libreria onnx-asr: https://github.com/istupakov/onnx-asr
- Herramienta de conversion: https://github.com/microsoft/onnxconverter-common
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
