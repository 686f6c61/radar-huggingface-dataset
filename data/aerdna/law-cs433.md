# aerdna/LAW-cs433

## Resumen

LAW (Loopholing All the Way) es un modelo de lenguaje de difusion continua desarrollado por el autor `aerdna` en el contexto del curso CS-433. Se trata de un trabajo de investigacion centrado en el razonamiento sobre tareas estructuradas y restringidas: Sudoku de dificultad alta y laberintos de 20x20. El modelo no es un LLM de proposito general, sino una implementacion de referencia con checkpoints entrenados para validar una receta concreta de difusion discreta sobre embeddings.

La innovacion principal reside en el bucle de denoising: en cada paso se realimenta el embedding esperado de la prediccion del paso anterior, en lugar de muestrear un token discreto. El repositorio incluye tres semillas de entrenamiento para Sudoku-hard (configuracion `tiny-loop`: 8 bloques DiT, anchura 512, longitud de secuencia 180) y cuatro checkpoints para Maze-Hard de 20x20 (configuracion `maze-loop`: 8 bloques DiT, anchura 256, unos 8M de parametros, longitud de secuencia 800).

Es relevante ahora como material reproducible para investigadores que trabajan en modelos de difusion para lenguaje y en razonamiento simbolico con restricciones duras. No esta pensado para uso en produccion ni para tareas de lenguaje abierto: su valor es experimental y academico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion continua (DiT, 8 bloques); bucle de denoising con realimentacion del embedding esperado |
| Parametros totales | Sudoku (`tiny-loop`): no disponible; Maze (`maze-loop`): aproximadamente 8M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 180 tokens (Sudoku); 800 tokens (Maze 20x20) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch Lightning en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural; opera sobre tokens de Sudoku y laberintos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch Lightning (`.ckpt`) con estado del optimizador y pesos EMA; configuracion Hydra en YAML |

## Arquitectura y entrenamiento

LAW es un modelo de difusion continua para lenguaje. La arquitectura subyacente es un transformer DiT de 8 bloques. En cada paso del bucle de denoising, el modelo recibe como entrada el embedding esperado de la prediccion del paso anterior (en lugar de un token muestreado), lo que constituye el mecanismo central de la propuesta. El entrenamiento usa perdida de entropia cruzada en la configuracion de Sudoku y perdida ELBO en la de laberintos.

Para Sudoku-hard se emplea la configuracion `tiny-loop` (anchura 512, longitud de secuencia 180), con `algo=law`, objetivo de ultimo paso, stop-gradient entre pasadas, avance temporal entre pasadas (dt = 1/180), regularizacion de temperatura de carry rho = 2, batch de 256 y 15.385 pasos. Para Maze-Hard 20x20 se usa `maze-loop` (anchura 256, unos 8M de parametros, longitud 800), con perdida ELBO, M = 2 pasadas con p = (0.25, 0.75), dt = 0.00125, batch 256 y 80.000 pasos. Los datos de laberinto provienen de la receta Maze-Hard de HRM (1.000 laberintos de entrenamiento y 1.000 de validacion). No se documenta uso de RLHF ni DPO.

## Capacidades

- Resolucion de Sudoku de dificultad alta mediante difusion iterativa (180 pasos de funcion de evaluacion, NFE).
- Resolucion de laberintos 20x20 generando caminos, incluida la produccion de caminos minimos validos.
- Razonamiento con restricciones duras: el bucle de denoising permite corregir progresivamente asignaciones invalidas.
- Generacion con multiples semillas de muestreo: la evaluacion de Sudoku promedia 8 semillas de muestreo por puzle.
- Reproducibilidad experimental: cada checkpoint incluye configuracion Hydra y, en el caso de laberintos, salida de evaluacion con generaciones por instancia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM conversacionales.
- No tiene capacidades multilingues ni de vision, audio o modalities de lenguaje natural.
- No dispone de modo de pensamiento explicito mas alla del bucle de difusion.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: el repositorio sirve como implementacion de referencia reproducible de la receta LAW, con tres semillas para medir varianza entre entrenamientos.
- Estudio de razonamiento simbolico con restricciones: el Sudoku-hard es un banco de pruebas controlado para evaluar como un modelo de difusion corrige estados invalidos paso a paso.
- Evaluacion de planificacion en grafos: los laberintos 20x20 permiten medir la tasa de caminos minimos validos (hasta 88,2 % con la variante sin regularizacion) frente a caminos etiquetados exactos.
- Reproduccion de resultados academicos: los checkpoints finales (`81-15385.ckpt` y `19999-80000.ckpt`) junto con `config.yaml` y `overrides.yaml` permiten replicar las cifras publicadas.
- Comparacion de objetivos de entrenamiento: la presencia de variantes con y sin regularizacion de temperatura de carry (rho = 2 frente a ninguna) facilita estudios ablativos sobre estabilidad del muestreo.
- Docencia y cursos de generacion: el tamano reducido (unos 8M de parametros en Maze) permite ejecutar experimentos en hardware modesto y analizar el bucle de denoising con trazabilidad completa.
- Analisis de sensibilidad a semillas: las tres semillas de Sudoku (95,7 %, 95,9 %, 94,4 %) permiten estudiar la varianza del entrenamiento en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados reportados en la model card.

Sudoku-hard (2.000 puzles de validacion, 180 NFE, T = 1, 8 semillas de muestreo):

| Checkpoint | Semilla | Precision |
|---|---|---|
| `seed1/` | 1 | 95,7 % |
| `seed2/` | 2 | 95,9 % |
| `seed3/` | 3 | 94,4 % |
| Media | - | 95,3 % |

La model card indica que el articulo reporta 96,5 % para esta configuracion, por encima de la media de los checkpoints publicados.

Maze-Hard 20x20 (1.000 laberintos de validacion, 800 pasos, T = 1, una muestra por laberinto):

| Checkpoint | Regularizacion | Semilla | Camino etiquetado exacto | Camino minimo valido |
|---|---|---|---|---|
| `maze/rho2-seed1/` | rho = 2 | 1 | 79,9 % | 87,3 % |
| `maze/rho2-seed2/` | rho = 2 | 2 | 77,9 % | 85,8 % |
| `maze/rho2-seed3/` | rho = 2 | 3 | 76,7 % | 84,5 % |
| `maze/noreg-seed1/` | ninguna | 1 | 81,1 % | 88,2 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint de Maze ronda los 8M de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer; el checkpoint de Sudoku es de mayor anchura (512) pero de dimensiones modestas.
- GPU recomendadas: cualquier GPU con soporte CUDA suficiente para PyTorch; una RTX 3060 o superior es mas que suficiente para los checkpoints de Maze. Para Sudoku, una RTX 4090 o A100 no aportan ventaja practica por el tamano reducido.
- Cabe en GPU consumer: si, en todas las variantes publicadas.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El unico camino documentado es cargar los checkpoints con PyTorch Lightning y el codigo del repositorio (`algo.LAW.load_from_checkpoint`), con configuracion Hydra.
- Latencia y throughput: no disponibles. La evaluacion de Sudoku usa 180 NFE por puzle y la de laberintos 800 pasos, lo que implica cientos de pasadas por instancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAW (este modelo) | ~8M (Maze); no disponible (Sudoku) | 180 / 800 tokens | Sudoku-hard y Maze 20x20 | Apache 2.0 | Hugging Face, checkpoints PyTorch |
| HRM (Hierarchical Reasoning Model) | no disponible en la informacion | no disponible | Maze-Hard 20x20 (receta de datos citada) | no disponible | no disponible |
| Modelos de difusion para lenguaje de proposito general | no disponible | no disponible | Generacion de texto | variable | variable |

No se dispone de datos comparativos de rendimiento frente a HRM ni frente a otros modelos de difusion en la informacion proporcionada. La unica referencia directa es que la receta de datos de Maze-Hard proviene de HRM.

## Limitaciones y advertencias

- Modelo de investigacion: no es un LLM de proposito general; no genera lenguaje natural ni mantiene conversaciones.
- Dominio restringido: solo Sudoku y laberintos 20x20. Fuera de esas tareas no hay garantia de comportamiento util.
- Varianza entre semillas: en Sudoku, la precision oscila entre 94,4 % y 95,9 %; en Maze, entre 76,7 % y 81,1 % en camino etiquetado exacto, lo que indica sensibilidad al entrenamiento.
- Brecha con el articulo: la media de los checkpoints de Sudoku (95,3 %) queda por debajo del 96,5 % reportado en el paper, por lo que la reproducibilidad no es exacta.
- Ambiguedad en la metrica de laberintos: el camino etiquetado es solo uno de los caminos minimos posibles; la metrica de camino minimo valido es mas representativa del rendimiento real.
- Sin datos de sesgo ni de alucinacion en lenguaje natural, porque el modelo no opera en ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de aplicacion comercial directa fuera de la investigacion.
- Sin soporte de herramientas de despliegue estandar (vLLM, llama.cpp, Ollama, TGI): la integracion requiere el codigo del repositorio y PyTorch Lightning.
- Idiomas no aplicables: no se documenta ningun soporte linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerdna/LAW-cs433
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo o demos.
