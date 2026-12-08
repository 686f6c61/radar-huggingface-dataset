# avnishs17/Qwen3-1.7B-Sudoku-SFT-GRPO

## Resumen

Qwen3-1.7B-Sudoku-SFT-GRPO es un ajuste fino del modelo Qwen3 de 1.700 millones de parametros, especializado en la resolucion de sudokus. Lo desarrolla el usuario avnishs17 y se construye en dos fases: primero un ajuste supervisado (SFT) sobre el modelo base Qwen3-1.7B, y despues un entrenamiento con GRPO (Group Relative Policy Optimization), la tecnica de aprendizaje por refuerzo introducida en DeepSeekMath para mejorar el razonamiento matematico en modelos de lenguaje abiertos.

El modelo hereda la arquitectura transformer densa de la familia Qwen3 y se distribuye en formato safetensors dentro de la libreria transformers, con un total de 1.720.574.976 parametros. Su proposito es acotado: demostrar que el refinamiento con RL sobre una tarea de razonamiento estructurado (resolver rejillas de sudoku) mejora la consistencia de las respuestas frente al ajuste supervisado puro.

Es relevante como caso de estudio tecnico del pipeline SFT + GRPO aplicado a un modelo pequeno, no como modelo de proposito general. La model card es minima y no documenta composicion del dataset, hiperparametros de entrenamiento ni resultados de evaluacion. A fecha de la informacion disponible no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo no incluye variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card incluye un campo "licence: license" sin contenido) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 10,3 GB |
| Modelo base | avnishs17/Qwen3-1.7B-Sudoku-SFT (a su vez derivado de Qwen3-1.7B) |
| Libreria | transformers |
| Metodo de entrenamiento | GRPO con TRL 1.19.0 |
| Version de transformers | 5.26.0 |
| Version de PyTorch | 2.13.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atencion causal estandar y mecanismos de razonamiento de la familia Qwen3. Sobre esa base se aplico primero un ajuste supervisado (SFT) para ensenar el formato de resolucion de sudokus, dando lugar a avnishs17/Qwen3-1.7B-Sudoku-SFT. Despues, ese checkpoint se refino con GRPO mediante la libreria TRL.

GRPO elimina el modelo critico separado del PPO clasico: en su lugar, genera un grupo de respuestas por prompt y estima la ventaja de cada una normalizando las recompensas dentro del grupo. Esto reduce el coste de memoria del entrenamiento y es especialmente util cuando existe una funcion de recompensa verificable, como la validez de una rejilla de sudoku resuelta. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, la funcion de recompensa concreta ni los hiperparametros (tamano de grupo, tasa de aprendizaje, numero de pasos). Tampoco se documenta si hubo etapas adicionales de alineacion como DPO o RLHF.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation con mensajes con rol de usuario).
- Resolucion de sudokus y, por extension, razonamiento sobre restricciones: el ajuste SFT + GRPO esta orientado a esta tarea.
- Razonamiento paso a paso en tareas estructuradas, potenciado por el entrenamiento con GRPO.
- Herencia de las capacidades generales de Qwen3-1.7B (generacion, codigo basico, matematicas elementales), aunque el ajuste fino puede haber degradado parcialmente el rendimiento general.
- Soporte de tool calling: no documentado en la model card; no se puede confirmar.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking explicito): no documentadas.

## Casos de uso

- Validacion de pipelines de RL para tareas verificables: el modelo sirve como referencia para comprobar que un flujo SFT + GRPO con TRL produce mejoras medibles en una tarea con recompensa objetiva, como resolver sudokus correctamente.
- Generacion y comprobacion de soluciones de sudoku en herramientas educativas: se puede integrar en una aplicacion que reciba una rejilla parcial y devuelva la solucion, usando el modelo como generador y un validador externo como filtro.
- Investigacion sobre razonamiento con recompensas verificables: util para experimentar con funciones de recompensa, tamanos de grupo en GRPO y comparativas frente al checkpoint SFT.
- Prototipado de asistentes de logica y restricciones: el modelo puede adaptarse a otros problemas de satisfaccion de restricciones mediante un nuevo ajuste fino sobre esta base.
- Docencia y divulgacion de tecnicas de RL: ejemplo practico de como aplicar GRPO a un modelo de 1,7B con recursos modestos.
- Evaluacion comparativa SFT frente a RL: al existir el checkpoint intermedio (Qwen3-1.7B-Sudoku-SFT), permite medir el efecto aislado de GRPO sobre la misma tarea y el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, cerca de 1 GB. No obstante, el repositorio no incluye variantes cuantizadas publicadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A10, L4). Para cuantizacion 4 bits, GPUs con 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en BF16; en GPUs de 6-8 GB mediante cuantizacion.
- Opciones de despliegue: transformers con pipeline, text-generation-inference (el modelo esta etiquetado como endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles. Para un modelo denso de 1,7B en una RTX 4090 se puede esperar un throughput alto, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Sudoku-SFT-GRPO | 1,72B | no disponible | Sudoku / razonamiento con restricciones | no disponible | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | segun model card de Qwen3 | Proposito general | Apache 2.0 (segun Qwen3) | Hugging Face |
| Qwen3-1.7B-Sudoku-SFT | 1,72B | no disponible | Sudoku (solo SFT) | no disponible | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | segun model card | Razonamiento general | MIT (segun model card) | Hugging Face |

La comparativa con el checkpoint SFT intermedio es la mas directa para medir el efecto de GRPO. Frente a modelos de razonamiento general de tamano similar, este modelo esta deliberadamente especializado y no es sustituto para tareas abiertas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino sobre sudokus puede degradar el rendimiento en tareas generales respecto a Qwen3-1.7B original.
- Riesgo de alucinacion: como todo modelo generativo, puede producir rejillas de sudoku invalidas o inconsistentes; se recomienda validar la salida con un comprobador externo.
- Licencia no disponible: la model card no especifica terminos, por lo que el uso comercial no esta garantizado y requiere contactar con el autor.
- Idiomas no documentados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Contexto no documentado: se desconoce la ventana maxima efectiva tras el ajuste fino.
- Model card incompleta: sin dataset, hiperparametros ni evaluacion, la reproducibilidad es limitada.
- Sin traccion en la comunidad: cero descargas y cero likes en el momento de la consulta; no hay evidencia externa de calidad.
- Fechas de creacion y actualizacion en 2026: conviene verificar la vigencia del checkpoint antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/avnishs17/Qwen3-1.7B-Sudoku-SFT-GRPO
- Modelo base intermedio (SFT): https://huggingface.co/avnishs17/Qwen3-1.7B-Sudoku-SFT
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio de TRL: https://github.com/huggingface/trl
