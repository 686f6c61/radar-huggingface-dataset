# jasonjimnz/BOE-SHEL-qwen3-4b-09-merged-v1

## Resumen

BOE-SHEL-qwen3-4b-09-merged-v1 es un modelo de generacion de texto en castellano derivado de Qwen/Qwen3-4B mediante un fine-tune con LoRA que posteriormente se fusiono en los pesos completos (merge_and_unload con PEFT). Lo publica el usuario jasonjimnz dentro de una linea de trabajo llamada BOE-SHEL y esta etiquetado con los terminos instruct, legal, es y boe-shel, lo que sugiere un ajuste orientado a contenido juridico en espanol vinculado al Boletin Oficial del Estado.

El modelo conserva la arquitectura Qwen3-4B y sus 4.022.468.096 parametros, pero no aporta informacion adicional sobre longitud de contexto, tokenizador o datos de entrenamiento. La unica documentacion disponible remite a un dataset privado generado por el propio loop de entrenamiento y a un checkpoint intermedio (ckpt-qwen3-4b-09-it1) entrenado en GPUs dedicadas.

Es relevante porque representa el tipo de adaptacion especifica de dominio que se puede desplegar en infraestructura modesta (4B parametros, pesos safetensors, licencia MIT) y porque la model card refleja una cadena iterativa de merge acumulativo. No obstante, no hay evaluaciones publicadas ni informacion sobre el conjunto de datos, por lo que su calidad en tareas juridicas debe verificarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Qwen3 (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors, compatible con las cuantizaciones habituales sobre modelos Qwen3 (BF16, FP16, 8 bits, 4 bits) |
| Idiomas soportados | no disponible en metadatos; la model card incluye la etiqueta "es" |
| Licencia | mit |
| Formato de pesos | safetensors (pesos completos fusionados tras el merge LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de 4.022.468.096 parametros con pipeline de generacion de texto. Sobre esa base se aplico un fine-tune con LoRA en GPUs dedicadas ("Nan dedicated GPUs") usando registros JSONL con formato messages, y posteriormente se ejecuto merge_and_unload mediante PEFT en CPU para obtener los safetensors completos. La model card indica que este merge se realiza fuera de la GB10 para no restar memoria al servidor de inferencia vLLM.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (descrito como privado, generado en un subconjunto tematico alojado en RustFS), ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco se detalla si se emplearon decodificacion especulativa, attention lineal u otras innovaciones. La unica innovacion documentada es el propio proceso de chain acumulativa: cada iteracion entrena sobre el modelo resultante del merge anterior, y esta version corresponde a la iteracion 2 de la tematica 09.

## Capacidades

- Generacion de texto en formato conversacional, dado que el fine-tune usa mensajes en formato JSONL.
- Orientacion declarada a contenido legal en castellano, segun las etiquetas legal, es y boe-shel.
- Compatibilidad con el pipeline text-generation de transformers y con text-generation-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Capacidades heredadas de Qwen3-4B no verificadas: razonamiento, generacion de codigo, matematicas y tool calling no se documentan en la model card.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; solo se declara la etiqueta es.
- Modos especiales (thinking, vision, audio): no disponible.

## Casos de uso

- Asistente de consultas sobre normativa: el modelo puede responder preguntas en castellano sobre textos legales del BOE si se verifica previamente su calidad mediante evaluaciones propias, dado que la model card no publica resultados.
- Extraccion y resumen de articulos: uso como generador de resumenes de documentos juridicos en pipelines internos, aprovechando el ajuste tematico declarado con la etiqueta legal.
- Clasificacion y redaccion asistida de textos administrativos: integracion en flujos de redaccion donde el desarrollador controla el prompt y el formato de salida mediante el formato messages.
- Despliegue en servidores modestos: gracias a sus 4.022.468.096 parametros y pesos safetensors, se puede servir con vLLM y text-generation-inference en una unica GPU consumer o en una GB10, como indica la propia model card.
- Prototipado de chat juridico en castellano: usar el modelo como base de un chatbot interno con RAG sobre una base documental propia, comprobando manualmente las respuestas por ausencia de evals publicadas.
- Generacion de borradores de informes normativos: emplear el modelo para producir un primer borrador que luego revisa un especialista, dado que no hay garantias de exactitud legal.
- Linea base para nuevos fine-tunes: al publicarse como pesos completos con licencia MIT, sirve como punto de partida para posteriores iteraciones de la cadena BOE-SHEL o para adaptaciones propias con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada: no hay datos en la model card; con 4.022.468.096 parametros, en BF16 son aproximadamente 8 GB de pesos, mas overhead de KV cache y activaciones.
- GPU recomendadas: la model card menciona GB10 y vLLM como entorno de servicio; no especifica otras GPUs.
- Cabe en GPU consumer: no disponible como dato oficial; por tamano es compatible con GPUs de 16 GB o mas en BF16 y con GPUs de 8 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado), text-generation-inference y endpoints compatibles (etiquetas del repositorio), vLLM (mencionado en la model card). Otras opciones como llama.cpp u Ollama no estan documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-09-merged-v1 | 4.022.468.096 | no disponible | MIT | Hub de Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B (base) | 4.022.468.096 | no disponible en esta ficha | licencia del base Qwen3 | Ampliamente disponible en el Hub |
| Adaptaciones LoRA de Qwen3-4B en castellano | no disponible | no disponible | variable | Repositorios publicos en el Hub, sin comparativa verificada |

No hay datos de rendimiento publicados para ninguno de los comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: la model card indica "sin eval registrado todavia", por lo que no existe evidencia publicada de calidad en tareas juridicas o en castellano.
- Dataset privado: los datos de entrenamiento no se describen ni se publican, lo que impide auditar sesgos, cobertura normativa o calidad.
- Riesgo de alucinacion: sin evals ni descripcion de datos, el riesgo de respuestas inventadas sobre normativa es significativo.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo.
- Limitaciones de contexto: la longitud de contexto no se especifica y no debe asumirse.
- Idiomas: solo hay una etiqueta es; no se confirma soporte multilingue.
- Licencia MIT: permite uso comercial, pero hereda las condiciones del modelo base Qwen3, que no se detallan en la model card.
- Uso en produccion: el modelo tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia, por lo que conviene tratarlo como experimental.
- El proceso de chain acumulativa (entrenar sobre el merge anterior) puede degradar capacidades generales si las iteraciones no estan validadas; no hay informacion al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-09-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
