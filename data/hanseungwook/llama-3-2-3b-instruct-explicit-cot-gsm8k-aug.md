# hanseungwook/Llama-3.2-3B-Instruct-explicit-cot-gsm8k-aug

## Resumen

Llama-3.2-3B-Instruct-explicit-cot-gsm8k-aug es un ajuste fino (fine-tuning) supervisado del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario hanseungwook en Hugging Face. El modelo ha sido entrenado con supervisión explícita de cadena de pensamiento (chain-of-thought, CoT) sobre el conjunto de datos GSM8K-Aug, una variante aumentada del benchmark GSM8K de problemas matemáticos de nivel escolar. Los pesos se distribuyen como un modelo causal estándar ya fusionado (el adaptador LoRA, si lo hubo, está integrado en los pesos finales).

El interés de este checkpoint es acotado pero técnico: según la model card, se trata del "profesor" de CoT explícito utilizado para inicializar el entrenamiento LOTUS sobre GSM8K-Aug en experimentos de razonamiento latente. Es decir, no es un modelo de propósito general pensado para producción, sino una pieza de un pipeline de investigación sobre destilación o transferencia de razonamiento.

Arquitectura transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros totales (aproximadamente 3,6 mil millones), licencia Llama 3.2 y formato de pesos safetensors. El repositorio ocupa 7,2 GB y acumula 248 descargas con 0 likes en el momento de la consulta. No se dispone de información sobre idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con 3,6 mil millones de parámetros, y se ajusta de forma supervisada sobre GSM8K-Aug con supervisión de cadena de pensamiento explícita. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset más allá de su nombre, ni si se emplearon técnicas de RLHF o DPO adicionales. Tampoco especifica hiperparámetros como tasa de aprendizaje, número de épocas o estrategia de enmascaramiento de la pérdida.

La innovación técnica declarada es el uso de este checkpoint como profesor de CoT explícito para inicializar el entrenamiento LOTUS (razonamiento latente) sobre GSM8K-Aug. Esto sugiere un esquema en el que el modelo genera cadenas de razonamiento explícitas que sirven de señal para un estudiante que aprende a razonar en espacio latente. No se documentan en la información disponible innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Instruct.
- Razonamiento matemático de nivel escolar con cadenas de pensamiento explícitas, fruto del ajuste sobre GSM8K-Aug.
- Resolución de problemas aritméticos de varios pasos mediante CoT supervisado.
- Soporte de tool calling / function calling: no confirmado en la model card (el modelo base lo soporta, pero el ajuste fino no lo garantiza).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles en los metadatos.
- Modo de pensamiento (thinking mode): no se menciona; el CoT es explícito en la salida, no un modo separado.

## Casos de uso

- Investigación sobre razonamiento latente: servir como profesor de CoT explícito para generar trazas de razonamiento que inicialicen o supervisen el entrenamiento de modelos LOTUS u otros esquemas de destilación de razonamiento.
- Generación de datos sintéticos de CoT matemático: producir cadenas de pensamiento paso a paso sobre problemas de GSM8K-Aug para ampliar datasets de entrenamiento de modelos más pequeños.
- Reproducción de experimentos académicos: al ser un checkpoint publicado con pesos fusionados, permite replicar los resultados del pipeline de investigación del autor sin necesidad de reentrenar.
- Evaluación comparativa de CoT explícito frente a razonamiento latente: medir la diferencia de precisión y de longitud de traza entre este modelo y su estudiante latente sobre el mismo conjunto de problemas.
- Fine-tuning posterior para dominios matemáticos específicos: partir de un modelo ya alineado con CoT explícito como inicialización para tareas de aritmética aplicada.
- Estudio de la fidelidad del razonamiento: analizar si las cadenas de pensamiento generadas son causalmente relevantes para la respuesta final en problemas de varios pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB para pesos, más overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-explicit-cot-gsm8k-aug | 3,6 B | no disponible | CoT explícito sobre GSM8K-Aug | llama3.2 | Hugging Face (248 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B aprox. | 128 K (según model card oficial) | Instruct generalista | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B aprox. | 32 K (según model card oficial) | Instruct generalista con matemáticas | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K (según model card oficial) | Instruct generalista con razonamiento | MIT | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de sus model cards oficiales; los de este checkpoint no están confirmados en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general; su ajuste está centrado en GSM8K-Aug y puede degradar el rendimiento en otras tareas respecto al modelo base.
- Riesgo de alucinación: al ser un modelo de 3,6 B parámetros ajustado con CoT, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio matemático de GSM8K.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Llama-3.2-3B-Instruct.
- Limitaciones de contexto e idioma: no especificadas; los metadatos no declaran idiomas soportados y la longitud de contexto no se confirma.
- Restricciones de licencia: licencia Llama 3.2, que impone condiciones de uso comercial, obligaciones de atribución y restricciones de redistribución; es necesario revisar los términos completos antes de un uso en producción.
- Caveat para producción: el autor no publica métricas de evaluación ni detalles de entrenamiento, por lo que no hay garantías cuantificables de calidad; el checkpoint está pensado como pieza de un pipeline de investigación, no como servicio final.
- El repositorio tiene 0 likes y 248 descargas, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hanseungwook/Llama-3.2-3B-Instruct-explicit-cot-gsm8k-aug
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
