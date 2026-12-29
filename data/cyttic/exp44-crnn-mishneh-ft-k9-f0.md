# cyttic/exp44-crnn-mishneh-ft-k9-f0

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k9-f0` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, especializado en escritura hebrea sefardi del siglo XV. Lo publica el usuario `cyttic` en Hugging Face y corresponde al ajuste fino (`k9`, `f0`, semilla 42) del modelo previo `cyttic/exp44-crnn-mishneh-pre-k9-f0`, dentro del experimento `exp44` sobre el metodo de paginas sin etiquetar.

El objetivo concreto es transcribir lineas manuscritas del *Mishneh Torah* conservado en la British Library (ms. Or. 10037). El entrenamiento se ha realizado con 693 lineas transcritas procedentes de 9 paginas, y la evaluacion sobre 2 paginas de desarrollo (152 lineas, decodificacion voraz o *greedy*) reporta un CER de 0,0288 y un WER de 0,1281.

Su relevancia es acotada pero tecnica: demuestra la viabilidad del metodo de entrenamiento con paginas sin etiquetar aplicado a un dominio de bajo recurso como el hebreo manuscrito historico, con un modelo pequeno (5.329.926 parametros) y licencia MIT. No es un modelo de proposito general ni un LLM: no genera texto libre, no razona ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre imagenes de linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo manuscrito (sefardi, siglo XV); no se declaran otros idiomas en los metadatos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: un extractor de caracteristicas convolucional procesa la imagen de una linea manuscrita, una capa recurrente modela la secuencia resultante y la cabeza CTC alinea la salida con la transcripcion sin necesidad de segmentacion a nivel de caracter. El modelo tiene 5.329.926 parametros y se distribuye en formato safetensors.

El ajuste fino parte de `cyttic/exp44-crnn-mishneh-pre-k9-f0` y emplea 693 lineas transcritas de 9 paginas del manuscrito Or. 10037 (British Library, Londres, siglo XV, escritura sefardi). Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025, liderado por Bianca Plattner (repositorio `HTR-School-Vienna/2025-hebrew`, licencia CC BY-SA 4.0), y las imagenes del proyecto "Ktiv" de la British Library y la National Library of Israel. La model card indica que las imagenes de linea y los conjuntos sinteticos no se publican. No se documenta el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO, ya que no son aplicables a este tipo de modelo supervisado con CTC.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de linea en escritura hebrea sefardi historica.
- Transcripcion linea a linea mediante decodificacion CTC (voraz o *greedy* en la evaluacion reportada).
- Ajuste especifico al dominio del *Mishneh Torah*, manuscrito Or. 10037.
- No soporta generacion de texto libre ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No declara capacidades multilingues fuera del hebreo manuscrito de este corpus.
- No dispone de modo thinking, vision general ni audio.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: transcribir lineas segmentadas de codices sefardies para construir ediciones digitales consultables, aprovechando que el modelo esta ajustado al estilo grafico del siglo XV.
- Investigacion en HTR de bajo recurso: servir como punto de partida (*baseline*) para experimentos de ajuste fino con pocas lineas etiquetadas (693 en este caso), util para validar metodologias de paginas sin etiquetar.
- Reproduccion de resultados academicos: el modelo permite replicar la evaluacion reportada (CER 0,0288; WER 0,1281 sobre 152 lineas de desarrollo) y comparar con variantes del experimento `exp44`.
- Apoyo a proyectos de humanidades digitales: generar transcripciones preliminares que despues revisan paleografos, reduciendo el tiempo de tecleo manual en corpus de hebreo sefardi.
- Construccion de corpus de entrenamiento: usar las transcripciones del modelo como etiquetas debiles para ampliar conjuntos de datos de HTR hebreo antes de una revision humana.
- Integracion en pipelines de procesamiento documental de archivo: combinar segmentacion de lineas con la inferencia del CRNN para procesar lotes de imagenes de la British Library o la National Library of Israel.
- Estudio comparativo de arquitecturas CRNN frente a modelos transformer de HTR en dominios historicos con datos escasos.

## Benchmarks y rendimiento

Unica metrica publicada en la informacion disponible:

| Conjunto | Lineas | Decodificacion | CER | WER |
|---|---|---|---|---|
| Desarrollo (2 paginas) | 152 | greedy | 0,0288 | 0,1281 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible; no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 millones de parametros, el modelo cabe holgadamente en cualquier GPU consumer (incluso integradas) y en CPU.
- GPU recomendadas: no disponibles; cualquier GPU con al menos unos pocos cientos de MB de memoria libre es suficiente.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: no se documentan en la model card (no se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un CRNN de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-ft-k9-f0 | 5.329.926 | no aplica | CER 0,0288 / WER 0,1281 (152 lineas) | MIT | Hugging Face |
| cyttic/exp44-crnn-mishneh-pre-k9-f0 | no disponible | no aplica | no disponible | no disponible | Hugging Face (modelo base citado) |
| Modelos HTR genericos de hebreo | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada datos suficientes de otros modelos HTR de hebreo historico para establecer una comparativa cuantitativa; la unica referencia directa es el modelo base del que parte el ajuste fino.

## Limitaciones y advertencias

- Dominio muy restringido: ajustado a 9 paginas y 693 lineas del manuscrito Or. 10037; su rendimiento fuera de esa escritura, epoca o mano no esta documentado.
- Las imagenes de linea y los conjuntos sinteticos no se publican, por lo que la inferencia completa sobre nuevas imagenes requiere segmentacion previa propia.
- Riesgo de alucinacion en el sentido de inserciones, sustituciones y omisiones propias de la decodificacion CTC; el WER (0,1281) es notablemente superior al CER (0,0288), lo que indica errores a nivel de palabra que requieren revision humana.
- Licencia MIT para el modelo, pero las transcripciones de origen estan bajo CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel, con las condiciones de uso de dichas instituciones y del proyecto Ktiv.
- El modelo no declara idiomas soportados en los metadatos; no debe asumirse soporte para otros idiomas ni para hebreo manuscrito moderno.
- No es un modelo de lenguaje: no admite prompts, no genera texto libre y no ofrece tool calling ni razonamiento.
- El repositorio tiene 0 descargas y se creo el 29 de diciembre de 2026; es un artefacto de investigacion sin validacion externa.
- La model card menciona "etiquetas think" solo en la instruccion de redaccion de esta ficha, no en la documentacion del propio modelo; en la card no aparece modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k9-f0
- Modelo base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k9-f0
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes: proyecto "Ktiv", The British Library / The National Library of Israel (no se proporciona URL directa en la informacion disponible)
- Paper, blog o demo: no disponibles
