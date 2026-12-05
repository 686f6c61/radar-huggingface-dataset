# agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-lora

## Resumen

El modelo `qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-lora` es un ajuste fino mediante aprendizaje por refuerzo (AsyncGRPO) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario `agent-distillation-hf` en Hugging Face. Se trata de un adaptador LoRA entrenado con la librería TRL (version 1.18.1) y orientado, por el nombre del repositorio y las etiquetas asociadas, a tareas de agentes y llamadas a herramientas (tool calling) en el contexto de un pipeline de destilación de agentes.

El modelo resuelve el problema de adaptar un LLM de tamano medio (4B parametros) a comportamientos de agente mediante refuerzo, en lugar de simple supervisión. El entrenamiento emplea AsyncGRPO, la variante asíncrona de Group Relative Policy Optimization popularizada por DeepSeekMath, que permite generar y puntuar trayectorias de forma desacoplada, algo especialmente útil para tareas de múltiples pasos con llamadas a herramientas.

Es relevante ahora porque representa un ejemplo de la tendencia hacia modelos pequeños (4B) especializados en razonamiento con etiquetas think y uso de herramientas, entrenados con RL en lugar de solo SFT. El repositorio tiene un tamano de 0,8 GB, lo que corresponde a los pesos del adaptador LoRA, no al modelo base completo. La información pública disponible es muy escasa: no hay licencia declarada, ni idiomas, ni pipeline, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen/Qwen3.5-4B); adaptador LoRA sobre el modelo base |
| Parametros totales | 4B (modelo base); el repositorio contiene únicamente los pesos del adaptador LoRA (0,8 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors (adaptador LoRA), compatible con transformers |
| Libreria | transformers 5.23.0, TRL 1.18.1, PyTorch 2.15.0, Datasets 5.2.0, Tokenizers 0.23.3 |
| Metodo de entrenamiento | AsyncGRPO (Group Relative Policy Optimization asíncrono) |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parametros. El ajuste se realiza con AsyncGRPO, método introducido en DeepSeekMath (arXiv:2402.03300), que aplica optimización de política con grupos de recompensa relativa. La variante asíncrona permite desacoplar la generación de trayectorias del cálculo de recompensas, lo que resulta útil para entrenar agentes que ejecutan múltiples pasos con llamadas a herramientas.

El nombre del repositorio sugiere un entrenamiento orientado a tool calling sobre un entorno tipo OpenCode, con un tamaño de ventana o grupo de trabajo (`w20`) y 124 pasos de GRPO, dentro de un piloto (`pilot`) que emplea URLs de papers como datos de referencia. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT previas o DPO. Las etiquetas incluyen `async-grpo`, `hf_jobs` y `generated_from_trainer`, lo que confirma que el entrenamiento se ejecutó con TRL en la infraestructura de trabajos de Hugging Face.

## Capacidades

- Generación de texto y razonamiento con etiquetas think (modo de pensamiento heredado del modelo base).
- Llamada a herramientas (tool calling / function calling), presumiblemente reforzada por el entrenamiento GRPO y el nombre del repositorio.
- Razonamiento de múltiples pasos orientado a agentes, dado el contexto de destilación de agentes.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Capacidades de visión o audio: no disponibles; el modelo base es de texto.
- No se documentan capacidades específicas adicionales en la model card.

## Casos de uso

- Agentes de código en pipelines de CI/CD: el modelo puede integrarse como agente que invoca herramientas de compilación, tests o linters, aprovechando el entrenamiento en tool calling para encadenar pasos de forma autónoma.
- Automatización de tareas de investigación: dado que el piloto emplea URLs de papers, puede usarse para resumir o consultar documentación técnica mediante llamadas a herramientas de búsqueda.
- Asistentes de desarrollo en entornos tipo OpenCode: el modelo puede gestionar conversaciones multi-turno con contexto de repositorio y emitir llamadas a funciones para leer o modificar ficheros.
- Destilación de agentes: sirve como modelo alumno en pipelines de destilación, donde se le transfieren comportamientos de un modelo mayor mediante RL, siendo el propio modelo un ejemplo de ese proceso.
- Prototipado de agentes con presupuesto reducido: al ser un adaptador sobre un 4B, permite experimentar con RL para agentes en hardware modesto comparado con modelos de 70B o superiores.
- Evaluación de métodos GRPO asíncronos: útil para investigadores que quieran reproducir o comparar variantes de AsyncGRPO en tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0,8 GB) se suma al modelo base Qwen/Qwen3.5-4B. En FP16, el modelo base requiere aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para FP16 sin cuantizar; GPUs consumer de 8-12 GB pueden ejecutar el modelo base cuantizado con el adaptador fusionado.
- Cabe en GPU consumer: sí, en modelos con al menos 8 GB de VRAM usando cuantización, o 12-16 GB en FP16.
- Opciones de despliegue: transformers (con PEFT para cargar el adaptador), vLLM, llama.cpp/Ollama (previa fusión y conversión del adaptador a GGUF), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (adaptador sobre Qwen3.5-4B) | 4B | no disponible | AsyncGRPO (LoRA) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Preentrenamiento + SFT/RL del autor original | según Qwen | Hugging Face |
| Qwen2.5-3B / Qwen2.5-7B | 3B / 7B | 32K (típico en la familia Qwen2.5) | SFT + DPO | Apache 2.0 (habitual) | Hugging Face, ampliamente usado |
| DeepSeekMath-7B | 7B | 4K (típico) | GRPO | MIT (habitual) | Hugging Face |

La comparativa es aproximada: los datos del modelo base Qwen3.5-4B no están disponibles en la información proporcionada, y las cifras de los modelos alternativos corresponden a sus versiones públicas habituales, no a este repositorio.

## Limitaciones y advertencias

- La model card no declara licencia concreta ("licence: license"), lo que impide confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen/Qwen3.5-4B.
- No se documentan idiomas soportados; el comportamiento multilingüe dependerá del modelo base.
- Riesgo de alucinación inherente a los modelos de 4B y al entrenamiento con RL, que puede optimizar recompensas sin garantizar veracidad factual.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente (2026-12-05); no hay evidencia de validación por la comunidad.
- El nombre del repositorio indica un piloto con parámetros muy específicos (`w20`, `pilot`, `124-grpo`), por lo que el ajuste puede estar sobreajustado a un conjunto de datos reducido y no generalizar bien.
- No hay benchmarks publicados, por lo que no se puede evaluar su rendimiento frente a alternativas.
- Al ser un adaptador LoRA, requiere cargar el modelo base Qwen/Qwen3.5-4B, lo que añade dependencia y coste de infraestructura.
- No se especifican sesgos conocidos ni limitaciones de contexto más allá de las del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-grpo-base-calls-w20-pilot-paper-urls-v2-opencode-124-grpo-lora
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper DeepSeekMath (AsyncGRPO): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- Paper TRL (BibTeX en model card): von Werra et al., 2020
