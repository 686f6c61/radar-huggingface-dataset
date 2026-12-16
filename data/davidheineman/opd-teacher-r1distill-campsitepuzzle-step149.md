# davidheineman/opd-teacher-R1Distill-CampsitePuzzle-step149

## Resumen

`opd-teacher-R1Distill-CampsitePuzzle-step149` es un checkpoint de ajuste fino (fine-tuning) del modelo `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario `davidheineman` bajo el paraguas de un proyecto de investigación etiquetado como "science-of-rl-data" y "reinforcement-learning". Se trata de un "teacher" (modelo profesor) entrenado específicamente para una única tarea de razonamiento denominada "Campsite puzzle", y corresponde al paso 149 de un proceso de entrenamiento.

El modelo hereda la arquitectura Qwen2 del checkpoint base de DeepSeek, con aproximadamente 1.500 millones de parámetros y capacidades de generación de texto conversacional. Su relevancia es limitada fuera del contexto de investigación para el que fue creado: no es un modelo de propósito general, sino un artefacto experimental destinado a servir como profesor en pipelines de destilación o entrenamiento por refuerzo sobre una tarea concreta.

La información pública disponible es muy escasa: la model card apenas contiene un fragmento de código de carga y una descripción de una línea. No se documentan datos de entrenamiento, hiperparámetros, licencia ni idiomas soportados, por lo que esta ficha refleja únicamente lo que puede inferirse del repositorio y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), heredada del modelo base |
| Parametros totales | Aproximadamente 1.500 millones (heredados de DeepSeek-R1-Distill-Qwen-1.5B; el recuento no está verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tamaño del repo: 3,6 GB) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Libreria | transformers |
| Pipeline | text-generation |
| Etiquetas | science-of-rl-data, reinforcement-learning, conversational |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `DeepSeek-R1-Distill-Qwen-1.5B`, que a su vez es un modelo Qwen2 de 1.500 millones de parámetros destilado a partir de DeepSeek-R1. La arquitectura subyacente es, por tanto, un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El checkpoint concreto corresponde al paso 149 de un entrenamiento orientado a una tarea de razonamiento específica ("Campsite puzzle").

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni de innovaciones técnicas concretas en este ajuste. Las etiquetas del repositorio sugieren que el entrenamiento se enmarca en un estudio sobre datos para aprendizaje por refuerzo ("science-of-rl-data"), y el nombre "opd-teacher" apunta a su uso como modelo profesor en un esquema de destilación on-policy (OPD). No hay más detalles verificables.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base.
- Razonamiento paso a paso sobre la tarea específica "Campsite puzzle" para la que fue entrenado.
- Capacidad de actuar como modelo profesor en pipelines de destilación o RL.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso general: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas; el modelo base DeepSeek-R1-Distill-Qwen-1.5B emplea etiquetas think en su formato de razonamiento, pero este ajuste no lo especifica.

## Casos de uso

- Investigación en destilación on-policy: el modelo puede emplearse como profesor para generar trayectorias de razonamiento sobre el "Campsite puzzle" que luego se destilan en un modelo alumno más pequeño.
- Experimentos de aprendizaje por refuerzo: sirve como política de referencia o punto de partida en estudios sobre datos de RL, dado su etiquetado explícito en esa línea de investigación.
- Reproducción de experimentos de "science-of-rl-data": permite replicar el paso 149 de un entrenamiento concreto para comparar curvas de aprendizaje frente a otros checkpoints.
- Evaluación de técnicas de ajuste fino: útil como caso de estudio de cómo un modelo de 1,5B se especializa en una tarea única tras 149 pasos de entrenamiento.
- Generación de datos sintéticos para dominios de razonamiento estructurado: puede producir soluciones paso a paso del puzzle para construir datasets de entrenamiento.
- Docencia y demostraciones sobre fine-tuning: ejemplo práctico de cómo derivar un modelo especializado a partir de un checkpoint destilado de DeepSeek-R1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 GB en fp16 (1,5B parámetros × 2 bytes) más overhead de activaciones y KV cache; aproximadamente 1–1,5 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, etc.) e incluso en algunas integradas con cuantización.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; llama.cpp/Ollama no están documentados pero serían viables convirtiendo los pesos a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opd-teacher-R1Distill-CampsitePuzzle-step149 | ~1,5B | No disponible | No disponible | No disponible | Hugging Face (17 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K (según documentación del modelo base) | Benchmark publicado por DeepSeek (no replicado aquí) | MIT (según el modelo base) | Hugging Face, ampliamente disponible |
| Qwen2-1.5B | 1,5B | 32K | Benchmark publicado por Qwen | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Benchmark publicado por Qwen | Apache 2.0 | Hugging Face |

La comparativa debe interpretarse con cautela: este checkpoint es una especialización experimental de un solo paso de entrenamiento, no un modelo de propósito general, por lo que no es directamente comparable en rendimiento con los modelos base o instruct de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de DeepSeek-R1-Distill-Qwen-1.5B hereda los sesgos del modelo base, no evaluados en este checkpoint.
- Riesgo de alucinación: alto fuera de la tarea "Campsite puzzle", dado que el ajuste fino está orientado a un dominio muy estrecho.
- Limitaciones de contexto o idioma: no se especifican; el modelo base soporta 32K de contexto y múltiples idiomas, pero este ajuste no garantiza su conservación.
- Restricciones de licencia: la licencia no está indicada en el repositorio, lo que impide asumir uso comercial sin consultar al autor; el modelo base DeepSeek-R1-Distill-Qwen-1.5B se distribuye bajo MIT, pero la licencia del derivado no está confirmada.
- Caveat para producción: es un artefacto de investigación con 17 descargas y 0 likes; no está pensado para despliegue en producción ni para tareas generales. El nombre del repo en la model card (`davidheineman/r1-1.5b-teacher-campsite-puzzle`) difiere del ID real (`davidheineman/opd-teacher-R1Distill-CampsitePuzzle-step149`), lo que puede causar errores al cargarlo.
- El tamaño del repo (3,6 GB) es mayor de lo esperado para un modelo de 1,5B en fp16 (~3 GB), probablemente por incluir pesos en múltiples precisiones u otros artefactos; conviene verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/davidheineman/opd-teacher-R1Distill-CampsitePuzzle-step149
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio alternativo citado en la model card: https://huggingface.co/davidheineman/r1-1.5b-teacher-campsite-puzzle
