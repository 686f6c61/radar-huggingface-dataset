# cyttic/exp44-crnn-mishneh-ft-k2-f0-seed44

## Resumen

`cyttic/exp44-crnn-mishneh-ft-k2-f0-seed44` es un modelo de reconocimiento optico de escritura manuscrita (HTR) basado en una red recurrente convolucional (CRNN) con decodificacion CTC, desarrollado por el usuario cyttic en el marco del experimento exp44 sobre el metodo de paginas sin etiquetar. Se trata de un ajuste fino (finetune) a partir del checkpoint `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44`, ejecutado con semilla 44 y fold 0.

El modelo esta especializado en la lectura de lineas de la obra *Mishneh Torah* conservada en la British Library (Londres, Or. 10037), un manuscrito hebreo sefardi del siglo XV. El entrenamiento empleo 154 lineas transcritas de 2 paginas, y el checkpoint reporta sobre el conjunto de desarrollo (2 paginas, 152 lineas, decodificacion greedy) un CER de 0,0383 y un WER de 0,1740.

Su relevancia es acotada pero tecnica: ilustra hasta donde se puede llevar una CRNN-CTC de 5,3 millones de parametros en transcripcion de manuscritos historicos con muy pocos datos etiquetados, en el contexto del HTR Winter School 2025 (grupo de hebreo, coordinado por Bianca Plattner). No es un modelo de proposito general, sino un artefacto de investigacion reutilizable para experimentos de HTR con alfabeto hebreo y script sefardi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC (red convolucional recurrente) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada de imagen de linea) |
| Tipos de cuantizacion | no disponible documentada; pesos en safetensors |
| Idiomas soportados | no disponible declarado; contenido en hebreo (escritura sefardi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para HTR: una pila de capas convolucionales extrae caracteristicas de la imagen de la linea manuscrita, que se secuencian y pasan por capas recurrentes; la salida se alinea con la transcripcion mediante una funcion de perdida CTC, lo que evita la necesidad de alineacion a nivel de caracter. No se dispone de detalles de profundidad, tipo de capa recurrente (LSTM/GRU), canales ni resolucion de entrada en la informacion proporcionada.

El entrenamiento se enmarca en el experimento exp44, que evalua un metodo de paginas sin etiquetar en un segundo manuscrito. El checkpoint espercifico corresponde a la ejecucion `a_f0_ft_s44`: un ajuste fino con seed 44 y fold 0 desde el modelo `cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44`. Los datos etiquetados son 154 lineas transcritas procedentes de 2 paginas del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV, script sefardi). Las transcripciones proceden del HTR Winter School 2025, grupo de hebreo, bajo licencia CC BY-SA 4.0, y las imagenes de la British Library / National Library of Israel (proyecto Ktiv). No consta el uso de RLHF, DPO ni datos sinteticos en este checkpoint concreto.

## Capacidades

- Transcripcion de lineas de manuscrito hebreo en script sefardi a texto Unicode/secuencia de caracteres.
- Reconocimiento con alineacion CTC, sin requerir alineacion previa a nivel de caracter.
- Aprendizaje con muy pocos datos etiquetados (154 lineas) mediante ajuste fino desde un modelo base.
- Salida con metricas de evaluacion CER y WER sobre paginas de desarrollo.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision general ni tool calling.
- No consta modo thinking ni etiquetas think en la model card.
- Multilingue: no disponible; el entrenamiento es exclusivamente hebreo.

## Casos de uso

- Reconocimiento de lineas en el proyecto de la *Mishneh Torah* (Or. 10037) de la British Library: el modelo esta ajustado a esa escritura sefardi y produce transcripciones con CER 0,0383 sobre las paginas de desarrollo, suficiente para indexacion y busqueda.
- Investigacion en HTR con pocos datos etiquetados: sirve como punto de partida para estudiar tecnicas de aprendizaje semi-supervisado con paginas sin etiquetar (metodo exp44), reutilizando el modelo base `pre-k2-f0-seed44`.
- Experimentos de comparacion entre folds y semillas: el nombre indica seed 44 y fold 0, lo que permite reproducir y comparar variabilidad de entrenamiento frente a otros folds/seeds del mismo experimento.
- Linea de base (baseline) reproducible: con licencia MIT y pesos en safetensors, es reutilizable para publicar resultados de referencia en reconocimiento de escritura hebrea.
- Integracion en pipelines de transcripcion de colecciones Ktiv de la BNI que compartan script sefardi similar al manuscrito de entrenamiento.
- Evaluacion de la transferencia de un modelo preentrenado (pre-k2) a un segundo manuscrito no visto, mediante finetune con 154 lineas etiquetadas.

## Benchmarks y rendimiento

Resultados disponibles unicamente sobre el conjunto de desarrollo del autor (2 paginas, 152 lineas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (greedy) | 0,0383 |
| WER (greedy) | 0,1740 |
| Conjunto | 2 paginas, 152 lineas de desarrollo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es de lenguaje general.

## Requisitos de hardware

- VRAM en inferencia: no disponible de forma oficial; con 5,3 millones de parametros el modelo cabe holgadamente en CPU y en cualquier GPU consumer (estimacion: pocos cientos de MB incluyendo buffers de activacion).
- GPU recomendadas: no aplica de forma estricta; cualquier GPU NVIDIA con CUDA (por ejemplo RTX 3060, RTX 4090) o incluso CPU es viable para inferencia linea a linea.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual; tambien en CPU.
- Opciones de despliegue: no se documenta ningun framework; al publicarse en safetensors, requiere el codigo de inferencia del proyecto CRNN-CTC del autor (no incluido en el repo). No consta soporte directo para vLLM, llama.cpp, Ollama ni TGI (no aplican a CRNN).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han documentado modelos comparables de CRNN-CTC para hebreo sefardi en la informacion proporcionada, mas alla de los checkpoints del mismo proyecto (`cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44` y variantes exp44).

| Modelo | Parametros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp44-crnn-mishneh-ft-k2-f0-seed44 | 5.329.926 | no aplica | 0,0383 / 0,1740 (dev) | MIT | Hugging Face |
| exp44-crnn-mishneh-pre-k2-f0-seed44 | no disponible | no aplica | no disponible | no disponible | Hugging Face (mencionado) |
| Otros modelos HTR hebreo | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estrecha: entrenado sobre 2 paginas y 154 lineas de un unico manuscrito; no se espera buena generalizacion a otras manos, epocas ni scripts hebraicos distintos.
- Riesgo de sobreajuste: el conjunto de desarrollo (2 paginas, 152 lineas) es minimo, por lo que las metricas pueden no reflejar el rendimiento en paginas nuevas de la misma obra.
- Alucinacion en HTR: las CRNN-CTC no generan texto libre, pero si pueden producir transcripciones incorrectas o caracteres espurios en zonas danadas, borrosas o con anotaciones.
- Sesgos: dependientes de la muestra (sefardi, siglo XV, Or. 10037); no se documentan analisis de sesgo por caracter o variante ortografica.
- Restricciones de licencia: el modelo es MIT, pero las transcripciones de origen son CC BY-SA 4.0 y las imagenes son de la British Library / National Library of Israel (proyecto Ktiv); su reutilizacion de imagenes y transcripciones debe respetar esas condiciones.
- En produccion: no se proporciona codigo de inferencia ni tokenizador/alfabeto; el despliegue exige recuperar el pipeline del proyecto y verificar el mapeo de caracteres.
- No sirve para tareas de NLP generativo ni tool calling; su uso es exclusivamente de vision/HTR.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f0-seed44
- Modelo base: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f0-seed44
- Transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Imagenes: proyecto Ktiv (The British Library / The National Library of Israel) - no disponible enlace directo en la informacion proporcionada
