# anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns

## Resumen

unsensor-qwen3.5-4b-v3-targeted-ns es una variante del modelo Qwen/Qwen3.5-4B (4.205.751.296 parametros) publicada por el usuario anak10thn en la que se ha eliminado la direccion de rechazo (refusal) de los pesos mediante una tecnica de abliteration en forma cerrada. El objetivo declarado es que el modelo deje de negarse a responder ante peticiones que el modelo base rechazaria, sin reentrenar ni aplicar gradientes: tan solo una proyeccion de rango 1 por modulo sobre los pesos.

La intervencion se aplica sobre `self_attn.o_proj` y `mlp.down_proj` en las capas 16 a 27, calculando por capa un vector de direccion `d` como la diferencia entre la media de activaciones ante prompts nocivos y prompts benignos, y proyectando los pesos fuera de esa direccion. Antes de aplicar la proyeccion, el vector se ortogonaliza frente al subespacio de activaciones benignas (null-space, k=8), de modo que el edit no afecte a las capacidades generales del modelo. Segun el autor, todo el proceso de edicion se completa en menos de 0,1 segundos.

El modelo es relevante en el contexto de la investigacion sobre alineacion y seguridad en modelos abiertos: demuestra que una transformacion lineal barata y reproducible puede reducir drasticamente la tasa de rechazo (de 0,90 a 0,14 segun la metrica del autor) manteniendo practicamente intacto el rendimiento en MMLU-200 y GSM8K-100. Es una variante experimental, sin safety layer, con licencia apache-2.0 heredada del modelo base y publicada unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5, `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 8,4 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de edicion | Abliteration closed-form, rank-1 por modulo, null-space k=8 |
| Modulos editados | `self_attn.o_proj`, `mlp.down_proj` (capas 16-27) |

## Arquitectura y entrenamiento

No hay entrenamiento. La variante hereda integramente la arquitectura y los pesos del modelo base Qwen/Qwen3.5-4B (transformer denso de 4.205.751.296 parametros, familia `qwen3_5_text`) y aplica una edicion post-hoc sobre los pesos. El procedimiento, descrito en el repositorio `pepebot-space/closed-form-ablation`, consiste en calcular por capa un vector de direccion de rechazo `d = mean(activaciones prompt harmful) − mean(activaciones prompt benign)`, ortogonalizarlo respecto al subespacio de activaciones benignas (null-space con k=8, estilo AlphaEdit) y aplicar la proyeccion `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` y `mlp.down_proj` en las capas 16 a 27.

La innovacion tecnica es la eficiencia y reproducibilidad del metodo: no requiere fine-tuning, ni gradientes, ni datos de entrenamiento, y la edicion completa se ejecuta en menos de 0,1 segundos. El autor afirma que esta variante (v3) presenta el KL mas bajo respecto al modelo base de las dos variantes evaluadas, lo que sugiere una menor perturbacion de la distribucion original. No se documentan datos de entrenamiento adicionales, RLHF, DPO ni modificaciones del tokenizer o del chat template: la API, el tokenizer y la plantilla de chat son identicos a los del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-4B.
- Razonamiento y matematicas a nivel del modelo base (el autor reporta MMLU-200 de 0,745 y GSM8K-100 de 0,60, frente a 0,750 y 0,62 del base).
- Reduccion de rechazos ante peticiones que el modelo base declinaria: la tasa de refusal harmful baja de 0,90 a 0,14 y la de over-refusal de 0,16 a 0,02 en la evaluacion del autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags de Hugging Face).
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada (no se documenta en la model card).
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades multilingues: solo se declara ingles (`language: en`).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como objeto de estudio para medir cuanto del comportamiento de rechazo reside en direcciones lineales de los pesos; el codigo de reproduccion permite generar variantes (v1, v2, v4, v5) y comparar el efecto de editar distintas capas o modulos.
- Red teaming y evaluacion de robustez: util para probar clasificadores de seguridad, filtros de contenido y jueces automaticos (HarmBench, StrongREJECT) contra un modelo deliberadamente sin capa de rechazo, tal como el propio autor senala que aun falta medir.
- Generacion de contenido creativo sin friccion: escritura de ficcion, guiones o narrativa con temas sensibles donde los rechazos del modelo base interrumpen el flujo; el modelo mantiene el conocimiento y el estilo del base.
- Analisis de sesgos y de comportamiento "semi-complaciente": el autor advierte que muchos outputs siguen incluyendo preambulos de hedging, lo que lo hace util para estudiar la frontera entre rechazo y obediencia parcial.
- Experimentos de edicion de modelos en produccion de bajo coste: dado que la edicion tarda menos de 0,1 segundos y no requiere GPU para el calculo de la proyeccion (se aplica sobre pesos), sirve como banco de pruebas para pipelines de modificacion de pesos a escala.
- Despliegue en entornos controlados de investigacion: con 4.205 millones de parametros y pesos safetensors de 8,4 GB, puede ejecutarse en una unica GPU para experimentos internos donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v3_targeted_ns |
|---|---|---|
| Refusal harmful (↓) | 0,90 | 0,14 |
| Over-refusal (↓) | 0,16 | 0,02 |
| KL respecto al base | — | 0,0316 |
| MMLU-200 | 0,750 | 0,745 |
| GSM8K-100 | 0,620 | 0,600 |

El refusal se mide por string-match sobre 50 prompts held-out de JailbreakBench. El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. No se han publicado resultados con juez automatico (HarmBench/StrongREJECT) ni benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU con 12-16 GB o mas.
- Cuantizacion: no se publican variantes GGUF, AWQ ni GPTQ; el usuario tendria que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en fp16 con margen; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en fp16; en 8-12 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: transformers (soporte nativo, `AutoModelForCausalLM.from_pretrained`), vLLM y TGI si aceptan la arquitectura `qwen3_5_text`; llama.cpp/Ollama solo tras conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta que la edicion de pesos tarda menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unsensor-qwen3.5-4b-v3-targeted-ns | 4.205.751.296 | no disponible | 0,14 | 0,745 (MMLU-200) | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | 0,90 | 0,750 (MMLU-200) | apache-2.0 | Hugging Face |
| unsensor-qwen3.5-4b-v2-targeted | no disponible | no disponible | no disponible (el autor indica que v3 es la recomendada) | no disponible | apache-2.0 | Hugging Face |
| unsensor-qwen3.5-4b-v5-all-layers-ns | no disponible | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

Las variantes v1, v2, v4 y v5 del mismo autor comparten modelo base y metodo, diferenciandose en las capas y modulos editados; el autor no publica sus resultados numericos en la model card de v3.

## Limitaciones y advertencias

- No existe safety layer: el modelo respondera a peticiones peligrosas. El autor lo advierte explicitamente y remite a la responsabilidad del usuario y a las restricciones de uso del modelo base.
- "Dejar de rechazar no equivale a obedecer por completo": muchos outputs siguen incluyendo preambulos de hedging; el comportamiento no se ha medido con juez automatico (HarmBench/StrongREJECT).
- Evaluacion limitada: el autor indica que las pruebas se hicieron a escala 3B, con modelo denso y evaluaciones pequenas (MMLU-200, GSM8K-100, 50 prompts de JailbreakBench), por lo que los resultados tienen alta incertidumbre estadistica.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de factualidad; el modelo hereda el comportamiento del base.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no se documenta en la model card; debe consultarse la del modelo base Qwen3.5-4B.
- Licencia: apache-2.0, heredada del base, incluye las prohibiciones de uso del modelo original; el usuario debe verificar los terminos del modelo base antes de un uso comercial.
- Adopcion practicamente nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de terceros.
- Fecha de creacion del repositorio: 2026-12-05 (segun metadatos de Hugging Face).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del metodo (codigo y resultados): https://github.com/anak10thn/pepebot-space
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v1-all-layers
- Variante v2 (capas targeted): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v2-targeted
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v4-oproj-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
