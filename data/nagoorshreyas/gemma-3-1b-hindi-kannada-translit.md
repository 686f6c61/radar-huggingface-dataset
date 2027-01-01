# NagoorShreyas/gemma-3-1b-hindi-kannada-translit

## Resumen

`gemma-3-1b-hindi-kannada-translit` es un ajuste fino (fine-tune) de `google/gemma-3-1b-it` desarrollado por el usuario NagoorShreyas y publicado en Hugging Face. El modelo resuelve un problema muy concreto: la transliteración bidireccional entre el alfabeto latino (Roman) y los alfabetos nativos del hindi (devanagari) y el kannada, tarea habitual en la normalización de texto, el procesamiento de entradas informales y la conversión de corpus entre sistemas de escritura.

Se trata de un transformer de 999.885.952 parámetros (aproximadamente 1.000 millones) con licencia Gemma, entrenado sobre el conjunto de datos Dakshina de Google Research. Al estar construido sobre la variante instruct de Gemma 3 1B, hereda la ventana de contexto y el formato de chat de la familia, y se invoca mediante plantilla de chat con una instrucción explícita de idioma y dirección de transliteración.

Su relevancia es práctica: un modelo de menos de 2 GB en el repositorio, desplegable en GPU de consumo, que ofrece tasas de coincidencia exacta de palabras del 72,8 % y 86,6 % en dirección nativo→Roman para hindi y kannada respectivamente, con una única arquitectura para ambos idiomas y ambas direcciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (tipo `gemma3_text`, transformer decoder-only) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizables a formatos habituales del ecosistema) |
| Idiomas soportados | hindi (`hi`), kannada (`kn`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 identificado en los metadatos como `gemma3_text`. El autor no documenta cambios estructurales: el ajuste es de pesos, conservando la arquitectura, la tokenización y la plantilla de chat del modelo base.

El entrenamiento se realizó sobre **Dakshina** (Google Research), un corpus de transliteración que cubre hindi y kannada. La model card no detalla el número de tokens, la composición exacta del conjunto, ni si hubo fases de RLHF o DPO posteriores; tampoco indica hiperparámetros. La evaluación se realizó sobre el conjunto de test de Dakshina usando hasta 1.000 filas por línea y búsqueda por haz (*beam search*) con 4 haces, lo que explica las métricas publicadas.

La innovación destacable es la unificación: **un solo modelo, dos idiomas y las dos direcciones de transliteración** (nativo→Roman y Roman→nativo), seleccionables mediante la instrucción del prompt, sin necesidad de cabeceras específicas ni modelos separados.

## Capacidades

- Transliteración de hindi nativo (devanagari) a script Roman.
- Transliteración de hindi en script Roman a devanagari.
- Transliteración de kannada nativo a script Roman.
- Transliteración de kannada en script Roman a kanada.
- Generación de texto conversacional heredada de la variante instruct de Gemma 3 1B.
- Instrucciones mediante plantilla de chat; conviene indicar idioma (`Hindi`/`Devanagari`, `Kannada`) y dirección (Roman→nativo o nativo→Roman) y solicitar que la respuesta contenga solo la transliteración.
- Soporte de tool calling y capacidad de agentes: no documentada en la información disponible.
- Multilingüismo: limitado a hindi y kannada según los metadatos; no se documentan otros idiomas.

## Casos de uso

- Normalización de texto en redes sociales: convertir mensajes escritos en Roman hindi o Roman kannada (chat, comentarios) a devanagari o escritura kannada nativa antes de almacenarlos o analizarlos, con una tasa de error de palabra (WER) de 15,1 % y 19,8 % respectivamente en el test de Dakshina.
- Construcción de corpus paralelos: generar transcripciones en script nativo a partir de textos romanizados para alimentar conjuntos de datos de entrenamiento de modelos de idioma, aprovechando la coincidencia exacta del 72,8 % (hindi) y 86,6 % (kannada) en sentido nativo→Roman como referencia de calidad.
- Sistemas de búsqueda y recuperación: indexar tanto en script nativo como en Roman y traducir la consulta de un sistema de escritura a otro antes de buscar, unificando las entradas de usuario.
- Limpieza de bases de datos lingüísticas: detectar y convertir registros inconsistentes en entradas con danagari o kannada uniformes, usando una ventana de generación acotada a la instrucción de transliteración.
- Aplicaciones de aprendizaje de idiomas: dar a estudiantes que leen en Roman la forma nativa de una palabra o frase, y viceversa; adecuado por su tamaño reducido para inferencia local en dispositivos de consumo.
- Procesamiento de entrada de usuario en asistentes conversacionales: transliterar entradas mixtas a la escritura que espere el backend del servicio, con un modelo de 1.000 millones de parámetros desplegable en hardware modesto.
- Evaluación y anotación asistida: prefiltrado de pares de palabras o frases candidatas en pipelines de anotación humana, donde la intervención humana filtra los errores en nombres y palabras sueltas.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el conjunto de test de Dakshina (hasta 1.000 filas por línea, beam search de 4 haces):

| Direccion | Palabras: coincidencia exacta | Frases: WER |
|---|---:|---:|
| Hindi, nativo → Roman | 72,8 % | 28,7 % |
| Hindi, Roman → nativo | 43,3 % | 15,1 % |
| Kannada, nativo → Roman | 86,6 % | 28,8 % |
| Kannada, Roman → nativo | 71,3 % | 19,8 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares), ni comparaciones con otros sistemas de transliteración.

## Requisitos de hardware

- Los pesos en safetensors suman 999.885.952 parámetros (unos 2,0 GB en el repositorio, presumiblemente en bf16/fp16).
- En fp16/bf16, la inferencia requiere aproximadamente 2 GB de pesos más el estado de la clave-valor y la sobrecarga del runtime; estimación práctica de VRAM: 4-6 GB según longitud de secuencia y lote.
- En cuantización de 8 bits, alrededor de 1 GB de pesos; en 4 bits, menos de 0,7 GB, con VRAM total por debajo de 2-3 GB.
- Cabe con holgura en GPU de consumo: RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 (12 GB) y RTX 4090 (24 GB); también en tarjetas anteriores con 6-8 GB si se cuantiza.
- En GPU de centro de datos (A100, H100, L40S) cabría sin problemas, aunque estaría sobredimensionada para un modelo de este tamaño.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF; al ser un `gemma3_text`, requiere runtimes con soporte para la arquitectura Gemma 3.
- Latencia y throughput: no disponibles en la información proporcionada. El coste de evaluación publicado (beam search de 4 haces sobre hasta 1.000 filas por línea) sugiere que la generación es corta y orientada a secuencias de salida breves.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NagoorShreyas/gemma-3-1b-hindi-kannada-translit | 999.885.952 | no disponible | Coincidencia exacta 43,3-86,6 % según dirección; WER 15,1-28,8 % (Dakshina) | Gemma | Hugging Face, 0 descargas, 0 likes |
| google/gemma-3-1b-it | no disponible en la informacion (familia 1B) | no disponible en la informacion | no disponible en la informacion | Gemma | Hugging Face (modelo base) |
| Otros sistemas de transliteracion hindi/kannada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma tarea no está documentada en la información proporcionada. Frente a su modelo base, el ajuste añade la tarea específica de transliteración a costa de especializar el modelo en hindi y kannada.

## Limitaciones y advertencias

- Puntos débiles reconocidos por el autor: palabras sueltas en Roman para hindi, grafías de chat con vocales omitidas y nombres propios.
- La dirección Roman→nativo para hindi es notablemente inferior (43,3 % de coincidencia exacta en palabras) frente al resto de direcciones (71,3-86,6 %); conviene revisar la salida en ese caso.
- Riesgo de alucinación: al ser un modelo generativo, puede inventar transliteraciones plausibles para términos fuera de distribución; no es un conversor determinista carácter a carácter.
- La respuesta debe obtenerse respetando la plantilla de chat y la instrucción de idioma/dirección; fuera de ese formato, el comportamiento no está documentado.
- Idiomas: los metadatos solo declaran hindi y kannada; no se garantiza ningún otro idioma.
- Licencia Gemma: el uso está sujeto a los Gemma Terms of Use (https://ai.google.dev/gemma/terms), con condiciones adicionales para uso comercial y de distribución; el modelo se declara como versión modificada de Gemma.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción ni de mantenimiento continuado.
- La coincidencia exacta de palabras y el WER publicados provienen de un único conjunto de evaluación (Dakshina, hasta 1.000 filas por línea, beam search de 4 haces); no se proporcionan intervalos de confianza ni resultados con otras estrategias de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NagoorShreyas/gemma-3-1b-hindi-kannada-translit
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
