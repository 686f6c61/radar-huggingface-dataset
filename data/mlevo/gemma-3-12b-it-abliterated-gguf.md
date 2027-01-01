# Mlevo/gemma-3-12b-it-abliterated-GGUF

## Resumen

Mlevo/gemma-3-12b-it-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo google/gemma-3-12b-it, publicada por el usuario Mlevo en Hugging Face. El proceso de abliteration elimina la direccion de rechazo en los estados ocultos de las capas del transformer, de modo que el modelo deja de negarse a responder ante peticiones que el modelo original filtraria. La model card indica que el proceso se aplico capa por capa (de la capa 3 a la 45) con un peso de rechazo de 0.6, y que se obtiene una tasa de aceptacion superior al 90 %.

El modelo conserva la arquitectura multimodal image-text-to-text del Gemma 3 12B original de Google DeepMind: es un transformer de 12 000 millones de parametros con soporte de vision y contexto largo. En este repositorio los pesos se distribuyen en formato GGUF, orientado a inferencia local con llama.cpp y sus derivados, e incluye el tag "autoquant", que apunta a cuantizaciones generadas automaticamente. El repo ocupa 95,8 GB y no tiene descargas ni likes en el momento de la consulta.

Es relevante ahora porque combina tres tendencias: la familia Gemma 3 de Google como referencia abierta de 12B con vision, las tecnicas de abliteration para eliminar filtros de seguridad, y el formato GGUF para despliegue en hardware de consumo. Se trata, segun su autor, de un experimento con posible degradacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-3-12b-it |
| Parametros totales | 12B (segun nombre y modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con tag "autoquant" (niveles concretos no detallados; "Quantization: TBD" en la model card) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (repo con libreria transformers y pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base google/gemma-3-12b-it es un transformer multimodal de Google DeepMind con 12 000 millones de parametros, entrenado para tareas de imagen y texto a texto. Esta version hereda esa arquitectura y ha sido modificada mediante "layerwise abliteration": en lugar de calcular una unica direccion de rechazo global comparando residual streams de muestras daninas frente a benignas, se calculan direcciones de rechazo a partir de hidden states de forma independiente para la mayoria de capas (de la 3 a la 45), inspirado en el repositorio de Sumandora. Esas direcciones se combinan con un peso de rechazo de 0.6 que amplifica su importancia en cada capa.

El autor indica que Gemma 3 resulto mas resistente a la abliteration que otros modelos como Qwen 2.5, y que probo varias recetas para eliminar los rechazos preservando capacidades. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ni innovaciones adicionales como decodificacion especulativa. El autor recomienda usar temperature=1.0, top_k=64 y top_p=0.95 para la generacion, y advierte de que el resultado es experimental y puede producir texto corrupto ocasionalmente.

## Capacidades

- Generacion de texto conversacional en formato chat (tag "conversational").
- Capacidades multimodales: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento y matematicas y codigo: heredados del modelo base Gemma 3 12B IT, aunque no se documentan metricas en la informacion disponible.
- Eliminacion de rechazos: tasa de aceptacion superior al 90 % segun el autor, es decir, responde a peticiones que el modelo base filtraria.
- Capacidad multilingue: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y red teaming: evaluar el comportamiento de un modelo sin filtros de rechazo para estudiar alineacion, resistencia a jailbreaks y eficacia de tecnicas de abliteration en comparacion con el modelo base.
- Inferencia local de vision-lenguaje: usar la modalidad image-text-to-text para describir imagenes, responder preguntas sobre capturas o diagramas en estaciones de trabajo con GPU de consumo, aprovechando el formato GGUF con llama.cpp.
- Generacion creativa sin restricciones de tono: escritura de ficcion o guiones en los que el modelo base podria negarse por contenido sensible, con ajuste de parametros de muestreo recomendados (temperature=1.0, top_k=64, top_p=0.95).
- Prototipado de chatbots conversacionales: partiendo del tag conversational, montar asistentes multi-turno en entornos de desarrollo con vLLM o llama.cpp para iterar rapido sobre prompts.
- Experimentos academicos de interpretabilidad: analizar la direccion de rechazo por capas (capas 3 a 45) y replicar la metodologia en otros modelos con arquitectura similar.
- Evaluacion comparativa de cuantizaciones: al distribuirse en GGUF con tag autoquant, el repo sirve para medir perdida de calidad entre niveles de cuantizacion y su efecto combinado con la abliteration.
- Base para fine-tuning ligero: punto de partida para adaptaciones con LoRA o QLoRA en tareas especificas, aunque la calidad degradada debe validarse antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. La informacion recuerda que el recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el repo ocupa 95,8 GB, lo que sugiere que contiene multiples cuantizaciones GGUF.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; el formato GGUF y el tag autoquant apuntan a despliegue local, pero no hay datos concretos de VRAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (a partir de GGUF), vLLM con soporte multimodal, transformers (declarado como libreria), y endpoints compatibles (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Abliterated | Disponibilidad |
|---|---|---|---|---|---|---|
| Mlevo/gemma-3-12b-it-abliterated-GGUF | 12B (sin verificar) | no disponible | Si (image-text-to-text) | gemma | Si | Hugging Face, GGUF |
| google/gemma-3-12b-it | 12B | no disponible | Si | gemma | No | Hugging Face, modelo base |
| mlabonne/gemma-3-4b-it-abliterated | 4B | no disponible | Si (Gemma 3) | gemma | Si | Hugging Face (enlazado en la card) |
| mlabonne/gemma-3-27b-it-abliterated | 27B | no disponible | Si (Gemma 3) | gemma | Si | Hugging Face (enlazado en la card) |

## Limitaciones y advertencias

- El autor advierte explicitamente de que el proceso es experimental y de que puede aparecer texto corrupto ocasionalmente ("It' my" en lugar de "It's my").
- La abliteration elimina los rechazos de seguridad, por lo que el modelo puede generar contenido danino o inapropiado; no es adecuado para aplicaciones orientadas al usuario sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la degradacion de coherencia por la abliteration agrava el riesgo.
- La model card indica "Quantization: TBD", por lo que los detalles de las cuantizaciones GGUF no estan documentados.
- Licencia gemma (Gemma Terms of Use): incluye condiciones de uso y restricciones de la politica de uso prohibido de Google; debe revisarse antes de uso comercial.
- El recuento de parametros del repo no esta verificado y no debe usarse para dimensionar hardware.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card incluye enlaces rotos o referencias a otros modelos dentro de su portada; la fiabilidad del repositorio no esta avalada por la comunidad.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mlevo/gemma-3-12b-it-abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Articulo sobre abliteration: https://huggingface.co/blog/mlabonne/abliteration
- Repositorio de referencia para eliminar rechazos con transformers: https://github.com/Sumandora/remove-refusals-with-transformers/
- Gemma 3 4B abliterated (enlazado en la card): https://huggingface.co/mlabonne/gemma-3-4b-it-abliterated
- Gemma 3 27B abliterated (enlazado en la card): https://huggingface.co/mlabonne/gemma-3-27b-it-abliterated
