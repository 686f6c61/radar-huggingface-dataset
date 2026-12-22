# hugo74130/Qwen4-35B-A3B-GPTQ-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 56.376.690.561 parámetros totales según los metadatos del Hub y aproximadamente 3.000 millones de parámetros activos por token (denominación A3B). Esta ficha corresponde a una cuantización comunitaria de baja precisión publicada por el usuario hugo74130, que ofrece dos variantes GGUF (Q3 y Q2) generadas directamente desde la versión oficial FP8 del modelo, sin paso intermedio en 16 bits.

La relevancia de esta publicación radica en que aplica corrección de error GPTQ sobre los expertos además de una matriz de importancia (imatrix) calibrada con datos de chat, código y llamadas a herramientas. Según el autor, esto reduce la divergencia KL respecto al modelo FP8 en un 20 % (Q3) y un 18 % (Q2) a igual tamaño, y permite ejecutar un modelo MoE de 56.000 millones de parámetros en GPUs de consumo como una RTX 5070 de 12 GB descargando parte de las capas de expertos a la RAM del sistema.

El repositorio ocupa 70,1 GB e incluye una tabla n-gram de 19,5 GB que puede residir en memoria del sistema. La cuantización es solo de texto: la torre de visión del modelo original no se incluye. La licencia es Apache 2.0, la misma que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parámetros totales | 56.376.690.561 (metadatos del Hub) |
| Parámetros activos | Aproximadamente 3.000 millones (denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | GGUF Q3 (IQ3_XXS / IQ3_S) y Q2 (IQ2_XXS / IQ2_XS), con corrección GPTQ e imatrix |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: 37,2 GB y 33,0 GB) |

Detalle interno de las cuantizaciones:

| Componente | Q3 | Q2 |
|---|---|---|
| Expertos, gate y up | IQ3_XXS | IQ2_XXS |
| Expertos, down | IQ3_S | IQ2_XS |
| Expertos de las 2 primeras capas | IQ4_XS | IQ3_XXS |
| Expertos de la última capa | Igual que el resto | IQ2_S |
| Atención, experto compartido, embeddings, salida | Mayoritariamente Q8_0 | Mayoritariamente Q8_0 |
| Router y normas | F32 | F32 |
| Tabla n-gram | FP8, sin modificar | FP8, sin modificar |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de Qwen, con 56.376.690.561 parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización se realizó directamente desde Qwen/Qwen4-35B-A3B-FP8 y se convirtió a GGUF, eliminando la torre de visión. La imatrix se calibró sobre datos de chat, código y llamadas a herramientas. No se eliminó ningún experto.

La innovación técnica de esta publicación es la combinación de imatrix con corrección de error GPTQ en los expertos: al redondear un grupo de pesos, el error se compensa con los pesos siguientes usando las correlaciones medidas de las entradas de cada capa. La corrección cubre todos los expertos excepto los cuantizados a IQ4_XS (las dos primeras capas). Se incluye la capa MTP (multi-token prediction) con sus expertos en Q4_K. Los ficheros usan únicamente tipos GGUF estándar, por lo que no requieren parchear llama.cpp: basta una versión reciente que soporte Qwen4. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en modo texto (la visión no está incluida en esta cuantización).
- Razonamiento y matemáticas: no hay benchmarks publicados en la información disponible que lo confirmen cuantitativamente.
- Generación de código: la imatrix se calibró con datos de código, lo que sugiere soporte, aunque no se aportan métricas.
- Soporte de tool calling / function calling: incluido en la calibración de la imatrix.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato explícito, aunque el ejemplo de ejecución usa `--jinja` para plantillas de chat con herramientas.
- Capacidades multilingües: no disponible.
- Capa MTP (multi-token prediction) incluida en Q4_K, lo que habilita decodificación especulativa en llama.cpp.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con 37,2 GB (Q3) o 33,0 GB (Q2) y la tabla n-gram de 19,5 GB en RAM, el modelo puede ejecutarse en una GPU de consumo descargando capas de expertos a CPU mediante `--n-cpu-moe`, lo que permite mantener un asistente privado sin conexión a servicios externos.
- Generación de código en pipelines de CI/CD: la imatrix calibrada con código y la inclusión de la capa MTP permiten integrar el modelo en flujos de revisión o generación de parches con llama-server y plantillas Jinja (`--jinja`), siempre que el contexto de 8.192 tokens sea suficiente para el tamaño del repositorio.
- Agentes con tool calling: el modelo admite llamadas a herramientas y la calibración incluyó ese tipo de datos, por lo que es adecuado para agentes que consultan APIs o bases de datos en varios pasos.
- Despliegue en hardware limitado con presupuesto de VRAM reducido: la variante Q2 (33,0 GB) permite mantener más expertos en VRAM y alcanza 87 t/s de generación en una RTX 5070 de 12 GB con 10 capas de expertos en CPU, frente a 62 t/s de la Q3 con 20 capas en CPU.
- Evaluación y experimentación con cuantizaciones de baja precisión: el repositorio publica métricas de KLD y coincidencia de token top frente al FP8, lo que lo convierte en un caso de estudio útil para investigadores que comparan técnicas de cuantización (GPTQ frente a sin GPTQ, Q2 frente a Q3).
- Servidor de inferencia con vLLM o llama.cpp en entornos con RAM abundante: la tabla n-gram de 19,5 GB puede residir en memoria del sistema, lo que reduce la presión sobre la VRAM y facilita servir el modelo en máquinas con GPU modesta y mucha RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no se ejecutaron benchmarks de tareas y que el conjunto de prueba de KLD es pequeño.

Calidad medida con `llama-perplexity --kl-divergence` frente a los pesos FP8, sobre 8 fragmentos de 2.048 tokens no usados en la calibración:

| Cuantización | KLD medio | KLD 99 % | Mismo token top | Perplejidad vs FP8 |
|---|---:|---:|---:|---:|
| Q3 + GPTQ | 0,0866 | 1,039 | 90,0 % | +1,2 % |
| Q3 sin GPTQ | 0,1077 | 1,251 | 88,7 % | +3,0 % |
| Q2 + GPTQ | 0,2434 | 2,816 | 84,1 % | +5,6 % |
| Q2 sin GPTQ | 0,2975 | 3,259 | 81,8 % | +11,1 % |

Velocidad medida con `llama-bench` en una RTX 5070 de 12 GB con CPU EPYC 7302:

| Cuantización | Capas de expertos en CPU | Generación | Prompt (512 tokens) |
|---|---:|---:|---:|
| Q3 + GPTQ | 20 | 62 t/s | 743 t/s |
| Q2 + GPTQ | 10 | 87 t/s | 1.256 t/s |

## Requisitos de hardware

- VRAM estimada: el fichero Q3 ocupa 37,2 GB y el Q2 33,0 GB; de ellos, 19,5 GB corresponden a la tabla n-gram, que puede permanecer en RAM del sistema. Con descarga de expertos a CPU, ambos caben en GPUs de consumo.
- GPU recomendadas: en el ejemplo del autor se usa una RTX 5070 de 12 GB con 20 capas de expertos en CPU (Q3) o 10 capas (Q2). Para mantener todo el modelo en VRAM se necesitarían GPUs de 40-48 GB o superiores (A100 80 GB, H100, A6000 48 GB), aunque no se aportan cifras medidas para esos casos.
- Cabe en GPU de consumo: sí, con `--n-cpu-moe` para descargar capas de expertos a RAM. No se dispone de datos para GPUs de 16 GB o 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench, llama-perplexity) con soporte reciente de Qwen4; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 62 t/s de generación y 743 t/s de prompt (Q3, 20 capas en CPU) y 87 t/s de generación y 1.256 t/s de prompt (Q2, 10 capas en CPU), ambos en RTX 5070 12 GB + EPYC 7302.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (FP8) | 56.376.690.561 totales | No disponible | Apache 2.0 | FP8 | Referencia de calidad; requiere más VRAM |
| Qwen4-35B-A3B-miFP4v2-GGUF (hugo74130) | 56.376.690.561 totales | No disponible | Apache 2.0 | GGUF miFP4 v2, 41,2 GB | KLD 0,0405; requiere parchear llama.cpp |
| Qwen4-35B-A3B-GPTQ-GGUF Q3 (esta ficha) | 56.376.690.561 totales | No disponible | Apache 2.0 | GGUF, 37,2 GB | KLD 0,0866; sin parche |
| Qwen4-35B-A3B-GPTQ-GGUF Q2 (esta ficha) | 56.376.690.561 totales | No disponible | Apache 2.0 | GGUF, 33,0 GB | KLD 0,2434; sin parche |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La variante Q2 pierde calidad de forma clara: KLD medio de 0,2434 frente a 0,0866 en Q3, y perplejidad un 5,6 % superior al FP8 frente a un 1,2 % en Q3. El autor recomienda Q3 si la velocidad no es prioridad.
- El conjunto de evaluación de KLD es pequeño (8 fragmentos de 2.048 tokens) y no se ejecutaron benchmarks de tareas, por lo que las cifras de calidad son orientativas.
- La torre de visión no está incluida: el modelo es solo de texto.
- La cuantización es comunitaria y no está afiliada ni respaldada por Qwen.
- La tabla n-gram de 19,5 GB debe residir en RAM del sistema o en VRAM; ignorar este requisito puede provocar fallos de memoria.
- La corrección GPTQ no cubre los expertos cuantizados a IQ4_XS (dos primeras capas).
- No hay información disponible sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto oficial.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero LICENSE y las condiciones del modelo base.
- El repositorio tiene 122 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hugo74130/Qwen4-35B-A3B-GPTQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante miFP4 v2 del mismo autor: https://huggingface.co/hugo74130/Qwen4-35B-A3B-miFP4v2-GGUF
