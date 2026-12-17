# ashrf96x/muno-zipformer_p-quran

## Resumen

`ashrf96x/muno-zipformer_p-quran` es un espejo sin modificaciones del modelo `Muno459/zipformer_p-quran`, un sistema de reconocimiento automatico del habla (ASR) basado en arquitectura Zipformer y distribuido en formato ONNX cuantizado a int8. El modelo esta orientado a la transcripcion fonetica de recitacion del Coran, segun se deduce del nombre del fichero de pesos (`quran_phoneme_zipformer.int8.onnx`) y del identificador del repositorio. El autor original es Muno459; el repositorio espejo lo mantiene ashrf96x para que la aplicacion Khatma Quran pueda descargar el modelo directamente.

El modelo se publica bajo la licencia No-Profit License 1.1 (NPL-1.1), que restringe el uso comercial. El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos ONNX, el fichero `tokens.txt` con el vocabulario y la documentacion original del autor en `ORIGINAL_README.md`. No se dispone de informacion publicada sobre el numero de parametros, la longitud de contexto ni los idiomas soportados mas alla de lo que sugiere el nombre del proyecto.

La relevancia actual del modelo radica en su caracter especializado: frente a modelos ASR genericos multilingues, este Zipformer esta entrenado especificamente para fonemas de recitacion coranica, lo que permite integrarlo en aplicaciones de lectura guiada, correccion de tajwid o sincronizacion de audio con texto en dispositivos con recursos limitados gracias a su formato ONNX int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (ASR, segun nombre del modelo y fichero de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (fichero `quran_phoneme_zipformer.int8.onnx`) |
| Idiomas soportados | no disponible (orientado a recitacion coranica en arabe, segun el nombre) |
| Licencia | npl-1.1 (No-Profit License, Version 1.1) |
| Formato de pesos | ONNX (int8) + `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura es Zipformer, una variante de encoder de tipo transformer eficiente en tiempo y memoria desarrollada en el ecosistema k2-fsa/icefall para tareas de reconocimiento de voz. El modelo se distribuye unicamente como grafo ONNX cuantizado a int8, lo que indica que la inferencia esta pensada para ejecutarse con ONNX Runtime en entornos de produccion o en dispositivos cliente, sin necesidad de framework de entrenamiento.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning supervisado sobre un modelo base. El nombre del fichero (`quran_phoneme_zipformer.int8.onnx`) sugiere que la salida del modelo es una secuencia de fonemas asociada a la recitacion coranica, pero no se detalla el esquema de tokens ni el vocabulario mas alla del fichero `tokens.txt` incluido en el repositorio.

## Capacidades

- Reconocimiento automatico del habla (ASR) especializado en recitacion coranica, con salida a nivel de fonemas segun el nombre del modelo.
- Inferencia en formato ONNX int8, apta para ejecucion en CPU y dispositivos con recursos limitados.
- Vocabulario de tokens incluido en el repositorio (`tokens.txt`) para mapear la salida del modelo.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se ha documentado soporte multilingue ni capacidades de vision o audio mas alla del reconocimiento de voz.
- No se ha documentado capacidad de generacion de texto libre; la tarea es de transcripcion.

## Casos de uso

- Aplicacion de lectura guiada del Coran: el modelo transcribe la recitacion del usuario a fonemas y permite a la aplicacion comparar la pronunciacion con la esperada para resaltar errores de tajwid en tiempo real, aprovechando el formato ONNX int8 para ejecutarse en el propio dispositivo.
- Correccion de pronunciacion en apps educativas: al recibir la secuencia de fonemas, la aplicacion puede mostrar al estudiante que letras o reglas de recitacion ha pronunciado incorrectamente, sin enviar audio a un servidor.
- Sincronizacion de audio con texto: en reproductores de recitacion, el modelo puede alinear la transcripcion fonetica con el versiculo correspondiente para resaltar la palabra que se esta recitando.
- Transcripcion de sesiones de recitacion para archivo o busqueda: el modelo permite indexar grabaciones de recitacion por contenido fonetico, facilitando la busqueda dentro de una biblioteca de audio.
- Integracion en la aplicacion Khatma Quran: segun la model card, el espejo se mantiene precisamente para que esta aplicacion gratuita y sin anuncios pueda descargar el modelo directamente, lo que constituye un caso de uso en produccion ya existente.
- Evaluacion de calidad de recitacion en entornos educativos: un sistema puede puntuar la fidelidad fonetica de una recitacion comparando la salida del modelo con una transcripcion de referencia, util en escuelas coranicas.
- Despliegue en dispositivos sin GPU: al ser un ONNX int8 de aproximadamente 0,1 GB, el modelo puede ejecutarse en moviles, Raspberry Pi o navegadores mediante ONNX Runtime Web para aplicaciones de lectura asistida sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,1 GB y el fichero de pesos es int8, por lo que la huella en memoria es del orden de decenas o pocos cientos de MB, aunque no se confirma el dato.
- GPU recomendadas: no disponible. El formato ONNX int8 sugiere que el modelo esta pensado para ejecucion en CPU, aunque puede acelerarse con ONNX Runtime sobre GPU si el proveedor de ejecucion esta disponible.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamano del repositorio (0,1 GB) y la cuantizacion int8; no se dispone de mediciones confirmadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, movil, Web), y en general cualquier runtime compatible con ONNX. No se ha documentado soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR ONNX de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashrf96x/muno-zipformer_p-quran | Zipformer (ASR) | no disponible | no disponible | npl-1.1 | ONNX int8 en Hugging Face |
| Muno459/zipformer_p-quran (original) | Zipformer (ASR) | no disponible | no disponible | npl-1.1 | Hugging Face (origen del espejo) |
| Whisper (OpenAI) | Transformer encoder-decoder ASR | 39M a 1,55B segun variante | 30 s de audio por ventana | MIT | Multiples formatos, ampliamente disponible |
| Zipformer ASR generico (k2-fsa/icefall) | Zipformer (ASR) | variable segun receta | no disponible | Apache 2.0 en recetas tipicas | Modelos y recetas en repositorios de icefall |

La comparativa con Whisper es orientativa: Whisper es un modelo ASR generico multilingue con licencia permisiva, mientras que este Zipformer esta especializado en fonemas de recitacion coranica y distribuido bajo una licencia no comercial. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia NPL-1.1 (No-Profit License): restringe el uso comercial. Cualquier despliegue en producto o servicio con animo de lucro requiere revisar los terminos o contactar con el autor.
- El repositorio es un espejo no oficial; el autor del espejo indica que lo eliminara si el autor original lo solicita, por lo que la disponibilidad a largo plazo no esta garantizada.
- No se ha publicado informacion sobre sesgos, cobertura de acentos, dialectos de recitacion (qira'at) ni robustez frente a ruido ambiental.
- Riesgo de alucinacion o transcripciones erroneas en audio fuera de dominio: al ser un modelo especializado en recitacion coranica, su comportamiento con habla general no esta documentado.
- No se dispone de datos sobre longitud maxima de audio procesable ni sobre el esquema exacto de tokens de salida mas alla del fichero `tokens.txt`.
- No se han publicado benchmarks ni metricas de error (WER, PER) que permitan evaluar su calidad frente a alternativas.
- El campo `pipeline` no esta definido en el repositorio, lo que puede dificultar el uso automatico desde las herramientas de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashrf96x/muno-zipformer_p-quran
- Modelo original: https://huggingface.co/Muno459/zipformer_p-quran
- Commit original referenciado: `49a0c646665dbaa2b13cbaae076ff9588a4aa0e3`
- Licencia NPL-1.1: fichero `LICENSE` dentro del repositorio
- Documentacion original del autor: fichero `ORIGINAL_README.md` dentro del repositorio
