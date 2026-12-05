# Masked-Diffusion-Project-26/mdm-sudoku-checkpoints

## Resumen
MDM Sudoku checkpoints es una coleccion de puntos de control de modelos de difusion enmascarada (masked diffusion models, MDM) entrenados sobre Sudoku, publicada por el grupo Masked-Diffusion-Project-26 como resultado de un proyecto de curso (CS2243). No es un modelo de lenguaje generalista: todos los pesos derivan del MDM de tipo GPT-2 de 6 millones de parametros del codebase `diffusion-vs-ar` de Ye et al., adaptado a la tarea de completar tableros de Sudoku mediante desenmascaramiento iterativo.

El interes del repositorio es experimental, no de producto. Explora dos preguntas de investigacion concretas: el orden de desenmascaramiento y la calibracion de confianza en modelos de difusion enmascarada. Incluye modelos base entrenados sobre dos datasets distintos (Ye et al. y Shah et al.), fine-tunes sobre puzzles ambiguos con diseno factorial 2x2 (datos mixtos frente a unicos, perdida focal frente a entropia cruzada) y una campana de auto-correccion que introduce digitos erroneos en las celdas visibles para que el modelo aprenda a dudar de sus propias asignaciones.

El repositorio pesa 14,9 GB y contiene multiples campanas con sus checkpoints, estados del entrenador y logs. La licencia es MIT y las etiquetas declaradas son masked-diffusion, sudoku y calibration. No se declaran idiomas soportados ni pipeline, lo cual es coherente con un artefacto de investigacion centrado en una tarea simbolica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion model (MDM) de tipo GPT-2, 6M parametros, segun el codebase `diffusion-vs-ar` de Ye et al. |
| Parametros totales | 6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la representacion del tablero de Sudoku) |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (tarea simbolica sobre Sudoku, no modelado de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `trainer_state.json` y `tokenizer_config.json` por checkpoint; algunos runs incluyen `optimizer.pt`, `scheduler.pt`, `rng_state.pth` y `training_args.bin` |

## Arquitectura y entrenamiento
La arquitectura es un transformer GPT-2 de 6M de parametros empleado como difusion enmascarada: en lugar de generar tokens de forma autorregresiva, el modelo parte de un tablero parcialmente enmascarado y predice las celdas ocultas de forma iterativa, refinando el estado a lo largo de pasos de desenmascaramiento. El entrenamiento se realiza sobre tableros de Sudoku tokenizados, con objetivos que dependen del regimen: puzzles unicos frente a puzzles subrestringidos con objetivos uniformes sobre los digitos validos.

El repositorio documenta tres campanas. La campana 01 entrena modelos base: `ye_mdm_tiny_seed42` sobre el Sudoku de Ye et al. (100k ejemplos de entrenamiento, checkpoint final en el paso 15.500), `kim_shah_mdm_tiny_seed42` sobre el dataset de 1,8M de puzzles de Shah et al. (checkpoint en el paso 204.000, usado como base de las campanas posteriores) y `kim_shah_halfA_mdm_tiny_seed42` sobre la mitad A de una particion disjunta del conjunto de Shah (paso 150.000). La campana 03 aplica fine-tunes de 20.000 pasos con un diseno factorial 2x2: datos mixtos (50% de puzzles subrestringidos con objetivos uniformes) frente a solo unicos, cruzado con perdida focal (la de Ye et al.) frente a entropia cruzada plana. La campana 06 anade fine-tunes de auto-correccion (20.000 pasos, misma configuracion que `ft_uniq_ce`) que corrompen digitos visibles con distintas probabilidades, usan pasos sin gradiente del propio modelo, rollouts del decodificador o perdidas sobre celdas visibles, con variantes de destilacion y profesor congelado. Las desviaciones respecto a los ajustes originales de los autores estan registradas en los `DEVIATIONS.md` de cada campana en el repositorio de codigo del proyecto.

Una advertencia relevante del autor: los modelos `kim_shah_*` son un reentrenamiento propio del setup de Kim et al. (2025), no pesos publicados por Kim et al., y se entrenaron durante 234.375 pasos frente a los aproximadamente 4,2M que reportan esos autores.

## Capacidades
- Resolucion de Sudoku mediante desenmascaramiento iterativo: dado un tablero parcial, predice las celdas ocultas a lo largo de varios pasos.
- Modelado de incertidumbre en puzzles subrestringidos: las variantes `mixed` aprenden objetivos uniformes sobre los digitos validos, lo que permite estudiar calibracion.
- Auto-correccion: las variantes de la campana 06 incorporan perdidas sobre celdas visibles para que el modelo aprenda a dudar de digitos ya comprometidos.
- Analisis de orden de desenmascaramiento: los checkpoints permiten comparar estrategias de orden y su efecto en la calidad final.
- No soporta tool calling, function calling, agentes, vision, audio ni generacion de texto libre; es un artefacto especifico de una tarea simbolica.
- Capacidades multilingues: no aplica.

## Casos de uso
- Investigacion sobre calibracion en modelos generativos: los checkpoints permiten medir la relacion entre confianza predicha y acierto en tableros subrestringidos, usando las variantes `ft_mixed_*` frente a `ft_uniq_*`.
- Estudio del orden de desenmascaramiento: comparar estrategias de desenmascaramiento sobre el mismo modelo base `kim_shah_mdm_tiny_seed42/checkpoint-204000` para aislar el efecto del orden.
- Reproducibilidad de experimentos docentes: el repositorio incluye logs, estados del entrenador y desviaciones documentadas, lo que facilita replicar las campanas en un curso o laboratorio.
- Auto-correccion y deteccion de errores: las variantes `ft_switch_ce`, `ft_own_ce` y `ft_roll_ce` sirven para estudiar como un modelo aprende a revisar celdas ya fijadas, un mecanismo trasladable a otros dominios de relleno estructurado.
- Destilacion y profesores congelados: `ft_self_ce` y `ft_selffrozen_ce` permiten analizar el efecto de etiquetas autodestiladas en un modelo pequeno de 6M de parametros.
- Docencia en modelos de difusion: al ser un modelo de 6M de parametros sobre una tarea acotada, es adecuado para practicas de entrenamiento, evaluacion y visualizacion de procesos de desenmascaramiento sin requerir hardware de gran escala.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB para un modelo de 6M de parametros en precision completa; no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con suficiente memoria para el framework, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga prevista es mediante `load_model(ckpt_dir)` del script `analysis/campaigns/01_sudoku_baselines/scripts/mdm.py` del repositorio del proyecto, que construye el modelo de Ye et al. y carga el `state_dict` de forma estricta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDM Sudoku checkpoints (este) | 6M | no disponible | Sudoku con difusion enmascarada | MIT | Hugging Face |
| MDM de Ye et al. (`diffusion-vs-ar`) | 6M | no disponible | Sudoku con difusion enmascarada | no disponible en la informacion | Codebase de referencia |
| Modelo de Kim et al. (2025) | no disponible | no disponible | Sudoku con difusion enmascarada | no disponible en la informacion | Pesos no publicados por los autores segun la model card |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta instrucciones en lenguaje natural.
- Dominio unico: solo Sudoku; cualquier uso fuera de esa tarea carece de sentido.
- Los modelos `kim_shah_*` son reentrenamientos propios con 234.375 pasos, muy por debajo de los aproximadamente 4,2M de Kim et al., por lo que no son comparables directamente con los resultados de ese paper.
- Riesgo de alucinacion: en el contexto de Sudoku, el modelo puede producir tableros con digitos invalidos o soluciones incorrectas, especialmente en puzzles subrestringidos.
- Sesgos: no se documentan sesgos sociales, pero el modelo hereda las limitaciones del dataset de entrenamiento (Ye et al. o Shah et al.) y de la representacion del tablero.
- Limitaciones de contexto o idioma: no se declaran idiomas ni ventana de contexto; la longitud efectiva depende de la tokenizacion del tablero.
- Licencia MIT: permite uso comercial, pero el artefacto no tiene aplicacion comercial directa mas alla de la investigacion.
- Caveat de produccion: los pesos se distribuyen como `pytorch_model.bin` sin versiones cuantizadas ni integracion con servidores de inferencia estandar; la carga requiere el codigo del proyecto y una carga estricta del `state_dict`.

## Enlaces
- Hugging Face: https://huggingface.co/Masked-Diffusion-Project-26/mdm-sudoku-checkpoints
- Codebase de referencia de Ye et al. (`diffusion-vs-ar`): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo del proyecto (scripts `mdm.py` y `DEVIATIONS.md`): no disponible como enlace directo en la informacion proporcionada
- Paper de Kim et al. (2025): no disponible como enlace directo en la informacion proporcionada
- Dataset de Shah et al.: no disponible como enlace directo en la informacion proporcionada
