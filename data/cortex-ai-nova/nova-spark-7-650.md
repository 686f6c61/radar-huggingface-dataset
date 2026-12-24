# cortex-ai-nova/NOVA-Spark-7-650

## Resumen

NOVA-Spark-7-650 es un checkpoint experimental de la serie NOVA-Spark desarrollada por Cortex AI, obtenido mediante ajuste fino con LoRA sobre el modelo base google/gemma-4-E4B-it. Se distribuye como modelo fusionado (merged) en formato safetensors y se presenta como la tercera etapa de un proyecto de desarrollo iterativo que persigue mejorar razonamiento, matematicas, programacion y logica sin perder las capacidades adquiridas en etapas anteriores (conocimiento sobre animales en la primera etapa y codigo en la segunda).

El modelo se etiqueta con el pipeline any-to-any, aunque la model card no detalla capacidades de audio o video; las capacidades documentadas se centran en generacion de texto, razonamiento matematico y logico, generacion y depuracion de codigo, conocimiento sobre animales, subtitulado de imagenes (image captioning) y razonamiento en ruso. El proyecto emplea datos sinteticos destilados de modelos como Claude Opus, GPT-5.5, glm-5.2 y MiniMax-M3, ademas de conjuntos publicos de matematicas y logica.

Es relevante ahora como ejemplo de un flujo de trabajo de bajo coste (LoRA con Unsloth en una NVIDIA T4 de Google Colab, 200 pasos configurados, longitud maxima de 2048) que produce checkpoints publicados de forma abierta. Su propio autor lo marca como experimental, early checkpoint y pre-checkpoint, y lo sustituye por una version posterior (NOVA-Spark-7-950), por lo que debe tratarse como material de investigacion mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4, image-text-to-text) |
| Parametros totales | No disponible (el repo indica que el recuento de parametros del modelo base google/gemma-4-E4B-it no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; la longitud maxima de secuencia configurada en el entrenamiento fue de 2048 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se mencionan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles en el campo de metadatos; la model card describe razonamiento en ruso y etiquetas de multilingue |
| Licencia | Apache 2.0 (en el repo); la licencia del modelo base google/gemma-4-E4B-it no se detalla en la informacion proporcionada |
| Formato de pesos | Safetensors (biblioteca peft, modelo fusionado/merged) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 etiquetado como image-text-to-text, y se ajusta mediante LoRA de rango 16 usando Unsloth, biblioteca peft y entrenamiento en Google Colab sobre una NVIDIA Tesla T4. La configuracion documentada es: pasos configurados 200, tamano de lote efectivo 8, tasa de aprendizaje 1e-4 y longitud maxima de secuencia 2048 tokens. Los adaptadores se fusionan en los pesos finales, de modo que el repositorio es de 16.0 GB.

La model card describe un proceso de entrenamiento multi-etapa (multi-stage training) dividido en tres fases: Polar-Bear-N1, centrada en conocimiento y descripcion de animales; NOVA-Spark-7-0101-Early, centrada en programacion, terminal y depuracion; y NOVA-Spark-7-0650 (este checkpoint), centrada en matematicas, logica y razonamiento en ruso, intentando conservar lo aprendido en las fases previas. Los datos provienen de mas de 25 conjuntos de Hugging Face, en su mayoria sinteticos o destilados de modelos cerrados (Claude Opus 4.6 y 4.5, GPT-5.5, glm-5.2, MiniMax-M3, gpt-oss-120b), junto con conjuntos de matematicas y logica como OpenR1-Math-220k, NuminaMath-CoT, OpenMathReasoning y gsm8k, y datos de animales como Animal-Caption y Other-Animals-10. La propia model card advierte de que la lista de fuentes de datos no garantiza que todos los ejemplos se procesaran durante el entrenamiento y que los valores de configuracion no deben interpretarse como resultados de entrenamiento verificados de forma independiente. No se documenta el uso de RLHF, DPO ni tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional y de tipo asistente (etiquetas conversational, chatbot, assistant).
- Razonamiento matematico y resolucion de problemas multi-paso con cadena de pensamiento.
- Razonamiento logico y puzles de deduccion.
- Generacion de codigo, analisis y depuracion, con enfasis en trazas de terminal y linea de comandos.
- Conocimiento y descripcion de animales y fauna.
- Subtitulado de imagenes (image captioning), segun las etiquetas y el pipeline any-to-any.
- Razonamiento en ruso, con etiqueta de multilingue.
- Capacidades multimodales heredadas del modelo base Gemma 4 E4B IT (tipo image-text-to-text).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Asistente de programacion en el terminal: el modelo se entrena con trazas de depuracion y comandos de terminal, por lo que puede utilizarse para sugerir comandos, interpretar mensajes de error y proponer parches en un entorno interactivo.
- Tutoria de matematicas de nivel escolar y preuniversitario: los datos de GSM8K, NuminaMath-CoT y OpenMathReasoning favorecen explicaciones paso a paso de problemas aritmeticos y algebraicos.
- Generacion de puzles y problemas de logica con solucion razonada: los conjuntos de logical-puzzles-cot y logic-problems-reasoning-dataset lo hacen adecuado para generar y resolver acertijos de forma interactiva.
- Razonamiento en ruso para usuarios de habla rusa: los dataset s85io/math-logic-ru y Helio-Reasoning-50K-RU apuntan a un uso especifico en matematicas y logica en ese idioma.
- Descripcion automatica de imagenes de fauna: el entrenamiento en Animal-Caption y Other-Animals-10 permite usarlo en catalogacion y etiquetado de imagenes de animales.
- Prototipado academico de pipelines de destilacion y ajuste fino: por su tamano de 4B activos y su entrenamiento en T4, sirve como base para experimentos de investigacion con LoRA y datos sinteticos sobre un modelo abierto.
- Evaluacion comparativa de checkpoints intermedios: al existir etapas anteriores (Polar-Bear-N1, 0101-Early) y posteriores (950), es util para estudiar como evoluciona o se degrada el rendimiento entre fases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia general del modelo base de 4B activos en bfloat16, se requiere aproximadamente 8-9 GB de VRAM para pesos en precision completa y alrededor de 5-6 GB en cuantizacion de 8 bits; no obstante, el repositorio de 16.0 GB y la falta de parametros totales verificados impiden confirmar esta cifra.
- GPU recomendadas: NVIDIA Tesla T4 fue la GPU usada en el entrenamiento; para inferencia se recomiendan GPUs con al menos 16 GB de VRAM (RTX 4080, RTX 4090, L4, A100, H100) para operar con holgura en precision nativa.
- Cabe en GPU de consumo: previsiblemente si, en GPUs con 16-24 GB (RTX 4060 Ti 16GB, RTX 4080, RTX 4090) y en cuantizacion de 8/4 bits si se generan pesos GGUF; no se proporcionan conversiones GGUF publicadas.
- Opciones de despliegue: al ser un modelo safetensors/peft, es compatible con transformers y vLLM; llama.cpp y Ollama requeririan convertir previamente los pesos a GGUF. TGI no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-Spark-7-650 | No disponible (base Gemma 4 E4B IT) | No disponible (entrenamiento a 2048) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, checkpoint experimental |
| google/gemma-4-E4B-it | No disponible (familia E4B de Gemma 4) | No disponible | Sin datos en la informacion disponible | No disponible | Hugging Face, modelo base oficial |
| NOVA-Spark-7-950 | No disponible | No disponible | Sin datos en la informacion disponible | No disponible | Hugging Face, version posterior del mismo proyecto (new_version en la model card) |

La comparacion con alternativas de otros desarrolladores no es posible con los datos proporcionados. Respecto a su propio modelo base, NOVA-Spark-7-650 anade ajuste con datos sinteticos de razonamiento, codigo y fauna, pero al ser un checkpoint experimental sin evaluacion publicada no hay evidencia de mejora frente a google/gemma-4-E4B-it. El autor indica que la version siguiente, NOVA-Spark-7-950, sustituye a este checkpoint.

## Limitaciones y advertencias

- Modelo marcado por su propio autor como experimental, early checkpoint y pre-checkpoint, pensado para desarrollo e investigacion, no para produccion.
- Sin benchmarks publicados: no existe evidencia cuantitativa de mejora en matematicas, logica o codigo frente al modelo base.
- Riesgo elevado de alucinacion: los datos de entrenamiento son mayoritariamente sinteticos y destilados de modelos cerrados, lo que puede arrastrar errores y sesgos de los profesores.
- El proyecto declara objetivos de retencion de capacidades entre etapas, lo que implica un riesgo conocido de olvido catastrofico (catastrophic forgetting) no evaluado.
- La lista de dataset puede no reflejar el uso real de todos los ejemplos, segun advierte la propia model card; la configuracion de entrenamiento (200 pasos, LR 1e-4, rank 16) no debe tomarse como resultados verificados.
- Contexto de entrenamiento limitado a 2048 tokens: las tareas que exijan ventanas mas largas pueden degradarse aunque el modelo base las soporte.
- Idiomas no declarados en los metadatos; el soporte multilingue se describe solo de forma generica con enfasis en ruso.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero la licencia del modelo base google/gemma-4-E4B-it no aparece en la informacion proporcionada y conviene verificarla antes de uso comercial.
- Tamano del repositorio de 16.0 GB sin recuento de parametros verificado: no debe inferirse VRAM ni numero de parametros a partir del tamano de los pesos.
- Capacidades multimodales (image-text-to-text) heredadas del modelo base, pero sin evaluacion propia documentada; el soporte de tool calling o agentes no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-650
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Version posterior del proyecto: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Dataset del proyecto: https://huggingface.co/datasets/cortex-ai-nova/Insider-Nano
