# cortex-ai-nova/NOVA-Spark-7-650

## Resumen

NOVA-Spark-7-650 es un checkpoint experimental de un proyecto de desarrollo de modelos de la organizacion Cortex AI (cortex-ai-nova), construido mediante fine-tuning con LoRA sobre el modelo base google/gemma-4-E4B-it. Forma parte de una serie de etapas encadenadas (Polar-Bear-N1, NOVA-Spark-7-0101-Early y este NOVA-Spark-7-0650) que buscan mejorar de forma progresiva capacidades de razonamiento, matematicas, programacion, logica y conocimiento general, intentando retener las habilidades adquiridas en etapas anteriores.

El checkpoint actual (etapa 3) se centra en razonamiento matematico y logico multietapa, con soporte adicional para razonamiento en ruso, mientras intenta conservar los conocimientos de programacion y de animales introducidos en las etapas previas. El modelo se distribuye como un adaptador LoRA fusionado (merged) en formato safetensors, entrenado con Unsloth en Google Colab sobre una GPU NVIDIA Tesla T4, con rango LoRA 16, longitud maxima de secuencia de 2048 y 200 pasos configurados.

Es relevante como ejemplo de proyecto de destilacion y entrenamiento multietapa de bajo coste sobre un modelo Gemma 4, pero debe tratarse como un checkpoint temprano y experimental: no hay benchmarks publicados, no hay descargas ni validacion externa, y la propia model card advierte de que los datos de configuracion no implican resultados de entrenamiento verificados independientemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-E4B-it); adaptador LoRA fusionado |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (longitud maxima de secuencia configurada en el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en la ficha de HF; la model card menciona soporte de ruso y multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo PEFT, adaptador fusionado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de la familia Gemma 4 de Google, y se ha adaptado mediante fine-tuning con LoRA de rango 16 usando el framework Unsloth en Google Colab con una NVIDIA Tesla T4. La configuracion indicada es de 200 pasos, batch efectivo de 8, learning rate 1e-4 y longitud maxima de secuencia de 2048. El adaptador se ha fusionado (merged) y se publica como repo PEFT en safetensors.

El entrenamiento sigue un enfoque multietapa y de destilacion con datos sinteticos procedentes de multiples datasets de terceros, muchos de ellos derivados de trazas de modelos como Claude Opus, GPT y MiniMax. Las fuentes se agrupan en programacion y razonamiento tecnico (por ejemplo, asparius/dolci-instruct-sft-opus5.5, PawanKrd/claude-fable-5-code, greghavens/glm-5.2-coding-and-debugging-traces), matematicas y logica (open-r1/OpenR1-Math-220k, AI-MO/NuminaMath-CoT, nvidia/OpenMathReasoning, openai/gsm8k, codelion/logical-puzzles-cot), conocimiento de animales (Cipher-AI/Animal-Caption, Rapidata/Other-Animals-10) y una fuente adicional propia (cortex-ai-nova/Insider-Nano). La model card aclara que la inclusion de un dataset no garantiza que todos sus ejemplos se procesaran durante el entrenamiento. No se detalla el numero total de tokens, la composicion porcentual del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y asistente generalista.
- Razonamiento matematico y resolucion de problemas multietapa (cadena de pensamiento).
- Razonamiento logico y puzzles de deduccion.
- Generacion de codigo, analisis y depuracion, con enfasis en conocimiento de terminal y linea de comandos.
- Capacidad multimodal imagen-texto heredada del modelo base (pipeline any-to-any), con enfasis en captioning de imagenes de animales.
- Conocimiento general sobre animales y fauna.
- Razonamiento en ruso, segun la model card.
- Soporte multilingue declarado en los tags, sin lista concreta de idiomas.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking con etiquetas think.

## Casos de uso

- Asistente de resolucion de problemas matematicos paso a paso: el modelo puede descomponer enunciados en cadenas de razonamiento gracias al entrenamiento con datasets de CoT como NuminaMath-CoT y OpenMathReasoning, util en herramientas educativas de apoyo al estudiante.
- Generacion y depuracion de codigo en entornos de desarrollo: los datos de trazas de depuracion y terminal permiten usarlo como asistente para explicar errores de linea de comandos y proponer correcciones en scripts.
- Captioning y clasificacion de imagenes de fauna: la herencia multimodal de Gemma 4 E4B IT junto con los datasets de animales lo hace adecuado para etiquetar fotos de animales en catalogos o bases de datos de biodiversidad.
- Razonamiento logico en ruso: para equipos que necesitan un asistente en ruso en tareas de deduccion o puzzles, el checkpoint incorpora datasets especificos en ese idioma (s85io/math-logic-ru, Helio-Reasoning-50K-RU).
- Prototipado de pipelines de destilacion: sirve como referencia para experimentar con fine-tuning LoRA multietapa sobre Gemma 4 en GPUs de gama media como la T4.
- Chatbot experimental de bajo coste: al estar fusionado en safetensors y derivar de un modelo E4B, puede desplegarse en entornos con recursos limitados para pruebas internas de conversacion.
- Evaluacion comparativa de checkpoints intermedios: util en investigacion para estudiar el olvido catastrofico entre etapas (animales, codigo, matematicas) en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 16,0 GB en safetensors, lo que orienta a un modelo de varios miles de millones de parametros en precision alta, pero el recuento de parametros no esta verificado.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA Tesla T4, lo que sugiere que la inferencia en precision reducida es viable en GPUs de gama media.
- Cabe en consumer GPU: probablemente si en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090) usando cuantizacion, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: al ser un repo PEFT en safetensors, es compatible con transformers y PyTorch; no se publican variantes GGUF, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-650 | no disponible | 2048 (entrenamiento) | sin benchmarks publicados | apache-2.0 | HF (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible en esta ficha | no disponible | licencia Gemma (segun modelo base) | HF oficial de Google |
| NOVA-Spark-7-0101-Early (etapa previa) | no disponible | no disponible | no disponible | apache-2.0 (segun proyecto) | HF de cortex-ai-nova |
| Polar-Bear-N1 (etapa 1) | no disponible | no disponible | no disponible | no disponible | HF de cortex-ai-nova |

No se dispone de datos verificados de parametros, contexto ni rendimiento de los modelos comparados en la informacion proporcionada; la comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint experimental y temprano: la propia model card lo etiqueta como experimental y advierte de que la configuracion descrita no implica resultados de entrenamiento verificados.
- Riesgo de alucinacion: al estar entrenado sobre datos sinteticos destilados de terceros y con solo 200 pasos configurados, la fidelidad factual no esta garantizada.
- Olvido catastrofico: el proyecto intenta retener capacidades de etapas previas, pero no hay evaluacion que confirme que el conocimiento de animales o de programacion se conserve tras la etapa 3.
- Contexto limitado: la longitud maxima de secuencia configurada es de 2048 tokens, insuficiente para tareas que requieran ventanas largas.
- Idiomas: no hay lista oficial de idiomas soportados; el ruso se menciona de forma cualitativa y el multilingue solo aparece en los tags.
- Licencia: se declara apache-2.0, pero al derivar de google/gemma-4-E4B-it conviene verificar la compatibilidad con la licencia del modelo base antes de uso comercial.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta; no hay issues, demos ni evaluaciones de terceros.
- Soporte de tool calling y agentes no documentado, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
