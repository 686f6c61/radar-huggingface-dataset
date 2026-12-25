# jasonjimnz/BOE-SHEL-minicpm5-10-merged-v1

## Resumen

BOE-SHEL-minicpm5-10-merged-v1 es un ajuste fino (fine-tune) del modelo base jasonjimnz/MiniCPM5-2B, publicado por el usuario jasonjimnz. Se trata de la segunda iteracion (it2) de la cadena de entrenamiento BOE-SHEL para el tema "10", entregada como pesos completos resultantes de fusionar (merge) el adaptador LoRA entrenado sobre el checkpoint anterior con el modelo base mediante `merge_and_unload` de PEFT.

El modelo esta orientado a generacion de texto en el dominio legal en castellano, segun indican las etiquetas `legal`, `es` e `instruct` de su ficha en Hugging Face. Con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y un repositorio de 5,0 GB en formato safetensors, es un modelo de escala pequena apto para inferencia en GPU de consumo. Su relevancia radica en ser un ejemplo de pipeline automatizado de fine-tuning encadenado con LoRA sobre un modelo de ~2B especializado en texto legal en espanol.

La informacion publicada es escasa: no hay datos de evaluacion, ni composicion del dataset, ni detalles de arquitectura mas alla de la etiqueta `llama` y del modelo base. Cualquier dato no recogido en la ficha o en los metadatos del Hub se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de arquitectura: llama; transformer decoder-only, segun el modelo base) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | No disponible (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos completos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible en metadatos; la etiqueta `es` sugiere espanol como idioma objetivo |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos; fine-tune LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo parte de jasonjimnz/MiniCPM5-2B como base original y como base de esta iteracion: cada paso de la cadena entrena sobre el modelo fusionado de la iteracion anterior. El ajuste se realizo mediante LoRA sobre JSONL con el esquema `messages` (formato conversacional de instrucciones), ejecutado en "Nan dedicated GPUs". Posteriormente se aplico `merge_and_unload` de PEFT en CPU para obtener los tensores completos en safetensors; segun la ficha, la fusion se realiza fuera de la GPU GB10 para no restar VRAM al servidor vLLM.

El checkpoint de entrenamiento corresponde a `ckpt-minicpm5-10-it1`. No se publican el numero de tokens de entrenamiento, la composicion del dataset (descrito como privado, generado a partir del tema y alojado en RustFS), ni si hubo etapas de RLHF, DPO u otro alineamiento. No se documentan innovaciones tecnicas adicionales mas alla del propio metodo de fine-tuning encadenado y fusion de LoRA.

## Capacidades

- Generacion de texto conversacional en modo instruccion (etiqueta `instruct`, pipeline `text-generation`).
- Especializacion declarada en el dominio legal en espanol (etiqueta `legal`, idioma `es`), probablemente orientada a contenido relacionado con el Boletin Oficial del Estado (BOE) y su sistema de gestion documental (SHEL), por la denominacion del modelo.
- Soporte de conversaciones multi-turno en formato de mensajes (`messages`), implicito en el dataset de entrenamiento.
- No disponible: tool calling, function calling, razonamiento en modo "thinking", capacidades de agentes, vision, audio o multilingue general. No hay evidencia en la informacion disponible.
- No se documentan modos de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Consultas sobre normativa y legislacion espanola: el modelo puede responder preguntas en castellano sobre disposiciones publicadas en el BOE, aprovechando su fine-tuning sobre un sub-dataset del dominio legal. Su tamano de ~2,5B permite despliegue en una GPU de consumo para uso interno o prototipado.
- Asistencia a la redaccion de documentos administrativos: generacion de borradores de texto juridico o administrativo en castellano con un formato de instruccion conversacional, util para bases de conocimiento internas.
- Clasificacion y resumen de textos legales: dado el dominio de entrenamiento, puede resumir disposiciones o extraer informacion de resoluciones y anuncios, aunque no hay evaluacion publicada que respalde el rendimiento.
- Chatbot interno de soporte documental: integrado en un flujo conversacional con el formato `messages`, puede atender consultas recurrentes de empleados o gestores sobre procedimientos y referencias normativas.
- Prototipado rapido de aplicaciones legales: su licencia MIT y su tamano facilitan integrarlo en entornos de desarrollo para validar ideas sin coste de licencia y con requisitos de GPU modestos.
- Fine-tuning adicional sobre normativa especifica: al ser un modelo pequeño con licencia permisiva, sirve como punto de partida para nuevas iteraciones LoRA sobre conjuntos legales propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "(sin eval registrado todavia)".

## Requisitos de hardware

- VRAM estimada para inferencia: con ~2,5B parametros en pesos completos (5,0 GB en el repositorio, probablemente bf16/fp16), se necesita aproximadamente 5-6 GB de VRAM para cargar los pesos; con cuantizacion 8 bits, alrededor de 3 GB; con 4 bits, alrededor de 1,5-2 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, son compatibles con GPU de consumo como RTX 3060 (12 GB) o RTX 4090 (24 GB) en precision completa, y con modelos de 8 GB mediante cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card); la ficha menciona vLLM como servidor en el entorno de entrenamiento; teoricamente compatibles TGI (etiqueta `text-generation-inference` y `endpoints_compatible`) y llama.cpp/Ollama si se generan conversiones GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles. No se registran mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BOE-SHEL-minicpm5-10-merged-v1 | 2,52B | No disponible | MIT | HF (`jasonjimnz/BOE-SHEL-minicpm5-10-merged-v1`) | Fine-tune legal en espanol; sin evals |
| jasonjimnz/MiniCPM5-2B (modelo base) | ~2B | No disponible | No disponible | HF | Base del fine-tune |
| MiniCPM (familia original) | ~2,4B | No disponible | No disponible | HF | Familia de referencia del nombre, no verificada |
| Otros modelos legales en espanol | No disponible | No disponible | Variable | Variable | No se dispone de comparativa verificada |

No se dispone de informacion suficiente para una comparativa cuantitativa con alternativas; los datos de benchmark del modelo no estan publicados.

## Limitaciones y advertencias

- Sin evaluaciones publicadas: no hay benchmarks que confirmen el rendimiento del modelo en tareas legales ni generales.
- Dataset privado: no se conoce la composicion, el tamano ni la calidad de los datos de entrenamiento, lo que impide evaluar sesgos o cobertura.
- Riesgo de alucinacion: como cualquier modelo de ~2,5B sin alineamiento documentado, puede generar referencias legales, articulos o fechas incorrectas. No debe usarse para asesoramiento juridico sin verificacion humana.
- Contexto e idiomas: no se documenta la longitud de contexto ni los idiomas soportados mas alla de la etiqueta `es`; el rendimiento en otros idiomas no esta verificado.
- Uso comercial: la licencia MIT permite uso comercial, pero la ausencia de evals y de informacion sobre el dataset supone un riesgo en produccion.
- Advertencia del pipeline: el modelo fue publicado automaticamente por un loop de entrenamiento (`train/chain.py`), sin revision manual aparente de evals ni de contenido.
- Sin descargas ni likes en el momento de la consulta, lo que indica una adopcion nula y falta de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-10-merged-v1
- Modelo base: https://huggingface.co/jasonjimnz/MiniCPM5-2B
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
