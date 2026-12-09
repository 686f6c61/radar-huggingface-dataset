# Megajujun228/MamayLM-4B-ukr-math-pot-lora-B_distill_synth

## Resumen

MamayLM-4B-ukr-math-pot-lora-B_distill_synth es un adaptador LoRA publicado por el usuario Megajujun228 sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante afinada para instrucciones del Gemma 3 de 4B desarrollada por el INSAIT Institute. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con las librerías TRL y Unsloth, y está empaquetado en formato PEFT, por lo que no constituye un modelo autónomo sino un conjunto de pesos incrementales que deben cargarse junto al modelo base.

El nombre del repositorio sugiere un ajuste orientado a matemáticas en ucraniano ("ukr-math") con algún tipo de destilación sintética ("distill_synth"), aunque la model card no documenta ni el dataset, ni los hiperparámetros, ni los objetivos concretos del entrenamiento. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,2 GB, coherente con un adaptador LoRA de rango bajo sobre un modelo de 4B.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación sin documentación técnica publicada, sin licencia declarada y sin resultados de evaluación. Resulta útil como ejemplo de flujo de trabajo PEFT + Unsloth sobre Gemma 3, pero no es apto para producción sin una validación previa exhaustiva por parte de quien lo adopte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | no disponible (adaptador de 0,2 GB; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite carga en bf16/fp16 segun el base) |
| Idiomas soportados | no disponible (el nombre sugiere ucraniano; el base soporta multiples idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo MamayLM-Gemma-3-4B-IT-v1.0, una variante instruida del Gemma 3 de 4B publicada por INSAIT. La arquitectura subyacente es, por tanto, la de Gemma 3: un transformer decoder-only con atención por ventanas deslizantes y atención global alternadas, normalización RMSNorm y activación GeGLU. El adaptador en sí no modifica la arquitectura, solo añade matrices de bajo rango en las capas seleccionadas.

El entrenamiento se realizó con SFT usando TRL y Unsloth, según las etiquetas del repositorio. No se documentan el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, el alpha, la tasa de aprendizaje ni si hubo etapas de DPO o RLHF. El sufijo "distill_synth" del nombre apunta a un dataset sintético generado por destilación, pero no hay ninguna confirmación en la model card, que es la plantilla por defecto de Hugging Face sin rellenar.

## Capacidades

- Generación de texto conversacional heredada del modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- Razonamiento matemático y resolución de problemas, presumiblemente reforzado por el ajuste, aunque sin evidencia publicada.
- Soporte multilingüe heredado de Gemma 3, con posible énfasis en ucraniano según el nombre del repositorio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico específico del adaptador.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad en el adaptador (aunque el base Gemma 3 sí es multimodal).

## Casos de uso

- Experimentación académica con PEFT: el adaptador sirve como ejemplo reproducible de cómo ajustar un Gemma 3 de 4B con Unsloth y TRL para una tarea concreta, útil en cursos y talleres de fine-tuning.
- Investigación en matemáticas en ucraniano: si se valida el comportamiento, podría emplearse como punto de partida para tareas de resolución de problemas aritméticos y algebraicos en ese idioma, siempre con evaluación propia.
- Base para nuevos ajustes: al ser un LoRA, se puede fusionar con el modelo base y continuar el entrenamiento con datos propios, lo que lo convierte en un starting point para proyectos internos.
- Prototipado rápido en local: con 0,2 GB de adaptador y un base de 4B, se puede cargar en una GPU de consumo (por ejemplo, RTX 4090 en bf16 o cuantizado a 4 bits) para pruebas de concepto.
- Evaluación comparativa de metodologías de destilación: el sufijo "distill_synth" permite usarlo como referencia en estudios sobre datos sintéticos frente a datos reales.
- Docencia sobre licencias y trazabilidad: sirve como caso práctico de por qué un artefacto sin licencia ni documentación no debe desplegarse en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB, pero requiere cargar el modelo base de 4B. En bf16, el base necesita aproximadamente 8 GB de VRAM; en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4), alrededor de 3-4 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4070 Ti (12 GB) o RTX 3060 (12 GB) para inferencia cuantizada a 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización, y en RTX 4090 en bf16.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI no soportan LoRA de forma nativa en todos los casos (vLLM sí admite LoRA dinámico); llama.cpp y Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-math-pot-lora-B_distill_synth | 4B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador sin documentacion |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | no disponible | Hugging Face | Modelo base oficial del adaptador |
| google/gemma-3-4b-it | 4B | 128K (segun ficha oficial de Gemma 3) | Gemma Terms of Use | Hugging Face, Vertex AI | Modelo original de Google, con licencia y evaluaciones publicadas |
| Qwen2.5-3B-Instruct | 3B | 32K (extensible a 128K) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva y benchmarks publicados |

## Limitaciones y advertencias

- La model card es la plantilla por defecto de Hugging Face y no contiene información real sobre el modelo, el entrenamiento ni la evaluación.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; además, el modelo base Gemma 3 tiene sus propios términos de uso que se heredan.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas; el adaptador podría amplificar sesgos presentes en el dataset sintético de destilación.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- Al ser un LoRA, no es un modelo autónomo: requiere cargar el base MamayLM-Gemma-3-4B-IT-v1.0, lo que añade dependencia y complejidad de despliegue.
- No se documenta el dataset de entrenamiento, por lo que no se puede auditar la procedencia de los datos ni el cumplimiento de licencias de terceros.
- No apto para producción sin una evaluación propia exhaustiva y sin aclarar la licencia con el autor.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Megajujun228/MamayLM-4B-ukr-math-pot-lora-B_distill_synth
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo original Gemma 3: https://huggingface.co/google/gemma-3-4b-it
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de TRL: https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
