# BricksDisplay/whisper-tiny-qnn

## Resumen

`BricksDisplay/whisper-tiny-qnn` es un reempaquetado de los binarios ONNX precompilados por Qualcomm AI Hub de Whisper-Tiny (release v0.70.0), preparados para ejecutarse mediante ONNX Runtime con el execution provider QNN sobre la NPU Hexagon de distintos SoC de Qualcomm. El modelo base es `openai/whisper-tiny`, un transformer encoder-decoder de reconocimiento automatico del habla de ~39 millones de parametros, y el trabajo de este repositorio consiste en reorganizar los ficheros por familia de chip, anadir un `config.json` con `model_type: "whisper_static"` y un bloque `static_io` que describe nombres, formas y tipos de las entradas y salidas, y exponerlos a traves de la libreria `@fugood/bricks-transformers` (compatible con transformers.js).

El interes practico esta en que permite ejecutar transcripcion de voz en local sobre hardware movil y de PC con NPU Qualcomm, sin depender de la nube. Las compilaciones de AI Hub para Whisper-Tiny solo existen en precision float: los grafos calculan en fp16 y todas las entradas y salidas son float16. Cada carpeta de chip contiene un context binary de QNN que solo carga en un HTP concreto (v69, v73, v75, v79, v81, v85), por lo que hay que seleccionar la variante correspondiente al SoC destino.

El repositorio ocupa 1,2 GB e incluye diez variantes de chip. Es importante senalar que, segun la propia model card, estas compilaciones todavia no se han ejecutado en un dispositivo real y que las JS bindings que distribuye BRICKS no pueden pasar tensores float16 en ambos sentidos, por lo que el modelo no funciona en React Native, Node, Bun ni Electron hasta que se corrijan dichas bindings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con grafos estaticos exportados a ONNX y nodo `EPContext` para QNN |
| Parametros totales | ~39 millones (Whisper-Tiny de OpenAI; cifra no explicita en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por ejecucion del encoder; hasta 200 posiciones de decoder por ventana; batch size 1 |
| Tipos de cuantizacion | Float unicamente: computo en fp16, entradas y salidas en float16 e ids int32 (no hay build w8a16 para Whisper-Tiny) |
| Idiomas soportados | no disponible en la model card (heredados de Whisper-Tiny) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con context binary de QNN en fichero `.onnx_data` adjunto; `encoder_model.onnx` y `decoder_model_merged.onnx` por chip |

## Arquitectura y entrenamiento

Se trata de Whisper-Tiny, un modelo encoder-decoder basado en transformer para reconocimiento automatico del habla. El encoder procesa una ventana de audio de 30 segundos y el decoder genera tokens de texto autoregresivamente con una cache KV fija de 200 posiciones y 4 capas, segun el protocolo declarado en el bloque `static_io` del `config.json`. Los grafos son estaticos: no admiten batch mayor que 1 ni timestamps a nivel de palabra, y el audio largo debe trocearse en ventanas.

No hay entrenamiento nuevo en este repositorio. Los ficheros proceden de las compilaciones de Qualcomm AI Hub (`qualcomm/Whisper-Tiny`, release v0.70.0, QAIRT 2.51.0.260929181845), derivadas de `openai/whisper-tiny`. El unico cambio realizado por el autor es el renombrado de ficheros y el ajuste de las rutas del context binary dentro de los wrappers ONNX. Cada variante esta compilada para una familia de chip y un HTP concreto: `qualcomm-qcs8275` (HTP v75), `qualcomm-qcs8550-proxy` (v73), `qualcomm-qcs9075` (v73), `qualcomm-snapdragon-8-elite-extreme-gen6` (v85), `qualcomm-snapdragon-8-elite-for-galaxy` (v79), `qualcomm-snapdragon-8-elite-gen5-for-galaxy` (v81), `qualcomm-snapdragon-8-elite-gen6` (v85), `qualcomm-snapdragon-8gen1` (v69), `qualcomm-snapdragon-x-elite` (v73) y `qualcomm-snapdragon-x2-elite` (v81).

Como validacion parcial, la model card indica que la ruta float16 del runtime se comprobo en CPU con una exportacion sustituta de los mismos wrappers de AI Hub (mismos nombres, I/O float16) y que las transcripciones coinciden con las de `onnx-community/whisper-tiny`. No se ha verificado en NPU real.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en audio en ingles y otros idiomas heredados de Whisper-Tiny, con seleccion de idioma y tarea (`transcribe` o `translate`) mediante parametros de la pipeline.
- Traduccion de voz a texto en ingles (tarea `translate` de Whisper), sujeta a las limitaciones del modelo base.
- Ejecucion acelerada en NPU Hexagon de Qualcomm mediante el execution provider QNN de ONNX Runtime, con backend HTP.
- Integracion en el ecosistema transformers.js a traves de `@fugood/bricks-transformers`, con pipeline `automatic-speech-recognition`.
- Procesamiento por ventanas de 30 s con troceado automatico de audio largo.
- Soporte de cache KV fija en el decoder (200 posiciones, 4 capas) declarada en `static_io`.
- No soporta timestamps a nivel de palabra, batch mayor que 1 ni tool calling.

## Casos de uso

- Transcripcion en dispositivos moviles Android con Snapdragon: usando la carpeta del chip correspondiente (por ejemplo `qualcomm-snapdragon-8gen1/onnx` para Galaxy S22), se puede transcribir voz en local sin enviar audio a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Dictado por voz en aplicaciones de escritorio con Snapdragon X Elite o X2 Elite: la variante `qualcomm-snapdragon-x-elite/onnx` permite integrar dictado en apps Electron o Node una vez resueltas las bindings float16.
- Subtitulado de notas de voz y grabaciones cortas: el modelo procesa ventanas de 30 s, adecuado para mensajes de voz de mensajeria troceados en segmentos.
- Asistentes de voz embebidos en vehiculos o dispositivos IoT con Dragonwing IQ-8275 o IQ-9075: la ejecucion en HTP libera CPU y reduce consumo energetico frente a inferencia en CPU.
- Prototipado de pipelines de ASR en entornos edge: sirve como referencia para validar el flujo ONNX Runtime + QNN antes de pasar a modelos mayores como `BricksDisplay/whisper-small-qnn`.
- Traduccion de voz a ingles en aplicaciones de viaje o atencion al cliente en dispositivo, usando la tarea `translate` de Whisper.
- Evaluacion comparativa de precision float16 frente a `onnx-community/whisper-tiny` en CPU, tal como hizo el autor con su exportacion sustituta, para decidir si merece la pena migrar a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia de rendimiento es cualitativa: las transcripciones de la exportacion sustituta en CPU coinciden con las de `onnx-community/whisper-tiny`. No hay datos de latencia ni throughput en NPU.

## Requisitos de hardware

- NPU Hexagon con HTP v69, v73, v75, v79, v81 o v85 segun la variante elegida; el context binary solo carga en un HTP que coincida con su compilacion.
- SoC soportados: Snapdragon 8 Gen 1 (sm8450), Snapdragon 8 Elite for Galaxy (sm8750-ac), Snapdragon 8 Elite Gen 5 for Galaxy (sm8850-ad), Snapdragon 8 Elite Gen 6 (sm8950), Snapdragon 8 Elite Extreme Gen 6 (sm8975), Snapdragon X Elite (sc8380xp) y X Plus 8-Core, Snapdragon X2 Elite (sc8480xp), QCS8550 (Proxy), QCS9075 y QCS8275 (Dragonwing IQ-8275 e IQ-9075).
- VRAM/RAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,2 GB y cada variante de chip incluye sus propios binarios ONNX y `.onnx_data`. Para Whisper-Tiny en fp16 se puede estimar un peso del orden de decenas de MB, pero la cifra no esta publicada.
- No cabe en GPU consumer NVIDIA: el formato no es GGUF ni safetensors y depende del execution provider QNN; no hay ruta CUDA documentada.
- Opciones de despliegue: ONNX Runtime con QNN execution provider (QAIRT 2.51 o posterior, backend `libQnnHtp.so`) y `@fugood/bricks-transformers` con soporte de `whisper_static` en float16. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BricksDisplay/whisper-tiny-qnn` | ~39 M | 30 s por encoder, 200 posiciones de decoder | fp16 (I/O float16) | Apache-2.0 | ONNX + QNN, 10 variantes de chip, sin probar en dispositivo |
| `BricksDisplay/whisper-small-qnn` | ~244 M (Whisper-Small) | no disponible en la informacion | w8a16 | Apache-2.0 (heredada) | ONNX + QNN, build w8a16 |
| `onnx-community/whisper-tiny` | ~39 M | 30 s por ventana | fp32/fp16 segun exportacion | Apache-2.0 | ONNX generico para ONNX Runtime en CPU/GPU |
| `openai/whisper-tiny` | ~39 M | 30 s por ventana | fp32/fp16 | Apache-2.0 | PyTorch/HF Transformers |

La diferencia clave frente a las otras tres es el backend: solo esta version esta compilada para la NPU Hexagon de Qualcomm. Frente a `whisper-small-qnn`, este modelo es mas pequeno pero no dispone de build cuantizado w8a16.

## Limitaciones y advertencias

- Las compilaciones no se han ejecutado todavia en un dispositivo real; la unica validacion es en CPU con una exportacion sustituta.
- Las JS bindings de BRICKS no pueden pasar tensores float16 en ambos sentidos: en React Native (`onnxruntime-react-native` 1.24.3) falla con `TypedArray constructor not found: Float16Array`; en Node, Bun y Electron (`onnxruntime-node` 1.31.1) el addon no acepta `Float16Array` como dato de tensor, por lo que la cache KV float16 no se puede realimentar. El modelo no funciona en esos entornos hasta que se corrijan las bindings.
- Cada context binary solo carga en un HTP coincidente; elegir mal la carpeta de chip provoca fallo de carga.
- Grafos estaticos con limitaciones estrictas: batch size 1, una ventana de 30 s por ejecucion del encoder, maximo de 200 posiciones de decoder por ventana y sin timestamps a nivel de palabra.
- Riesgo de alucinacion y errores de transcripcion propios de Whisper-Tiny, especialmente en audio con ruido, acentos marcados o idiomas poco representados.
- La model card no detalla los idiomas soportados ni datos de sesgo; deben consultarse en la documentacion de `openai/whisper-tiny`.
- Licencia Apache-2.0, permisiva para uso comercial, con la misma licencia que el modelo fuente; los ficheros son builds de Qualcomm AI Hub con renombrado de ficheros y rutas.
- Requiere QAIRT 2.51 o posterior y un runtime con soporte float16; versiones anteriores no son compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BricksDisplay/whisper-tiny-qnn
- Modelo base en AI Hub: https://huggingface.co/qualcomm/Whisper-Tiny
- Modelo original: https://huggingface.co/openai/whisper-tiny
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Libreria `@fugood/bricks-transformers`: https://github.com/mybigday
- Variante w8a16 de Whisper Small: https://huggingface.co/BricksDisplay/whisper-small-qnn
