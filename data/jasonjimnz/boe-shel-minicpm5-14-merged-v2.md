# jasonjimnz/BOE-SHEL-minicpm5-14-merged-v2

## Resumen

BOE-SHEL-minicpm5-14-merged-v2 es un modelo de lenguaje instructivo de 2.516.756.480 parametros (aproximadamente 2,5 mil millones), derivado de la familia MiniCPM y publicado por el usuario jasonjimnz. Se trata de una fusion completa de un modelo base (BOE-SHEL-minicpm5-14-merged-v1) con un adaptador LoRA entrenado sobre un conjunto de datos privado de tematica legal en Espanol, generado dentro del proyecto BOE-SHEL.

El modelo esta orientado a generacion de texto conversacional en el dominio legal espanol (termino "BOE" sugiere relacion con el Boletin Oficial del Estado). Su relevancia es limitada: es una iteracion experimental de una cadena de fine-tuning automatizada, con cero descargas y cero likes en el momento del registro, y sin evaluaciones publicadas.

La informacion disponible es escasa: no se documentan datos sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks. Esta ficha recoge todo lo disponible de forma explicita y marca como "no disponible" aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM; detalles no disponibles) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (etiqueta "es" en tags; sin lista oficial) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la linea `minicpm5`, tematica `14`, iteracion `3`, y que se trata de pesos completos obtenidos al fusionar el modelo base `jasonjimnz/BOE-SHEL-minicpm5-14-merged-v1` con un adaptador LoRA (`ckpt-minicpm5-14-it2`). El fine-tuning LoRA se realizo sobre GPUs dedicadas denominadas "Nan", a partir de ficheros JSONL con campos `messages`, y la fusion se ejecuto con `merge_and_unload` de PEFT en CPU, fuera de la GB10, para no consumir VRAM destinada a vLLM.

La cadena de entrenamiento es acumulativa: cada iteracion entrena el LoRA sobre el modelo ya fusionado de la iteracion anterior. No se publican detalles sobre la arquitectura interna (mecanismo de atencion, normalizacion, etc.), el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. El dataset de entrenamiento es privado (un sub-dataset generado del tema, almacenado en RustFS) y no se libera.

## Capacidades

- Generacion de texto en arquitectura instructiva (pipeline `text-generation`).
- Orientado a contenido legal en espanol (etiquetas `legal` y `es`).
- Conversacion multi-turno segun el formato `messages` usado en entrenamiento (capacidad inferida del formato, no documentada explicitamente).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas (solo etiqueta `es`).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Consulta de normativa espanola: el modelo esta afinado en tematica legal y espanol, por lo que puede usarse para responder preguntas sobre terminologia y estructura de textos legales en ese dominio, siempre con verificacion humana de las citas.
- Asistencia a la redaccion de borradores juridicos: puede generar plantillas o resumenes de documentos legales en espanol como punto de partida para revision por un profesional.
- Prototipado de buscadores conversacionales del BOE: por su tamano reducido (2,5 mil millones de parametros) puede desplegarse en una GPU de consumo para experimentar con interfaces de consulta en lenguaje natural sobre normativa.
- Integracion via Hugging Face Inference Endpoints: los tags incluyen `endpoints_compatible` y `text-generation-inference`, lo que facilita su despliegue gestionado para pruebas.
- Base para nuevas iteraciones de la cadena BOE-SHEL: el repo esta pensado como eslabon de una cadena de fine-tuning (v2 sobre v1), util como punto de partida para quien replique el pipeline.
- Generacion de explicaciones divulgativas de articulos legales: puede transformar lenguaje juridico en explicaciones mas sencillas en espanol, con supervision posterior.
- Evaluacion comparativa de metodos de merge LoRA: su documentacion del proceso (PEFT `merge_and_unload`, entrenamiento en JSONL `messages`) lo hace util como referencia metodologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavia".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia por tamano (2,5 mil millones de parametros en FP16, aproximadamente 5 GB de pesos, coherente con el tamano de repo de 5,0 GB), se requeririan del orden de 6 a 8 GB de VRAM para inferencia en FP16 con margen para cache KV; en cuantizacion de 8 bits o 4 bits el consumo seria sustancialmente menor, aunque no se publican ficheros cuantizados.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090, y en GPUs de datacenter como A100 u H100 sin problema; la model card menciona una GB10 (GPU Grace Blackwell) en el entorno de entrenamiento.
- Cabe en GPU de consumo: si, segun el calculo de tamano anterior (no confirmado por el autor).
- Opciones de despliegue: transformers; los tags incluyen `text-generation-inference` y `endpoints_compatible`. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM, aunque la model card menciona vLLM en su infraestructura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: no se documentan modelos comparables ni metricas propias para establecer una comparativa rigurosa. A modo de referencia de categoria, este modelo pertenece al rango de 2 a 3 mil millones de parametros, donde existen alternativas como Qwen2.5-3B o Llama-3.2-3B, pero no constan datos de rendimiento del modelo evaluado que permitan compararlos.

## Limitaciones y advertencias

- Ausencia de evaluaciones: no hay benchmarks, lo que impide verificar calidad, robustez o tasas de alucinacion.
- Dataset privado: el conjunto de entrenamiento no se publica, lo que dificulta auditar sesgos o fuga de datos.
- Dominio estrecho: el fine-tuning esta orientado a tematica legal espanola; fuera de ese dominio el comportamiento puede degradarse.
- Riesgo de alucinacion: en aplicaciones legales el riesgo es alto y no hay métricas que lo acoten; toda salida debe verificarse contra la fuente oficial.
- Idiomas: solo se etiqueta espanol; el soporte de otros idiomas no esta documentado.
- Contexto: la longitud de contexto no es conocida, lo que impide planificar aplicaciones con documentos largos.
- Licencia MIT: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no recogidas en la model card; conviene revisarlo.
- Estado experimental: 0 descargas y 0 likes en el momento del registro; modelo publicado automaticamente por un bucle de entrenamiento y sin mantenimiento documentado.
- Reproducibilidad: el autor indica publicaciones automaticas; laibilidad de futuras actualizaciones no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-14-merged-v2
- Modelo base (iteracion previa): https://huggingface.co/jasonjimnz/BOE-SHEL-minicpm5-14-merged-v1
