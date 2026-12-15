# alphaedge-ai/gemma-3-4b-it-nya-16384

## Resumen

`alphaedge-ai/gemma-3-4b-it-nya-16384` es una variante podada (*trimmed*) del modelo multimodal `google/gemma-3-4b-it`, publicada por el usuario `alphaedge-ai` y optimizada para el idioma chichewa (codigo ISO `ny`). La poda se realiza reduciendo el vocabulario del tokenizador de 262.144 a 16.384 tokens, lo que elimina el 93,75% de las entradas y reduce el numero total de parametros de 4.300.079.472 a 3.670.770.032 (un 14,63% menos).

El modelo conserva la arquitectura Gemma 3 y el pipeline `image-text-to-text` del modelo base, pero su tokenizador esta especializado en chichewa, por lo que el rendimiento en otros idiomas puede degradarse de forma notable. El objetivo es ofrecer una huella de memoria menor y un tokenizador mas eficiente para un idioma de bajos recursos, manteniendo un comportamiento cercano al original en dicha lengua.

Es relevante porque ilustra una tecnica practica (trimmming de vocabulario) para adaptar modelos grandes a idiomas minoritarios sin reentrenar los pesos del transformer, algo especialmente util en entornos con recursos limitados. La licencia es Gemma Terms of Use, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3, multimodal image-text-to-text) |
| Parametros totales | 3.670.770.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el sufijo 16384 del nombre corresponde al tamano de vocabulario, no al contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 7,3 GB) |
| Idiomas soportados | Chichewa (`ny`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una poda de vocabulario del `google/gemma-3-4b-it`. No se ha reentrenado: los pesos del transformer se mantienen y lo que cambia es el tokenizador, reducido de 262.144 a 16.384 tokens mediante la tecnica de *trimming* descrita en el blog de Hugging Face. El dataset empleado para minar los tokens a conservar es `lbourdois/fineweb-2-trimming`, con 97.692 textos utilizados para el minado.

La arquitectura subyacente es la de Gemma 3 4B instruct, un transformer multimodal capaz de procesar texto e imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla y se remite al informe tecnico de Gemma 3 (arXiv:2503.19786). La innovacion tecnica destacable es precisamente el trimming: al eliminar los tokens poco frecuentes en chichewa se reduce el tamano del embedding y de la cabeza de salida, disminuyendo el consumo de memoria sin tocar el resto de la red.

## Capacidades

- Generacion de texto conversacional en chichewa, con plantilla de chat (`apply_chat_template`).
- Capacidad multimodal de tipo image-text-to-text heredada del modelo base (procesamiento de imagenes y texto).
- Razonamiento y generacion de codigo y matematicas: heredadas del modelo base, aunque el tokenizador podado puede degradar el rendimiento fuera del chichewa.
- Soporte de tool calling / function calling: heredado de Gemma 3 instruct (no verificado especificamente en esta poda).
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, sujetas a la limitacion del vocabulario reducido.
- Capacidades multilingues: limitadas practicamente al chichewa; el resto de idiomas puede funcionar mal por la eliminacion de tokens.

## Casos de uso

- Atencion al cliente en chichewa: el modelo puede gestionar conversaciones multi-turno en chichewa con una huella de memoria menor que el Gemma 3 4B original, adecuado para despliegues en servidores modestos.
- Traduccion y generacion de contenido en chichewa: util para redactar textos, resumenes o respuestas en un idioma de bajos recursos donde los modelos generales tienen tokenizadores ineficientes.
- Procesamiento de documentos con imagenes en chichewa: al conservar la capacidad image-text-to-text, puede extraer y describir informacion de imagenes acompanadas de texto en chichewa.
- Asistentes conversacionales locales: al reducir el vocabulario a 16.384 tokens, el modelo ocupa menos memoria y puede ejecutarse en GPUs de consumo para prototipos en chichewa.
- Educacion y tutoria en chichewa: generacion de explicaciones y respuestas en un idioma con pocos recursos, aprovechando la base instruct de Gemma 3.
- Investigacion sobre trimming de vocabulario: sirve como caso de estudio reproducible para evaluar el impacto de la poda de vocabulario en idiomas minoritarios, con dataset y metodo documentados.
- Clasificacion y etiquetado de texto en chichewa: tareas de generacion condicionada (resumen, extraccion) en pipelines de datos para ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" en chichewa, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,3 GB en safetensors; en precision completa (fp32) los 3,67B parametros rondarian 14,7 GB, en bf16/fp16 unos 7,3 GB, y en cuantizacion de 8 bits o 4 bits aproximadamente 3,7 GB y 1,8-2 GB respectivamente (estimaciones, no datos del autor).
- GPU recomendadas: A100, H100 o L40S para produccion en bf16; RTX 4090 o RTX 3090 para inferencia en bf16 o cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB de VRAM usando cuantizacion (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (soporte oficial en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se mencionan GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-4b-it-nya-16384 | 3.670.770.032 | 16.384 | no disponible | Gemma Terms of Use | Hugging Face (40 descargas) |
| google/gemma-3-4b-it | 4.300.079.472 | 262.144 | no disponible en esta ficha | Gemma Terms of Use | Hugging Face |
| Otras podas de vocabulario de Gemma 3 4B | no disponible | variable | no disponible | Gemma Terms of Use | Hugging Face (familia trimming) |

La comparativa principal es frente al modelo base: la poda reduce parametros un 14,63% y el vocabulario un 93,75%, a cambio de especializarse en chichewa y perder cobertura en otros idiomas.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Gemma 3 4B; no se documentan sesgos especificos de esta poda.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; no se han publicado evaluaciones especificas.
- Limitacion de idioma: el vocabulario reducido a 16.384 tokens esta optimizado para chichewa; el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Restricciones de licencia: uso comercial sujeto a Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveat de produccion: no se han publicado benchmarks ni evaluaciones; conviene validar el comportamiento real en chichewa antes de desplegarlo. El contexto maximo no se especifica en la informacion disponible.
- El modelo tiene muy pocas descargas (40) y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-4b-it-nya-16384
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
