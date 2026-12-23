# hypermnesic/Qwen2.5-1.5B-TS2

## Resumen

`hypermnesic/Qwen2.5-1.5B-TS2` es una variante derivada del modelo `Qwen/Qwen2.5-1.5B` publicada por el usuario hypermnesic en Hugging Face. Segun la model card, se trata de una obra derivada con pesos modificados respecto al modelo base, identificada con la variante "TS²" (el significado exacto de las siglas no se detalla en la informacion disponible). El repositorio ocupa 2,4 GB y contiene pesos en formato safetensors.

El modelo conserva la arquitectura Qwen2 y el numero de parametros del original (1.196.897.792 parametros, aproximadamente 1,2 mil millones), por lo que hereda las caracteristicas generales de la familia Qwen2.5-1.5B: transformer decoder-only con soporte de contexto largo, generacion de texto, codigo y capacidades multilingues. La model card reporta metricas de evaluacion sobre un conjunto de validacion inedito, incluyendo NLL por token (3,7671), divergencia KL respecto al modelo base (0,6407) y un throughput medido de 3481,9 tokens/s en una NVIDIA GeForce RTX 5080.

Su relevancia es limitada pero concreta: se trata de un experimento de modificacion de pesos sobre un modelo pequeno y ampliamente desplegable, con licencia Apache 2.0 declarada en la model card. No cuenta con descargas ni likes en el momento de la consulta, lo que indica que es un artefacto de investigacion o prueba personal mas que un modelo con adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, segun los tags del Hub) |
| Parametros totales | 1.196.897.792 (aprox. 1,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma para esta variante) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache License 2.0 (segun la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors (2282,9 MB de pesos; 2293,8 MB en disco) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento de esta variante. Por los tags del Hub (`qwen2`, `safetensors`) y por el identificador del modelo base (`Qwen/Qwen2.5-1.5B`), se infiere que mantiene la arquitectura Qwen2: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y embeddings rotatorios (RoPE). El numero de parametros coincide con el del modelo base, lo que sugiere que la modificacion de pesos no altera la topologia de la red, sino los valores de los parametros.

La model card indica explicitamente que "les poids sont modifies" y que se trata de una obra derivada. No se especifica la tecnica empleada para modificar los pesos (fine-tuning, merging, pruning, destilacion u otra). Las unicas metricas de entrenamiento o evaluacion reportadas son la NLL media por token (3,7671) sobre un conjunto de validacion inedito, la divergencia KL respecto al modelo base (0,6407) y la "part d'unites actives" (70,0 %), un dato cuya definicion no se aclara en la informacion disponible. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en el idioma y contexto que herede del modelo base Qwen2.5-1.5B (no confirmado explicitamente para esta variante).
- Razonamiento, generacion de codigo y matematicas: capacidades esperables por herencia del base Qwen2.5-1.5B, aunque no verificadas en la model card.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no confirmadas; el modelo base Qwen2.5 es multilingue, pero esta variante no documenta idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- La model card no documenta ninguna capacidad adicional especifica de esta variante.

## Casos de uso

- Evaluacion de tecnicas de modificacion de pesos: el modelo sirve como caso de estudio para comparar una variante con pesos alterados frente al Qwen2.5-1.5B original, usando la NLL y la KL reportadas como referencia de fidelidad al base.
- Experimentos academicos de interpretabilidad: al ser una obra derivada con divergencia KL medida respecto al base (0,6407), puede emplearse para estudiar como cambios en los pesos afectan al comportamiento del modelo en tareas controladas.
- Prototipado en entornos con recursos limitados: con 1,2 B de parametros y 2,3 GB de pesos en fp16/bf16, cabe en GPUs de consumo y permite pruebas rapidas de generacion de texto en local.
- Generacion de texto en aplicaciones de bajo coste: si el comportamiento heredado del base se mantiene, puede usarse para tareas de resumen, clasificacion o redaccion en entornos donde no se requiere un modelo grande.
- Base para cuantizacion y despliegue en CPU: al estar en safetensors, puede convertirse a GGUF y ejecutarse con llama.cpp u Ollama en equipos sin GPU, aunque no se publican cuantizaciones listas.
- Referencia en pipelines de evaluacion de modelos derivados: puede integrarse en un banco de pruebas que mida NLL, KL y throughput frente al modelo base para validar variantes antes de adoptarlas.

## Benchmarks y rendimiento

La model card solo publica metricas internas de evaluacion sobre un conjunto de validacion inedito, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| NLL (media por token) | 3,7671 |
| KL respecto al modelo base | 0,6407 |
| Tamano en disco | 2293,8 MB |
| Peso de safetensors | 2282,9 MB |
| Throughput (RTX 5080) | 3481,9 tokens/s |
| Parte de unidades activas | 70,0 % |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-2,6 GB en fp16/bf16 (los pesos safetensors ocupan 2282,9 MB); en cuantizacion de 8 bits rondaria 1,3-1,5 GB y en 4 bits alrededor de 0,8-1,0 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el autor reporta mediciones en una NVIDIA GeForce RTX 5080 con 3481,9 tokens/s. Tambien es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 1,2 B de parametros.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM (GTX 1650 4 GB en adelante, con cuantizacion).
- Opciones de despliegue: al estar en safetensors, es compatible con vLLM, TGI y Transformers; para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no publicada por el autor.
- Latencia y throughput estimados: 3481,9 tokens/s medidos por el autor en RTX 5080; no se reportan latencias ni throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hypermnesic/Qwen2.5-1.5B-TS2 | 1,2 B | No disponible | NLL 3,7671; KL 0,6407; 3481,9 tok/s (RTX 5080) | Apache 2.0 (segun model card) | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B (base) | 1,2 B | Hasta 32.768 tokens (segun documentacion de Qwen) | Benchmarks publicados por Qwen (no reproducidos aqui) | Apache 2.0 | Hugging Face, ampliamente descargado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,2 B | Hasta 32.768 tokens (segun documentacion de Qwen) | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, ampliamente descargado |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens (segun documentacion de Meta) | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face |

La comparativa directa mas relevante es con el Qwen2.5-1.5B original, del que esta variante deriva. La KL de 0,6407 indica una divergencia moderada respecto al base, pero sin benchmarks estandar no es posible afirmar si la variante mejora o degrada tareas concretas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al ser una modificacion de pesos sin documentacion, el comportamiento puede desviarse del modelo base de forma no caracterizada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un modelo de 1,2 B, el riesgo es inherentemente mayor que en modelos de mayor tamano.
- Limitaciones de contexto e idioma: no confirmadas para esta variante; no se especifica que ventana de contexto ni que idiomas soporta tras la modificacion de pesos.
- Restricciones de licencia: la model card declara Apache 2.0, pero el campo de licencia del Hub figura como no disponible; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes, no cuenta con benchmarks estandar ni documentacion de entrenamiento, y la definicion de "part d'unites actives" (70,0 %) no se aclara. No es recomendable como base de produccion sin una evaluacion propia.
- La fecha de creacion del repositorio (2026-12-23) y la ausencia de pipeline declarado sugieren un artefacto experimental sin mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen2.5-1.5B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
