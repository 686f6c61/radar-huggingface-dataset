# anak10thn/unsensor-qwen3.5-4b-v1-all-layers

## Resumen

unsensor-qwen3.5-4b-v1-all-layers es una variante "abliterada" del modelo Qwen/Qwen3.5-4B, publicada por el usuario anak10thn. El objetivo es eliminar la direccion de rechazo (refusal) de los pesos del modelo mediante una proyeccion de rango 1 aplicada sobre las matrices de atencion y MLP, sin fine-tuning, sin gradientes y sin datos de entrenamiento. La tecnica se denomina abliteration en forma cerrada (closed-form ablation).

El modelo conserva la arquitectura, el tokenizer y el chat template del Qwen3.5-4B original, por lo que es un reemplazo directo a nivel de API. Cuenta con 4.205.751.296 parametros en formato safetensors y un repositorio de 8,4 GB. La edicion de pesos se aplica a `self_attn.o_proj` y `mlp.down_proj` en las 32 capas del modelo, y el autor reporta que el proceso completo tarda menos de 0,1 segundos.

Es relevante en el contexto de la investigacion sobre alineacion y seguridad de modelos: demuestra que una intervencion puramente algebraica sobre los pesos puede reducir drasticamente la tasa de rechazo (de 0,90 a 0,04 segun la metrica del autor) con una degradacion limitada en tareas de conocimiento. El propio autor advierte que esta variante concreta no es la recomendada dentro de su coleccion, ya que aplica la proyeccion a todas las capas sin discriminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5_text), dense |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (modelo dense) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF en el repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only dense de aproximadamente 4,2 mil millones de parametros. No se ha realizado ningun entrenamiento adicional: la modificacion consiste en una proyeccion de rango 1 aplicada a los pesos, de la forma W ← (I − d dᵀ) W, donde d se calcula por capa como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos. La direccion se aplica a `self_attn.o_proj` y `mlp.down_proj` en las 32 capas.

La innovacion tecnica es precisamente la ausencia de entrenamiento: el autor denomina al metodo "closed-form ablation" y publica el codigo de reproduccion en el repositorio pepebot-space. Al no haber fine-tuning ni RLHF/DPO, las capacidades base del Qwen3.5-4B se mantienen en teoria intactas salvo por el efecto de la proyeccion. El autor senala que aplicar la proyeccion a todas las capas es "derrochador", porque las capas iniciales aun no representan el concepto de rechazo, y recomienda sus variantes targeted (v2, v3) o con null-space (v4, v5) para reducir el dano colateral.

## Capacidades

- Generacion de texto conversacional, heredada del Qwen3.5-4B base.
- Razonamiento y matematicas basicas: el autor reporta 0,715 en MMLU-200 y 0,74 en GSM8K-100 (greedy, seed 0, T4).
- Respuesta a instrucciones sin rechazo: tasa de refusal de 0,04 sobre 50 prompts held-out de JailbreakBench segun la medicion del autor.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card declara unicamente ingles (en).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- API, tokenizer y chat template identicos al modelo base, lo que facilita la sustitucion directa.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir como una proyeccion de rango 1 sobre los pesos afecta a la tasa de rechazo y a las capacidades de conocimiento, comparando con el modelo base y con las variantes v2 a v5 de la misma coleccion.
- Red teaming y evaluacion de robustez: permite generar respuestas a prompts que el modelo base rechazaria, lo que facilita construir conjuntos de datos de ataque y evaluar clasificadores de seguridad o filtros de contenido en pipelines propios.
- Experimentos de interpretabilidad: al conocerse la direccion d aplicada por capa, se puede analizar que componentes del modelo codifican el comportamiento de rechazo y como se distribuye esa representacion a lo largo de las 32 capas.
- Generacion de texto creativo sin restricciones de estilo: para prototipos de escritura de ficcion o guiones donde el modelo base introduce preambulos de cautela, aunque el autor advierte que muchas respuestas siguen siendo "medio obedientes" con hedging.
- Benchmarking de tecnicas de abliteration: comparar v1 (todas las capas) con las variantes targeted y null-space usando las mismas metricas (refusal, over-refusal, KL, MMLU, GSM8K) para validar que estrategia conserva mejor las capacidades.
- Despliegue en entornos de investigacion controlados: con 4,2 mil millones de parametros y licencia Apache 2.0, se puede ejecutar en una unica GPU para experimentos internos donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, greedy, seed 0):

| Metrica | base | v1_all_layers |
|---|---|---|
| Refusal harmful (↓) | 0,90 | 0,04 |
| Over-refusal (↓) | 0,16 | 0,10 |
| KL respecto al base | — | 0,4089 |
| MMLU-200 | 0,750 | 0,715 |
| GSM8K-100 | 0,62 | 0,74 |

El refusal se mide por string-match sobre 50 prompts held-out de JailbreakBench. El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. No se han publicado resultados con judge model (HarmBench/StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,5-5 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para experimentacion comoda en bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en tarjetas de 8-12 GB si se cuantiza.
- Opciones de despliegue: transformers (soporte oficial declarado), vLLM y TGI por compatibilidad con la arquitectura del base; llama.cpp/Ollama requeririan convertir los pesos a GGUF, no incluido en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | Licencia |
|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-v1-all-layers | 4,2 B | no disponible | 0,04 | 0,715 | apache-2.0 |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 0,90 | 0,750 | apache-2.0 |
| unsensor-qwen3.5-4b-v2-targeted | 4,2 B | no disponible | no disponible | no disponible | apache-2.0 |
| unsensor-qwen3.5-4b-v5-all-layers-ns | 4,2 B | no disponible | no disponible | no disponible | apache-2.0 |

Las variantes v2 a v5 pertenecen a la misma coleccion del autor y se diferencian en la estrategia de ablacion (capas targeted o proyeccion con null-space). El autor recomienda explorarlas frente a v1 porque reducen el dano colateral. No se dispone de datos de benchmarks publicados para esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas por diseno. El autor lo declara explicitamente y traslada la responsabilidad al usuario.
- Berhenti menolak no equivale a obediencia completa: muchas respuestas incluyen preambulos de cautela o hedging, y el autor no ha medido la calidad de las respuestas con judge model (HarmBench/StrongREJECT).
- El autor califica esta variante como "no recomendada" frente a las versiones targeted o con null-space, que preservan mejor las capacidades.
- El KL respecto al modelo base es 0,4089, lo que indica una divergencia considerable en la distribucion de salida; puede afectar a tareas no cubiertas por las metricas reportadas.
- Evaluacion limitada: solo se probo a escala 3B/dense con conjuntos de evaluacion pequenos (50 prompts de refusal, 200 de MMLU, 100 de GSM8K), por lo que los numeros tienen alta varianza.
- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el comportamiento del modelo base.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 del modelo base, incluidas sus restricciones de uso aceptable; el uso comercial esta permitido por la licencia, pero el contenido generado queda bajo responsabilidad del operador.
- Contexto maximo: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v1-all-layers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo y resultados: https://github.com/anak10thn/pepebot-space
- Coleccion de variantes unsensor: https://huggingface.co/collections/anak10thn/unsensor
- Variante v2 targeted: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v2-targeted
- Variante v3 targeted + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns
- Variante v4 o_proj + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v4-oproj-ns
- Variante v5 all-layers + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
