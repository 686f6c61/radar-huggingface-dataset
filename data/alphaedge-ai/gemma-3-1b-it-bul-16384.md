# alphaedge-ai/gemma-3-1b-it-bul-16384

## Resumen

`alphaedge-ai/gemma-3-1b-it-bul-16384` es una variante recortada (trimmed) de `google/gemma-3-1b-it` optimizada para el idioma búlgaro mediante reduccion del vocabulario. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Hugging Face para eliminar los tokens poco frecuentes en bulgaro y reducir el tamano del vocabulario de 262.144 a 16.384 tokens, lo que se traduce en una reduccion del 93,75 % del vocabulario y del 28,31 % del numero total de parametros (de 999.885.952 a 716.770.432).

El modelo mantiene la arquitectura `gemma3_text` del modelo base y se distribuye en formato safetensors para su uso con la libreria transformers. Es relevante porque permite desplegar un modelo conversacional de ~717 M de parametros con una huella de memoria notablemente menor, a costa de perder cobertura en idiomas distintos del bulgaro. El modelo se publica bajo licencia Gemma y esta orientado a generacion de texto en bulgaro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (gemma3_text), transformer decoder-only |
| Parametros totales | 716.770.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. La modificacion consiste en el recorte del vocabulario: se seleccionaron los 16.384 tokens mas relevantes para el bulgaro a partir de un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando el resto de las 262.144 entradas del vocabulario original. Como consecuencia, las matrices de embedding y de proyeccion de salida se reducen, lo que explica la disminucion del 28,31 % en el numero de parametros.

No se dispone de informacion sobre el proceso de entrenamiento posterior al recorte (si hubo ajuste fino, cuantos tokens se usaron ni que tecnicas de alineacion como RLHF o DPO se aplicaron). La model card indica que el modelo recortado deberia comportarse de forma similar al original dentro del bulgaro, pero advierte de que puede rendir peor en otros idiomas porque se eliminaron tokens no frecuentes en la lengua seleccionada.

## Capacidades

- Generacion de texto conversacional en bulgaro, con plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de texto general heredados del modelo base Gemma 3 1B.
- Capacidad multilingue muy limitada: solo se declara soporte para bulgaro; otros idiomas pueden degradarse por la reduccion de vocabulario.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo es `gemma3_text` (solo texto).

## Casos de uso

- Atencion al cliente en bulgaro: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat, con una huella de memoria reducida que facilita el despliegue en infraestructura modesta.
- Generacion de contenido en bulgaro: redaccion de descripciones, resumenes y textos breves en búlgaro aprovechando el vocabulario especializado en ese idioma.
- Asistentes conversacionales embebidos: al tener ~717 M de parametros, es adecuado para entornos con recursos limitados donde no es viable un modelo de varios miles de millones de parametros.
- Prototipado rapido de aplicaciones NLP en bulgaro: permite iterar con transformers y `device_map="auto"` sin requerir GPU de gran capacidad.
- Clasificacion y etiquetado de texto en bulgaro mediante generacion condicionada: util para tareas de extraccion o categorizacion en pipelines ligeros.
- Educacion e investigacion: sirve como caso de estudio de la tecnica de trimming y de su impacto en el rendimiento y el tamano del modelo.
- Despliegue en entornos con restricciones de memoria: la reduccion del 28,31 % en parametros y del 93,75 % en vocabulario disminuye el consumo de memoria de embeddings y de la capa de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~717 M de parametros, en precision fp16 requiere aproximadamente 1,4-1,5 GB de VRAM para los pesos, mas memoria para el contexto y el estado de generacion; en cuantizacion de 8 bits o 4 bits puede reducirse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia lenta.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (segun la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); no se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-bul-16384 | 716.770.432 | no disponible | bulgaro | Gemma Terms of Use | Hugging Face |
| google/gemma-3-1b-it | 999.885.952 | no disponible | multilingue | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la misma familia | no disponible | no disponible | segun idioma | Gemma Terms of Use | no disponible |

El modelo recortado reduce parametros y vocabulario frente al base `google/gemma-3-1b-it`, a cambio de restringir el soporte idiomatico al bulgaro.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3, puede heredar los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de ~1B de parametros; la model card no aporta evaluaciones especificas.
- Limitaciones de contexto o idioma: el soporte se limita al bulgaro; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en la lengua seleccionada.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: la model card no documenta la longitud de contexto, el proceso de ajuste tras el recorte ni benchmarks; conviene validar el rendimiento en la tarea concreta antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-bul-16384
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
