# cosmicishan/gemma-7b-PDDL-CoT-binary

## Resumen

`cosmicishan/gemma-7b-PDDL-CoT-binary` es un ajuste fino (fine-tuning) del modelo Gemma 7B de Google, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en generación de planes PDDL (Planning Domain Definition Language) mediante razonamiento en cadena de pensamiento (chain-of-thought) y una salida de tipo binario, orientado a tareas de planificación automática. Se distribuye como un modelo de generación de texto con pesos en formato safetensors y una arquitectura transformer de aproximadamente 8.537 millones de parámetros.

El modelo parte de un ajuste previo del mismo autor (`cosmicishan/gemma-7b-PDDL-CoT-SFT`), lo que sugiere un pipeline de entrenamiento en dos fases: primero un SFT (supervised fine-tuning) general sobre datos de PDDL con CoT, y después un ajuste adicional con salida binaria. Es relevante para investigadores y desarrolladores que trabajan en planificación simbólica asistida por LLM, donde se necesita que el modelo razone paso a paso sobre precondiciones y efectos de acciones antes de emitir una decisión o plan.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones de uso en Hugging Face antes de descargar los pesos. La licencia es la licencia Gemma de Google, con las restricciones de uso comercial que esta implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 7B, decoder-only) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 7B base: 8.192 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | cosmicishan/gemma-7b-PDDL-CoT-SFT |
| Tamano del repositorio | 17,1 GB |
| Pipeline | text-generation |
| Libreria | transformers |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Gemma 7B, con 8.537 millones de parámetros. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF o DPO. Los tags del repositorio indican que el ajuste se centra en PDDL, planificación y chain-of-thought, y que el modelo base es un SFT previo del mismo autor (`gemma-7b-PDDL-CoT-SFT`), lo que apunta a un entrenamiento supervisado en dos etapas.

La etiqueta "binary" en el nombre sugiere que la salida final del modelo se reduce a una decisión binaria (por ejemplo, si un plan es válido o no, o si una acción es aplicable), aunque no se detalla en la información proporcionada cómo se implementa esta salida binaria ni qué formato exacto produce. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto orientada a razonamiento paso a paso (chain-of-thought) sobre problemas de planificación.
- Generación y evaluación de planes en PDDL (Planning Domain Definition Language).
- Salida binaria sobre decisiones de planificación (según el nombre del modelo; formato exacto no disponible).
- Razonamiento multi-paso sobre precondiciones, efectos y estados de un dominio de planificación.
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas de Gemma 7B, pero no verificadas para este ajuste).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no documentado explícitamente; el enfoque CoT sugiere razonamiento multi-paso, pero no se confirma integración con frameworks de agentes.
- Capacidades especiales: modo de razonamiento chain-of-thought (etiquetas think no confirmadas en la información disponible).

## Casos de uso

- Validación automática de planes PDDL: el modelo puede recibir un dominio y un problema junto con un plan candidato y emitir una decisión binaria sobre su validez, gracias a su ajuste específico en PDDL y CoT.
- Generación de planes en entornos de planificación simbólica: integrado en un pipeline que traduzca descripciones en lenguaje natural a PDDL y solicite al modelo un plan razonado paso a paso.
- Asistente para investigadores en IA clásica: ayuda a depurar dominios PDDL explicando por qué una acción no es aplicable o por qué un plan falla, mediante el razonamiento CoT.
- Enseñanza de planificación automática: el modelo puede generar explicaciones paso a paso de por qué un plan es válido o inválido, útil en contextos educativos.
- Filtrado de candidatos en búsqueda de planes: dado un conjunto de planes generados por un planificador clásico, el modelo actúa como verificador binario para priorizar los más prometedores.
- Prototipado de agentes de planificación: como componente de razonamiento en un sistema mayor que combine un planificador simbólico con un LLM para tareas de robótica o logística simulada.
- Evaluación de dominios PDDL generados por LLM: el modelo puede comprobar si un dominio o problema generado sintéticamente es coherente, emitiendo una decisión binaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 34 GB, lo que requiere GPUs de gama alta como A100 40GB o H100.
- En bf16/fp16: aproximadamente 17 GB de VRAM, viable en A100 40GB, H100, o GPUs consumer de 24 GB como RTX 4090 (con margen ajustado).
- En cuantización de 8 bits: aproximadamente 8,5 GB de VRAM, cabe en RTX 3090, RTX 4090 o GPUs de 12 GB con cuidado.
- En cuantización de 4 bits: aproximadamente 4,5 GB de VRAM, cabe en GPUs consumer de 8 GB o superiores (RTX 3060 12GB, RTX 4060 Ti 16GB, etc.).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de llama.cpp, Ollama o vLLM en la información proporcionada, aunque al ser un modelo Gemma en safetensors es compatible con las herramientas habituales para Gemma.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cosmicishan/gemma-7b-PDDL-CoT-binary | 8,54B | no disponible | PDDL + CoT + salida binaria | Gemma | Gated en HF |
| google/gemma-7b | 8,54B | 8.192 tokens | Generacion de texto general | Gemma | Publico en HF |
| cosmicishan/gemma-7b-PDDL-CoT-SFT | 8,54B | no disponible | PDDL + CoT (SFT) | Gemma | Segun repositorio base |
| Mistral-7B-Instruct | 7,24B | 32.768 tokens | Instrucciones generales | Apache 2.0 | Publico en HF |

La comparativa se basa en características conocidas de los modelos base y alternativas de tamaño similar; no hay datos de benchmarks del modelo ajustado que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de uso en Hugging Face antes de la descarga.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribución; es necesario revisar dichos términos antes de usar el modelo en producción.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar de Gemma 7B, es probable que presente los sesgos del modelo base, pero no se han caracterizado para este ajuste.
- Riesgo de alucinación: no evaluado; en tareas de planificación PDDL, una alucinación en precondiciones o efectos puede producir planes inválidos, por lo que se recomienda validación simbólica externa.
- Limitaciones de contexto e idioma: no disponibles; no se especifica si el ajuste degrada las capacidades multilingües del modelo base.
- Especialización estrecha: el modelo está ajustado para PDDL y CoT binario, por lo que su rendimiento en tareas generales de generación de texto puede ser inferior al de Gemma 7B original.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del ajuste frente al modelo base ni frente a alternativas.
- Formato de salida binaria no documentado: no se especifica cómo se interpreta la salida binaria ni qué tokens o estructura produce el modelo, lo que dificulta su integración en producción sin pruebas previas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-binary
- Modelo base: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-SFT
- Gemma 7B original (referencia): https://huggingface.co/google/gemma-7b
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
