# Clobax-Creator/DVI-MODEL-8B

## Resumen

DVI-MODEL-8B es un modelo de lenguaje de aproximadamente 7,6 mil millones de parámetros publicado por el usuario Clobax-Creator en Hugging Face. Se trata de un modelo fusionado mediante SLERP (interpolación lineal esférica) a partir de dos modelos base de la familia Qwen2.5: Qwen/Qwen2.5-7B-Instruct y gaotang/RM-R1-DeepSeek-Distilled-Qwen-7B, según los metadatos del Hub. La model card, sin embargo, describe la fusión entre DeepSeek-R1-Distill-Qwen-7B y Qwen2.5-Coder-7B-Instruct, lo que supone una discrepancia entre la documentación y los metadatos declarados.

El objetivo declarado de la fusión es combinar el razonamiento paso a paso (cadena de pensamiento) con capacidades de generación y depuración de código. El modelo se distribuye en formato safetensors con precisión float16, licencia Apache 2.0 y soporte declarado únicamente para inglés. Su relevancia es limitada: se trata de un experimento comunitario con 120 descargas y sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (Qwen2.5) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2.5, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parámetros. El modelo no se ha entrenado desde cero: es el resultado de una fusión de pesos mediante SLERP, una técnica de interpolación esférica entre dos checkpoints del mismo espacio de parámetros. La configuración YAML incluida en la model card especifica un rango de capas [0, 28] para ambos modelos fuente, con valores de interpolación `t` variables por tipo de capa: para `self_attn` se aplican valores [0, 0.5, 0.3, 0.7, 1] y para `mlp` valores [1, 0.5, 0.7, 0.3, 0], con un valor por defecto de 0.5. El modelo base de referencia para la fusión es Qwen2.5-Coder-7B-Instruct y el dtype de salida es float16.

No se documenta ningún entrenamiento adicional posterior a la fusión: no hay datos sobre número de tokens, composición del dataset, RLHF, DPO ni ninguna otra fase de alineamiento. La model card lo indica explícitamente al señalar que es un modelo fusionado sin alineamiento RLHF/DPO posterior a la fusión. Tampoco se describen innovaciones técnicas propias más allá del propio procedimiento de merge. Existe una inconsistencia relevante: los metadatos del Hub listan como modelos base Qwen/Qwen2.5-7B-Instruct y gaotang/RM-R1-DeepSeek-Distilled-Qwen-7B, mientras que la model card describe la fusión de DeepSeek-R1-Distill-Qwen-7B y Qwen2.5-Coder-7B-Instruct. No es posible determinar a partir de la información disponible cuál de las dos descripciones refleja la fusión realmente ejecutada.

## Capacidades

- Generación de texto en inglés con formato de chat ChatML (etiquetas `im_start` e `im_end`).
- Razonamiento paso a paso: la model card indica que el modelo puede emitir bloques de razonamiento delimitados por etiquetas think antes de la respuesta final, dependiendo de la complejidad del prompt.
- Generación de código y resolución de problemas algorítmicos: funciones, scripts y explicación de lógica compleja.
- Depuración y análisis de código, según el uso previsto declarado por el autor.
- Seguimiento de instrucciones conversacionales multi-turno mediante plantilla de chat.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso estructurado más allá de la cadena de pensamiento implícita.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de pensamiento configurable.

## Casos de uso

- Asistente de programación en línea de comandos: el modelo puede recibir un prompt con un problema algorítmico y devolver una función en Python junto con su complejidad temporal, como muestra el ejemplo de la model card (detección de ciclos en grafos dirigidos). Es adecuado porque la fusión busca precisamente combinar razonamiento y síntesis de código.
- Explicación de lógica compleja: para fragmentos de código o algoritmos que el desarrollador no comprende, el modelo puede generar una explicación paso a paso aprovechando los bloques de razonamiento que emite antes de la respuesta final.
- Prototipado de scripts y utilidades: generación de funciones y scripts en un entorno de desarrollo local con `transformers`, usando `device_map="auto"` y precisión float16, sin necesidad de infraestructura de servido compleja.
- Apoyo a la depuración: dado un fragmento de código y un mensaje de error, el modelo puede proponer hipótesis de causa y correcciones, siempre que el desarrollador revise y pruebe la salida antes de aplicarla.
- Generación de documentación técnica: a partir de código fuente, el modelo puede redactar comentarios y explicaciones en inglés, aprovechando su capacidad de seguir instrucciones en formato chat.
- Evaluación comparativa de técnicas de merge: para investigadores interesados en fusión de modelos, este checkpoint sirve como caso de estudio reproducible de SLERP con valores de `t` diferenciados por tipo de capa (atención frente a MLP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15,2 GB solo para los pesos (7,6 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-18 GB de VRAM.
- GPU recomendadas: A100 40 GB, H100, L40S o similares para servido en producción; en consumer, una RTX 4090 (24 GB) puede cargar el modelo en float16 con margen.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 (24 GB) en float16; en GPUs de 12-16 GB sería necesario cuantizar, pero no se publican versiones cuantizadas oficiales.
- Opciones de despliegue: la model card solo documenta `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DVI-MODEL-8B | ~7,6 B | No disponible | Apache 2.0 | Hugging Face (120 descargas) |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | No disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente adoptado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | ~7,6 B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct | ~7,6 B | No disponible en esta ficha | Apache 2.0 | Hugging Face |

Los tres modelos de referencia son los progenitores declarados en la model card y en los metadatos. DVI-MODEL-8B no aporta datos de rendimiento que permitan compararlo cuantitativamente con ellos; su única diferencia verificable es el procedimiento de fusión SLERP y la ausencia de alineamiento posterior. No se dispone de información suficiente para comparar contexto, benchmarks ni calidad de salida frente a los modelos base.

## Limitaciones y advertencias

- Alucinación de APIs y librerías: la propia model card advierte de que el modelo puede inventar APIs de librerías poco conocidas; todo el código generado debe revisarse y probarse antes de llevarlo a producción.
- Mezcla de etiquetas de razonamiento: al ser una fusión sin alineamiento posterior, el modelo puede mezclar o emitir de forma inconsistente las etiquetas think procedentes del modelo de razonamiento.
- Ausencia de RLHF/DPO posterior a la fusión: no hay garantías de alineamiento, seguridad ni consistencia conversacional equivalentes a las de un modelo instruido convencional.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será inferior.
- Discrepancia de documentación: los metadatos del Hub y la model card describen fusiones con modelos base distintos; conviene verificar los pesos reales antes de confiar en las capacidades declaradas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de modelos con licencias propias, conviene revisar las condiciones de los modelos progenitores.
- Madurez del proyecto: 120 descargas, 0 likes, sin benchmarks ni comunidad de usuarios; no hay evidencia pública de robustez en producción.
- Gobernanza del repositorio: la model card indica que el creador tiene 11 años y que la cuenta está supervisada por su madre; esto no afecta a la licencia, pero conviene tenerlo en cuenta al evaluar el mantenimiento del proyecto.
- Contexto: no se documenta la longitud de contexto soportada, por lo que no debe asumirse la ventana de Qwen2.5 sin verificarla empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Modelo base declarado en metadatos: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo base declarado en metadatos: https://huggingface.co/gaotang/RM-R1-DeepSeek-Distilled-Qwen-7B
- Modelo base declarado en la model card: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base declarado en la model card: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
