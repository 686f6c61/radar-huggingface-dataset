# alphaedge-ai/gemma-3-1b-it-ceb-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-ceb-32768` es una version recortada (trimmed) del modelo instructivo `google/gemma-3-1b-it` de Google, optimizada para el idioma cebuano (codigo `ceb`) mediante reduccion del vocabulario. El autor del repositorio es `alphaedge-ai`, que aplica la tecnica de trimming documentada por Loick Bourdois y colaboradores en el blog de Hugging Face, reduciendo el vocabulario de 262.144 a 32.768 tokens (una reduccion del 87,50 %) y el numero de parametros de 999.885.952 a 735.644.800 (26,43 % menos).

El modelo conserva la arquitectura `gemma3_text` de la familia Gemma 3 de Google, con 735,6 millones de parametros y pesos en formato `safetensors` compatibles con `transformers`. Su relevancia practica es que permite desplegar un modelo conversacional en cebuano con una huella de memoria notablemente menor que el original, a costa de perder cobertura en otros idiomas. El repositorio ocupa 1,5 GB y esta etiquetado como `text-generation`, `conversational` y `trimmed`, con soporte para `text-generation-inference` y `endpoints_compatible`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only de la familia Gemma 3) |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | cebuano (`ceb`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Modelo base | google/gemma-3-1b-it |
| Relacion con el modelo base | quantized (recorte de vocabulario) |
| Vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Dataset de minado | lbourdois/fineweb-2-trimming (173.644 textos) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un recorte del checkpoint instructivo `google/gemma-3-1b-it`, que pertenece a la familia Gemma 3 de Google y usa la arquitectura `gemma3_text` (transformer decoder-only con atencion causal). El proceso de trimming no reentrena el modelo desde cero: elimina del vocabulario los tokens poco frecuentes en cebuano y reduce las matrices de embedding y de proyeccion de salida en consecuencia, conservando el resto de pesos del modelo base. El resultado son 735.644.800 parametros frente a los 999.885.952 del original.

La seleccion de tokens se realizo minando 173.644 textos del dataset `lbourdois/fineweb-2-trimming`, orientado a la construccion de vocabularios reducidos por idioma. La model card no detalla el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF o DPO, aunque el checkpoint original es la variante instructiva de Gemma 3, por lo que hereda el ajuste conversacional de Google. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en esta ficha.

## Capacidades

- Generacion de texto conversacional en cebuano, con plantilla de chat (`apply_chat_template`) y soporte de mensajes con roles `user` y `assistant`.
- Razonamiento y respuesta a instrucciones heredados del checkpoint instructivo `gemma-3-1b-it`.
- Generacion de codigo y matematicas basicas: capacidad heredada del modelo base, aunque degradada por el recorte de vocabulario en tokens no cebuano.
- Capacidades multilingues muy limitadas: el modelo esta disenado exclusivamente para `ceb`; los tokens de otros idiomas se eliminaron del vocabulario.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el pipeline es `text-generation` y la arquitectura es `gemma3_text`.

## Casos de uso

- Chatbot de atencion al cliente en cebuano: el modelo puede gestionar conversaciones multi-turno mediante la plantilla de chat de `transformers`, con una huella de 1,5 GB que permite desplegarlo en infraestructura modesta. Es adecuado porque el vocabulario esta optimizado para cebuano y el checkpoint base es instructivo.
- Generacion de contenido local en cebuano: redaccion de respuestas, resumenes y textos breves para medios o servicios publicos dirigidos a hablantes de cebuano, aprovechando que el modelo conserva el comportamiento conversacional del original.
- Prototipado rapido en entornos con poca VRAM: al reducir los parametros un 26,43 %, el modelo cabe en GPUs de consumo y permite iterar sobre prompts y plantillas sin necesidad de hardware de datacenter.
- Educacion y tutoria en cebuano: asistente de preguntas y respuestas para estudiantes, con respuestas generadas a partir de instrucciones en cebuano y sin coste de licencia adicional mas alla de los terminos de Gemma.
- Traduccion y normalizacion de texto cebuano: el modelo puede usarse como componente en pipelines de procesamiento de lenguaje para `ceb`, aunque su cobertura fuera de ese idioma es muy reducida.
- Evaluacion comparativa de tecnicas de trimming: util como caso de estudio reproducible para investigadores que quieran medir el impacto del recorte de vocabulario en un modelo de 1B, dado que el dataset de minado y la metodologia estan publicados.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` y el soporte de `text-generation-inference` permiten servirlo como API de generacion de texto en infraestructura gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 735,6 millones de parametros, en `float16` se requieren aproximadamente 1,5 GB solo para pesos, mas memoria para el contexto y el estado de atencion; en cuantizacion de 8 bits o 4 bits el requisito baja por debajo de 1 GB, aunque los tipos de cuantizacion concretos no estan documentados.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4060 o superiores funcionan sin problema. En datacenter, A100 o H100 estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`) y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/gemma-3-1b-it-ceb-32768` | 735.644.800 | no disponible | ceb | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` | 999.885.952 | no disponible | multilingue (segun model card original) | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la familia Gemma 3 | no disponible | no disponible | segun idioma de recorte | Gemma Terms of Use | Hugging Face |

El modelo comparado mas directo es el checkpoint original `google/gemma-3-1b-it`: el recorte reduce un 26,43 % los parametros y un 87,50 % el vocabulario, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks que permitan comparar el rendimiento en cebuano entre ambas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo de 1B parametros; la model card no documenta mitigaciones especificas.
- Limitaciones de idioma: el modelo esta optimizado solo para cebuano; los tokens de otros idiomas se eliminaron del vocabulario, por lo que el rendimiento fuera de `ceb` sera pobre, tal y como advierte la propia model card.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribucion antes de integrarlo en produccion. El modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: al ser un modelo recortado, puede degradarse en tareas que requieran tokens eliminados (codigo, matematicas, otros idiomas); conviene validar el comportamiento en el dominio concreto antes de desplegarlo.
- Longitud de contexto: no documentada en la informacion proporcionada; no asumir la ventana de contexto del modelo base sin verificarla.
- Popularidad baja: 17 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ceb-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png
