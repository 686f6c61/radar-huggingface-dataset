# jasonjimnz/BOE-SHEL-minicpm5-18-merged-v2

## Resumen

BOE-SHEL-minicpm5-18-merged-v2 es un modelo de generacion de texto de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) publicado por el usuario jasonjimnz en Hugging Face el 26 de diciembre de 2026. Se trata de la tercera iteracion de una cadena de fine-tuning denominada BOE-SHEL, orientada a la tematica legal en espanol, construida sobre la familia Minicpm5 y distribuida como pesos completos con la LoRA fusionada.

El modelo parte de la iteracion anterior (BOE-SHEL-minicpm5-18-merged-v1) y aplica un nuevo entrenamiento LoRA sobre esa base ya fusionada, de modo que cada eslabon de la cadena hereda el peso acumulado del anterior. El resultado se exporta en safetensors completos mediante `merge_and_unload` de PEFT, lo que permite cargarlo directamente con `transformers` sin necesidad de gestionar adaptadores.

Su relevancia es acotada pero concreta: es un ejemplo de pipeline automatizado de fine-tuning legal en espanol sobre modelos compactos, adecuado para experimentacion en dominios del Boletin Oficial del Estado. No obstante, la model card no publica evaluaciones, el dataset es privado y el repositorio apenas acumula 115 descargas, por lo que debe considerarse un checkpoint de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Minicpm5 (arquitectura exacta no disponible) |
| Parametros totales | 2.516.756.480 (aproximadamente 2,5 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en BF16/FP16, sin GGUF) |
| Idiomas soportados | No disponibles en metadatos; la tematica declarada es espanol (`es`) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Minicpm5, un transformer decoder-only de aproximadamente 2,5 mil millones de parametros. El modelo no es un entrenamiento desde cero, sino un fine-tuning por LoRA sobre la iteracion v1 de la misma cadena: el autor aplica un adaptador LoRA (checkpoint `ckpt-minicpm5-18-it2`) sobre el merged anterior y despues fusiona los pesos con `merge_and_unload` de PEFT, ejecutado en CPU para no competir por la VRAM con el servidor de inferencia vLLM.

El dataset de entrenamiento es privado: se describe como un sub-dataset generado del tema 18 de la cadena BOE-SHEL, almacenado en RustFS y no publicado, con formato JSONL de mensajes. No se documenta el numero de tokens, la composicion del corpus, ni si hubo etapas de RLHF, DPO o SFT adicionales. Tampoco se registran evaluaciones ("sin eval registrado todavia"). El entrenamiento y la publicacion se realizaron de forma automatica mediante el script `train/chain.py` del loop BOE-SHEL.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun los tags `instruct` y `conversational`.
- Especializacion declarada en dominio legal espanol (tags `legal` y `es`), orientada a consultas sobre el Boletin Oficial del Estado.
- Formato de entrenamiento basado en `messages` JSONL, lo que sugiere soporte de conversaciones multi-turno.
- Capacidades multilingues: no disponibles; solo se declara el espanol como tematica.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (pipeline `text-generation`).
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Consulta y resumen de normativa del BOE: el modelo puede recibir fragmentos de disposiciones legales y generar resumenes o respuestas en espanol, aprovechando el fine-tuning especifico sobre el sub-dataset del tema 18 de la cadena BOE-SHEL.
- Prototipado de asistentes legales internos: al ser un modelo de 2,5 mil millones de parametros con licencia MIT, puede desplegarse en infraestructura modesta para validar flujos conversacionales antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion de textos legales: el formato instruct permite plantear tareas de extraccion de campos (fechas, referencias, organos emisores) como prompts conversacionales.
- Generacion de borradores de documentacion administrativa: util para producir plantillas y textos preliminares que despues revisa un profesional, dado el dominio legal del fine-tuning.
- Investigacion sobre cadenas de fine-tuning iterativo: el modelo documenta una metodologia concreta (LoRA + merge acumulativo por iteraciones) replicable en otros dominios y util como referencia experimental.
- Evaluacion de pipelines de entrenamiento automatizados: sirve para estudiar el comportamiento del loop `train/chain.py`, la trazabilidad de checkpoints y la gestion de recursos en GPU dedicadas.
- Base para fine-tuning adicional: al distribuirse como pesos completos safetensors (no solo adaptadores), puede emplearse como punto de partida para nuevos LoRA sobre el dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia" y no incluye datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos completos en BF16/FP16, los 2,5 mil millones de parametros ocupan aproximadamente 5 GB, mas la cache KV. En cuantizacion de 8 bits rondaria los 2,5-3 GB y en 4 bits alrededor de 1,5-2 GB.
- GPU recomendadas: el autor menciona entrenamiento en "Nan dedicated GPUs" y un merge ejecutado fuera de una "GB10", lo que sugiere uso de hardware NVIDIA de gama alta o sistemas tipo DGX Spark. Para inferencia son suficientes GPUs de gama media.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM de forma holgada en BF16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: compatible con `transformers`, `text-generation-inference` (tag TGI) y endpoints compatibles segun los metadatos del Hub; tambien puede servirse con vLLM, software que el autor indica haber usado en su entorno. No se distribuyen pesos GGUF, por lo que `llama.cpp` u `Ollama` requeririan conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-18-merged-v2 | 2,5 mil millones | No disponible | Sin evals | MIT | Hugging Face (115 descargas) |
| BOE-SHEL-minicpm5-18-merged-v1 | No disponible | No disponible | Sin evals | MIT | Hugging Face (base del v2) |
| Familias Minicpm base (sin fine-tuning legal) | Variable | No disponible en la informacion | No comparado | Segun variante | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de las alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al ser un fine-tuning sobre corpus legal en espanol con dataset privado, puede heredar sesgos del modelo base Minicpm5 y del sub-dataset no publicado.
- Riesgo de alucinacion: elevado para un modelo de 2,5 mil millones de parametros sin evaluaciones; en dominio legal la verificacion humana es imprescindible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte de idiomas distintos del espanol no esta garantizado.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, siempre que se respete el aviso de copyright; conviene revisar las condiciones de la familia Minicpm5 subyacente.
- Dataset privado: impide auditar la composicion del entrenamiento y reproducir el resultado.
- Compromiso de calidad: solo 115 descargas y 0 likes; es un checkpoint de investigacion, no un modelo validado para produccion.
- Trazabilidad del pipeline: la publicacion se realiza de forma automatica, lo que reduce la revision manual de la documentacion asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-18-merged-v2
- Modelo base (iteracion anterior): https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-18-merged-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
