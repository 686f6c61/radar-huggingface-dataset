# BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8550

## Resumen

`wwt-tester-transcript-parakeet-v2-en-sm8550` es un paquete de reconocimiento automatico del habla (ASR) en ingles derivado de `nvidia/parakeet-tdt-0.6b-v2`, convertido por BrnCorp para ejecutarse en el NPU de Qualcomm integrado en el Snapdragon 8 Gen 2 (SM8550) mediante LiteRT y el backend QNN. No es un modelo entrenado desde cero: los pesos son los del modelo base de NVIDIA, almacenados en fp16 o int8, sin entrenamiento adicional.

El paquete forma parte de la aplicacion Android "What was that?" de BrnCorp.ie, orientada a transcripcion offline de llamadas y reuniones, de modo que el audio no sale del telefono. La distribucion se realiza como un ZIP de 1,29 GB que la app descarga y verifica con sha256.

Se trata de una compilacion de prueba ("tester build") con 0 descargas y 0 likes en el momento de la consulta, creada y actualizada el 22 de diciembre de 2026. Su relevancia es limitada fuera del contexto de la app: el binario esta precompilado exclusivamente para un SoC concreto y el propio autor indica que el rendimiento, el consumo de memoria y la precision en un telefono real aun no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (FastConformer + decodificador TDT), segun el modelo base nvidia/parakeet-tdt-0.6b-v2 |
| Parametros totales | 0,6 B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 o int8 en almacenamiento de pesos (no se especifica cual usa el paquete) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT / QNN precompilado para Snapdragon 8 Gen 2 (SM8550); distribuido como `wwt-parakeet-v2-en-snapdragon-SM8550-split8.zip` (1,29 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `nvidia/parakeet-tdt-0.6b-v2`: un encoder FastConformer acoplado a un decodificador Token-and-Duration Transducer (TDT), una variante de transducer que predice de forma conjunta el token y su duracion, lo que reduce pasos de decodificacion en ASR. El paquete no introduce cambios arquitectonicos: la conversion se realizo para inferencia on-device con LiteRT y sherpa-onnx, y los pesos son los del modelo original en fp16 o int8.

No hubo entrenamiento adicional ni ajuste fino. El autor indica que la salida puede aparecer en minusculas y sin puntuacion en aquellos tramos donde el modelo base fue entrenado con texto normalizado. Como unica verificacion, se comprobo que la transcripcion de un clip de prueba en el simulador QNN coincide con la del modelo original; no se aportan datos de entrenamiento propios (tokens, composicion del dataset ni fases de RLHF/DPO), que corresponderian en todo caso al modelo base.

## Capacidades

- Reconocimiento automatico del habla en ingles, con salida de texto plano (sin resumenes: el autor especifica explicitamente que el proposito es speech-to-text, no summaries).
- Ejecucion totalmente offline en el dispositivo, sin envio de audio a servidores.
- Inferencia acelerada en NPU Qualcomm mediante LiteRT + QNN, precompilada para Snapdragon 8 Gen 2 (SM8550).
- Decodificacion TDT heredada del modelo base, orientada a reducir latencia en transcripcion.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, tool calling, agentes ni multimodalidad.

## Casos de uso

- Transcripcion de llamadas telefonicas en el propio telefono: la app "What was that?" descarga el paquete y transcribe audio de llamadas sin salir del dispositivo, lo que encaja con el requisito de privacidad del producto.
- Actas de reuniones presenciales: grabacion y transcripcion local en un movil con Snapdragon 8 Gen 2 y al menos 8 GB de RAM, sin coste de API ni conexion.
- Notas de voz a texto en entornos sin cobertura: al ser un modelo on-device, funciona en modo avion o en zonas sin red.
- Prototipado de ASR embebido en Android: util como referencia para integrar LiteRT + QNN en una app propia, aunque el binario este atado a un SoC concreto.
- Evaluacion de compilaciones LiteRT/QNN: el paquete sirve para comparar la salida del modelo convertido frente al original de NVIDIA en el simulador QNN.
- Transcripcion de contenido en ingles para indexacion local: al no requerir red, permite generar transcripciones buscables en el dispositivo para audios personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la velocidad, el uso de memoria y la precision en un telefono real "aun no se han medido", y que la unica comprobacion realizada es la coincidencia de la transcripcion de un clip de prueba en el simulador QNN con la del modelo original.

## Requisitos de hardware

- VRAM/RAM: el autor indica 8 GB de RAM o mas en el dispositivo; el paquete ZIP ocupa 1,29 GB y el repositorio 1,3 GB.
- Acelerador: NPU Qualcomm del Snapdragon 8 Gen 2 (SM8550) exclusivamente; el binario esta precompilado para ese SoC (LiteRT + QNN).
- GPU de escritorio: no aplica; no se distribuyen pesos en formatos como GGUF, safetensors o similar para inferencia en PC.
- Cabe en GPU consumer: no disponible; el artefacto no esta pensado para ese escenario.
- Opciones de despliegue: integracion en la app Android "What was that?" mediante LiteRT/sherpa-onnx; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no medidos en telefono real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8550 | 0,6 B | no disponible | no medido en dispositivo | CC-BY-4.0 | Paquete LiteRT/QNN solo para SM8550 |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible | no disponible en esta ficha | CC-BY-4.0 | Modelo base en Hugging Face |
| Otros ASR on-device en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que este paquete es una conversion sin reentrenamiento. No se dispone de datos de benchmarks de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Compilacion de prueba: el autor advierte que puede fallar o ser reemplazada en cualquier momento y que no se ha medido en un telefono real.
- Hardware restringido: solo funciona en Snapdragon 8 Gen 2 (SM8550); no es portable a otros SoC ni a escritorio.
- Solo ingles; no se documenta soporte multilingue.
- Salida potencialmente en minusculas y sin puntuacion donde el modelo base se entreno con texto normalizado.
- Sin datos de sesgos, tasa de alucinacion ni metricas de error (WER) en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion obligatoria a los autores del modelo base (NVIDIA) y a BrnCorp.ie por la conversion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- El paquete se distribuye como ZIP con hash sha256 publicado; cualquier integracion debe verificar ese hash antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-tester-transcript-parakeet-v2-en-sm8550
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
