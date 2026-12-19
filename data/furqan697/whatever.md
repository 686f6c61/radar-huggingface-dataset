# Furqan697/WHatever

## Resumen

WHatever es un fine-tune conversacional del modelo Jackrong/Qwopus3.5-0.8B-v3, una variante de la familia Qwen3.5 de 0,8B de parametros. Lo desarrolla el usuario Furqan697 y se publica en Hugging Face como un modelo multimodal de tipo image-text-to-text, aunque la model card lo describe como un fine-tune conversacional con pesos fusionados en 16 bits. El modelo resuelve el ajuste de un modelo pequeno de proposito general hacia un estilo de respuesta conversacional inspirado en Claude Opus 4.6, incorporando ademas datos de razonamiento matematico, generacion de codigo y function calling.

La relevancia de este modelo radica en su tamano reducido (873 millones de parametros) y su contexto nativo de 8192 tokens, lo que permite desplegarlo en hardware de consumo. El entrenamiento se realizo con LoRA (rank 16, alpha 32) sobre 4670 ejemplos filtrados y deduplicados, con una unica epoca y una tasa de aprendizaje de 1e-05. El repositorio incluye el adaptador LoRA en la subcarpeta `adapter/`, junto con generaciones de referencia y informes de transparencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags del repositorio) |
| Parametros totales | 873.438.784 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (heredada de la configuracion base) |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits fusionados) |
| Idiomas soportados | no disponible |
| Licencia | other (pendiente de verificacion de terminos upstream) |
| Formato de pesos | safetensors (merged-16bit) |

## Arquitectura y entrenamiento

El modelo parte de Jackrong/Qwopus3.5-0.8B-v3, una variante de Qwen3.5, y se ajusta mediante LoRA con rank 16 y alpha 32. El entrenamiento se realizo durante 1,0 epoca con una tasa de aprendizaje de 1e-05 y una longitud maxima de secuencia de 8192 tokens, coincidente con la ventana de contexto nativa de la configuracion base. Tras el filtrado, deduplicacion y auditoria de longitud, se utilizaron 4670 ejemplos de entrenamiento.

Los datos de entrenamiento provienen de cinco conjuntos: HuggingFaceH4/ultrachat_200k (conversacion), meta-math/MetaMathQA (matematicas), nvidia/OpenCodeReasoning (razonamiento de codigo), stindardlogic/openai-function-calling-5k (function calling) y TeichAI/Claude-Opus-4.6-Reasoning-887x. De este ultimo se extrajeron 885 filas de estilo Opus 4.6 conservando solo las respuestas finales y descartando las etiquetas think. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en estilo Claude, segun la model card.
- Razonamiento matematico, entrenado con MetaMathQA.
- Razonamiento de codigo, entrenado con OpenCodeReasoning.
- Soporte de function calling / tool calling, entrenado con openai-function-calling-5k.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en el Hub (compatible con la familia Qwen3.5), aunque la model card no detalla tareas de vision.
- Conversaciones multi-turno dentro de la ventana de 8192 tokens.
- Etiquetas think mencionadas en la model card como parte de los datos de origen, descartadas en el entrenamiento final.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar dialogos multi-turno dentro de 8192 tokens de contexto, adecuado para entornos de escritorio o prototipos donde no se dispone de GPU de datacenter.
- Generacion de codigo asistida en editores: al estar entrenado con OpenCodeReasoning, puede integrarse en extensiones de IDE para autocompletado y explicacion de fragmentos, con baja latencia gracias a su tamano de 0,8B.
- Resolucion de problemas matematicos basicos: el ajuste con MetaMathQA permite usarlo en tutores o validadores de ejercicios de nivel escolar.
- Integracion en pipelines de agentes con function calling: el entrenamiento con openai-function-calling-5k facilita la invocacion estructurada de herramientas en flujos automatizados.
- Prototipado de chatbots con estilo de respuesta Claude: util para evaluar estilos conversacionales antes de migrar a modelos mayores.
- Educacion y experimentacion en fine-tuning: el repositorio incluye el adaptador LoRA y generaciones de referencia, lo que lo convierte en un caso de estudio para investigar ajuste de modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB en 16 bits (coincide con el tamano del repositorio); en cuantizacion de 8 bits rondaria 1 GB y en 4 bits unos 0,5-0,6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en 16 bits; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En datacenter, A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (segun la model card), y previsiblemente llama.cpp, Ollama o vLLM si se generan conversiones GGUF o se adapta el formato, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Furqan697/WHatever | 0,8B | 8192 | other | Fine-tune conversacional de Qwen3.5 con LoRA |
| Jackrong/Qwopus3.5-0.8B-v3 | 0,8B | no disponible | no disponible | Modelo base del fine-tune |
| Qwen3.5-0.8B (oficial) | 0,8B | no disponible | no disponible | Familia base de Qwen3.5 |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia esta marcada como `other` pendiente de verificacion de los terminos de Qwen3.5 y de los conjuntos de datos utilizados.
- El slice de Opus 4.6 se destila a partir de salidas de Claude Opus 4.6; conviene revisar los terminos de Anthropic antes de cualquier uso comercial.
- El modelo no es un producto oficial de Anthropic ni de Claude, segun advierte la propia model card.
- Al tratarse de un modelo de 0,8B, es esperable un riesgo elevado de alucinacion y una capacidad de razonamiento limitada en comparacion con modelos mayores.
- No se documentan idiomas soportados; el entrenamiento se basa en datasets mayoritariamente en ingles.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de su rendimiento frente al modelo base.
- El contexto maximo de 8192 tokens limita tareas que requieran ventanas mas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Furqan697/WHatever
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.5-0.8B-v3
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset openai-function-calling-5k: https://huggingface.co/datasets/stindardlogic/openai-function-calling-5k
- Dataset Claude-Opus-4.6-Reasoning-887x: https://huggingface.co/datasets/TeichAI/Claude-Opus-4.6-Reasoning-887x
