# 16th-research-lab-ai/actum-llm-gguf

## Resumen

Actum LLM es un modelo multimodal de tipo image-text-to-text desarrollado por el laboratorio 16th-research-lab-ai, distribuido en formato GGUF para su uso con llama.cpp. Con aproximadamente 25.230 millones de parametros, el modelo esta disenado para tareas conversacionales que combinan entrada de imagen y texto, lo que lo situa en la categoria de modelos de vision-lenguaje de tamano medio.

La distribucion en GGUF y el uso de tecnicas como imatrix (importance matrix) indican que el modelo esta optimizado para inferencia en hardware de consumo mediante cuantizacion, y la etiqueta endpoints_compatible sugiere compatibilidad con infraestructuras de despliegue tipo API. La licencia Apache 2.0 facilita su adopcion tanto en entornos de investigacion como comerciales.

El acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La informacion publica disponible es limitada: no se detallan los idiomas soportados, la longitud de contexto ni los datos de entrenamiento, lo que obliga a tratar muchas especificaciones como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text) |
| Parametros totales | 25.233.142.046 (~25,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 18,1 GB); pesos originales en safetensors segun metadatos de parametros |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo (tipo de transformer, atencion, componentes de vision o estrategia de fusion multimodal). El pipeline declarado es image-text-to-text, lo que confirma que acepta imagenes y texto como entrada y genera texto como salida, pero no se detalla el codificador visual ni el mecanismo de proyeccion utilizado.

Tampoco se han publicado datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas. El unico detalle tecnico relevante es el uso de imatrix en la cuantizacion GGUF, una tecnica que calibra los pesos cuantizados con una matriz de importancia derivada de datos de calibracion para reducir la perdida de calidad en precisiones bajas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento conjunto de imagenes y texto (image-text-to-text), lo que permite describir imagenes, responder preguntas sobre ellas o razonar sobre contenido visual.
- Formato GGUF compatible con llama.cpp, lo que facilita la inferencia local.
- Etiqueta endpoints_compatible, que sugiere integracion con APIs compatibles con endpoints estandar.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion publicada.

## Casos de uso

- Descripcion y analisis de imagenes en local: el modelo puede recibir una imagen y generar descripciones o responder preguntas sobre su contenido, ejecutandose en formato GGUF sobre llama.cpp sin depender de servicios en la nube.
- Asistentes conversacionales con entrada visual: integrable en chatbots que necesiten interpretar capturas de pantalla, fotografias o diagramas junto al texto del usuario.
- Documentacion tecnica asistida: analisis de capturas de interfaces, diagramas de arquitectura o graficos para generar explicaciones en texto.
- Prototipado de investigacion multimodal: su licencia Apache 2.0 y su tamano medio permiten experimentar con pipelines vision-lenguaje sin restricciones comerciales.
- Despliegue en infraestructura propia: al estar en GGUF y ser compatible con endpoints, puede servirse como API interna para equipos que requieran confidencialidad de datos visuales.
- Evaluacion comparativa de cuantizaciones: el uso de imatrix lo hace util para estudiar la degradacion de calidad entre niveles de cuantizacion en modelos multimodales de ~25B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para ~25,2B parametros, en cuantizacion Q4_K_M se requieren aproximadamente 15-16 GB de VRAM; en Q8_0 en torno a 27-28 GB; en FP16 unos 50 GB. Los niveles exactos publicados en el repo no estan disponibles.
- GPU recomendadas: A100 40/80 GB o H100 para precision completa; RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB usando cuantizaciones Q4/Q5, y potencialmente con offloading parcial a RAM en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa conversion o importacion del GGUF), servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Actum LLM (este modelo) | ~25,2B | no disponible | image-text-to-text | Apache 2.0 | GGUF |
| Qwen2.5-VL-32B | ~32B | 128K (segun model card publica) | vision-lenguaje | Apache 2.0 | safetensors, GGUF |
| InternVL2.5-26B | ~26B | hasta 128K (segun model card publica) | vision-lenguaje | MIT (variantes) | safetensors |
| Gemma 3 27B | ~27B | 128K (segun model card publica) | vision-lenguaje | Gemma license | safetensors, GGUF |

Nota: los datos de los modelos comparables provienen de sus fichas publicas habituales; los de Actum LLM no estan disponibles salvo el numero de parametros y la licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Falta de documentacion: no se publican idiomas, contexto, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: sin datos de evaluacion no puede acotarse; en modelos multimodales es habitual que se inventen detalles de imagenes ambiguas.
- Sesgos: desconocidos, al no documentarse la composicion del dataset.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated.
- Madurez: con muy pocas descargas y sin comunidad documentada, no es recomendable para produccion critica sin una evaluacion propia previa.
- Idiomas: al no declararse, no puede garantizarse un rendimiento adecuado en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-llm-gguf
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
