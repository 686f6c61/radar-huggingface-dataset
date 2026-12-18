# ireumgo/ireumgo-whisper-small-litert

## Resumen

`ireumgo/ireumgo-whisper-small-litert` es una conversión a LiteRT (`.tflite`) del modelo de reconocimiento automático de voz `openai/whisper-small`, publicada por el usuario ireumgo para su uso dentro de la aplicación Android 여행일음 (subtitulado en dispositivo). No se ha reentrenado ni ajustado: el autor partió de los pesos originales de Whisper Small y los exportó con `litert-torch` 0.11.1 aplicando cuantización dinámica INT8 por defecto, extrayendo después el grafo `.tflite` del paquete `.litertlm` generado.

El interés de esta ficha es práctico: ofrece un Whisper Small (arquitectura encoder-decoder transformer de OpenAI, 244 millones de parámetros en el original) en un formato pensado para inferencia on-device en Android, con dos variantes: una genérica de 250 MB y otra compilada ahead-of-time para la NPU Qualcomm Snapdragon 8 Elite Gen 5 (SM8850). El modelo procesa audio localmente en el teléfono, sin envío a servidores.

La relevancia actual radica en la creciente demanda de transcripción y subtitulado offline en dispositivos móviles, donde LiteRT y los runtimes de NPU permiten ejecutar modelos de voz sin depender de la nube. La licencia Apache 2.0 del modelo base facilita su integración comercial, aunque la variante SM8850 incorpora un grafo compilado sujeto a la Qualcomm AI Stack License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small de OpenAI), exportado a grafo LiteRT/TFLite |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Whisper Small tiene 244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (entrada log-mel `float32[1,80,3000]`) |
| Tipos de cuantizacion | INT8 (dynamic-range quantization, pesos INT8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (la variante SM8850 incluye grafo compilado bajo Qualcomm AI Stack License) |
| Formato de pesos | `.tflite` (LiteRT), dos ficheros: `whisper_small_30s_i8.tflite` y `whisper_small_30s_i8_SM8850.tflite` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Small de OpenAI (Radford et al., "Robust Speech Recognition via Large-Scale Weak Supervision"), un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcripción de audio. La entrada es un espectrograma log-mel de 80 canales y 3000 frames (30 segundos); el encoder produce estados de `float32[1,1500,768]` y el decoder es stateful, generando un token por llamada con 24 tensores de caché KV de forma `float32[1,12,256,64]`, posición y logits de salida `float32[1,1,51865]`.

No hubo reentrenamiento ni fine-tuning en esta conversión. El proceso consistió en exportar los pesos PyTorch con `litert-torch` 0.11.1 mediante `python -m litert_torch.generative.export_hf openai/whisper-small --stateful_after=0`, aplicar cuantización dinámica INT8 y extraer el grafo `.tflite` del paquete `.litertlm`. La variante `whisper_small_30s_i8_SM8850.tflite` es el mismo modelo compilado ahead-of-time para la NPU del Snapdragon 8 Elite Gen 5 con `ai_edge_litert.aot` y QAIRT 2.52. La cuantización introduce pequeñas variaciones numéricas respecto al modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) sobre ventanas de audio de hasta 30 segundos.
- Generacion de subtitulos a partir de audio, tal como se usa en la app 여행일음.
- Inferencia completamente on-device en Android mediante LiteRT, sin envio de audio a la nube.
- Ejecucion acelerada en NPU Qualcomm en la variante SM8850 (requiere LiteRT Qualcomm dispatch library y QNN HTP runtime).
- Decodificacion stateful token a token con cache KV gestionada por el grafo.
- No se documentan capacidades de traduccion, identificacion de idioma, tool calling, agentes ni vision en la informacion disponible.
- Los idiomas soportados no estan especificados en la model card (heredados del modelo base Whisper Small, pero sin confirmacion en la ficha).

## Casos de uso

- Subtitulado en tiempo real en aplicaciones Android: el modelo recibe espectrogramas log-mel de 30 segundos y devuelve tokens de transcripcion, procesando el audio localmente en el telefono sin conexion a red, lo que encaja con el caso de uso declarado por el autor (app 여행일음).
- Transcripcion offline en entornos sin conectividad: util para aplicaciones de notas de voz, grabacion de reuniones o diarios personales en dispositivos moviles donde no se quiere o no se puede enviar audio a la nube.
- Privacidad por diseno en aplicaciones sensibles: al ejecutarse integramente en el dispositivo, evita el envio de audio a servidores, adecuado para aplicaciones medicas, legales o de grabacion confidencial.
- Integracion en pipelines de subtitulado de video en movil: el grafo stateful permite decodificar token a token y encadenar ventanas de 30 segundos para generar subtitulos de grabaciones mas largas.
- Aceleracion en dispositivos de gama alta con Snapdragon 8 Elite Gen 5: la variante SM8850 aprovecha la NPU mediante QAIRT, reduciendo latencia y consumo en comparacion con la ejecucion en CPU.
- Prototipado de ASR on-device con LiteRT: sirve como referencia para desarrolladores que quieran convertir otros modelos Whisper a TFLite y medir el impacto de la cuantizacion INT8 en la calidad de transcripcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: los ficheros pesan 250.322.720 bytes (`whisper_small_30s_i8.tflite`) y 312.185.248 bytes (`whisper_small_30s_i8_SM8850.tflite`), aproximadamente 250 MB y 312 MB respectivamente; el repo completo ocupa 0,6 GB.
- GPU/NPU recomendadas: la variante SM8850 esta compilada especificamente para la NPU Qualcomm Snapdragon 8 Elite Gen 5 (SM8850) y solo funciona en ese chip, con LiteRT Qualcomm dispatch library y QNN HTP runtime instalados. La variante generica no especifica acelerador concreto en la informacion disponible.
- Cabe en dispositivos moviles Android: el objetivo declarado es inferencia on-device en telefono; no se documentan requisitos de GPU de escritorio ni de consumer GPU.
- Opciones de despliegue: LiteRT (libreria `litert`), con el grafo `.tflite`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ireumgo/ireumgo-whisper-small-litert` | No disponible (base Whisper Small, 244 M) | Audio de 30 s | `.tflite` (LiteRT), INT8 | Apache 2.0 (SM8850 con Qualcomm AI Stack License) | Hugging Face, 85 descargas |
| `openai/whisper-small` | 244 M | Audio de 30 s | PyTorch/safetensors | Apache 2.0 | Hugging Face, modelo base |
| Whisper Small en otros formatos (p. ej. GGUF/ONNX) | 244 M | Audio de 30 s | GGUF/ONNX | Apache 2.0 | Depende del conversor; no disponible en la informacion proporcionada |

La diferencia principal frente al modelo base es el formato de despliegue (LiteRT/TFLite con cuantizacion INT8 y decoder stateful) y la variante compilada para NPU Qualcomm. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce pequenas variaciones numericas respecto a los pesos originales de Whisper Small; no se documenta el impacto exacto en la tasa de error de transcripcion.
- Los idiomas soportados no estan especificados en la ficha; deben verificarse contra el comportamiento del modelo base.
- La variante `whisper_small_30s_i8_SM8850.tflite` solo funciona en el Snapdragon 8 Elite Gen 5 y requiere librerias de runtime Qualcomm adicionales; no es portable a otros chips.
- El grafo compilado para NPU incluido en la variante SM8850 esta sujeto a la Qualcomm AI Stack License, adicional a la Apache 2.0 del modelo.
- La ventana de audio esta limitada a 30 segundos por llamada; audio mas largo requiere segmentacion y encadenamiento externo.
- No se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio con ruido, silencio o habla no cubierta por los datos de entrenamiento del modelo base.
- Repositorio con muy poca traccion (85 descargas, 0 likes) y sin historial de mantenimiento documentado; conviene validar el fichero y su SHA-256 antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ireumgo/ireumgo-whisper-small-litert
- Modelo base: https://huggingface.co/openai/whisper-small
- Herramienta de conversion litert-torch: https://github.com/google-ai-edge/litert-torch
- Paper de Whisper (Radford et al.): no disponible como enlace en la informacion proporcionada
