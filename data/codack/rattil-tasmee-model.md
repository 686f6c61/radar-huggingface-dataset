# Codack/rattil-tasmee-model

## Resumen

Rattil-tasmee-model es una copia publica del modelo de reconocimiento de fonemas del Coran que utiliza la aplicacion Rattil para la practica de recitacion. El modelo se distribuye sin modificaciones para que la aplicacion pueda descargarlo sin necesidad de token de acceso, ya que el repositorio original (Quran-Lab/zipformer_p-arabic-v3) esta restringido. Lo publica el usuario Codack en Hugging Face y esta especializado exclusivamente en arabe y en la tarea de reconocimiento de fonemas con fines de tajweed (reglas de recitacion coranica).

Tecnicamente se trata de un modelo Zipformer con cabecera CTC exportado a ONNX en cuantizacion int8, con un peso de aproximadamente 72,7 MB. No es un modelo generativo ni conversacional: es un modelo acustico de reconocimiento de fonemas que emite secuencias de fonemas a partir de audio. El repositorio incluye el grafo ONNX, un fichero de fonemas ordenados del Coran (ordered_quran_phonemes.json, 5,1 MB) y el vocabulario de tokens (tokens.txt).

Su relevancia es acotada pero clara: es un componente de inferencia en dispositivo (on-device) para una aplicacion movil de practica de recitacion, distribuido bajo una licencia no lucrativa especifica. No dispone de descargas ni likes en el momento de la consulta, y la informacion publica sobre entrenamiento, datos y evaluacion es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabecera CTC (reconocimiento de fonemas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo acustico por ventanas, no generativo) |
| Tipos de cuantizacion | int8 (unico fichero publicado: zipformer_p_arabic_v3.int8.onnx) |
| Idiomas soportados | arabe (ar) |
| Licencia | Quran-Lab No-Profit License 1.3 (NPL-1.3) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

La arquitectura es un Zipformer, una variante de conformer con downsampleado por etapas y atencion multi-cabecera eficiente, habitual en reconocimiento de voz de Icefall/k2. La salida se decodifica mediante CTC sobre un vocabulario de fonemas arabes orientado a la recitacion coranica, tal como indica el fichero ordered_quran_phonemes.json y el tag ctc. El modelo se exporta a ONNX en precision int8, lo que explica su tamano reducido (72,7 MB) y su orientacion a inferencia en dispositivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de aumentacion de datos ni si hubo etapas de ajuste fino supervisado adicionales. La model card unicamente indica que es una redistribucion sin cambios del modelo original alojado en Quran-Lab/zipformer_p-arabic-v3. No se documentan innovaciones tecnicas propias mas alla del propio diseno Zipformer y la cuantizacion int8 para despliegue movil.

## Capacidades

- Reconocimiento de fonemas arabes a partir de audio, orientado a la recitacion del Coran.
- Deteccion implicita de desviaciones de pronunciacion respecto al patron de fonemas esperado (util para practica de tajweed), segun el proposito declarado de la aplicacion Rattil.
- Salida CTC alineable con una secuencia de fonemas de referencia (ordered_quran_phonemes.json).
- Inferencia en dispositivo mediante ONNX Runtime en precision int8.
- Soporte multilingue: no, unicamente arabe.
- Tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio generativo.

## Casos de uso

- Practica de recitacion coranica en aplicacion movil: el modelo transcribe el audio del usuario a fonemas y permite compararlos con la secuencia esperada del versiculo para senalar errores de pronunciacion. Es adecuado por su tamano reducido (72,7 MB) y su formato ONNX int8, pensado para ejecucion local.
- Correccion de tajweed asistida: alineando la salida de fonemas con la referencia, una aplicacion puede resaltar reglas de recitacion mal aplicadas (por ejemplo, prolongaciones o asimilaciones) sin enviar audio a un servidor.
- Evaluacion automatica de estudiantes en entornos con conectividad limitada: la inferencia en dispositivo evita dependencias de red y protege la privacidad del audio.
- Herramientas de investigacion en fonetica arabe coranica: el vocabulario de fonemas y el modelo permiten construir corpus anotados a nivel de fonema a partir de grabaciones.
- Preprocesado para sistemas de verificacion de recitacion: la salida de fonemas puede alimentar un comparador o un sistema de puntuacion aguas abajo.
- Aplicaciones educativas offline para madrasas o dispositivos de bajo consumo: el modelo cabe en moviles y equipos sin GPU dedicada gracias a su cuantizacion int8 y su tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el fichero ONNX int8 ocupa 72,7 MB, por lo que la huella en memoria es del orden de decenas o pocos cientos de MB incluyendo buffers de activaciones.
- GPU recomendadas: no requiere GPU; disenado para CPU y aceleradores moviles mediante ONNX Runtime. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero es sobredimensionada para esta carga.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo e incluso en CPU de movil.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o movil), con posibles exportaciones adicionales no documentadas. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rattil-tasmee-model | Zipformer CTC, fonemas arabes | no disponible | no aplica | NPL-1.3 | Publico en HF (copia) |
| Quran-Lab/zipformer_p-arabic-v3 | Zipformer CTC, fonemas arabes | no disponible | no aplica | no disponible | Restringido (gated) |
| Modelos ASR arabes genericos (p. ej. Whisper) | Transformer encoder-decoder | variable | variable | variable | Publicos |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparacion con Whisper u otros ASR genericos es cualitativa: aquellos transcriben texto, mientras que este modelo emite fonemas orientados a tajweed y esta optimizado para inferencia en dispositivo.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en arabe coranico; no es util para otros idiomas ni para transcripcion general.
- No es un modelo generativo: no responde a instrucciones ni mantiene conversaciones.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluacion, lo que impide valorar su robustez fuera del dominio previsto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede producir fonemas incorrectos ante audio ruidoso, acentos no vistos o recitacion atipica.
- La licencia NPL-1.3 es no lucrativa; el uso comercial requiere revision expresa de los terminos del fichero LICENSE.
- El autor declara no estar afiliado ni respaldado por Quran-Lab, y que las salidas no constituyen un dictamen religioso sobre la recitacion de nadie.
- El repositorio original esta restringido (gated); esta copia depende de la voluntad de redistribucion del autor y podria quedar desactualizada respecto al upstream.
- No se documentan requisitos de preprocesado de audio (frecuencia de muestreo, normalizacion) en la informacion disponible, lo que complica su integracion sin consultar el codigo de la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Codack/rattil-tasmee-model
- Repositorio original (restringido): https://huggingface.co/Quran-Lab/zipformer_p-arabic-v3
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
