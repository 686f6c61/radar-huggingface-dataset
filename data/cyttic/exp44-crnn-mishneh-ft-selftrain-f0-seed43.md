# cyttic/exp44-crnn-mishneh-ft-selftrain-f0-seed43

## Resumen
`exp44-crnn-mishneh-ft-selftrain-f0-seed43` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el usuario de Hugging Face `cyttic`. Se trata de una red neuronal convolucional recurrente (CRNN, convolution recurrente) con decodificacion CTC, afinada a partir de un modelo previo de la misma serie para leer lineas de un manuscrito hebreo sefardi del siglo XV: el *Mishneh Torah* conservado en la British Library con signatura Or. 10037.

El modelo se enmarca en un experimento sobre aprendizaje auto-supervisado con paginas no etiquetadas (metodo denominado "unlabelled-pages"), donde un primer modelo de dos paginas genera pseudoetiquetas que se usan para afinar el lector. En concreto esta corrida (`b_f0_ft_s43`) usa 154 lineas transcritas de dos paginas y 269 lineas adicionales etiquetadas por el modelo de dos paginas, con semilla 43 y fold 0.

Es relevante como ejemplo documentado de autoentrenamiento aplicado a HTR en un script historico poco representado, con transcripciones abiertas (HTR Winter School 2025) y metricas publicadas en el conjunto de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC |
| Parametros totales | 5.329.926 (segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre texto hebreo de un manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es una CRNN con cabecera de clasificacion CTC, el esquema clasico en reconocimiento de lineas manuscritas: capas convolucionales para extraer rasgos espaciales de la imagen de la linea, capas recurrentes para modelar la secuencia y decodificacion CTC para producir la transcripcion sin alineamiento caracter a caracter.

El entrenamiento parte del modelo `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43` (inicializacion desde preentrenamiento) y aplica un ajuste fino sobre 154 lineas transcritas manualmente de dos paginas del manuscrito, mas 269 lineas de otras paginas etiquetadas automaticamente por el modelo de dos paginas (pseudoetiquetado). La particion corresponde a la semilla 43 y el fold 0. El autor no detalla hiperparametros, funcion de perdida, composicion del conjunto sintetico ni el numero total de tokens o epocas.

## Capacidades
- Reconocimiento de lineas de texto manuscrito en escritura hebrea sefardi.
- Transcripcion caracter a caracter mediante decodificacion CTC.
- Lectura de lineas de un manuscrito concreto (*Mishneh Torah*, British Library Or. 10037).
- No se declaran capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling ni agentes.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso
- Transcripcion asistida de manuscritos hebreos medievales: el modelo toma la imagen de una linea y devuelve una transcripcion candidata que un paleografo revisa, reduciendo el trabajo manual en documentos sefardies.
- Generacion de pre-etiquetados para nuevos lotes: las predicciones del modelo pueden servir como punto de partida para anotadores humanos en proyectos de digitalizacion de colecciones hebraicas.
- Entrenamiento iterativo (self-training): las transcripciones generadas sobre paginas no etiquetadas alimentan un siguiente ciclo de ajuste fino, como muestra el propio experimento exp44.
- Investigacion en HTR de bajos recursos: banco de pruebas reproducible para comparar estrategias de pseudoetiquetado sobre un corpus pequeno (154+269 lineas).
- Evaluacion comparativa de modelos CRNN-CTC: permite contrastar semillas y folds frente a modelos de la misma familia usando CER y WER en el conjunto de desarrollo.
- Integracion en pipelines de humanidades digitales: el modelo puede invocarse via `transformers` o librerias de inferencia para procesar lotes de recortes de lineas e incorporar los resultados a bases de datos de transcripcion.

## Benchmarks y rendimiento
Unicos resultados publicados por el autor, sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (error de caracteres) | 0.0322 |
| WER (error de palabras) | 0.1481 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en precision completa, dado el tamano de 5,3 M de parametros (estimacion orientativa, no publicada).
- Cabe en cualquier GPU consumer (RTX 3090, RTX 4090, incluso GTX 1660) e incluso en CPU para lotes pequenos de imagnes de linea.
- Opciones de despliegue: `transformers` (pesos safetensors), `ONNX Runtime` tras conversion; vLLM, llama.cpp u Ollama no aplican a un modelo CRNN-CTC de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de modelos comparables con datos publicados de parametros, contexto, rendimiento y licencia en la misma tarea y script.

| Modelo | Parametros | Tarea | Licencia | Estado |
|---|---|---|---|---|
| exp44-crnn-mishneh-ft-selftrain-f0-seed43 | 5.329.926 | HTR hebreo sefardi (CRNN-CTC) | MIT | Disponible en HF |
| cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43 | No disponible | HTR hebreo sefardi (CRNN-CTC) | MIT | Disponible en HF (modelo base citado) |
| Otros modelos de HTR hebreo | No disponible | HTR hebreo | No disponible | No disponible |

## Limitaciones y advertencias
- Modelo muy especializado: entrenado y evaluado sobre un unico manuscrito (British Library Or. 10037) y una unica tradicion grafica; el rendimiento fuera de ese contexto no esta garantizado.
- Conjunto de desarrollo minusculo (152 lineas, dos paginas), relativamente cercano al material de entrenamiento, por lo que las metricas pueden ser optimistas.
- La licencia MIT cubre los pesos, pero las transcripciones de origen se publican bajo CC BY-SA 4.0 (HTR Winter School 2025) y las imagenes pertenecen a British Library / National Library of Israel (proyecto Ktiv); el uso comercial de las imagenes y de los datos de origen debe respetar esas condiciones.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir caracteres plausibles pero incorrectos en zonas danadas, borrosas o con tinta desvanecida.
- No hay informacion sobre sesgos, cobertura dialectal, robustez a variaciones de resolucion o a otros alfabetos (incluido hebreo cuadrado o cursi moderno).
- Se advierte de que el metodo de autoentrenamiento con pseudoetiquetas puede amplificar errores sistematicos del modelo generador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-selftrain-f0-seed43
- Modelo base citado: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed43
- Transcripciones (HTR Winter School 2025, grupo hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes de la British Library / National Library of Israel): no disponible en la informacion proporcionada
- Manuscrito de referencia: *Mishneh Torah*, Londres, British Library, Or. 10037 (15th c., escritura sefardi)
