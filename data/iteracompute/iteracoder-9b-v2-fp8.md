# IteraCompute/IteraCoder-9B-v2-FP8

## Resumen

IteraCoder-9B-v2-FP8 es la versión cuantizada en FP8 del modelo IteraCoder-9B-v2, un modelo multimodal de tipo imagen-texto-a-texto desarrollado por IteraCompute y derivado de Qwen/Qwen3.5-9B. Está especializado en generación de código, uso de herramientas (tool calling) y flujos de agentes, e incorpora una arquitectura híbrida con capas DeltaNet (atención lineal) y atención clásica, además de un módulo visual de 333 tensores y un módulo de predicción multi-token (MTP) de 15 tensores.

El modelo se distribuye en formato FineGrainedFP8 con bloques de cuantización de 128×128 y esquema E4M3, lo que reduce el peso de 17,98 GiB (BF16) a 11,54 GiB (-35,8 %), con una SQNR media de 31,55 dB. Los módulos críticos (embeddings, lm_head, visión, MTP, gates DeltaNet y normalizaciones) se mantienen en BF16 nativo. El objetivo es servir el modelo en una única GPU de 16 GB con vLLM o SGLang, manteniendo el rendimiento del modelo padre.

Su relevancia actual radica en que ofrece un modelo de 9,65 mil millones de parámetros con capacidades de agente, tool calling y visión, licencia Apache 2.0, y un formato de cuantización compatible con Tensor Cores FP8, pensado para despliegues locales y en la nube con requisitos de VRAM reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas DeltaNet (atención lineal) y atención clásica, más módulo visual y MTP |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de vLLM y SGLang) |
| Tipos de cuantizacion | FP8 E4M3 con bloques de 128×128 (weight_block_size [128,128], activation_scheme dynamic); módulos protegidos en BF16 nativo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 11,54 GiB / 12,40 GB); existe versión GGUF en el mismo repositorio de familia |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y ha sido ajustado por IteraCompute mediante una combinación de técnicas indicadas en las etiquetas de la model card: RS-LoRA (Low-Rank Adaptation con rangos selectivos), ORPO (preferencia por optimización directa sin modelo de referencia) y RLVR (refuerzo con recompensa verificable). La arquitectura combina capas de atención clásica con capas DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en contextos largos; los gates de estado DeltaNet (in_proj_a, in_proj_b, conv1d, A_log, dt_bias) se mantienen en BF16 para preservar la fidelidad numérica. Además, el modelo incorpora un módulo visual (333 tensores) para entrada de imágenes y un módulo MTP (15 tensores) que permite decodificación especulativa multi-token.

La cuantización FP8 se aplica a 200 matrices densas de atención, DeltaNet y proyecciones MLP del lenguaje, con un SQNR medio de 31,5499 dB y un RMSE de pesos del 2,645 %. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Generación y ejecución de código Python y tareas de ingeniería de software (SWE), con un 91,67 % de Pass@1 en las 12 tareas ejecutables del benchmark propio.
- Razonamiento matemático y algorítmico (83,33 % de Pass@1 en 12 tareas de matemáticas y sistemas).
- Uso estructurado de herramientas (tool calling / function calling), con un 100 % de Pass@1 en las 12 tareas de tool-use del benchmark.
- Modo de razonamiento con etiquetas think, con una tasa de cierre limpio del 97,22 % y una media de 107,9 tokens de razonamiento en el nivel rápido.
- Capacidad multimodal de entrada de imágenes (pipeline image-text-to-text) gracias al módulo visual.
- Soporte para agentes y razonamiento multi-paso, orientado a flujos de trabajo de codificación.
- Compatible con los parsers de tool calling y razonamiento de Qwen3 en vLLM y SGLang (qwen3_coder y qwen3).

## Casos de uso

- Asistente de codificación local en una GPU de 16 GB: el modelo puede servir código y tool calling con vLLM o SGLang en una RTX 4060 Ti 16G o RTX 4080, manteniendo el 91,7 % de Pass@1 del modelo padre y una huella de 11,54 GiB.
- Agente de ingeniería de software en pipelines de CI/CD: con soporte de tool calling y 32.768 tokens de contexto, puede invocar herramientas de compilación, ejecutar pruebas y corregir errores en tareas de varios pasos.
- Atención al cliente técnica multilingüe (inglés y chino): el modelo gestiona conversaciones multi-turno con razonamiento explícito y una tasa de cierre limpio del 97,22 % en las etiquetas think.
- Generación de código asistida por imagen: al aceptar entradas de imagen, puede interpretar diagramas, capturas de interfaz o esquemas y generar código a partir de ellos.
- Sistemas de razonamiento matemático y algorítmico: con un 83,33 % de Pass@1 en tareas de matemáticas y sistemas, es adecuado para resolver problemas de optimización o análisis de algoritmos en entornos educativos o de prototipado.
- Despliegue en la nube con alta densidad: el formato FP8 E4M3 aprovecha los Tensor Cores FP8 de GPUs como L4 o A100, permitiendo servir más instancias por GPU que la versión BF16.
- Evaluación y research de modelos de agentes: la licencia Apache 2.0 y los formatos safetensors y GGUF facilitan la experimentación y el ajuste fino posterior.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre IteraCoder-9B-v2 en BF16 fusionado, evaluado con el conjunto IteraCoder-36-Deterministic-Eval-v1 (do_sample=False, max_new_tokens=768). No se han publicado resultados específicos de la versión FP8 en la información disponible.

| Metrica (36 tareas) | Base Qwen3.5-9B | IteraCoder-9B-v2 | Delta verificado |
|---|---|---|---|
| Overall Pass@1 | 52,78 % | 91,67 % | +38,89 pp |
| Python / SWE ejecutable (12 tareas) | 50,00 % | 91,67 % | +41,67 pp |
| Matemáticas / sistemas algorítmicos (12 tareas) | 8,33 % | 83,33 % | +75,00 pp |
| Tool-use estructurado (12 tareas) | 100,00 % | 100,00 % | +0,00 pp |
| Precisión nivel rápido (14 tareas) | 64,29 % | 100,00 % | +35,71 pp |
| Precisión nivel profundo (22 tareas) | 45,45 % | 86,36 % | +40,91 pp |
| Tasa de cierre limpio de etiquetas think | 75,00 % | 97,22 % | +22,22 pp |
| Media de tokens think en nivel rápido | 360,1 | 107,9 | -252,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,54 GiB de pesos FP8 más overhead de activaciones y KV cache; con --max-model-len 32768 y --gpu-memory-utilization 0.90 cabe en una GPU de 16 GB.
- GPU recomendadas: RTX 4060 Ti 16G, RTX 4080, L4 (16 GB); también RTX 4090, A100 o H100 con margen adicional para contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos de 16 GB o superiores. Para GPUs de 8 GB existe la variante GGUF Q4_K_M (5,43 GiB) del mismo modelo.
- Opciones de despliegue: vLLM y SGLang (soportados oficialmente con parsers qwen3_coder y qwen3), Transformers; para la variante GGUF, Ollama, LM Studio y llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-v2-FP8 | 9,65 B | 32.768 tokens | Hereda el 91,67 % Pass@1 del padre (evaluación en BF16) | Apache 2.0 | Hugging Face, FP8 safetensors |
| IteraCoder-9B-v2 (BF16) | 9,65 B | 32.768 tokens | 91,67 % Pass@1 en 36 tareas | Apache 2.0 | Hugging Face, BF16 safetensors (17,98 GiB) |
| IteraCoder-9B-v2-GGUF | 9,65 B | 32.768 tokens | 91,7 % Pass@1 según la model card | Apache 2.0 | Hugging Face, GGUF Q4_K_M/Q6_K/Q8_0 |
| Qwen/Qwen3.5-9B (base) | no disponible en la información | no disponible en la información | 52,78 % Pass@1 en el mismo benchmark | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado principalmente en inglés y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinación: no se han publicado tasas específicas; como modelo de 9,65 B con modo de razonamiento, puede generar explicaciones plausibles pero incorrectas en tareas fuera de su dominio de entrenamiento.
- Limitaciones de contexto e idioma: el contexto máximo configurado en los ejemplos es de 32.768 tokens; solo se declaran inglés y chino como idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar las obligaciones de la licencia del modelo base Qwen3.5-9B si se redistribuye.
- Caveats para producción: los benchmarks publicados corresponden al modelo padre en BF16, no a la versión FP8; la cuantización introduce un RMSE de pesos del 2,645 % y una SQNR de 31,55 dB, por lo que el rendimiento real en FP8 puede diferir ligeramente. Los módulos protegidos en BF16 (visión, MTP, gates DeltaNet) aumentan el peso total respecto a una cuantización completa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que la validación comunitaria es todavía limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Colección IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
