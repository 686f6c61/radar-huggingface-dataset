# CevaIP/Llama-2-7b-hf-W4A8-g128

## Resumen

Llama-2-7b-hf-W4A8-g128 es una versión cuantizada del modelo meta-llama/Llama-2-7b-hf, publicada por CevaIP (CEVA) como artefacto de entrada para su flujo de despliegue en hardware de borde NeuPro-M. La cuantización se ha realizado con la herramienta propietaria CEVA LiteML, empleando pesos INT4 simétricos en grupos de 128 con escalas en float16 y activaciones INT8 simétricas dinámicas, también en grupos de 128. El resultado es un checkpoint de 3.500.412.992 parámetros almacenados (frente a los 6.738.415.616 del modelo original en float16), lo que reduce el repositorio a 3,7 GB.

El propósito del modelo no es la inferencia directa en transformers como producto final, sino servir de entrada al flujo NeuPro-M: exportación a ONNX QDQ (opset 21) y compilación posterior con el compilador de grafos de CEVA. Por tanto, es relevante para equipos que evalúan el despliegue de Llama 2 de 7.000 millones de parámetros en aceleradores de borde con soporte INT4/INT8, y que necesitan medir la degradación de calidad introducida por la cuantización antes de compilar.

La arquitectura subyacente es la de Llama 2: un transformer decoder-only con atención causal, 32 capas, 32 cabezas de atención, dimensión oculta de 4096 y contexto nativo de 4096 tokens. La model card reporta una recuperación de calidad del 96,8 % al 99,0 % en benchmarks de conocimiento y razonamiento comunes, con un aumento de perplejidad del 8,4 % en wikitext-2. La licencia es la Llama 2 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), atención causal multi-cabeza |
| Parametros totales | 3.500.412.992 almacenados en safetensors (modelo base: 6.738.415.616) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (nativo del modelo base); exportación ONNX con `--context_len` configurable, por ejemplo 2048 |
| Tipos de cuantizacion | Pesos INT4 simétricos, grupo 128, escalas float16; activaciones INT8 simétricas dinámicas, grupo 128; lm_head en INT8 por canal; matmul_qkt y matmul_pv con activaciones INT8 (dinámicas por cabeza y token, y estáticas por tensor); embeddings, norms y KV cache en float16 |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 2 está entrenado mayoritariamente en inglés) |
| Licencia | llama2 (Llama 2 Community License), heredada de meta-llama/Llama-2-7b-hf |
| Formato de pesos | safetensors (formato de checkpoint LiteML 2.0); exportable a ONNX QDQ opset 21 |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del checkpoint meta-llama/Llama-2-7b-hf, sin reentrenamiento ni ajuste fino adicional. La receta aplicada es round-to-nearest (RTN) para los pesos, con calibración de escalas de activación sobre el 10 % del split de entrenamiento de wikitext-2-raw-v1 en ventanas de 1024 tokens. El checkpoint resultante contiene 289 capas cuantizadas en formato LiteML 2.0. La decisión de mantener en float16 los embeddings, las capas de normalización y la caché KV reduce el riesgo de degradación en las partes más sensibles numéricamente, mientras que el lm_head se cuantiza a INT8 por canal para limitar el error en la distribución de logits.

La innovación técnica principal no está en la arquitectura, sino en el pipeline de despliegue: el checkpoint se convierte en un único grafo ONNX QDQ que cubre prefill, decode y cálculo de perplejidad, con longitud de secuencia simbólica y caché KV estática dimensionada según `--context_len`. Las operaciones de cuantización se representan explícitamente en el grafo mediante nodos `QuantizeLinear`/`DequantizeLinear`, lo que permite al compilador de CEVA mapear las operaciones al acelerador NeuPro-M. La carga en transformers requiere la librería LiteML y la importación de su integración de Hugging Face antes de `from_pretrained`.

## Capacidades

- Generación de texto autoregresiva en inglés, con la calidad del modelo base Llama 2 de 7.000 millones de parámetros menos la degradación medida por la cuantización.
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple, evaluado en ARC-Easy, HellaSwag, PIQA, OpenBookQA y Winogrande.
- Modelado de lenguaje y cálculo de perplejidad, con soporte explícito en el flujo de exportación ONNX para prefill, decode y evaluación de perplejidad.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking) en la model card.
- No se documentan capacidades multimodales (visión, audio) ni de agentes multi-paso.
- Capacidades multilingües no especificadas; el modelo base Llama 2 está orientado principalmente al inglés.
- Al ser un artefacto de cuantización, su uso previsto es la exportación a ONNX y la compilación para NeuPro-M, no la inferencia en producción con transformers.

## Casos de uso

- Evaluación de degradación por cuantización: comparar la perplejidad y las métricas de benchmarks del checkpoint W4A8 con el modelo float16 usando los comandos `genai-evaluate` documentados, para decidir si la pérdida de calidad es aceptable antes de invertir en el despliegue en hardware.
- Despliegue en aceleradores de borde NeuPro-M: exportar el checkpoint a ONNX QDQ con `genai-export --context_len 2048` y compilarlo con el compilador de grafos de CEVA para ejecutar Llama 2 de 7.000 millones en dispositivos con presupuesto energético y de memoria reducido.
- Prototipado de asistentes conversacionales en inglés sobre hardware embebido: el contexto de 4096 tokens del modelo base permite conversaciones multi-turno y resumen de documentos cortos dentro del dispositivo.
- Generación de texto en entornos con memoria limitada: los 3,7 GB del repositorio y los pesos INT4 permiten almacenar el modelo en dispositivos con menos de 8 GB de memoria, algo inviable con el checkpoint float16 de aproximadamente 13,5 GB.
- Validación de pipelines de cuantización personalizados: la receta `recipe.yaml` incluida y los comandos de reproducción sirven como referencia para ajustar calibración, grupos y esquemas de cuantización en otros modelos Llama.
- Investigación sobre robustez numérica de transformers: el checkpoint permite estudiar qué capas toleran mejor INT4 (por ejemplo, comparando la recuperación en tareas de elección múltiple frente a la perplejidad) y qué componentes conviene mantener en float16.
- Benchmarking de compiladores de grafos: el grafo ONNX QDQ con secuencia simbólica y caché KV estática es un caso de prueba realista para medir la calidad de compilación y el rendimiento de toolchains de aceleradores.

## Benchmarks y rendimiento

| Benchmark | Metrica | meta-llama/Llama-2-7b-hf | CevaIP/Llama-2-7b-hf-W4A8-g128 | Recuperacion |
|---|---|---|---|---|
| wikitext-2 | Perplejidad (menor es mejor) | 6,098 | 6,610 | +8,4 % de empeoramiento |
| arc_easy | acc_norm | 73,78 | 72,69 | 98,5 % |
| hellaswag | acc_norm | 76,17 | 75,37 | 99,0 % |
| piqa | acc | 78,13 | 77,37 | 99,0 % |
| openbookqa | acc_norm | 44,00 | 42,60 | 96,8 % |
| winogrande | acc | 69,30 | 68,51 | 98,9 % |

La perplejidad se calcula sobre el split de test completo de wikitext-2-raw-v1 en ventanas no solapadas de 1024 tokens; las precisiones en porcentaje provienen de lm-evaluation-harness con el número de shots por defecto de cada tarea. La recuperación es la puntuación del modelo cuantizado como porcentaje de la del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en transformers: el repositorio ocupa 3,7 GB en disco; en memoria, los pesos INT4 más las escalas y los componentes en float16 (embeddings, norms, KV cache) requieren del orden de 4 a 5 GB, a lo que hay que sumar la caché KV para el contexto elegido.
- GPU recomendadas para evaluación con LiteML: cualquier GPU con al menos 8 GB de VRAM; una RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100 o H100 son suficientes para cargar el checkpoint y ejecutar `genai-evaluate`.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, siempre que se instale LiteML y su integración con transformers.
- Opciones de despliegue: transformers con LiteML (carga directa), exportación a ONNX QDQ y compilación con el compilador de grafos de CEVA para NeuPro-M. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint cuantizado.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del acelerador NeuPro-M y de la configuración de compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CevaIP/Llama-2-7b-hf-W4A8-g128 | 3.500.412.992 almacenados (base 6.738.415.616) | 4096 | W4A8-g128 con LiteML | llama2 | Hugging Face (4 descargas) |
| meta-llama/Llama-2-7b-hf | 6.738.415.616 | 4096 | float16 | llama2 | Hugging Face, ampliamente adoptado |
| Cuantizaciones comunitarias de Llama 2 7B (por ejemplo, GPTQ o GGUF de 4 bits) | Variable | 4096 | INT4/INT8 segun receta | llama2 | Hugging Face; compatibles con llama.cpp, vLLM o GPTQ |
| Mistral-7B-v0.1 | 7.242 millones | 8192 | float16 y cuantizaciones comunitarias | Apache 2.0 | Hugging Face |

La comparación directa con cuantizaciones comunitarias es limitada porque la model card no publica métricas de esas alternativas; los datos de esta ficha se restringen a los benchmarks del autor. Frente a Mistral-7B, la diferencia principal es la licencia (Apache 2.0 frente a llama2) y el contexto (8192 frente a 4096), aunque Mistral no está optimizado para el flujo NeuPro-M.

## Limitaciones y advertencias

- Degradación medible de calidad: la perplejidad empeora un 8,4 % y OpenBookQA cae al 96,8 % de recuperación; en tareas sensibles a matices numéricos o de razonamiento fino la pérdida puede ser mayor que la reflejada en estos benchmarks.
- Requiere LiteML: la carga en transformers falla si no se instala la librería y se importa `liteml.ailabs_liteml.hf` antes de `from_pretrained`; no es un checkpoint estándar de transformers.
- Uso previsto restringido: el autor lo describe como entrada para el flujo NeuPro-M y se proporciona "tal cual" para evaluación en ese hardware; el soporte depende de un representante de CEVA.
- Sesgos y alucinaciones heredados: al no haber ajuste fino adicional, el modelo conserva los sesgos y la tendencia a la alucinación del Llama 2 base, documentados por Meta.
- Idioma: la model card no especifica idiomas soportados; el modelo base está entrenado principalmente en inglés y su rendimiento en castellano no está medido.
- Contexto limitado a 4096 tokens, inferior al de modelos más recientes de la misma categoría.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribución ("Built with Llama") y restricciones de uso aceptable; debe revisarse el archivo LICENSE incluido antes de un despliegue en producción.
- Sin datos de latencia ni throughput publicados: el rendimiento real depende del acelerador NeuPro-M y de la compilación, por lo que no puede extrapolarse a GPU sin mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CevaIP/Llama-2-7b-hf-W4A8-g128
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Perfil del autor en Hugging Face: https://huggingface.co/CevaIP
- Página de CEVA NeuPro-M: https://www.ceva-ip.com/product/ceva-neupro-m/
- Página de CEVA LiteML: https://www.ceva-ip.com/product/ceva-liteml/
- Paper de Llama 2 (Meta): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
