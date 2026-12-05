# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-smoke-grpo-merged

## Resumen

Este modelo es un fine-tuning por destilación de agentes sobre Qwen3.5-4B, publicado por el colectivo agent-distillation-hf. Se trata de un merge de un adaptador LoRA (entrenado con GRPO, un algoritmo de aprendizaje por refuerzo) sobre los pesos del modelo base Qwen/Qwen3.5-4B, lo que da como resultado un checkpoint denso de 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) en formato safetensors.

El modelo está orientado a tareas de agente: según la nomenclatura del repositorio, se ha entrenado para una tarea concreta llamada paper-urls-v2 usando el agente opencode en su versión 1.2.4, dentro de un pipeline de destilación de agentes. El nombre incluye "think", lo que sugiere que el entrenamiento incorpora modo de razonamiento con etiquetas think, y "grpo", indicando optimización mediante Group Relative Policy Optimization.

Es relevante como ejemplo de la tendencia actual de destilar trayectorias de agentes (llamadas a herramientas, recuperación de URLs de papers, uso de la CLI opencode) en modelos pequeños de 4B, de forma que un modelo compacto pueda ejecutar flujos de agente multi-paso en hardware modesto. El repositorio es un "smoke test" (prueba de humo) con cero descargas y cero likes en el momento de la consulta, y no incluye licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, derivado del modelo base Qwen/Qwen3.5-4B); multimodal image-text-to-text segun los tags |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); tamano del repo 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de entrenamiento | GRPO con LoRA, posteriormente mergeado en los pesos base |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4,5 mil millones de parámetros. Los tags del repositorio indican la modalidad image-text-to-text, por lo que hereda la capacidad de entrada de imagen del modelo base, aunque el pipeline declarado es text-generation. Sobre este base se entrenó un adaptador LoRA mediante GRPO (Group Relative Policy Optimization), un método de RL que optimiza recompensas comparando grupos de respuestas muestreadas, y posteriormente se fusionó (merge) el adaptador en los pesos del modelo base para producir un checkpoint denso estándar.

El entrenamiento forma parte de una ejecución de destilación de agentes denominada qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-smoke, orientada a la tarea paper-urls-v2 con el agente opencode 1.2.4. El prefijo "think" sugiere que las trayectorias de entrenamiento incluyen razonamiento explícito con etiquetas think antes de las llamadas a herramientas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el número de pasos de RL ni los hiperparámetros del LoRA; todos estos datos deben considerarse no disponibles.

## Capacidades

- Generación de texto conversacional y multi-turno, heredada del modelo base Qwen3.5-4B.
- Razonamiento con etiquetas think antes de emitir la respuesta o la llamada a herramienta, según la nomenclatura del checkpoint.
- Llamadas a herramientas (tool calling / function calling) para tareas de agente, dado el entrenamiento sobre el agente opencode.
- Ejecución de flujos de agente multi-paso orientados a la tarea paper-urls-v2 (recuperación y manejo de URLs de papers).
- Entrada de imagen según los tags image-text-to-text del modelo base, aunque no se documenta el alcance real de esta capacidad en el checkpoint.
- Capacidades multilingües: no disponibles (no declaradas en el repositorio).

## Casos de uso

- Pruebas de humo de pipelines de agente: el checkpoint está pensado como smoke test de una ejecución de destilación, por lo que sirve para validar que un flujo de llamadas a herramientas con opencode funciona de extremo a extremo antes de lanzar entrenamientos mayores.
- Extracción y verificación de URLs de papers: el modelo se ha entrenado específicamente para la tarea paper-urls-v2, de modo que puede usarse para localizar, formatear y devolver enlaces de papers dentro de un agente de investigación documental.
- Agente de línea de comandos: al haberse destilado sobre opencode 1.2.4, es adecuado para prototipar asistentes que invocan herramientas de shell y edición de ficheros en un entorno de desarrollo.
- Investigación en destilación de agentes: sirve como referencia reproducible para estudiar cómo se comporta un modelo de 4B tras GRPO con LoRA y merge, comparándolo con el base sin ajustar.
- Evaluación de razonamiento con etiquetas think: útil para medir la calidad y la longitud de las cadenas de razonamiento en un modelo pequeño antes de las llamadas a herramientas.
- Despliegue en hardware modesto para demos: con 4,5 B de parámetros, el checkpoint cabe en GPUs de consumo con cuantización, lo que permite montar demos locales de agentes sin infraestructura de datacenter.
- Base para fine-tuning posterior: al ser un merge denso en safetensors, puede recargarse con transformers y servir como punto de partida para nuevos adaptadores LoRA en tareas de agente relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 3 GB de pesos, aunque no se publican variantes GGUF oficiales.
- GPU recomendadas: A100 40 GB u H100 para servir con vLLM en fp16 con contexto largo; RTX 4090 (24 GB) para inferencia cómoda en fp16; RTX 3090/4080 (16-24 GB) para fp16 con contexto limitado.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB y en RTX 3060 12 GB en cuantización de 8 o 4 bits; en 8 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en fp16, llama.cpp/Ollama si se generan GGUF a partir de los pesos safetensors (no publicados por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (qwen35-4b-think-grpo-...-merged) | 4,5 B | no disponible | no disponible | Hugging Face, 0 descargas | Merge LoRA+GRPO para tarea de agente paper-urls-v2 |
| Qwen/Qwen3.5-4B (base) | 4,5 B | no disponible | no disponible en la informacion proporcionada | Hugging Face, modelo oficial | Sin ajuste de agente; referencia directa del fine-tuning |
| Alternativas de 4B para agentes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio es un smoke test con cero descargas y cero likes; no hay evidencia de validación externa ni de calidad en producción.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier despliegue.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- El entrenamiento está especializado en una única tarea (paper-urls-v2 con opencode 1.2.4), por lo que el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en la generación de URLs y referencias de papers, donde puede inventar enlaces plausibles pero incorrectos.
- No se publican datos de sesgos, evaluación de seguridad ni filtrado del dataset de entrenamiento.
- El merge de LoRA elimina la modularidad del adaptador: no es posible desactivar el ajuste sin volver al modelo base.
- No se han publicado benchmarks ni mediciones de latencia, por lo que las estimaciones de hardware son aproximadas y basadas en el recuento de parámetros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-smoke-grpo-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-paper-urls-v2-opencode-124-smoke-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
