# capybaraczh/qwen3_4B_Base_SERA

## Resumen

Qwen3_4B_Base_SERA es un ajuste fino del modelo base Qwen3-4B-Base de Alibaba Qwen, desarrollado por el usuario capybaraczh, orientado especificamente al razonamiento matematico. El modelo parte de la arquitectura transformer densa de Qwen3 en su variante de 4B parametros y aplica una tecnica de entrenamiento por refuerzo denominada Scale-Equalized Rollout Allocation (SERA), descrita en el paper arXiv:2609.36552. El objetivo es mejorar la asignacion de rollouts durante el aprendizaje por refuerzo con estimacion de maxima verosimilitud, compensando el desequilibrio de escala entre problemas de distinta dificultad.

El checkpoint cuenta con 4.411.424.256 parametros reales en formato safetensors y un repositorio de 8,8 GB, lo que corresponde a pesos en precision bf16/fp16 sin cuantizar. Se entrena sobre el dataset POLARIS-53K, un conjunto de aproximadamente 53.000 problemas matematicos. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que ofrece un punto de partida abierto y ligero para tareas de razonamiento matematico con un modelo de 4B, desplegable en hardware de consumo, y en que documenta una metodologia de RL concreta (SERA) reproducible a partir del paper citado. No obstante, la informacion publicada es escasa: no hay model card detallada, benchmarks ni especificaciones de contexto mas alla de las heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base, no confirmada) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors bf16/fp16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Base, con atencion por auto-atencion multi-cabeza estandar y sin componentes MoE. El ajuste fino se realiza mediante aprendizaje por refuerzo con la metodologia SERA (Scale-Equalized Rollout Allocation), que segun el titulo del paper busca igualar la escala de asignacion de rollouts para el aprendizaje por refuerzo basado en maxima verosimilitud. Esto sugiere que el entrenamiento genera multiples muestras (rollouts) por prompt y reasigna su peso o cantidad segun la escala del problema, con el fin de evitar que problemas de distinta dificultad dominen la senal de gradiente.

El dataset de entrenamiento es POLARIS-53K (POLARIS-Project/Polaris-Dataset-53K), compuesto por aproximadamente 53.000 problemas matematicos. No se especifica en la informacion disponible el numero total de tokens vistos, la composicion exacta del dataset, ni si se aplicaron etapas adicionales de SFT, DPO o RLHF mas alla del procedimiento SERA. Tampoco se detalla si se emplearon tecnicas como decodificacion especulativa o atencion lineal; al partir de Qwen3-4B-Base, cabe esperar las optimizaciones propias del modelo base, pero no estan confirmadas en esta ficha.

## Capacidades

- Generacion de texto y razonamiento matematico, especialidad principal del ajuste fino.
- Resolucion de problemas matematicos de nivel escolar y competitivo, segun el dataset POLARIS-53K empleado.
- Razonamiento multi-paso (chain-of-thought) implícito en el entrenamiento por RL con rollouts.
- Generacion de codigo y matematicas aplicadas, como capacidad heredada del modelo base Qwen3-4B.
- Soporte multilingue: no confirmado en la informacion disponible; depende del modelo base.
- Tool calling / function calling: no confirmado para este checkpoint; el modelo base Qwen3 lo soporta, pero el ajuste fino puede haber alterado dicho comportamiento.
- Capacidades de agente y multi-step reasoning: no documentadas en la model card.
- Modo thinking explicito: no documentado; la model card no menciona etiquetas think.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver y explicar paso a paso problemas de algebra, calculo y aritmetica, aprovechando el ajuste fino sobre POLARIS-53K para generar razonamientos intermedios coherentes.
- Generacion de problemas y soluciones para plataformas educativas: util para crear bancos de ejercicios con solucionario verificado, dado el enfasis del entrenamiento en maxima verosimilitud sobre soluciones correctas.
- Evaluacion automatica de razonamiento matematico: puede emplearse como modelo de referencia para comparar cadenas de razonamiento generadas por otros sistemas en tareas de benchmark.
- Fine-tuning posterior en dominios especificos: al ser un checkpoint base ajustado y con licencia MIT, sirve como punto de partida para RL adicional sobre dominios cientificos o de ingenieria.
- Asistente de calculo en entornos de desarrollo: integrable en notebooks o pipelines de analisis de datos para resolver expresiones simbolicas y explicar derivaciones.
- Investigacion en RL para LLMs: el checkpoint y el paper SERA permiten reproducir y comparar la metodologia de asignacion de rollouts frente a otros esquemas de RL, como GRPO o PPO.
- Despliegue en hardware de consumo: con 4,4B parametros, es viable en GPUs de gama media para prototipos de razonamiento local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB (4,4B parametros x 2 bytes, mas overhead de activaciones y cache KV).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): aproximadamente 3-4 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o RTX 3090 para bf16 sin problemas; A100 40/80 GB y H100 para despliegue por lotes o contextos largos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF, y transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3_4B_Base_SERA | 4,41B | no disponible | Razonamiento matematico (SERA) | MIT | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,0B aprox. | no disponible | Modelo base generalista | Apache 2.0 (segun modelo base) | Hugging Face |
| Qwen/Qwen2.5-Math-7B | 7,6B aprox. | no disponible | Matematicas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible | Razonamiento matematico | MIT | Hugging Face |

La comparacion con Qwen3-4B-Base es directa por herencia; frente a Qwen2.5-Math-7B el modelo SERA es mas pequeno y con licencia MIT, aunque no hay datos de rendimiento que permitan afirmar superioridad. No se dispone de resultados de benchmarks para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-4B-Base, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente, especialmente en problemas matematicos fuera de la distribucion de POLARIS-53K; el ajuste fino por RL no garantiza correccion formal.
- Limitaciones de contexto o idioma: no se especifican; el soporte multilingue no esta confirmado y el ajuste fino puede haber degradado capacidades generales del modelo base.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base Qwen3-4B-Base y del dataset POLARIS-53K para usos derivados.
- Caveat para produccion: el checkpoint tiene muy pocas descargas y likes (18 y 0 en el momento de la consulta) y no cuenta con evaluacion independiente; se recomienda validacion exhaustiva antes de desplegarlo.
- El ajuste fino especializado puede reducir el rendimiento en tareas generales de texto, codigo o conversacion respecto al modelo base.
- No hay informacion sobre el modo thinking ni sobre el formato de prompt esperado; es necesario probar el comportamiento empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capybaraczh/qwen3_4B_Base_SERA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Paper SERA: https://arxiv.org/abs/2609.36552
- Dataset POLARIS-53K: https://huggingface.co/datasets/POLARIS-Project/Polaris-Dataset-53K
