# Altushkins/GigaAM-v4-onnx

## Resumen

GigaAM-v4-onnx es un paquete de conversiones ONNX cuantizadas en INT8 del modelo de reconocimiento automatico del habla (ASR) ai-sage/GigaAM-v4, publicado por el usuario Altushkins. El repositorio no contiene pesos originales, sino exportaciones listas para inferencia en CPU con sherpa-onnx, con tres variantes: un transductor RNN-T bilingue ruso-ingles con decodificacion BPE (recomendada), y dos cabezas CTC a nivel de caracter, una solo en ruso y otra bilingue.

El modelo resuelve la transcripcion de voz a texto con puntuacion, mayusculas, digitos y la letra `ё` ya integrados en la propia salida (end-to-end), sin necesidad de post-procesado. La arquitectura subyacente es un encoder Zapformer con factor de subsampling 4, acompanado de una red de prediccion y una red conjunta en el caso RNN-T. El contexto de audio se procesa en ventanas de 16 kHz con 64 bins mel, tal como exige sherpa-onnx con `is_giga_am=1`.

La relevancia de esta ficha radica en que ofrece una via de despliegue en produccion muy ligera (alrededor de 240-247 MB por variante) para un modelo ASR de calidad competitiva en ruso e ingles, con soporte de sesgo contextual (hotwords) mediante `modified_beam_search`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse una conversion comunitaria no validada por el autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Zapformer + cabeza RNN-T (transducer) o CTC; exportado a ONNX (opset 17) |
| Parametros totales | No disponible (el repositorio publica tamanos de fichero, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio procesada por segmentos; sample_rate 16 kHz, 64 bins mel, subsampling_factor=4) |
| Tipos de cuantizacion | INT8 dinamica QUInt8 en el encoder; FP32 en decoder y joiner del RNN-T |
| Idiomas soportados | Ruso (ru) e ingles (en); la variante CTC `gigaam-v4-ru` es solo ruso |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx, model.int8.onnx) + tokens.txt + bpe.vocab |

## Arquitectura y entrenamiento

El modelo base ai-sage/GigaAM-v4 emplea un encoder denominado Zapformer con factor de subsampling 4 y salida de features de 64 bins mel a 16 kHz. Sobre este encoder se montan dos tipos de cabeza segun la revision: una cabeza RNN-T (`revision="rnnt"`) con red de prediccion de 1 capa recurrente y dimension oculta 320, vocabulario BPE de 1024 subpalabras SentencePiece mas el token `<blk>` (indice 1024); y una cabeza CTC (`revision="ctc"`) con vocabulario de 146 caracteres (145 tokens mas `<blk>` en indice 145).

La conversion a ONNX mantiene la firma de E/S de `OfflineTransducerNeMoModel` para el RNN-T y `nemo_ctc` para las variantes CTC, lo que permite integrarlas directamente en sherpa-onnx con `is_giga_am=1`. El encoder se cuantiza dinamicamente a QUInt8 (INT8), mientras que decoder y joiner del RNN-T permanecen en FP32 por su reducido tamano (4,6 MB y 2,7 MB respectivamente). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Transcripcion de voz a texto end-to-end con puntuacion, mayusculas, digitos y `ё` integrados en la salida.
- Reconocimiento bilingue ruso-ingles en las variantes RNN-T y CTC `gigaam-v4-ru-en`; la variante `gigaam-v4-ru` restringe la salida a ruso para evitar falsos positivos en palabras cortas o wake words.
- Sesgo contextual (hotwords) en la variante RNN-T mediante `modified_beam_search` con `modeling_unit="bpe"` y `bpe.vocab`, con `hotwords_score` recomendado en torno a 1.5.
- Coherencia de script dentro de una misma palabra en la variante RNN-T (evita mezclar cirilico y latin en terminos IT como Docker, GitHub o Дискорд).
- Decodificacion greedy para modo rapido en las tres variantes.
- Inferencia en CPU mediante sherpa-onnx, sin necesidad de GPU.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido (no aplica a un modelo ASR).

## Casos de uso

- Transcripcion de reuniones y llamadas en entornos corporativos rusos: el modelo RNN-T procesa audio de 16 kHz con puntuacion y mayusculas ya resueltas, lo que reduce el post-procesado necesario para generar actas o resumenes automaticos.
- Subtitulado y transcripcion de contenido audiovisual bilingue ruso-ingles: la variante `gigaam-v4-ru-en` reconoce ambos idiomas en la misma grabacion, util en entrevistas o podcasts con invitados angloparlantes.
- Asistentes de voz y wake words en ruso: la variante `gigaam-v4-ru` suprime sesgos hacia tokens latinos, evitando que palabras cortas rusas se transcriban erroneamente como terminos en ingles.
- Dictado tecnico con jerga de desarrollo: la variante RNN-T con hotwords permite sesgar el reconocimiento hacia nombres de herramientas (Docker, GitHub, Kubernetes) manteniendo coherencia de script dentro de cada palabra.
- Atencion al cliente en centros de llamadas: el modelo cabe en CPU y puede desplegarse en contenedores ligeros para transcribir llamadas en tiempo real o en diferido con sherpa-onnx.
- Sistemas embebidos y edge computing: con aproximadamente 240 MB por variante en INT8, el modelo es viable en dispositivos sin GPU dedicada, como mini-PC o Raspberry Pi con suficiente RAM.
- Generacion de datos etiquetados para entrenamiento ASR: la salida end-to-end con puntuacion y digitos facilita la creacion de corpus transcritos a partir de audio sin anotacion humana.

## Benchmarks y rendimiento

La model card proporciona un unico dato de rendimiento para la variante RNN-T: WER del 5.99%. No se especifica el conjunto de evaluacion ni las condiciones exactas de la medicion.

| Variante | Metrica | Valor |
|---|---|---|
| gigaam-v4-rnnt | WER | 5.99% |
| gigaam-v4-ru | No disponible | No disponible |
| gigaam-v4-ru-en | No disponible | No disponible |

No se han publicado resultados de benchmarks adicionales (como comparativas con modelos similares o desglose por idioma) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 250-500 MB de RAM por variante en CPU, dado que el encoder INT8 ocupa 240,2 MB (RNN-T) o 240,3 MB (CTC) y el resto de componentes son de pocos MB.
- GPU recomendadas: no requiere GPU; el modelo esta pensado para inferencia en CPU con sherpa-onnx. Cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque su uso previsto es CPU.
- Opciones de despliegue: sherpa-onnx (unico runtime documentado en la model card), con `model_type="nemo_transducer"` o `model_type="nemo_ctc"`. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos ASR).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-v4-onnx (RNN-T, INT8) | ASR transducer ONNX | ru, en | 247,5 MB | MIT | Hugging Face (0 descargas) |
| GigaAM-v4 (original) | ASR Zapformer | ru, en | No disponible | MIT | Hugging Face (ai-sage) |
| Whisper (variantes small/medium) | ASR transformer | Multiidioma | No disponible en esta ficha | MIT | OpenAI / Hugging Face |
| Vosk (modelos rusos) | ASR Kaldi/ONNX | ru y otros | Variable | Apache 2.0 / otros | alphacephei |

La comparativa con Whisper y Vosk se incluye como referencia de categoria, pero no se dispone de datos de benchmark comparativos en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- Conversion comunitaria: el repositorio pertenece a Altushkins, no al autor original ai-sage, y no consta validacion oficial. Tiene 0 descargas y 0 likes en el momento de la consulta.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con acentos marcados o con vocabulario fuera de dominio.
- Limitacion de idioma: la variante `gigaam-v4-ru` solo reconoce ruso; las variantes bilingues estan entrenadas para ruso e ingles, sin garantia de comportamiento en otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion al proyecto original ai-sage/GigaAM-v4.
- Caveat de produccion: el `hotwords_score` debe mantenerse cerca de 1.5; valores altos como 3.0 pueden sesgar en exceso la decodificacion. El encoder esta cuantizado a INT8, lo que puede degradar ligeramente la precision frente al modelo FP32 original.
- No se documentan requisitos de contexto maximo de audio ni comportamiento en grabaciones de muy larga duracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Altushkins/GigaAM-v4-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- sherpa-onnx (runtime de inferencia): no se proporciona enlace en la informacion disponible.
