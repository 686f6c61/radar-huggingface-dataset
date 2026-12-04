# hencohen83/zipformer2-66m-streaming-en-litert-sm8750

## Resumen

Zipformer2 66M streaming English es un modelo de reconocimiento automático del habla (ASR) en inglés, de tipo transducer y arquitectura Zipformer2 en modo causal, desarrollado originalmente por Zengwei Yao y el equipo k2-fsa mediante el framework icefall. El repositorio que nos ocupa, publicado por hencohen83, no aporta pesos nuevos: únicamente convierte el modelo original a formato LiteRT/TFLite y lo compila de forma anticipada (ahead-of-time) para la NPU del SoC Qualcomm Snapdragon 8 Elite (SM8750), lo que lo hace relevante para quienes despliegan ASR en dispositivos móviles Android de gama alta.

El modelo base tiene aproximadamente 66 millones de parámetros, procesa audio en streaming por fragmentos y está entrenado exclusivamente sobre LibriSpeech (inglés). Su interés práctico reside en la cadena de conversión: de los grafos float32 exportados a ONNX por icefall se pasa a LiteRT 2.4.1 y QAIRT 2.52.0.261104, generando grafos ejecutables sobre la NPU Hexagon del SM8750. Es, por tanto, una pieza de infraestructura más que un modelo nuevo.

Conviene subrayar que el autor advierte explícitamente de que el modelo **no se ha ejecutado todavía en un teléfono**. Se trata de un artefacto compilado y verificado en cuanto a formatos, pero sin validación en hardware real publicada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 streaming (transducer encoder-decoder-joiner), causal |
| Parametros totales | 66 M (aproximado, segun nombre del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; chunk de 64 frames, left-context de 256 frames, avance de 128 frames por chunk |
| Tipos de cuantizacion | no disponible (los grafos se compilan desde float32; no se documentan variantes int8/int16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT / TFLite (grafos compilados para SM8750) |

## Arquitectura y entrenamiento

El modelo es un transducer (RNN-T) con encoder Zipformer2 en configuracion streaming y causal (`--causal 1`). La configuracion del encoder, tal como se documenta, es de seis etapas con `--num-encoder-layers 2,2,3,4,3,2`, `--feedforward-dim 512,768,1024,1536,1024,768`, `--encoder-dim 192,256,384,512,384,256` y `--encoder-unmasked-dim 192,192,256,256,256,192`. El procesamiento es por fragmentos (`--chunk-size 64`) con contexto izquierdo de 256 frames, lo que permite inferencia de baja latencia en flujo continuo.

El entrenamiento se realizo con icefall (commit `9c96676`) sobre LibriSpeech (CC-BY-4.0), partiendo del checkpoint `exp/pretrained.pt` del repositorio original en el commit `37cb5606808f3d5e55a3fc73554bdf757d82465a`. No hay reentrenamiento ni ajuste fino en este repositorio: el trabajo consiste en exportar los grafos mediante `export-onnx-streaming.py` y convertirlos con `litert-torch` 0.10 a LiteRT, compilandolos despues con LiteRT 2.4.1 y QAIRT 2.52.0.261104 para el SM8750. No se documentan detalles sobre composicion del dataset mas alla de LibriSpeech ni sobre etapas de RLHF/DPO (no aplicables a un modelo ASR de este tipo).

## Capacidades

- Reconocimiento de voz en ingles en modo streaming, con estado interno mantenido entre fragmentos.
- Entrada de caracteristicas fbank Kaldi de 80 bandas (16 kHz, ventanas de 25 ms cada 10 ms, sin dither, `snip_edges` desactivado, `high_freq -400`).
- Salida de texto en mayusculas y sin puntuacion.
- Tres grafos con firma `serving_default`: encoder (entrada `[1, 141, 80]` mas 98 estados de streaming, salida `[1, 32, 512]`), decoder (entrada int32 `[1, 2]`, salida `[1, 512]`) y joiner (entrada `[1, 512]` + `[1, 512]`, salida de logits `[1, 500]`, blank = 0).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente acustico-secuencial.
- No dispone de capacidad multilingue: solo ingles.
- No incorpora vision, audio generativo ni modo thinking.

## Casos de uso

- **Dictado y transcripcion en tiempo real en Android de gama alta**: el modelo esta compilado especificamente para la NPU del SM8750, por lo que encaja en aplicaciones de teclado o notas de voz que necesitan baja latencia y consumo reducido, procesando audio en chunks de 64 frames.
- **Subtitulado en directo de contenido en ingles**: la naturaleza streaming y causal permite emitir hipotesis parciales conforme llega el audio, sin requerir el enunciado completo.
- **Asistentes de voz on-device**: al ejecutarse sobre NPU y no requerir conexion, resulta adecuado para comandos de voz y transcripcion en escenarios con requisitos de privacidad.
- **Pipelines de evaluacion de ASR embebido**: util como referencia para comparar el rendimiento de la NPU Hexagon frente a CPU/GPU en tareas de reconocimiento continuo.
- **Prototipado de integracion LiteRT en Android**: sirve como ejemplo funcional de como convertir un modelo icefall a LiteRT y compilarlo para un SoC concreto, reutilizable para otros modelos del ecosistema k2-fsa.
- **Transcripcion por lotes de audio ingles de dominio limpio**: dado su entrenamiento exclusivo en LibriSpeech (lectura de audiolibros), es adecuado para voz leida y condiciones acusticas controladas, no para conversacion espontanea ruidosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, latencia ni throughput medidos, y advierte que el modelo no se ha ejecutado aun en un telefono.

## Requisitos de hardware

- **VRAM/objetivo**: el modelo esta compilado para la NPU del Qualcomm Snapdragon 8 Elite (SM8750); no se documentan requisitos de VRAM para GPU.
- **GPU recomendadas**: no aplica; el artefacto es especifico de NPU Hexagon del SM8750.
- **Consumer GPU**: no disponible; los grafos LiteRT compilados para SM8750 no son portables a GPU de escritorio sin reconversion.
- **Dependencias de ejecucion**: requiere LiteRT 2.4.1 y QAIRT 2.52.0.261104 en el dispositivo; las librerias de Qualcomm no se incluyen en el repositorio.
- **Opciones de despliegue**: LiteRT en Android con las librerias anteriores; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hencohen83/zipformer2-66m-streaming-en-litert-sm8750 | ~66 M | streaming, chunk 64 frames | en | Apache-2.0 | LiteRT/TFLite (SM8750) |
| Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17 (modelo base) | ~66 M | streaming, chunk 64 frames | en | Apache-2.0 | PyTorch / ONNX |
| Whisper small (referencia generica) | ~244 M | no streaming nativo (ventanas de 30 s) | multilingue | MIT | PyTorch, GGUF, etc. |

La comparacion con Whisper se ofrece solo como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- **Sin validacion en hardware**: el autor indica explicitamente que el modelo no se ha ejecutado aun en un telefono; el rendimiento real en la NPU del SM8750 es desconocido.
- **Dependencia de librerias propietarias**: requiere QAIRT de Qualcomm, no incluido en el repositorio, lo que condiciona su redistribucion y uso.
- **Especifico de un SoC**: los grafos compilados para SM8750 no son portables a otros dispositivos sin recompilacion.
- **Solo ingles y dominio de audiolibros**: entrenado unicamente con LibriSpeech, por lo que el rendimiento degradara en acentos no vistos, ruido ambiental o habla espontanea.
- **Salida sin puntuacion ni mayusculas/minusculas diferenciadas**: el texto se emite en mayusculas y sin signos de puntuacion, lo que exige postprocesado.
- **Riesgo de alucinacion y errores de transcripcion**: como todo ASR, puede producir sustituciones e inserciones, especialmente en audio ruidoso.
- **Sesgos**: no documentados en la model card; al derivar de LibriSpeech, hereda los sesgos de ese corpus (predominantemente lectura en ingles estadounidense).
- **Licencia**: Apache-2.0 permite uso comercial, pero debe acreditarse a los autores originales (Zengwei Yao y el equipo k2-fsa) y respetarse la licencia CC-BY-4.0 de LibriSpeech.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hencohen83/zipformer2-66m-streaming-en-litert-sm8750
- Modelo base: https://huggingface.co/Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17
- Framework icefall: https://github.com/k2-fsa/icefall
- Dataset LibriSpeech: https://www.openslr.org/12
