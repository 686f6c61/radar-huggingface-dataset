# IteraCompute/IteraCoder-27B-v2

## Resumen

IteraCoder-27B-v2 es un ajuste fino (post-entrenamiento) del modelo multimodal Qwen/Qwen3.8-27B, desarrollado por IteraCompute y publicado bajo licencia Apache 2.0. Se trata de un modelo de 27.781.427.952 parametros (27,78 mil millones) orientado a tareas de codigo, razonamiento agentico y uso de herramientas, con soporte de entrada de imagen y texto (pipeline image-text-to-text). El modelo se distribuye en formato nativo BF16 fusionado (11 shards, 51,75 GiB) y cuenta con variantes FP8 y GGUF publicadas por el mismo autor.

La relevancia de esta publicacion es doble. Por un lado, ofrece un checkpoint de codigo y agentes construido sobre Qwen3.8-27B con un pipeline de tres etapas (SFT con rsLoRA, ORPO monolítico y RLVR online con GRPO). Por otro, el autor lo presenta explicitamente como un **baseline de ablacion del umbral de actualizaciones de RLVR**: en su presupuesto de entrenamiento (una sola A100-80GB, ~51 minutos) solo se completaron 2 actualizaciones de optimizador con varianza no nula en la etapa RLVR, lo que produjo paridad exacta con el modelo base en el benchmark determinista de 36 tareas (66,67% Pass@1 en ambos). El propio autor recomienda IteraCoder-9B-v2 o IteraCoder-4B-v2 para maxima precision en codigo.

El modelo esta etiquetado para ingles y chino, aunque la model card esta redactada principalmente en ingles con una seccion en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5/Qwen3.8), con capas densas y DeltaNet; incluye torre de vision y modulo MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo (fusionado), FP8 E4M3 con escalado 128x128, GGUF Q4_K_M y Q6_K |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 51,75 GiB en BF16); GGUF en el repo -GGUF |

Datos adicionales del repositorio: tamano total del repo 55,6 GB, libreria `transformers`, pipeline `image-text-to-text`, compatible con endpoints. Modelo base: `Qwen/Qwen3.8-27B`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con torre de vision y un modulo MTP (multi-token prediction) que, segun la model card, se preservan intactos tras la fusion (333 tensores de vision y 15 de MTP verificados como bit-exactos). El ajuste se realizo con adaptadores **rsLoRA** (r=16, alpha=16) combinados con **LoRA+** (factor 4,0x en el learning rate de la matriz B) sobre 400 capas lineales densas/DeltaNet, lo que supone 108,79 M de parametros entrenables (0,396% del total).

El entrenamiento se ejecuto en una unica NVIDIA A100-SXM4-80GB en BF16 nativo (`load_in_4bit=False`), con un pico de VRAM de 55,07 GiB y una duracion total de 3.053,4 s (50,9 min). El pipeline consta de tres etapas:

1. **SFT con rsLoRA+**: 25 pasos, lr=2e-5, perdida de 0,6361 a 0,2140 (1.487,6 s).
2. **ORPO monolítico**: 20 pasos, lr=1e-5, beta=0,18, perdida de 0,3706 a 0,2043, margen log-odds +2,2931 y precision de preferencia del 98,8% (1.195,9 s).
3. **GRPO-RLVR online**: 4 pasos con G=4, solo 2 actualizaciones de optimizador y KL medio de 0,00001; tasa de aprobacion verificada online del 75,0% y cierre de etiquetas think del 81,25% (347,1 s).

La fusion se realizo sobre safetensors en bruto: 1.199 tensores (51,747 GiB, 11 shards), de los cuales 400 se fusionaron y el resto se conservo sin cambios. El dataset de entrenamiento es `IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO`.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de pensamiento (etiquetas think) y cierre limpio de dichas etiquetas.
- Generacion de codigo y resolucion de problemas de programacion ejecutable (Python/SWE).
- Razonamiento matematico y algoritmico (la model card reporta 83,33% en tareas de matematicas de sistemas/algoritmos).
- Uso estructurado de herramientas (tool calling / function calling): 91,67% en tareas de tool-use estructurado.
- Comportamiento agentico de multiples pasos, entrenado con datos SFT de agentes adaptativos y RLVR online.
- Capacidades multimodales de entrada: imagen + texto, con la torre de vision original de Qwen3.8-27B preservada bit-exacta.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con `vLLM` y `SGLang` para despliegue de alto rendimiento, y con `Ollama`, `LM Studio` y `llama.cpp` a traves de la variante GGUF.
- Alineacion de preferencias mediante ORPO y RLVR, con un 98,8% de precision de preferencia declarado.

## Casos de uso

- **Generacion de codigo asistida en IDE o pipelines de CI**: el modelo puede resolver tareas de programacion ejecutable y razonamiento de sistemas; su modo de pensamiento con etiquetas think permite inspeccionar la cadena de razonamiento antes de aceptar el parche. La precision reportada en tareas Python/SWE es del 25%, por lo que encaja mejor como asistente con revision humana que como generador autonomo.
- **Agentes con uso de herramientas**: con un 91,67% en tool-use estructurado, es adecuado para orquestacion de llamadas a APIs, consultas a bases de datos y flujos multi-paso donde el modelo debe decidir que herramienta invocar y con que argumentos.
- **Asistentes de razonamiento matematico y algoritmico**: el 83,33% en tareas de matematicas de sistemas lo hace util para explicar algoritmos, analizar complejidad y resolver problemas de logica formal en entornos educativos o de documentacion tecnica.
- **Analisis de capturas y diagramas tecnicos**: al conservar la torre de vision de Qwen3.8-27B, puede procesar imagenes junto con texto para interpretar diagramas de arquitectura, capturas de errores o documentacion escaneada y responder preguntas sobre ellas.
- **Servicio de inferencia en produccion con FP8**: la variante FP8 (29,10 GiB, SQNR de 31,55 dB) permite servir el modelo en una unica GPU de 32 GB (RTX 5090) o 48 GB (L40S) con vLLM o SGLang, reduciendo el coste de infraestructura frente al BF16.
- **Ejecucion local en escritorio**: la variante GGUF Q4_K_M (15,84 GiB) cabe en una RTX 4090 de 24 GB o en Apple Silicon de 32 GB, lo que permite usar el modelo como asistente de codigo offline con Ollama o LM Studio.
- **Base para investigacion en post-entrenamiento**: el checkpoint se publica como baseline reproducible de ablacion RLVR, con manifiestos de fusion y metricas de entrenamiento, lo que lo hace util para estudiar umbrales de actualizacion en RLVR y tecnicas de fusion de adaptadores.

## Benchmarks y rendimiento

Resultados del benchmark determinista `IteraCoder-36-Deterministic-Eval-v1` (BF16 fusionado, `do_sample=False`, `max_new_tokens=768`):

| Metrica | Base Qwen3.8-27B | IteraCoder-27B-v2 | Delta |
|---|---|---|---|
| Pass@1 global (36 tareas) | 66,67% | 66,67% | 0,00 pp |
| Matematicas algoritmicas / sistemas (12 tareas) | 83,33% | 83,33% | 0,00 pp |
| Tool-use estructurado (12 tareas) | 91,67% | 91,67% | 0,00 pp |
| Python ejecutable / SWE (12 tareas) | 25,00% | 25,00% | 0,00 pp |
| Tasa de cierre limpio de etiquetas think | 80,56% | 75,00% | -5,56 pp |
| Tokens think medios (nivel profundo) | 425,2 | 409,6 | -3,69% |
| Tokens generados totales medios | 442,0 | 419,6 | -5,08% |
| Latencia media (BF16 fusionado) | 52,18 s | 51,22 s | 1,02x |

Metricas de entrenamiento declaradas: precision de preferencia ORPO del 98,8%, tasa de aprobacion verificada online del 75,0% y cierre de etiquetas think del 81,25% en la etapa RLVR.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **BF16 nativo (51,75 GiB, 11 shards)**: requiere 1x GPU de 80 GB (A100, H100) o 96 GB (RTX PRO 6000). Pico de VRAM medido durante entrenamiento: 55,07 GiB en A100-80GB.
- **FP8 E4M3 (29,10 GiB)**: cabe en 1x RTX 5090 (32 GB) o 1x L40S (48 GB).
- **GGUF Q4_K_M (15,84 GiB)**: cabe en 1x RTX 4090 (24 GB) o en Apple Silicon de 32 GB.
- **GGUF Q6_K (20,89 GiB)**: cabe en 1x RTX 4090 (24 GB) con margen ajustado.
- **Opciones de despliegue**: vLLM, SGLang y Transformers para BF16 y FP8; Ollama, LM Studio y llama.cpp para GGUF.
- **Latencia y throughput**: latencia media de 51,22 s por tarea en el benchmark de 36 tareas con BF16 fusionado y `max_new_tokens=768` (reduccion del 5,08% en tokens generados respecto al base). No se publican cifras de throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (36 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v2 | 27,78 B | No disponible | 66,67% | Apache 2.0 | BF16, FP8, GGUF |
| IteraCoder-9B-v2 | No disponible | No disponible | 91,67% | Apache 2.0 | GGUF 5,43 GiB |
| IteraCoder-4B-v2 | No disponible | No disponible | 69,44% | Apache 2.0 | GGUF 2,62 GiB |
| Qwen3.8-27B (base) | 27,78 B | No disponible | 66,67% | Apache 2.0 (segun modelo base) | safetensors |

Segun la model card, IteraCoder-9B-v2 alcanza 91,67% de Pass@1 con 9 actualizaciones RLVR (+38,89 pp) y 1,72x mas rapido, e IteraCoder-4B-v2 alcanza 69,44% con 7 actualizaciones RLVR (+13,88 pp) y 2,58x mas rapido. El autor recomienda estos dos modelos para maxima precision en codigo, reservando el 27B-v2 como baseline de ablacion.

## Limitaciones y advertencias

- **Paridad con el modelo base**: el ajuste no mejora el Pass@1 global ni ninguna de las tres categorias evaluadas (0,00 pp en todas). Solo reduce el numero de tokens generados (-5,08%) y la latencia (1,02x).
- **Degradacion del cierre de etiquetas think**: la tasa de cierre limpio baja 5,56 pp (de 80,56% a 75,00%), lo que puede provocar respuestas truncadas o mal formadas en modo razonamiento.
- **Bajo rendimiento en codigo ejecutable**: 25,00% en tareas Python/SWE, claramente inferior al 83,33% en matematicas y al 91,67% en tool-use.
- **RLVR insuficiente**: solo 2 actualizaciones de optimizador con varianza no nula y KL medio de 0,00001; el propio autor lo identifica como evidencia de un umbral de actualizaciones (>= 7, KL ~ 0,004-0,016) no alcanzado.
- **Idiomas**: solo ingles y chino; no se declara soporte de castellano.
- **Contexto**: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- **Riesgo de alucinacion**: no se publican evaluaciones de factualidad ni de sesgos; como cualquier LLM de 27B en tareas de codigo, puede generar APIs o librerias inexistentes.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.8-27B y de los datos de entrenamiento antes de desplegar en produccion.
- **Adopcion nula**: 0 descargas y 0 likes en el momento de la consulta; el modelo no tiene validacion externa de la comunidad.
- **Uso de etiquetas think**: la model card menciona literalmente las etiquetas de razonamiento; en produccion conviene filtrarlas o parsearlas antes de mostrar la salida al usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v2
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v2-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- IteraCoder-9B-v2: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- IteraCoder-4B-v2: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Web del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
