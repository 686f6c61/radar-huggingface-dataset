# Felldude/Qwen3-VL-8B-Instruct_abliterated-uncensored-json-caption-6GB

## Resumen

Felldude/Qwen3-VL-8B-Instruct_abliterated-uncensored-json-caption-6GB es una variante derivada de Qwen3-VL-8B-Instruct, el modelo multimodal de vision-lenguaje de la familia Qwen3-VL desarrollada por Alibaba (equipo Qwen). Esta version concreta ha sido modificada por el usuario Felldude mediante tecnicas de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) y ajuste orientado a generar leyendas descriptivas en formato JSON, con pesos cuantizados a 4 bits mediante bitsandbytes para reducir el repositorio a unos 6,4 GB.

El modelo resuelve tareas de comprension de imagen y generacion de texto estructurado, especialmente la produccion de captions JSON a partir de imagenes. Su relevancia practica reside en que permite ejecutar un VLM de 8.000 millones de parametros en GPUs de consumo con cuantizacion de 4 bits, aunque el acceso al repositorio esta restringido (gated) y el modelo ha sufrido modificaciones que eliminan salvaguardas de contenido.

La informacion disponible en la ficha de Hugging Face es limitada: no se detallan idiomas soportados, pipeline, ni resultados de evaluacion. Los datos tecnicos que se muestran a continuacion proceden de las etiquetas del repositorio y de las caracteristicas conocidas de la familia Qwen3-VL-8B-Instruct, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal vision-lenguaje, tag `qwen3_vl`) |
| Parametros totales | 8B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (bitsandbytes, segun tags) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 6,4 GB, pesos cuantizados 4-bit) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-VL-8B-Instruct, pertenece a la tercera generacion de la familia Qwen-VL de Alibaba, con arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje de 8.000 millones de parametros. La variante "Instruct" ha sido ajustada para seguir instrucciones y responder a peticiones de usuario en tareas de vision y lenguaje. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Sobre el modelo base, el autor ha aplicado dos modificaciones: abliteration, que consiste en identificar y proyectar fuera las direcciones de activacion asociadas a comportamientos de rechazo, y un ajuste especifico para generar captions descriptivos en JSON (segun el sufijo `json-caption` del nombre). Los pesos finales se han cuantizado a 4 bits con bitsandbytes, lo que explica el tamano del repositorio (6,4 GB frente a los aproximadamente 16 GB de un modelo de 8B en precision fp16). No se documenta la metodologia exacta de abliteration ni el dataset usado para el ajuste de captions.

## Capacidades

- Comprension de imagen y generacion de descripciones textuales (image captioning).
- Generacion de captions estructurados en formato JSON, segun el ajuste declarado en el nombre del modelo.
- Generacion de texto y respuesta a instrucciones propias de un modelo Instruct.
- Capacidad multimodal vision-lenguaje heredada de Qwen3-VL-8B-Instruct.
- Comportamiento sin rechazo (uncensored) derivado de la abliteration, lo que implica que el modelo no aplica las salvaguardas estandar del modelo original.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion masiva de captions JSON para datasets de entrenamiento: el ajuste especifico del modelo permite procesar imagenes y producir metadatos estructurados (descripcion, atributos) listos para alimentar pipelines de entrenamiento de otros modelos de vision.
- Etiquetado automatico de catalogos de producto: el modelo puede generar descripciones estructuradas de imagenes de producto en formato JSON, integrables en bases de datos de e-commerce.
- Accesibilidad y descripcion de imagenes: generacion de texto alternativo descriptivo para contenido visual en aplicaciones de accesibilidad, aprovechando la salida JSON para separar campos como descripcion corta y detallada.
- Moderacion y analisis de contenido sin filtros: al haberse eliminado los comportamientos de rechazo, el modelo puede describir contenido que el modelo base rechazaria, util en tareas de analisis forense o moderacion donde se necesita descripcion objetiva sin bloqueos (con las advertencias legales correspondientes).
- Prototipado en GPU de consumo: la cuantizacion 4-bit y el tamano de 6,4 GB permiten ejecutar un VLM de 8B en GPUs consumer con 8-12 GB de VRAM para pruebas de concepto de vision-lenguaje.
- Investigacion sobre abliteration: el repositorio sirve como caso de estudio de los efectos de eliminar direcciones de rechazo en un VLM y su impacto en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB con los pesos cuantizados a 4 bits incluidos en el repositorio (6,4 GB de pesos), mas overhead de activaciones y cache KV; el contexto largo incrementa el consumo de forma proporcional.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 4080 (16 GB o mas) para margen comodo; A100, H100 o L40S para despliegue en produccion.
- GPU de consumo: cabe en GPUs con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB) usando la cuantizacion 4-bit proporcionada; en 8 GB el margen es ajustado.
- Opciones de despliegue: al usar pesos bitsandbytes 4-bit, la carga directa con transformers y bitsandbytes es la via natural; vLLM y TGI pueden servir el modelo si soportan la configuracion cuantizada; la conversion a GGUF para llama.cpp u Ollama no esta documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Felldude/Qwen3-VL-8B-Instruct_abliterated-uncensored-json-caption-6GB | 8B (no verificado) | no disponible | apache-2.0 | Gated en Hugging Face | Cuantizado 4-bit, abliterated, ajustado a captions JSON |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | apache-2.0 | Publico en Hugging Face | Modelo base con salvaguardas estandar |
| Qwen2.5-VL-7B-Instruct | 7B | 128K (segun documentacion de la familia) | apache-2.0 | Publico en Hugging Face | Generacion anterior de la familia Qwen-VL |
| LLaVA-OneVision-7B | 7B | 32K (segun documentacion del modelo) | apache-2.0 | Publico en Hugging Face | Alternativa multimodal open source de 7B |

La comparativa se basa en caracteristicas conocidas de los modelos de la misma categoria; no hay datos de rendimiento comparativo en la informacion proporcionada para esta variante concreta.

## Limitaciones y advertencias

- La abliteration elimina los comportamientos de rechazo del modelo original: el modelo puede generar contenido sensible, ofensivo o inapropiado que el Qwen3-VL-8B-Instruct base bloquearia. No es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo VLM de 8B, puede describir objetos o detalles inexistentes en la imagen; la cuantizacion 4-bit puede degradar adicionalmente la fidelidad de las descripciones.
- La cuantizacion 4-bit introduce perdida de precision frente a los pesos originales en fp16/bf16, con impacto no cuantificado en la calidad de las salidas.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita la reproducibilidad automatica en pipelines.
- No se documentan los idiomas soportados ni la longitud de contexto; no debe asumirse el soporte multilingue del modelo base sin verificacion.
- El recuento de parametros no esta verificado y el tamano del repo (6,4 GB) corresponde a pesos cuantizados, no a los pesos completos.
- La licencia apache-2.0 del repositorio no exime de las obligaciones legales sobre el contenido generado ni de las condiciones de uso del modelo base Qwen.
- No hay evidencia publicada de calidad (benchmarks, evaluaciones) para esta variante concreta; su uso en produccion deberia ir precedido de evaluacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Felldude/Qwen3-VL-8B-Instruct_abliterated-uncensored-json-caption-6GB
- Modelo base de referencia (familia Qwen3-VL): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
