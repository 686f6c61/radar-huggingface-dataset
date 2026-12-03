# hanseungwook/Llama-3.2-1B-Instruct-explicit-cot-csqa

## Resumen

Llama-3.2-1B-Instruct-explicit-cot-csqa es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario hanseungwook. El modelo ha sido entrenado con supervisión explícita de cadena de pensamiento (chain-of-thought, CoT) sobre el conjunto de datos CommonsenseQA, un benchmark de razonamiento de sentido común con preguntas de opción múltiple. Los pesos publicados son un modelo causal estándar ya fusionado (el adaptador LoRA, si lo hubo, está integrado en los pesos finales).

La relevancia de este checkpoint es instrumental: según la model card, se trata del "profesor" (teacher) de CoT explícito utilizado para inicializar el entrenamiento LOTUS sobre CommonsenseQA en experimentos de razonamiento latente. Es decir, no es un modelo pensado para uso general en producción, sino una pieza de un pipeline de investigación sobre destilación o transferencia de razonamiento explícito a razonamiento latente.

Con 1.235.814.400 parámetros reales (según safetensors) y un repositorio de 2,5 GB, se enmarca en la gama ultraligera de la familia Llama 3.2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset más allá de CommonsenseQA ni los hiperparámetros utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos fusionados tras fine-tuning |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.2 1B soporta 128k tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero no se documenta en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, propia de la familia Llama 3. Sobre esta base se aplicó un fine-tuning supervisado con ejemplos de cadena de pensamiento explícita sobre CommonsenseQA. La model card indica que los pesos son un modelo causal estándar con el adaptador LoRA ya fusionado, lo que simplifica su carga con `transformers` sin necesidad de cargar adaptadores PEFT por separado.

No se especifican en la información disponible el número de tokens de entrenamiento, la proporción de datos de CommonsenseQA frente a otros datasets, ni si se aplicaron etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del uso de supervisión CoT explícita como paso previo al entrenamiento LOTUS (razonamiento latente). El propósito declarado es servir de inicialización para un profesor de CoT explícito, no de modelo final de razonamiento latente.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento de sentido común sobre preguntas de opción múltiple, específicamente el formato de CommonsenseQA.
- Producción de cadenas de pensamiento explícitas (pasos intermedios de razonamiento) antes de la respuesta final, gracias a la supervisión CoT.
- Soporte de conversación multi-turno según el formato de chat del modelo base.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta capacidad de visión, audio ni modo thinking con etiquetas think.
- Capacidades multilingües: no documentadas en esta ficha, aunque el modelo base es multilingüe.

## Casos de uso

- Investigación sobre razonamiento latente: el checkpoint sirve como profesor de CoT explícito para inicializar el entrenamiento LOTUS sobre CommonsenseQA, tal y como declara el autor. Es su uso principal y documentado.
- Destilación de razonamiento: puede emplearse para generar trazas de razonamiento explícito que sirvan como datos de entrenamiento para modelos más pequeños o para técnicas de razonamiento latente.
- Evaluación de CoT en modelos pequeños: permite estudiar hasta qué punto un modelo de 1,2B parámetros puede producir cadenas de pensamiento coherentes en tareas de sentido común.
- Baseline en benchmarks de CommonsenseQA: útil como referencia de un modelo ajustado con CoT explícito frente a variantes con razonamiento latente o sin CoT.
- Generación de explicaciones para QA de opción múltiple: el modelo puede producir justificaciones paso a paso de por qué una opción es correcta, útil para anotación asistida o análisis cualitativo.
- Prototipado educativo o de demostración: por su tamaño reducido (2,5 GB en safetensors), puede ejecutarse en entornos con recursos limitados para mostrar el funcionamiento de CoT en modelos pequeños.
- Fine-tuning posterior sobre dominios específicos de sentido común: al ser un checkpoint ya fusionado y ligero, sirve como punto de partida para ajustes adicionales en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,7-0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para cuantización 4 bits basta con GPUs de 2-4 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs dedicadas de los últimos años, e incluso en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles, y previsiblemente llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-explicit-cot-csqa | 1,24B | no disponible | Fine-tuning CoT explícito en CommonsenseQA | llama3.2 | Hugging Face (254 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k (según model card oficial) | Instruct generalista | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k (según model card oficial) | Instruct generalista multilingüe | Apache 2.0 | Hugging Face (oficial) |
| TinyLlama-1.1B-Chat | 1,1B | 2k (según model card oficial) | Chat generalista | Apache 2.0 | Hugging Face (oficial) |

La comparativa con alternativas generalistas no es del todo equitativa: este checkpoint está especializado en CoT sobre CommonsenseQA y su propósito es servir de profesor en experimentos de razonamiento latente, no competir como asistente general. No se dispone de métricas de rendimiento para comparar cuantitativamente con las alternativas.

## Limitaciones y advertencias

- Especialización estrecha: el fine-tuning se limita a CommonsenseQA con CoT explícito; su rendimiento fuera de ese dominio no está documentado y probablemente degrade respecto al modelo base.
- Riesgo de alucinación: como todo modelo de 1,2B parámetros, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente en tareas fuera de distribución.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Idiomas no documentados: aunque el modelo base es multilingüe, no se confirma el comportamiento del fine-tuning en idiomas distintos del inglés.
- Contexto no confirmado: no se especifica en esta ficha la longitud de contexto efectiva tras el fine-tuning; debe verificarse contra la model card del modelo base.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2 de Meta, que incluye restricciones (por ejemplo, la cláusula de 700 millones de usuarios mensuales) y obligaciones de atribución.
- Madurez: creado el 2026-12-01 y con 0 likes y 254 descargas, es un checkpoint de investigación sin validación comunitaria extensa; no se recomienda para producción sin evaluación propia.
- Cuantizaciones no publicadas: no hay GGUF ni AWQ oficiales, por lo que el despliegue en llama.cpp/Ollama requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanseungwook/Llama-3.2-1B-Instruct-explicit-cot-csqa
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset CommonsenseQA (referencia): https://huggingface.co/datasets/tau/commonsense_qa
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
