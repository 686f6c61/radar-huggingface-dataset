# mradermacher/awkweave-7b-i1-GGUF

## Resumen

awkweave-7b-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base asterbraid/awkweave-7b, un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) especializado en generación de código, con un enfoque particular en el lenguaje AWK y en la conversión de texto a código. El modelo base está construido sobre una arquitectura derivada de Qwen, según indican las etiquetas de la model card, y ha sido entrenado con los datasets asterbraid/awkweave-data y asterbraid/awkweave-realistic-data, con verificación de ejecución del código generado.

La relevancia de esta ficha radica en que el repositorio que nos ocupa no es el modelo original, sino el conjunto de cuantizaciones con imatrix (denominadas i1) que permiten ejecutar el modelo en hardware de consumo. El autor ofrece 25 variantes de cuantización que van desde IQ1_S (2,0 GB) hasta Q6_K (6,4 GB), lo que posibilita desplegar el modelo en GPUs consumer con VRAM limitada o incluso en CPU mediante llama.cpp.

El modelo está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y declara el inglés como único idioma de entrenamiento. Su especialización en AWK y generación de código verificado lo posiciona como una herramienta de nicho para tareas de automatización de shell y transformación de texto estructurado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen (según etiquetas de la model card) |
| Parámetros totales | 7.615.616.512 (aproximadamente 7,6 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (variantes i1 con imatrix) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base original en safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta "qwen" incluida en los tags de la model card y de la librería transformers. El modelo base asterbraid/awkweave-7b es un transformer de aproximadamente 7,6 mil millones de parámetros, lo que sugiere una arquitectura densa (no MoE) típica de la familia Qwen de 7B. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El aspecto técnico más destacable es el uso de verificación de ejecución durante el entrenamiento ("execution-verified" en los tags), lo que implica que el modelo fue ajustado con ejemplos de código AWK que se validaron ejecutándolos, no solo comparando texto. Los datasets asterbraid/awkweave-data y asterbraid/awkweave-realistic-data sugieren una mezcla de ejemplos sintéticos y casos realistas de uso de AWK. Las cuantizaciones i1 de mradermacher utilizan ficheros imatrix (importance matrix) para preservar mejor la calidad en tasas de bits bajas, una técnica que mejora la perplejidad de las cuantizaciones IQ frente a las K-quants estándar de tamaño similar.

## Capacidades

- Generación de código, con especialización declarada en el lenguaje AWK y en tareas de conversión de texto a código.
- Generación de scripts de transformación de texto y procesamiento de flujos estructurados.
- Conversación multi-turno (etiqueta "conversational" en la model card).
- Capacidad de ejecución verificada: el modelo fue entrenado con código validado por ejecución, lo que debería reducir errores sintácticos en AWK.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Automatización de procesamiento de logs en servidores: el modelo puede generar scripts AWK para filtrar, agregar y resumir ficheros de log de gran tamaño, una tarea para la que AWK es especialmente eficiente y donde el ajuste específico del modelo reduce la necesidad de correcciones manuales.

- Generación de pipelines de transformación de texto en entornos Unix: integrado en herramientas de línea de comandos o en editores, el modelo convierte descripciones en lenguaje natural en scripts AWK listos para ejecutar, aprovechando el entrenamiento con verificación de ejecución.

- Asistencia en migración de scripts legacy: equipos que mantienen código AWK antiguo pueden usar el modelo para explicar, modernizar o portar fragmentos a otros lenguajes, gracias a su conocimiento especializado del lenguaje.

- Educación y formación en AWK: el modelo puede generar ejemplos didácticos y explicar construcciones del lenguaje, útil en cursos de administración de sistemas y bioinformática (donde AWK es común para procesar ficheros tabulares).

- Procesamiento de datos biomédicos y genómicos: AWK se usa habitualmente para manipular ficheros VCF, BED y TSV; el modelo puede generar los one-liners necesarios para tareas repetitivas de filtrado y agregación.

- Despliegue en local para equipos con privacidad estricta: al ofrecerse en cuantizaciones desde 2,0 GB, puede ejecutarse en portátiles y estaciones de trabajo sin conexión, lo que permite usarlo sobre código propietario sin enviar datos a la nube.

- Integración en pipelines de CI/CD para validación de scripts: dado su enfoque en código verificado, puede emplearse para generar y comprobar scripts AWK en tareas de build o de procesamiento de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,0 GB (IQ1_S) y 6,4 GB (Q6_K) solo para los pesos; hay que añadir el espacio para el contexto KV cache, que puede oscilar entre 1 y varios GB según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para las cuantizaciones Q4_K_M y superiores; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 y H100 son válidas. Las cuantizaciones IQ2 e IQ3 caben en GPUs de 4-6 GB.
- Cabe en GPU consumer: sí, en todas las cuantizaciones; las variantes Q4_K_S y Q4_K_M (4,6-4,8 GB) son las más equilibradas para GPUs de 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La model card indica endpoints_compatible, lo que sugiere compatibilidad con servidores de inferencia tipo OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada; dependerá del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awkweave-7b-i1-GGUF | 7,6 B | no disponible | AWK y generación de código verificada | Apache 2.0 | GGUF en HF |
| Qwen2.5-Coder-7B | 7,6 B | 32 K (típico de la familia) | Código generalista | Apache 2.0 | safetensors y GGUF |
| CodeLlama-7B | 6,7 B | 16 K | Código generalista | Llama 2 custom | safetensors y GGUF |
| DeepSeek-Coder-6.7B | 6,7 B | 16 K | Código generalista | DeepSeek license | safetensors y GGUF |

La comparativa se ofrece a título orientativo: los datos de contexto de los modelos alternativos no proceden de la información proporcionada para este modelo y deben verificarse en sus respectivas fichas. awkweave-7b se diferencia por su especialización vertical en AWK, frente al enfoque generalista de los otros tres.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés según la model card; su rendimiento en castellano u otros idiomas no está garantizado.
- Es un modelo de nicho centrado en AWK; su rendimiento en lenguajes de programación generalistas probablemente sea inferior al de modelos de código especializados de tamaño similar.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en explicaciones de código y en la generación de scripts complejos; se recomienda validar la ejecución antes de usar en producción.
- No se dispone de información sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base no ofrece garantías; conviene revisar la ficha de asterbraid/awkweave-7b para condiciones adicionales.
- Las cuantizaciones de muy baja calidad (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El repositorio ocupa 89,0 GB en total por incluir todas las variantes; conviene descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/awkweave-7b-i1-GGUF
- Modelo base: https://huggingface.co/asterbraid/awkweave-7b
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/awkweave-7b-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#awkweave-7b-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de entrenamiento realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
