# cyttic/exp44-crnn-mishneh-ft-unlab-f0-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-ft-unlab-f0-seed44` es un modelo de reconocimiento óptico de texto manuscrito (HTR, Handwritten Text Recognition) basado en una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificador CTC. Lo desarrolla el usuario cyttic como parte de la serie de experimentos `exp44`, centrados en validar un metodo de entrenamiento con paginas no etiquetadas ("unlabelled-pages method") sobre manuscritos historicos en hebreo.

Concretamente, este checkpoint es el resultado de un finetune (run `c_f0_ft_s44`) a partir de `cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed44`, con semilla 44 y fold 0, sobre 154 lineas transcritas de 2 paginas del *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi). El modelo tiene 5.329.926 parametros y se distribuye en formato safetensors bajo licencia MIT.

Su relevancia es acotada pero concreta: demuestra que un CRNN CTC puede adaptarse con muy pocos datos etiquetados (154 lineas) a una mano y un libro especificos, alcanzando un CER de 0,0322 y un WER de 0,1524 en las paginas de desarrollo. Es un modelo especializado y experimental, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con decodificador CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto, no autoregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado para escritura hebrea manuscrita) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico CRNN + CTC: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea manuscrita, una capa recurrente modela la secuencia resultante y la cabeza CTC realiza la alineacion y decodificacion greedy sin necesidad de segmentacion previa a nivel de caracter. Con 5,33 millones de parametros, es un modelo pequeno pensado para leer lineas individuales, no documentos completos.

El entrenamiento parte de `cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed44` (semilla 44, fold 0) y aplica un finetune sobre 154 lineas transcritas de 2 paginas del *Mishneh Torah*. La metodologia `exp44` ("unlabelled-pages method") combina paginas etiquetadas con paginas sin anotar para mejorar la adaptacion al dominio. Las transcripciones provienen del HTR Winter School 2025 (grupo de hebrew, liderado por Bianca Plattner, CC BY-SA 4.0) y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. Las imagenes de linea y los conjuntos sinteticos no se publican.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en lineas individuales de escritura hebrea sefardi del siglo XV.
- Decodificacion CTC greedy de secuencias de caracteres.
- Finetune especializado en un manuscrito concreto (*Mishneh Torah*, Or. 10037).
- Adaptacion a dominio con muy pocos datos etiquetados (154 lineas).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades de agente.
- No es un modelo multilingue: esta entrenado para escritura hebrea manuscrita.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: aplicar el modelo linea a linea sobre imagenes segmentadas del *Mishneh Torah* para obtener transcripciones provisionales con un CER bajo (0,0322 en desarrollo) que luego se revisan manualmente.
- Creacion de transcripciones asistidas para proyectos academicos de humanidades digitales: el modelo sirve como primer pasada para reducir el trabajo de transcripcion manual en colecciones con una sola mano.
- Linea base para experimentacion en HTR: el checkpoint y la metodologia `exp44` permiten comparar el impacto de paginas no etiquetadas frente a modelos entrenados solo con datos etiquetados.
- Reentrenamiento de bajo coste por manuscrito: con 150-200 lineas transcritas se puede finetunear el modelo para nuevas manos o sefardies, dado su reducido tamano (5,33 M de parametros).
- Integracion en pipelines de HTR existentes que usen CTC greedy para tener una alternativa ligera frente a modelos de mayor tamano.
- Analisis cuantitativo de errores (CER/WER) por pagina o por tipo de caracter en investigacion sobre lectura automatica de escritura hebraica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es un modelo de lenguaje. Los unicos datos publicados son de evaluacion interna sobre las paginas de desarrollo del propio manuscrito:

| Metrica | Valor | Notas |
|---|---|---|
| CER | 0,0322 | Dev, 2 paginas, 152 lineas, decodificacion greedy |
| WER | 0,1524 | Dev, 2 paginas, 152 lineas, decodificacion greedy |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero con 5,33 M de parametros (unos 21 MB en fp32) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna; es un modelo muy pequeno que puede ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, tanto en GPU de escritorio como en portatiles y en CPU.
- Opciones de despliegue: no disponible (no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI; al ser un CRNN CTC, requiere un runtime de inferencia de vision, no un servidor de LLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada modelos comparables con la misma tarea (HTR CRNN CTC para hebreo manuscrito) ni parametros, contexto, rendimiento, licencia o disponibilidad para contrastar.

## Limitaciones y advertencias

- Modelo experimental y muy especializado: entrenado con solo 154 lineas de 2 paginas de un unico manuscrito; la generalizacion a otras manos, libros o epocas no esta demostrada.
- Rendimiento evaluado en un conjunto de desarrollo muy pequeno (152 lineas), por lo que CER 0,0322 y WER 0,1524 no garantizan prestaciones equivalentes en produccion.
- Sin informacion de sesgos ni de robustez frente a ruido, iluminacion o deterioro del soporte.
- Riesgo de confusion de caracteres en escritura hebraica sefardi antigua; la decodificacion greedy no explota modelos de lenguaje de rescoring.
- Restricciones de licencia: el modelo es MIT, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes pertenecen a la British Library / National Library of Israel (proyecto "Ktiv"), por lo que el uso de las imagenes y transcripciones esta sujeto a sus propias condiciones.
- Las imagenes de linea y los conjuntos sinteticos no estan publicados, lo que dificulta la reproducibilidad del finetune.
- No es un modelo de lenguaje general: no debe usarse para tareas de texto, razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f0-seed44>
- Checkpoint previo: <https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f0-seed44>
- Transcripciones HTR Winter School 2025 (hebrew): <https://github.com/HTR-School-Vienna/2025-hebrew>
- Proyecto "Ktiv" (British Library / National Library of Israel): enlace no disponible en la informacion proporcionada
