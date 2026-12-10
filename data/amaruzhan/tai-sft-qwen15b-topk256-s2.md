# amaruzhan/tai-sft-qwen15b-topk256-s2

## Resumen

`tai-sft-qwen15b-topk256-s2` es un ajuste fino supervisado (SFT) del modelo base Qwen2.5-Math-1.5B, desarrollado por el usuario amaruzhan y publicado en Hugging Face. Se trata de un experimento de fine-tuning con TRL sobre un modelo de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), orientado a generacion de texto conversacional. El nombre del modelo sugiere un entrenamiento con seleccion top-k de 256 elementos y una segunda etapa (s2), aunque la model card no detalla el significado exacto de estos terminos.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2 de Alibaba, especializada originalmente en razonamiento matematico. Al estar construido sobre Qwen2.5-Math-1.5B, parte de un modelo preentrenado con enfasis en matematicas y razonamiento, y el SFT lo adapta a formato conversacional. Es relevante como ejemplo de pipeline de fine-tuning reproducible con TRL y Hugging Face Jobs sobre hardware A100, aunque su adopcion practica es limitada al no contar con benchmarks publicados ni documentacion detallada.

La informacion disponible es escasa: no se especifican idiomas, licencia explicita, composicion del dataset de entrenamiento ni resultados de evaluacion. El repositorio ocupa 6,2 GB, lo que sugiere pesos en precision completa (fp32) o multiples formatos, y fue creado en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-Math-1.5B, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license", sin terminos concretos) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-1.5B |
| Framework de entrenamiento | TRL 1.20.0, Transformers 5.27.0, PyTorch 2.15.0 |
| Hardware de entrenamiento | a100-large (Hugging Face Jobs) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Qwen2.5-Math-1.5B, que emplea la arquitectura transformer decoder-only de Qwen2, con atencion causal estandar y normalizacion RMSNorm. No se trata de un modelo MoE ni de una arquitectura hibrida: todos los parametros estan activos en cada paso de inferencia. La model card no documenta innovaciones arquitectonicas adicionales respecto al modelo base.

El entrenamiento se realizo con TRL (version 1.20.0) mediante SFT, sobre hardware `a100-large` gestionado por Hugging Face Jobs. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO posteriores. El nombre del modelo (`topk256-s2`) sugiere una seleccion top-k de 256 ejemplos o tokens y una segunda etapa de entrenamiento, pero estos detalles no se confirman en la documentacion. El seguimiento del entrenamiento esta disponible en un panel de Trackio enlazado en la model card.

## Capacidades

- Generacion de texto conversacional en formato chat (la model card incluye un ejemplo con `pipeline` y mensajes con rol `user`).
- Razonamiento matematico heredado del modelo base Qwen2.5-Math-1.5B, aunque el SFT puede haber desplazado parte de esta capacidad hacia el dialogo general.
- Generacion de codigo y matematicas: capacidad probable por herencia del base, sin verificar tras el fine-tuning.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base Qwen2.5 soporta multiples idiomas, pero no se confirma su preservacion tras el SFT.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede gestionar dialogos de un solo turno o multi-turno en entornos de desarrollo, gracias a su formato chat y a su tamano reducido que permite iteracion rapida.
- Experimentacion academica con SFT: sirve como referencia reproducible de un pipeline TRL sobre un modelo matematico de 1,5 B, util para estudiar el efecto del fine-tuning en modelos pequenos.
- Generacion de respuestas matematicas en entornos educativos: hereda del base la capacidad de resolver problemas aritmeticos y algebraicos simples, adecuado para tutoria automatizada de bajo coste.
- Fine-tuning adicional sobre dominios especificos: al ser un checkpoint pequeno, puede servir como punto de partida para ajustes posteriores en tareas concretas con recursos limitados.
- Despliegue en hardware consumer: con 1,5 B de parametros, cabe en GPUs de gama media (por ejemplo, RTX 3060 de 12 GB) en cuantizacion de 8 o 4 bits, lo que permite inferencia local para pruebas.
- Generacion de codigo en tareas simples: puede emplearse en autocompletado o generacion de fragmentos de codigo en pipelines de desarrollo, aunque sin garantias de calidad al no haber benchmarks.
- Evaluacion comparativa de metodos de SFT: util como caso de estudio para comparar estrategias de seleccion de datos (top-k) frente a otros checkpoints del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (1,5 B parametros x 2 bytes) mas overhead de activaciones y cache KV; en fp32, unos 6,2 GB.
- Cuantizacion: en 8 bits, ~1,6 GB; en 4 bits, ~0,8 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o RTX 3060 (12 GB) para inferencia en consumer.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (pipeline nativo), text-generation-inference (tag `text-generation-inference` presente), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tai-sft-qwen15b-topk256-s2 | 1,5 B | no disponible | no disponible | Hugging Face (0 descargas) | SFT de Qwen2.5-Math-1.5B |
| Qwen2.5-Math-1.5B (base) | 1,5 B | 4.096 tokens (segun documentacion de Qwen) | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado | Especializado en matematicas, con benchmarks publicados |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face | Version instruct generalista del mismo tamano |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequena para dialogos |

Nota: los datos de contexto y licencia de los modelos comparables provienen de su documentacion publica, no de la model card de este checkpoint. La licencia del modelo evaluado no esta confirmada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad del modelo tras el SFT, por lo que no se puede recomendar para produccion sin evaluacion propia.
- Licencia no definida: la model card indica "licence: license" sin terminos concretos, lo que impide determinar si el uso comercial esta permitido. El modelo base Qwen2.5-Math-1.5B es Apache 2.0, pero el autor no confirma la licencia derivada.
- Idiomas no documentados: se desconoce si el SFT ha degradado el multilingusimo del modelo base.
- Riesgo de alucinacion: como todo modelo de 1,5 B, tiende a inventar datos en tareas de razonamiento complejo o factual.
- Sesgos: no documentados; el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Capacidad matematica potencialmente degradada: el SFT conversacional puede haber reducido el rendimiento en tareas matematicas respecto al base Qwen2.5-Math-1.5B.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin validacion previa.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (diciembre de 2026): metadato anomalo que sugiere posible error en la publicacion o en la informacion del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amaruzhan/tai-sft-qwen15b-topk256-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Panel de entrenamiento (Trackio): https://amaruzhan-tai-lean-sft-trackio.hf.space?project=tai-lean-sft&runs=amaruzhan-1796914920&sidebar=collapsed
- Repositorio TRL: https://github.com/huggingface/trl
