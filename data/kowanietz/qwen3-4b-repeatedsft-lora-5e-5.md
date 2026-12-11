# kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5

## Resumen

Qwen3-4B-RepeatedSFT-LoRA-5e-5 es un adaptador LoRA publicado por el usuario kowanietz sobre el modelo base Qwen/Qwen3-4B-Base. No se trata de un modelo completo, sino de un conjunto de checkpoints LoRA (rank 32, alpha 32) resultantes de un estudio en curso sobre el efecto de repetir el ajuste fino supervisado (SFT) sobre un subconjunto fijo de trazas de razonamiento. El adaptador se entrena sobre 3.198 trazas del dataset Dolci-Think-SFT-7B, un corpus de razonamiento de AllenAI.

El interes del artefacto es metodologico: el autor publica varios checkpoints correspondientes a distintas epocas (1, 2, 4, 8 y 16) para estudiar como evoluciona el modelo al repetir el mismo conjunto de datos. La epoca 8 es la revision por defecto. Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings de tokens estructurales, un detalle relevante para quien quiera reproducir el entrenamiento.

Al estar construido sobre Qwen3-4B-Base, hereda la arquitectura y la ventana de contexto del modelo base, pero el adaptador en si solo modifica un subconjunto pequeno de pesos. Su licencia es Apache 2.0 y el repositorio ocupa 1,3 GB, coherente con unos pesos LoRA en FP32. No se han publicado resultados de benchmarks ni la model card detalla idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen3-4B-Base |
| Parametros totales | no disponible (el adaptador LoRA es un subconjunto; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible (los adaptadores se conservan en FP32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | 32 |
| Alpha LoRA | 32 |
| Learning rate | 5e-5 |
| Batch efectivo | 4 |
| Semilla | 42 |
| Dataset de entrenamiento | allenai/Dolci-Think-SFT-7B (subconjunto de 3.198 trazas), dakopi/dolci_think__train_3200 |
| Epocas publicadas | 1, 2, 4, 8 (por defecto), 16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer denso de 4.000 millones de parametros. El entrenamiento consiste en SFT con LoRA de rango 32 y alpha 32, learning rate 5e-5, batch efectivo de 4 y semilla 42, sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas de Dolci-Think-SFT-7B. La particularidad del experimento es la repeticion: se publican checkpoints tras 1, 2, 4, 8 y 16 epocas sobre exactamente los mismos datos, lo que permite analizar el sobreajuste y la degradacion o mejora del razonamiento al reiterar el mismo corpus.

Ademas de los parametros LoRA, se entrenan cuatro filas de embeddings de tokens estructurales, un detalle que sugiere que el autor quiso ajustar tambien tokens especiales de formato (probablemente relacionados con las etiquetas think del razonamiento). Los adaptadores se conservan en precision FP32 original. No se especifica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento descrito es exclusivamente SFT con LoRA.

## Capacidades

- Generacion de texto condicionada por el ajuste SFT sobre trazas de razonamiento.
- Razonamiento multi-paso, al haber sido entrenado sobre Dolci-Think-SFT, un corpus orientado a cadenas de pensamiento.
- Uso de etiquetas think para estructurar el razonamiento, segun el tipo de datos de entrenamiento.
- Capacidades del modelo base Qwen3-4B-Base (generacion, codigo, matematicas) potencialmente preservadas, aunque el adaptador solo modifica un subconjunto de pesos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (el modelo base es de texto).

## Casos de uso

- Estudio de sobreajuste en SFT repetido: comparar los checkpoints de las epocas 1, 2, 4, 8 y 16 sobre el mismo conjunto de evaluacion para medir como evoluciona el razonamiento y cuando aparece degradacion.
- Reproduccion de experimentos de ajuste fino: el autor publica configuracion completa (rank, alpha, learning rate, batch, semilla), lo que permite replicar el entrenamiento en un entorno con GPU unica.
- Investigacion sobre destilacion de razonamiento: usar el adaptador como punto de partida para estudiar como un modelo de 4B absorbe trazas de razonamiento de un corpus mayor (Dolci-Think-SFT-7B).
- Prototipado de asistentes con razonamiento explicito: desplegar el adaptador sobre Qwen3-4B-Base para generar cadenas de pensamiento en tareas de logica o matematicas basicas, con la ventaja de un modelo pequeno.
- Base para ablaciones de hiperparametros: al estar el adaptador aislado del modelo base, se puede cargar y descargar facilmente para comparar con otros adaptadores entrenados sobre el mismo corpus.
- Docencia y formacion: ilustrar el flujo completo de PEFT (carga del base, aplicacion del adaptador, evaluacion por epocas) en cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 1,3 GB en el repositorio, pero requiere cargar el modelo base Qwen3-4B-Base para inferencia.
- VRAM estimada para el modelo base en FP16: en torno a 8-9 GB; en cuantizacion de 4 bits, en torno a 3-4 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: una RTX 4090 (24 GB) o superior permite cargar el base en FP16 con margen; una RTX 3090 o 4080 tambien es suficiente para FP16. Para cuantizacion 4 bits cabe en GPUs consumer de 8 GB.
- Despliegue: al ser un adaptador PEFT, se puede cargar con la libreria peft sobre transformers, y combinarse con vLLM o TGI si estos soportan adaptadores LoRA. llama.cpp y Ollama requeririan fusionar el adaptador con el base previamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-LoRA-5e-5 | 4B (base) + LoRA r=32 | no disponible | apache-2.0 | safetensors (PEFT) | Adaptador de investigacion sobre razonamiento |
| Qwen/Qwen3-4B-Base | 4B | no disponible | apache-2.0 | safetensors | Modelo base sin ajuste de razonamiento |
| Adaptadores SFT sobre Qwen3-4B (genericos) | 4B (base) + LoRA | no disponible | variable | safetensors (PEFT) | Alternativas de la comunidad; rendimiento no comparable sin benchmarks |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen3-4B-Base y la libreria peft para funcionar.
- Entrenado sobre un subconjunto pequeno (3.198 trazas) y repetido hasta 16 epocas, lo que aumenta el riesgo de sobreajuste en las revisiones tardias.
- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real es desconocido.
- Idiomas soportados no documentados; el comportamiento multilingue depende del modelo base y del corpus de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de razonamiento pequenos, no cuantificado en la informacion disponible.
- Sesgos: no documentados; el dataset Dolci-Think-SFT puede introducir sesgos propios de su composicion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; es un artefacto de investigacion en curso.
- La model card indica que el informe tecnico y el codigo de reproduccion se publicaran mas adelante, por lo que parte de la metodologia aun no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-LoRA-5e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Dataset secundario: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing: https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre: https://www.fz-juelich.de/en/jsc
