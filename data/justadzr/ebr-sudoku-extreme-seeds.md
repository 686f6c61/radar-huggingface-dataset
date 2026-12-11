# justadzr/ebr-sudoku-extreme-seeds

## Resumen

EBR Sudoku-Extreme Seeds es una coleccion de checkpoints de entrenamiento del modelo Energy-Based Reasoner (EBR), publicada por el usuario justadzr. No se trata de un modelo de lenguaje generativo, sino de un artefacto de investigacion: tres ejecuciones de entrenamiento (semillas 2077, 2177 y 2277) del codigo de los autores originales de EBR, aplicado a la receta de Sudoku del paper arXiv 2611.08977 (Chen, Gladstone, Li, Ji, Du). Cada semilla se entreno durante 60.000 pasos y se guardaron estados cada 5.000 pasos.

El proposito del repositorio es reproducir y auditar la variabilidad entre semillas de un modelo de razonamiento basado en energia aplicado a Sudoku-Extreme, un benchmark de sudoku de dificultad extrema. El autor declara explicitamente que estos checkpoints no son los publicados por los autores originales (wxingxu/ebr), sino replicas propias entrenadas con su codigo y configuracion. Es, por tanto, material de investigacion reproducible mas que un modelo listo para produccion.

La relevancia actual reside en el interes creciente por modelos de razonamiento iterativo (looped reasoning) y por enfoques alternativos a los transformers autoregresivos puros, como los razonadores basados en energia. El repositorio ocupa 3,1 GB y contiene estados de entrenamiento en formato .pth de PyTorch, no pesos en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Energy-Based Reasoner (EBR), razonamiento iterativo basado en energia segun arXiv 2611.08977 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen estados de entrenamiento .pth, no pesos cuantizados) |
| Idiomas soportados | no disponible (tarea de Sudoku, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | .pth (estados de entrenamiento de PyTorch), con SHA256SUMS y all_config.yaml |
| Tamano del repositorio | 3,1 GB |
| Semillas de entrenamiento | 2077, 2177, 2277 |
| Pasos de entrenamiento | 60.000 por semilla, checkpoints cada 5.000 pasos (12 estados por semilla) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Energy-Based Reasoner descrita en arXiv 2611.08977, un enfoque de razonamiento iterativo que, en lugar de generar una solucion token a token, define una funcion de energia sobre estados candidatos y optimiza la solucion mediante descenso iterativo. El autor entreno con el codigo oficial de los autores (`wwillchen/ebr` en el commit aaeddf7) y la receta `config/train/sudoku.yaml`, durante 60.000 pasos por semilla, con tres semillas distintas (2077, 2177, 2277).

Cada carpeta de semilla contiene 12 estados de entrenamiento (`train_state_step<N>.pth`, cada 5.000 pasos hasta 60.000), el fichero `all_config.yaml` con la configuracion del modelo y `run_record/all_config.yaml` con la configuracion del trabajo de entrenamiento. El repositorio incluye `SHA256SUMS` con el hash de cada checkpoint para verificar integridad. No se detalla en la informacion disponible la composicion del dataset de entrenamiento mas alla de la receta de Sudoku, ni si hubo fases de RLHF o DPO (no aplicables a esta tarea).

## Capacidades

- Resolucion de sudokus de dificultad extrema mediante razonamiento iterativo basado en energia.
- Generacion de multiples muestras por problema (protocolo de 8 muestras y 64 segmentos) para estimar pass@1.
- Entrenamiento reproducible: los estados intermedios permiten analizar la evolucion del aprendizaje cada 5.000 pasos.
- Comparacion entre semillas para estudiar varianza de entrenamiento en modelos de razonamiento.
- No dispone de generacion de texto, codigo, matematicas generales, vision, audio, tool calling ni capacidades multilingues, segun la informacion disponible.
- No se documenta soporte de agentes ni modos de pensamiento explicitos.

## Casos de uso

- Investigacion en razonamiento iterativo: usar los checkpoints para reproducir los resultados del paper y estudiar como evoluciona la precision a lo largo de los 60.000 pasos en cada semilla.
- Analisis de varianza entre semillas: comparar los tres entrenamientos para cuantificar la sensibilidad del entrenamiento EBR a la inicializacion aleatoria, con diferencias observadas de hasta 0,7 puntos porcentuales en pass@1.
- Auditoria de reproducibilidad: verificar los hashes SHA256SUMS y reentrenar con la configuracion incluida para validar la receta del paper.
- Estudio de tecnicas de steering basadas en memoria: el paper asociado propone "Memory-Based Steering"; estos checkpoints sirven como base para experimentar con variantes de esa tecnica.
- Docencia y divulgacion: ilustrar como se comporta un razonador basado en energia frente a un transformer autoregresivo en una tarea con solucion verificable.
- Benchmarking de metodos alternativos: usar el protocolo de 8 muestras y 64 segmentos como referencia para comparar nuevos algoritmos de razonamiento en Sudoku-Extreme.
- Analisis de curvas de aprendizaje: los 12 estados por semilla permiten trazar la curva de precision frente a pasos de entrenamiento sin reentrenar.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del protocolo de los autores (8 muestras, 64 segmentos, validacion10k pass@1 en el segmento 64):

| Modelo / semilla | pass@1 (validacion10k, segmento 64) |
|---|---|
| EBR semilla 2077 | 99,24 % |
| EBR semilla 2177 | 99,12 % |
| EBR semilla 2277 | 98,54 % |
| Checkpoint oficial de los autores (wxingxu/ebr) | 99,51 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), lo cual es esperable dado que el modelo esta especializado en Sudoku y no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio distribuye estados de entrenamiento .pth, no pesos de inferencia optimizados.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento se realizo con el codigo oficial de los autores, cuyos requisitos no se detallan en la model card.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio (3,1 GB) sugiere que un unico checkpoint podria caber en GPUs de consumo, pero no se especifica el tamano por checkpoint ni la VRAM necesaria.
- Opciones de despliegue: el formato .pth requiere cargar los estados con PyTorch y el codigo de `wwillchen/ebr`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | pass@1 (Sudoku-Extreme) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EBR Sudoku-Extreme Seeds (este repo) | Razonador basado en energia, 3 semillas | no disponible | no disponible | 98,54-99,24 % | MIT | Hugging Face (justadzr) |
| EBR checkpoint oficial (wxingxu/ebr) | Razonador basado en energia | no disponible | no disponible | 99,51 % | no disponible en la informacion | Hugging Face (wxingxu) |
| Modelos de lenguaje general con razonamiento (p. ej. familias tipo Qwen o Llama) | Transformer autoregresivo | variable | variable | no disponible para Sudoku-Extreme en esta informacion | variable | amplia |

La comparacion con modelos de lenguaje general no es directa: EBR esta especializado en una tarea de satisfaccion de restricciones y no compite en generacion de texto. No se dispone de datos de benchmarks comparables de otros razonadores especializados en Sudoku en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo resuelve Sudoku; no sirve para generacion de texto, codigo ni tareas generales.
- No son los checkpoints oficiales de los autores: el propio autor advierte que se entrenaron con su codigo y receta, y que el checkpoint de referencia es wxingxu/ebr.
- Diferencia de rendimiento respecto al oficial: la mejor semilla alcanza 99,24 % frente al 99,51 % del checkpoint oficial, una brecha de 0,27 puntos porcentuales.
- Varianza entre semillas: la semilla 2277 rinde 0,7 puntos porcentuales por debajo de la 2077, lo que indica sensibilidad al entrenamiento.
- Formato no listo para produccion: los .pth son estados de entrenamiento, no pesos de inferencia empaquetados; requieren el codigo de `wwillchen/ebr` para su uso.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma: no aplica en el sentido habitual, pero tampoco se documenta nada al respecto.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar la licencia del codigo y del paper originales de EBR antes de explotar los checkpoints en productos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente de estos pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/justadzr/ebr-sudoku-extreme-seeds
- Checkpoint oficial de los autores: https://huggingface.co/wxingxu/ebr
- Codigo de los autores: https://github.com/wwillchen/ebr (commit aaeddf7)
- Paper de referencia: arXiv 2611.08977, "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering" (Chen, Gladstone, Li, Ji, Du)
- Paper original de Energy-Based Reasoners: arXiv 2611.08977 (referenciado en la model card)
