# endo-ly/hkomi-transcribe-nano-ja-sherpa-onnx-int8

## Resumen

`hkomi-transcribe-nano-ja` en formato sherpa-onnx INT8 es una conversion no oficial a ONNX del modelo `hKomi/hkomi-transcribe-nano-ja`, un ajuste fino al japones de Cohere Transcribe 2.0 Nano. La publica el usuario `endo-ly` y esta empaquetada para inferencia offline en dispositivos moviles, en concreto para la aplicacion Mozu for Android.

El modelo resuelve reconocimiento automatico del habla (ASR) en japones sobre ficheros de audio de hasta 35 segundos por emision. Su relevancia practica esta en el formato: dos grafos ONNX cuantizados en INT8 (encoder de 499,5 MB y decoder de 128,6 MB) mas una tabla de vocabulario de 223,8 KB, lo que reduce el peso en disco de unos 955 MB a unos 628 MB y permite ejecutarlo en moviles sin conexion mediante la libreria sherpa-onnx.

No es un modelo entrenado desde cero ni un fine-tune adicional: los pesos proceden del modelo base `hKomi/hkomi-transcribe-nano-ja` y solo se han exportado y cuantizado. La licencia es Apache 2.0, heredada del modelo base, y el idioma soportado es unicamente japones (`ja`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Cohere Transcribe 2.0 Nano (familia Cohere Transcribe), exportada a ONNX en dos grafos: encoder y decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; la model card limita cada emision de audio a 35 segundos |
| Tipos de cuantizacion | INT8 dinamica (`QInt8`, per-channel, solo `MatMul` excluyendo proyecciones sensibles a precision); pesos grandes no cuantizados almacenados en FP16 y convertidos a FP32 en carga |
| Idiomas soportados | japones (`ja`) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`cohere-encoder.int8.onnx`, `cohere-decoder.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Cohere Transcribe 2.0 Nano, un sistema de reconocimiento automatico del habla con encoder y decoder, del que este repositorio solo distribuye la conversion a ONNX. No hay informacion disponible sobre numero de parametros, datos de entrenamiento, composicion del corpus, numero de tokens ni uso de RLHF o DPO en la informacion proporcionada.

El proceso de conversion, documentado en la model card, parte de la revision `ed9e2fcc8c9ec0cfd32cc0174496df58870a7f6d` del modelo `hKomi/hkomi-transcribe-nano-ja` y usa el script `scripts/cohere_transcribe/v2/export_onnx.py --quantize` del repositorio `k2-fsa/sherpa-onnx` en el commit `e08581f0079f56b6579d33e36ee4bc92c78fce8f`. La cuantizacion INT8 es dinamica, per-channel y se aplica solo a operadores `MatMul`, excluyendo las proyecciones sensibles a precision. Los tensores FP32 grandes que quedan sin cuantizar (`MatMul`, `Conv` y embeddings de tokens, de dos o mas dimensiones y 64 KB o mas) se almacenan en FP16 y se convierten a FP32 en tiempo de carga, con lo que se mantiene la precision de calculo en FP32. No se ha realizado ningun reentrenamiento ni ajuste fino adicional, y no se incluyen cabeceras de timestamps a nivel de palabra.

## Capacidades

- Reconocimiento automatico del habla en japones (`ja`), en modo offline.
- Transcripcion de emisiones de audio de hasta 35 segundos de duracion.
- Inferencia en moviles y dispositivos de recursos limitados mediante sherpa-onnx.
- Ejecucion en CPU con pesos cuantizados a INT8 y sin dependencia de red.
- No soporta otros idiomas distintos del japones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de razonamiento.
- No incluye marcas temporales a nivel de palabra.

## Casos de uso

- Transcripcion de notas de voz en una aplicacion android: el modelo se ejecuta embebido via sherpa-onnx en el dispositivo, sin enviar audio a la nube, y convierte grabaciones de hasta 35 segundos en texto japones.
- Subtitulado de clips cortos en japones: al aceptar emisiones de hasta 35 segundos, encaja en fragmentos de video cortos u entrevistas divididas en segmentos.
- Asistentes de voz offline en japones: integrado en un pipeline de captura de microfono y postprocesado de texto, permite dictado y comandos por voz en entornos sin conectividad.
- Indexacion de grabaciones de atencion al cliente en japones: la transcripcion offline permite generar texto buscable a partir de llamadas segmentadas en bloques de menos de 35 segundos.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real de conversaciones presenciales grabadas en japones en un telefono.
- Investigacion en ASR japones de bajo consumo: el paquete ONNX INT8 sirve como referencia reproducible para medir latencia y calidad en dispositivos moviles frente al modelo base en FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso total del repositorio: aproximadamente 0,6 GB (628 MB segun la model card, frente a unos 955 MB antes del empaquetado FP16).
- Encoder INT8: 499,5 MB. Decoder INT8: 128,6 MB. Vocabulario: 223,8 KB.
- VRAM estimada para inferencia: no disponible de forma explicita; los pesos INT8 ocupan del orden de 0,63 GB en disco y los tensores FP16 se convierten a FP32 en carga, por lo que el modelo esta pensado para ejecucion en CPU sin GPU dedicada.
- GPU recomendadas: no aplica de forma especifica; el objetivo declarado es inferencia movil offline en Android.
- Cabe en GPU de consumo: no se especifica, pero el tamano (menos de 1 GB de pesos) es compatible con cualquier GPU de consumo si se usa un runtime ONNX compatible.
- Opciones de despliegue: sherpa-onnx (requiere el commit `e08581f0079f56b6579d33e36ee4bc92c78fce8f` o posterior), linea de comandos `sherpa-onnx-offline` con los flags `--tokens`, `--cohere-transcribe-encoder`, `--cohere-transcribe-decoder` y `--cohere-transcribe-language=ja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| endo-ly/hkomi-transcribe-nano-ja-sherpa-onnx-int8 | no disponible | hasta 35 s por emision | ja | Apache 2.0 | Hugging Face, ONNX INT8 para sherpa-onnx |
| hKomi/hkomi-transcribe-nano-ja (base) | no disponible | no disponible | ja | Apache 2.0 (heredada) | Hugging Face |
| Otros modelos ASR japones para sherpa-onnx | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a la relacion entre este paquete cuantizado y su modelo base.

## Limitaciones y advertencias

- Solo soporta japones (`ja`); cualquier otro idioma queda fuera de alcance.
- Limite duro de 35 segundos por emision: los audios mas largos deben segmentarse antes de la inferencia.
- No incluye cabeceras de timestamps a nivel de palabra, por lo que no sirve para alineacion fina de audio y texto.
- Es una conversion no oficial de la comunidad: no esta afiliada ni respaldada por hKomi ni por Cohere.
- No se han publicado benchmarks, por lo que no hay evidencia publicada de la degradacion de calidad introducida por la cuantizacion INT8 y el empaquetado FP16.
- Requiere una version concreta de sherpa-onnx (commit `e08581f0079f56b6579d33e36ee4bc92c78fce8f` o posterior); versiones anteriores no cargaran los grafos.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo o tasas de error del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion; el repositorio incluye los ficheros `LICENSE`, `NOTICE` y `THIRD_PARTY_ATTRIBUTIONS.md` que deben conservarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/endo-ly/hkomi-transcribe-nano-ja-sherpa-onnx-int8
- Modelo base: https://huggingface.co/hKomi/hkomi-transcribe-nano-ja
- Revision del modelo base: https://huggingface.co/hKomi/hkomi-transcribe-nano-ja/tree/ed9e2fcc8c9ec0cfd32cc0174496df58870a7f6d
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Commit de sherpa-onnx usado en la exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/e08581f0079f56b6579d33e36ee4bc92c78fce8f
- Aplicacion Mozu for Android: https://github.com/endo-ly/mozu-android
