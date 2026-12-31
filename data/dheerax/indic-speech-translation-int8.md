# Dheerax/indic-speech-translation-int8

## Resumen

`Dheerax/indic-speech-translation-int8` es un repositorio de pesos convertidos a CTranslate2 en cuantizacion int8 que agrupa varios modelos de reconocimiento automatico del habla (ASR) y de traduccion automatica para el par ingles-indico. Lo publica el usuario Dheerax y esta pensado para ejecutar inferencia en CPU sin GPU, algo relevante para despliegues en entornos con recursos limitados o para lenguas con poca cobertura comercial. El paquete no contiene pesos originales entrenados por el autor: son conversiones sin modificar de modelos ya existentes de OpenAI (Whisper small), del Speech Lab del IIT Madras (variantes en hindi y telugu de Whisper small) y de IndicTrans2 destilado de 200M parametros de AI4Bharat.

El repositorio ocupa 1,2 GB y cubre tres idiomas declarados: ingles (en), hindi (hi) y telugu (te). La pipeline en Hugging Face aparece como `translation`, aunque las etiquetas incluyen tanto `speech-recognition` como `translation`, de modo que puede usarse tanto para transcribir audio como para traducir texto entre ingles y las lenguas indicas indicadas.

Su interes practico es que proporciona un flujo completo speech-to-text-to-translation para hindi y telugu en formato listo para `ctranslate2` con int8, con licencias permisivas (MIT y Apache-2.0) que facilitan el uso comercial siempre que se cumplan las condiciones de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (ASR) e IndicTrans2 destilado 200M (traduccion), convertidos a CTranslate2 |
| Parametros totales | no disponible (Whisper small ~244M; IndicTrans2 destilado ~200M, segun modelos originales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | en, hi, te |
| Licencia | mixed-mit-apache-2.0 (otra: MIT para Whisper small e IndicTrans2; Apache-2.0 para las variantes Whisper hindi y telugu) |
| Formato de pesos | CTranslate2 (int8) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco componentes. Los tres primeros son modelos encoder-decoder tipo Whisper small: uno generalista (`whisper-small`, derivado de `openai/whisper-small` y `Systran/faster-whisper-small`) y dos especializados en hindi y telugu (`whisper-hindi` y `whisper-telugu`, de `vasista22`, Speech Lab del IIT Madras). Estos ultimos siguen el enfoque de ajuste fino de Whisper small sobre datos de idiomas indicos. El cuarto y quinto bloque corresponden a dos direcciones de traduccion (`en-indic` e `indic-en`) basadas en IndicTrans2 destilado de 200M de AI4Bharat.

La unica transformacion realizada por el autor es la conversion a CTranslate2 en precision int8 sobre los pesos originales sin modificar, lo que reduce el peso y acelera la inferencia en CPU. El autor declara explicitamente que todo el merito corresponde a los autores originales y no describe datos de entrenamiento propios. No se indica si los modelos originales usaron RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ingles, hindi y telugu mediante Whisper small y sus variantes.
- Traduccion automatica de texto entre ingles e indicos en ambas direcciones (`en-indic`, `indic-en`).
- Flujos encadenados de audio en hindi o telugu a texto en ingles (y a la inversa) combinando los componentes ASR y de traduccion.
- Inferencia optimizada en CPU gracias a la cuantizacion int8 de CTranslate2.
- Soporte de `faster-whisper`, la libreria de referencia para Whisper sobre CTranslate2.
- Tool calling / function calling: no disponible.
- Modo razonamiento (etiquetas think): no disponible.
- Vision, audio generativo y otras modalidades: no disponibles salvo la entrada de audio de los modelos Whisper.

## Casos de uso

- Transcripcion de audio en hindi o telugu para generacion de subtitulos: usar `whisper-hindi` o `whisper-telugu` con `faster-whisper` sobre CPU para producir segmentos con marcas de tiempo, util en archivos audiovisuales regionales o contenidos deYouTube en lenguas indicas.
- Traduccion de transcripciones a ingles: encadenar la salida del ASR con `indic-en` para obtener texto en ingles sin necesidad de GPU, apropiado para monitorizacion de medios o analisis de llamadas.
- Traduccion de documentacion en ingles a hindi o telugu: usar `en-indic` sobre lotes de texto, por ejemplo guias tecnicas o notas de soporte, en entornos sin GPU.
- Atencion al cliente en call centers regionales: transcribir llamadas en hindi o telugu y traducirlas para agentes angloparlantes, con un coste de infraestructura bajo al correr en CPU.
- Investigacion en NLP indico: servir de linea base reproducible en int8 para comparar precision y velocidad frente a Whisper small original o IndicTrans2 en fp16/bf16.
- Despliegue en dispositivos con restricciones de memoria: el formato int8 reduce el consumo de RAM, lo que permite correr los modelos en servidores modestos o contenedores con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: es el caso de diseno del repositorio, con CTranslate2 int8; el paquete completo ocupa 1,2 GB en disco, por lo que la memoria RAM necesaria para cargar cada componente es muy inferior a ese tamano.
- GPU: no se especifican requisitos; los modelos Whisper small e IndicTrans2 destilado de 200M caben en cualquier GPU consumer (por ejemplo, RTX 3060 o superiores), aunque ejecutados con `ctranslate2` no es necesario GPU.
- Capa consumer: si, tanto en CPU como en GPU consumer, con margen amplio.
- Opciones de despliegue: `ctranslate2` / `faster-whisper` para el ASR, y `ctranslate2` o `translate` via CTranslate2 para los modelos de traduccion; no se indica soporte nativo de vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Dheerax/indic-speech-translation-int8 | Whisper small (~244M) + IndicTrans2 distil 200M | en, hi, te | no disponible | MIT / Apache-2.0 | CTranslate2 int8 |
| openai/whisper-small | ~244M | multilingue | 30 s de audio | MIT | original PyTorch / safetensors |
| Systran/faster-whisper-small | ~244M | multilingue | 30 s de audio | MIT | CTranslate2 |
| AI4Bharat IndicTrans2 distil 200M | ~200M | indicos e ingles | no disponible | MIT | PyTorch / safetensors |

La ventaja especifica de este repositorio frente a esos originales es el empaquetado conjunto de ASR y traduccion en int8 para CPU para el trio en-hi-te, mientras que los originales cubren por separado una u otra tarea.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier bug, sesgo o limitacion proviene de los modelos originales (Whisper small, Whisper hindi/telugu fine-tuned, IndicTrans2 distil).
- La cuantizacion int8 puede degradar la precision respecto a los pesos originales en fp16 o bf16, especialmente en ASR con acentos o ruido.
- Cobertura linguistica limitada a en, hi y te; no se garantiza el rendimiento en otras lenguas indicas ni en dialectos del telugu o hindi.
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio o ruido, y posibilidad de errores de traduccion en IndicTrans2 distilado dado su tamano reducido.
- Restricciones de licencia: el paquete hereda MIT para Whisper small e IndicTrans2 y Apache-2.0 para los Whisper fine-tuned; es necesario citar y respetar los avisos de cada directorio (`LICENSE` dentro de cada carpeta).
- Al estar etiquetado como `license: other` con nombre combinado, conviene revisar cada carpeta antes de redistribuirlo en produccion.
- Repositorio con 0 descargas y 0 likes y creado en la misma fecha que el dia de consulta: no hay evidencia de validacion comunitaria, por lo que se recomienda validar precisión en datos propios antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Dheerax/indic-speech-translation-int8
- openai/whisper-small: https://huggingface.co/openai/whisper-small
- Systran/faster-whisper-small: https://huggingface.co/Systran/faster-whisper-small
- vasista22/whisper-hindi-small: https://huggingface.co/vasista22/whisper-hindi-small
- vasista22/whisper-telugu-small: https://huggingface.co/vasista22/whisper-telugu-small
- AI4Bharat IndicTrans2: https://github.com/AI4Bharat/IndicTrans2
