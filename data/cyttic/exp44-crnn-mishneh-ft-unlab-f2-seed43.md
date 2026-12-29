# cyttic/exp44-crnn-mishneh-ft-unlab-f2-seed43

## Resumen

`exp44-crnn-mishneh-ft-unlab-f2-seed43` es un modelo de reconocimiento optico de escritura manual (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el marco del experimento `exp44`, dedicado al metodo de paginas no etiquetadas o *unlabelled-pages method*. Se trata de un lector CRNN con decodificacion CTC especializado en escritura hebrea sefardi del siglo XV, entrenado sobre el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037).

El modelo se obtiene por *finetune* del checkpoint previo `cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed43`, corresponde a la semilla 43 y al pliegue 2 (fold 2) de validacion cruzada, y dispone de 5.329.926 parametros en total. Su entrenamiento parte de solo 153 lineas transcritas de 2 paginas, lo que lo convierte en un ejemplo de adaptacion de bajo recurso a una mano y una tradicion caligrafica muy concretas.

Es relevante para investigadores de HTR historico y proyectos de humanidades digitales que necesitan transcribir grandes corpus hebreos medievales con recursos de supervision minimos. El checkpoint publicado alcanza un CER de 0,0313 y un WER de 0,1359 con decodificacion voraz sobre las 2 paginas de desarrollo (152 lineas), bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de linea: procesa recortes de linea, no secuencias de texto en el sentido de un LLM) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible como lista; el entrenamiento y evaluacion se realizan sobre texto hebreo (escritura sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,0 GB |
| Checkpoint de origen | cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed43 |
| Seed / fold | 43 / fold 2 |

## Arquitectura y entrenamiento

La arquitectura es un CRNN estandar: capas convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidas de capas recurrentes (no se especifica el tipo concreto, LSTM o GRU, ni el numero de capas) y una cabeza CTC para alinear secuencia de imagen y secuencia de caracteres sin segmentacion previa. El modelo no usa mecanismos de atencion ni arquitecturas transformer; es un lector de lineas puro.

El entrenamiento sigue el denominado *unlabelled-pages method* (`exp44`), ejecucion `c_f2_ft_s43`, que parte del checkpoint preentrenado `pre-unlab-f2-seed43` y aplica un *finetune* sobre 153 lineas transcritas procedentes de 2 paginas. Ademas de las lineas reales, la model card menciona "synthetic sets" (conjuntos sinteticos) como parte del material de entrenamiento, aunque no se publican ni las imagenes de lineas ni los conjuntos sinteticos. Las transcripciones provienen de la HTR Winter School 2025, grupo de hebreo coordinado por Bianca Plattner (CC BY-SA 4.0), y las imagenes de la British Library y la National Library of Israel dentro del proyecto Ktiv. No se documentan RLHF, DPO ni tecnicas de refuerzo: es un entrenamiento supervisado por CTC.

## Capacidades

- Reconocimiento de texto manuscrito hebreo (escritura sefardi, siglo XV) a nivel de linea completa: entrada imagen de linea, salida secuencia de caracteres decodificada por CTC.
- Transduccion sin segmentacion previa de caracteres o palabras gracias a la alineacion CTC.
- Decodificacion voraz (greedy) reportada por el autor; no se documenta decodificacion por haz (*beam search*) ni uso de modelo de lenguaje externo.
- No soporta tool calling, function calling ni comportamiento de agente: no es un modelo generativo conversacional.
- No dispone de capacidades multilingues declaradas; su dominio es la escritura hebrea del manuscrito concreto de entrenamiento.
- No incorpora modo de razonamiento, vision general ni audio.
- El autor destaca el uso de paginas no etiquetadas como parte del metodo, lo que implica capacidad de aprovechar corpus sin transcripciones para adaptar el lector.

## Casos de uso

- Transcripcion masiva de manuscritos hebreos medievales en bibliotecas: el modelo puede aplicarse linea a linea sobre recortes generados por un detector de lineas para obtener una transcripcion preliminar con un CER del 3,13 % en el dominio de desarrollo, reduciendo drasticamente el trabajo de transcripcion manual.
- Priorizacion de revision humana en proyectos de humanidades digitales: una salida con WER del 13,59 % permite que un revisor humano corrija solo las lineas con mayor probabilidad de error, calculada a partir de la confianza CTC, en lugar de transcribir todo desde cero.
- Busqueda y recuperacion de texto en corpus no transcritos: al generar transcripciones automaticas de un fondo manuscrito, se habilita la indexacion y busqueda por palabras clave en colecciones previamente inaccesibles.
- Entrenamiento de pipelines HTR en dos fases: este checkpoint sirve como punto de partida (*finetune*) para otros manuscritos con la misma tradicion caligrafica sefardi, aprovechando las 5,3 M de parametros del CRNN y un coste de adaptacion bajo.
- Evaluacion de metodos de aprendizaje con paginas no etiquetadas: investigadores pueden reproducir o comparar el metodo `exp44` a partir de este checkpoint y sus resultados de referencia (CER 0,0313, WER 0,1359).
- Integracion en herramientas de anotacion asistida: un editor de transcripciones puede cargar el modelo para proponer texto inicial a los paleografos, que corrigen y confirman linea a linea.
- Investigacion sobre modelos compactos de HTR: con 5,3 M de parametros y pesos en safetensors, es util como linea base ligera frente a arquitecturas transformer de gran tamano en tareas de escritura historica con pocos datos.

## Benchmarks y rendimiento

| Metrica | Conjunto | Resultado |
|---|---|---|
| CER | 2 paginas de desarrollo (152 lineas), decodificacion greedy | 0,0313 |
| WER | 2 paginas de desarrollo (152 lineas), decodificacion greedy | 0,1359 |
| Tokens de entrenamiento | Lineas transcritas | 153 lineas de 2 paginas |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 5.329.926 parametros en safetensors, los pesos ocupan aproximadamente 21 MB en fp32 (unos 5 MB en fp16); el consumo dominado por la VRAM sera el de las activaciones de las imagenes de linea, tipicamente por debajo de 1 GB incluso en lotes grandes.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el autor no especifica requisitos. Un modelo de este tamano puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc., y tambien en portatiles sin GPU dedicada.
- Opciones de despliegue: al ser un CRNN en safetensors, el despliegue requiere cargar los pesos en PyTorch (o convertirlos manualmente a ONNX/TorchScript); no se publican variantes GGUF ni configuraciones para llama.cpp, Ollama, vLLM o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible. No se reportan tiempos de inferencia en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparaciones con modelos similares en la informacion disponible. Como referencia estructural, la unica alternativa documentada es el checkpoint previo del mismo autor del que parte este *finetune*:

| Modelo | Parametros | Contexto / entrada | CER dev | Licencia |
|---|---|---|---|---|
| exp44-crnn-mishneh-ft-unlab-f2-seed43 (este modelo) | 5.329.926 | Imagen de linea (CRNN + CTC) | 0,0313 (2 paginas, 152 lineas) | MIT |
| exp44-crnn-mishneh-pre-unlab-f2-seed43 | no disponible | Imagen de linea (CRNN + CTC) | no disponible | MIT (segun repositorio del autor; no detallado) |

No se dispone de datos de otros lectores CRNN o transformer para escritura hebrea sefardi en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio fuerte: el modelo se ha entrenado y evaluado sobre un unico manuscrito (Mishneh Torah, British Library Or. 10037, siglo XV, escritura sefardi) y una unica semilla (43); no hay garantia de generalizacion a otras manos, epocas o tradiciones caligraficas hebreas.
- Evaluacion limitada: los resultados de CER y WER proceden de solo 2 paginas (152 lineas) de desarrollo, por lo que la varianza estadistica es alta y las metricas pueden no reflejar el rendimiento sobre un corpus completo.
- Riesgo de alucinacion en el sentido de sustitucion o insercion erronea de caracteres en el texto: como cualquier lector HTR, puede confundir grafias similares; no se publica analisis de errores.
- Sin datos sobre idiomas: la model card no declara oficialmente que idiomas soporta; todo apunta a texto hebreo, pero no se documenta cobertura de otros alfabetos ni de anotaciones diacriticas.
- Datos de entrenamiento no publicados: las imagenes de lineas y los conjuntos sinteticos no se distribuyen, lo que dificulta la reproduccion exacta del experimento.
- Licencia MIT en el modelo, pero las transcripciones de origen estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel (proyecto Ktiv): es necesario respetar esas condiciones en cualquier uso derivado de los materiales.
- No se publican instrucciones de uso, preprocesado de imagenes, resolucion esperada ni formato de salida; habria que inferirlos a partir de la arquitectura CRNN y del repositorio del autor.
- No es un modelo de proposito general: no debe utilizarse para generacion de texto, conversacion ni tareas fuera del reconocimiento de lineas manuscritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-unlab-f2-seed43
- Checkpoint previo: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-unlab-f2-seed43
- Repositorio de transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Manuscrito: Mishneh Torah, London, The British Library, Or. 10037 (proyecto Ktiv)
- Paper o blog adicional: no disponible
