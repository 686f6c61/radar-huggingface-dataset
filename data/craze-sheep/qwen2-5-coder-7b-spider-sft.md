# craze-sheep/Qwen2.5-Coder-7B-Spider-SFT

## Resumen

Qwen2.5-Coder-7B-Spider-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario craze-sheep, orientado especificamente a la tarea de text-to-SQL sobre el conjunto de datos Spider. El modelo parte de la base instruct de Qwen2.5-Coder-7B, un transformer decoder-only de 7.600 millones de parametros, y se especializa en traducir preguntas en lenguaje natural, junto con un esquema de base de datos, a consultas SQL ejecutables en SQLite.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino con QLoRA sobre 3.782 ejemplos del split de entrenamiento de Spider, con un presupuesto de aproximadamente 1,08 millones de tokens. No es un modelo generalista ni compite con los grandes modelos de codigo, sino una prueba de concepto de especializacion en una tarea concreta con un resultado medido de 0,810 de exactitud de ejecucion en el split de desarrollo de Spider.

El modelo se publica bajo licencia Apache 2.0, con pesos en formato transformers (safetensors), y solo declara soporte para ingles. Es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones (heredados del modelo base; no se especifica en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card; el modelo base soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la model card; el entrenamiento uso QLoRA (cuantizacion 4-bit del base) y FP16 para el adaptador |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible explicitamente; se infiere safetensors por el uso de `AutoModelForCausalLM.from_pretrained` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-Coder-7B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizo con QLoRA-SFT, es decir, el modelo base se cuantizo a 4 bits y se entrenaron adaptadores de bajo rango con r=32 y alpha=64, en precision FP16 y con decodificacion greedy durante la evaluacion.

El conjunto de entrenamiento es el split de entrenamiento de Spider (3.782 ejemplos), con un total de aproximadamente 1.078.470 tokens procesados. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un SFT puro sobre pares pregunta-esquema-SQL. No se mencionan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y un esquema de base de datos proporcionado en el prompt.
- Especializacion en el dialecto SQLite, segun el ejemplo de uso de la model card y el ejecutor empleado en la evaluacion.
- Formato de salida controlado: el prompt de ejemplo solicita "Return SQL only", lo que sugiere que el modelo esta entrenado para devolver la consulta sin explicaciones adicionales.
- Capacidades heredadas del base Qwen2.5-Coder-7B-Instruct: generacion de codigo, comprension de esquemas y razonamiento sobre estructuras de datos.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo se declara ingles; el resto de idiomas no esta validado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de consultas SQL en asistentes de analitica: el modelo recibe un esquema de tablas y una pregunta en ingles y devuelve una consulta SQLite ejecutable, adecuado para integrarse en interfaces de consulta sobre bases de datos relacionales pequenas o medianas.
- Prototipado de pipelines text-to-SQL: sirve como baseline reproducible con metrica publicada (0,810 de exactitud de ejecucion en Spider Dev) para comparar con otros enfoques de ajuste fino.
- Automatizacion de informes internos: dado un esquema conocido y una pregunta recurrente, el modelo puede generar la consulta que alimenta un panel o un informe periodico, reduciendo la intervencion manual.
- Educacion y entrenamiento en SQL: el modelo puede usarse para generar consultas de referencia a partir de enunciados, utiles en entornos de aprendizaje con esquemas controlados.
- Investigacion en especializacion de modelos de codigo: el artefacto documenta un experimento completo de QLoRA-SFT con hiperparametros y metricas, lo que facilita la replicacion y el analisis de la transferencia desde un modelo generalista a una tarea concreta.
- Evaluacion de robustez en esquemas desconocidos: la caida de rendimiento en BIRD (0,299 de exactitud de ejecucion en Dev y 0,146 en Holdout) lo convierte en un caso de estudio util para medir la generalizacion fuera del dominio de entrenamiento.
- Integracion en herramientas de BI con esquemas fijos: en entornos donde el esquema cambia poco y las preguntas son en ingles, el modelo puede desplegarse detras de una API para traducir preguntas a SQL, con validacion posterior de la consulta antes de ejecutarla.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Spider Dev (1.034 preguntas) | Exactitud de ejecucion | 0,810 |
| Spider Dev (1.034 preguntas) | Exact match | 0,742 |
| BIRD Dev (1.020 preguntas) | Exactitud de ejecucion | 0,2990 |
| BIRD Holdout (514 preguntas) | Exactitud de ejecucion | 0,1459 |

La evaluacion de BIRD se realizo con un ejecutor SQLite con timeout de subproceso de 30 segundos por consulta. No se proporcionan comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB para los 7.600 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8-bit: alrededor de 8-9 GB.
- VRAM estimada en cuantizacion 4-bit (GGUF Q4_K_M o similar): alrededor de 5-6 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090 (24 GB) tambien es suficiente en FP16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, justo en FP16) y en GPUs de 8-12 GB si se usa cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no se confirma su disponibilidad en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev (EX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| craze-sheep/Qwen2.5-Coder-7B-Spider-SFT | 7.600 M | no disponible | 0,810 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7.600 M | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |
| CodeS-7B (modelo especializado en text-to-SQL) | 7.000 M | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. El base Qwen2.5-Coder-7B-Instruct sirve como referencia de partida, pero no se documenta su rendimiento en Spider en esta ficha.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; las preguntas en castellano no estan validadas y probablemente degraden el rendimiento.
- La exactitud de ejecucion cae drasticamente fuera del dominio de Spider: 0,299 en BIRD Dev y 0,146 en BIRD Holdout, lo que indica poca generalizacion a esquemas y dialectos distintos de los vistos en entrenamiento.
- El conjunto de entrenamiento es pequeno (3.782 ejemplos) y especifico de Spider, por lo que el modelo puede sobreajustarse a los patrones de ese benchmark.
- Riesgo de alucinacion de tablas, columnas o funciones SQL no presentes en el esquema; se recomienda validar la consulta generada antes de ejecutarla en produccion.
- El modelo devuelve SQL sin explicaciones, lo que dificulta la depuracion cuando la consulta es incorrecta.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un dataset academico en ingles, puede reflejar los sesgos de ese corpus.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-7B-Instruct tiene sus propios terminos que deben verificarse.
- El modelo tiene cero descargas y cero likes, sin validacion externa conocida; no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- No se especifica la longitud de contexto efectiva tras el ajuste fino, lo que limita la planificacion de prompts con esquemas grandes.

## Enlaces

- [Hugging Face: craze-sheep/Qwen2.5-Coder-7B-Spider-SFT](https://huggingface.co/craze-sheep/Qwen2.5-Coder-7B-Spider-SFT)
- [Modelo base: Qwen/Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- [Benchmark Spider](https://yale-lily.github.io/spider)
- [Benchmark BIRD](https://bird-bench.github.io/)
