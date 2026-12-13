# hridya423/gary-3b-youtube-comments

## Resumen

Gary 3B es un ajuste fino del modelo base Qwen2.5-3B (no la variante instruct) especializado en generar comentarios de YouTube a partir de un titulo de video y un recuento de likes. Lo desarrolla hridya423 como parte del video "I Trained an AI ONLY on 1,400,000 YouTube Comments", y su unica funcion es imitar el estilo, el tono y las dinamicas de la seccion de comentarios de YouTube. No ve el video, solo el titulo.

El modelo se entrena en dos fases: un ajuste supervisado (SFT) con LoRA r=64 sobre 97.997 comentarios filtrados de videos de entretenimiento, seguido de un DPO con LoRA r=32 sobre 22.954 pares donde el comentario con mas likes se prefiere sobre el que tiene pocos o ninguno. La senal de preferencia es literalmente el boton de like. El resultado es un modelo de 3B parametros con licencia Qwen Research, distribuido en safetensors con pesos completos fusionados.

Es relevante como experimento de alineacion basada en senales implicitas de la web (likes) y como caso practico de DPO aplicado a un dominio muy concreto. No es un modelo de proposito general: es una pieza de arte/experimento que demuestra como una senal de preferencia ruidosa pero masiva puede moldear el estilo de un LLM pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3B (modelo base Qwen2.5-3B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se listan GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B base, un transformer decoder-only denso de 3.000 millones de parametros. Sobre esa base se aplica un primer ajuste SFT con LoRA de rango 64 durante 1.200 pasos sobre 97.997 comentarios filtrados de videos de entretenimiento (se eliminaron tutoriales, noticias y politica porque el modelo sin filtrar de 0,5B resultaba demasiado educado). Despues se aplica un DPO con un LoRA nuevo de rango 32 durante 550 pasos sobre 22.954 pares de comentarios del mismo video, donde el comentario con muchos likes se marca como preferido frente al que tiene pocos o ninguno; el 53% de los pares enfrentan un chiste viral contra un comentario educado o aburrido.

Los datos originales suman 1.411.349 comentarios: dos datasets publicos de Hugging Face (AmaanP314 y akaruineko) mas 89.012 comentarios scrapeados de videos populares de 2025-2026; otros dos datasets se descartaron por estar corruptos. El entrenamiento completo se ejecuto en una A100-80GB en unos 25 minutos. Esta es una repeticion del run original del video, que solo guardo el adaptador DPO y perdio la etapa SFT; aqui se guardan los pesos fusionados completos.

## Capacidades

- Generacion de comentarios de YouTube a partir de un titulo de video y un bucket de likes (`0`, `1-10`, `11-100`, `101-1K`, `1K-10K`, `10K+`).
- Imitacion de estilo: chistes, emojis, sarcasmo, jerga de seccion de comentarios y ocasionalmente tacos.
- Control de tono mediante el bucket de likes: `10K+` produce comentarios estilo top-comment; `0` produce comentarios que nadie votaria.
- Generacion condicionada solo por el titulo (no procesa el video, solo texto).
- Capacidades multilingues: solo ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma fiable; es un modelo de generacion de texto corto y estilistico.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de comentarios sinteticos para pruebas: permite poblar una base de datos de desarrollo con comentarios realistas de YouTube sin usar datos reales de usuarios, controlando el bucket de likes para simular distintos niveles de popularidad.
- Investigacion sobre alineacion con senales implicitas: sirve como caso de estudio de DPO donde la preferencia se deriva de likes, util para experimentos sobre como el feedback ruidoso de la web moldea el estilo de un LLM.
- Creacion de contenido y entretenimiento: generar comentarios graciosos a partir de titulos para videos, streams o demos, con temperatura y top-p ajustables (por ejemplo, 0,86 y 0,92 como en la model card).
- Prototipado de clasificadores o filtros de toxicidad: los comentarios generados pueden usarse como datos negativos o de aumento para entrenar moderadores de comentarios.
- Docencia y divulgacion: demostrar de forma tangible el pipeline SFT + DPO con LoRA y pesos fusionados en un modelo pequeno que cabe en una GPU consumer.
- Pruebas de estilo y tono en productos de comunidad: evaluar como se percibe un tono "de seccion de comentarios" antes de disenar politicas de moderacion o sistemas de recomendacion de respuestas.

## Benchmarks y rendimiento

| Run | Precision en held-out | Test ciego contra Claude |
|---|---|---|
| Run del video (solo adaptador, no subido) | 91,9% | enganio a Claude 7 de 25 veces |
| Esta repeticion | 91,9% | no repetido |

La precision en held-out mide, sobre pares de videos no vistos en entrenamiento, con que frecuencia el modelo prefiere el comentario que obtuvo mas likes. El test ciego consistia en mostrar a Claude un comentario real top y un comentario de Gary del mismo titulo, y pedirle que identificara el falso; un falso perfecto lo enganaria unas 12,5 veces de 25.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 6,2 GB en safetensors, por lo que en bfloat16 requiere del orden de 6-7 GB de pesos mas overhead de activaciones y cache KV.
- GPU recomendadas: A100-80GB para entrenamiento (usada por el autor); para inferencia, cualquier GPU con al menos 8-10 GB de VRAM en bfloat16.
- Cabe en GPU consumer: previsiblemente si en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares; no confirmado en la model card.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `device_map="auto"`); no se documentan vLLM, llama.cpp, Ollama ni TGI, y no se ofrecen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gary 3B | 3B | no disponible | Comentarios de YouTube (SFT + DPO) | qwen-research | Hugging Face |
| Qwen2.5-3B (base) | 3B | no disponible en esta ficha | Proposito general | qwen-research | Hugging Face |
| Gary 0.5B | 0,5B | no disponible | Comentarios de YouTube | no disponible | Hugging Face (hridya423/gary-0.5b-youtube-comments) |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Escribe como una seccion de comentarios de YouTube: chistes, emojis, hechos inventados y tacos. No es apto para generar contenido factual.
- Riesgo alto de alucinacion: inventa datos, referencias y afirmaciones sin base.
- Solo ingles; no soporta otros idiomas.
- Pensado para diversion y experimentos, no para publicar comentarios falsos en plataformas reales.
- Licencia Qwen Research: revisar antes de cualquier uso comercial; el autor lo advierte explicitamente.
- Al ser un ajuste sobre Qwen2.5-3B base (no instruct), no tiene las salvaguardas de alineacion de la variante instruct.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hridya423/gary-3b-youtube-comments
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Modelo hermano (0,5B): https://huggingface.co/hridya423/gary-0.5b-youtube-comments
- Video del autor: https://youtu.be/ugrnU_1MTFY
