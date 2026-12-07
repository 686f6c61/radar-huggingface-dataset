# ebisen1444/trap-qwen3-1.7b-tone-dpo-ojousama

## Resumen

El modelo `trap-qwen3-1.7b-tone-dpo-ojousama` es un adaptador LoRA publicado por el usuario ebisen1444 dentro del taller traP, construido sobre el modelo base Qwen/Qwen3-1.7B-Base. No se trata de un modelo completo, sino de un adaptador PEFT (LoRA/QLoRA entrenado con Unsloth) que modifica el tono de las respuestas del modelo base para aproximarlas a un registro "ojousama" (estilo de personaje femenino de clase alta en el imaginario japonés), partiendo de un adaptador SFT previo del mismo autor.

El adaptador se ha entrenado en dos fases: primero un ajuste supervisado (SFT) sobre datos de matemáticas en japonés, GSM8K traducido, respuestas en keigo (lenguaje cortés) y conversación general, y después una fase de preferencia (RPO/DPO) con 160 pares de conversación generados por DeepSeek V4.1 Flash 1017, donde la respuesta "chosen" es el tono ojousama y la "rejected" el tono estándar. El resultado es un único artefacto LoRA que incorpora los pesos de ambas fases y se aplica directamente sobre el modelo base.

Su relevancia es acotada y muy específica: demuestra un flujo de trabajo reproducible de personalización de tono en modelos pequeños (1.700 millones de parámetros) con recursos mínimos, orientado a la comunidad japonesa de aficionados y a experimentos de estilización de personajes. No está pensado como modelo de propósito general ni como base de producción seria, y su volumen de descargas y ausencia de likes reflejan un alcance muy minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (cuantía no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; admite combinación con el base en cuantizaciones habituales (no especificadas) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, librería peft) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B-Base, un transformer decoder-only de 1.700 millones de parámetros. El entrenamiento se realizó con Unsloth y técnicas QLoRA, produciendo un adaptador LoRA de bajo rango. La fase de preferencia empleó DPO/RPO con `beta=0.2`, `lr=8e-05`, `sft_weight=0.5`, `max_length=512` y 50 pasos de actualización sobre 160 pares de conversación, con el tono ojousama como respuesta preferida frente al tono estándar.

Los datos de la fase SFT (que el adaptador incorpora) proceden de cuatro fuentes con licencia Apache-2.0: 1.000 ejemplos de instrucciones matemáticas en japonés de `magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct` (filtrados por `score == '1'`), 500 de `magpie-math-japanese-instruction-evolved`, 500 del split `train` de `gsm8k-ja` y 349 respuestas en keigo del subconjunto japonés de `aya_dataset`. Los pares DPO (160) fueron generados por DeepSeek V4.1 Flash 1017 bajo licencia MIT. En cada fuente se reservaron 200 ejemplos finales para evaluación.

## Capacidades

- Generación de texto en japonés con un registro estilizado "ojousama" (tono aristocrático femenino).
- Conversación general de varios turnos, heredada del modelo base.
- Razonamiento matemático básico y resolución de problemas aritméticos, gracias a los datos SFT de matemáticas y GSM8K en japonés.
- Respuestas en keigo (lenguaje cortés japonés) por influencia del corpus aya.
- Estilización de personajes y role-play conversacional en japonés.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documentan capacidades de visión ni audio.
- No se documenta un modo de razonamiento explícito (thinking mode).

## Casos de uso

- Prototipado de personajes conversacionales en japonés: el adaptador permite dotar a un chatbot de un registro ojousama coherente sin reentrenar el modelo base, útil para demos de ficción interactiva o novelas visuales.
- Experimentación académica con DPO sobre modelos pequeños: sirve como ejemplo reproducible de cómo un par de preferencia (chosen/rejected) modifica el tono de un modelo de 1.700 millones de parámetros con 50 pasos de entrenamiento.
- Generación de diálogos estilizados para guiones o contenido narrativo: el tono aristocrático resulta adecuado para borradores de escenas con personajes de ese arquetipo.
- Evaluación de técnicas de personalización con LoRA/QLoRA y Unsloth: el repositorio documenta hiperparámetros concretos (beta, lr, sft_weight, max_length) que sirven de referencia para replicar el flujo.
- Asistente de conversación en japonés para entornos de bajo recursos: al ser un adaptador sobre un modelo de 1.700 millones, puede ejecutarse en hardware modesto para pruebas de interacción.
- Investigación sobre sesgos de estilo y registro lingüístico: permite estudiar cómo el DPO desplaza la distribución de respuestas hacia un registro muy marcado y qué efectos secundarios tiene sobre la corrección factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en el repositorio; requiere cargar además el modelo base Qwen3-1.7B-Base.
- VRAM estimada para inferencia en FP16: en torno a 3,5-4 GB solo para los pesos del base, más overhead de activaciones y contexto.
- En cuantización de 8 bits: aproximadamente 2 GB; en 4 bits: en torno a 1-1,5 GB.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; también en GPUs de 8 GB con cuantización 4 bits.
- Despliegue posible con llama.cpp/Ollama (tras convertir el base a GGUF y fusionar el adaptador), vLLM o TGI con soporte de adaptadores PEFT, y transformers + peft directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-ojousama | 1.700 M (base) + LoRA | No disponible | Apache-2.0 | Adaptador de tono en japonés sobre Qwen3-1.7B-Base |
| Qwen/Qwen3-1.7B-Base | 1.700 M | No disponible | Apache-2.0 | Modelo base de propósito general, multilingüe |
| trap-qwen3-1.7b-tone-sft (mismo autor) | 1.700 M (base) + LoRA | No disponible | Apache-2.0 | Adaptador SFT previo, sin fase DPO |
| Modelos de personaje japoneses de la comunidad (p. ej. variantes de Qwen o Llama afinadas) | Variable | Variable | Variable | Estilización conversacional; datos comparativos no disponibles |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que el autor no publica métricas de benchmarks.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en japonés; su comportamiento en castellano u otros idiomas no está validado y probablemente degradado.
- El tono ojousama es muy marcado y puede resultar inadecuado para aplicaciones profesionales o de atención al cliente real.
- Riesgo de alucinación heredado del modelo base de 1.700 millones, agravado por el sesgo de estilo introducido por el DPO.
- El corpus de preferencia es muy pequeño (160 pares), lo que limita la robustez y la generalización del ajuste de tono.
- La fase SFT se apoya en datos matemáticos y de conversación cortés; no hay garantía de calidad en dominios ajenos a esos datos.
- No se documentan evaluaciones de seguridad, sesgos de género o toxicidad; el arquetipo ojousama puede reforzar estereotipos.
- La licencia Apache-2.0 permite uso comercial, pero el material generado por DeepSeek V4.1 Flash 1017 está sujeto a su propia licencia MIT, que debe respetarse en la redistribución.
- El repositorio tiene un volumen muy bajo de descargas (65) y ningún like, por lo que no hay validación comunitaria del comportamiento real del modelo.
- Al ser un adaptador PEFT, requiere fusionarse o cargarse junto al base; no es un modelo autónomo listo para usar sin pasos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-ojousama
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Adaptador SFT previo: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de tono: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- Dataset de matemáticas japonés (magpie): https://huggingface.co/datasets/Kendamarron/magpie-japanese-math-instruction-17k-qwen2.5-bakeneko-32b-instruct
- Dataset de matemáticas evolucionado: https://huggingface.co/datasets/Kendamarron/magpie-math-japanese-instruction-evolved
- GSM8K en japonés: https://huggingface.co/datasets/ryota39/gsm8k-ja
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
