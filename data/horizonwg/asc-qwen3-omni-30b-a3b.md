# HorizonWg/ASC-Qwen3-Omni-30B-A3B

## Resumen

ASC-Qwen3-Omni-30B-A3B es un ajuste fino del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Alibaba Qwen, publicado por el usuario HorizonWg. Su proposito es adaptar los pesos del modelo base para soportar Anchor-Segment Consolidation (ASC), un metodo de compresion de tokens audio-visuales orientado a la comprension de video de larga duracion. El checkpoint no introduce una arquitectura nueva, sino que modifica el comportamiento del modelo para operar con el pipeline de inferencia ASC.

El modelo hereda la arquitectura Qwen3-Omni MoE, con aproximadamente 31.700 millones de parametros totales y unos 3.000 millones activos por token (la nomenclatura A3B del nombre base). Al tratarse de un modelo omni, esta disenado para procesar texto, imagen, audio y video de forma conjunta, lo que lo hace relevante para tareas de comprension multimodal con contexto audiovisual extenso.

La relevancia actual del checkpoint es acotada: se trata de una publicacion reciente (diciembre de 2026) sin descargas ni interacciones registradas, sin licencia explicita en los metadatos de Hugging Face y sin resultados de benchmarks publicados. Su interes practico depende de la disponibilidad del codigo de inferencia ASC, que el autor referencia pero no enlaza en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE (transformer multimodal omni) |
| Parametros totales | 31.719.223.920 |
| Parametros activos | ~3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos; la model card indica que el fichero LICENSE reproduce la licencia upstream de Qwen |
| Formato de pesos | safetensors |
| Tamano del repositorio | 63,5 GB |
| Modelo base | Qwen/Qwen3-Omni-30B-A3B-Instruct |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-Omni-30B-A3B-Instruct, un modelo omni con arquitectura Mixture of Experts. La adaptacion publicada no describe cambios estructurales en la red: los pesos se han ajustado para integrarse con Anchor-Segment Consolidation, un esquema de compresion de tokens audio-visuales que consolida segmentos ancla para reducir el coste computacional en video largo. El repositorio incluye un fichero adicional `frame_embeddings.safetensors` que debe mantenerse junto a los shards del modelo y los ficheros del procesador.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles del procedimiento de ajuste. La model card unicamente indica que se debe usar el codigo de inferencia ASC con este checkpoint, sin especificar hiperparametros ni metodologia.

## Capacidades

- Comprension de video de larga duracion mediante compresion de tokens audio-visuales (ASC).
- Procesamiento multimodal omni heredado del modelo base: texto, imagen, audio y video.
- Generacion de texto y razonamiento multimodal sobre entradas audiovisuales.
- Integracion con el pipeline de inferencia ASC, que requiere el fichero `frame_embeddings.safetensors`.
- Capacidades de tool calling, agentes y multilingues: no confirmadas de forma explicita en la informacion disponible, aunque plausibles por herencia del modelo base.

## Casos de uso

- Analisis de video largo en entornos de investigacion: el metodo ASC reduce el numero de tokens audio-visuales, lo que permite procesar grabaciones extensas sin agotar la ventana de contexto del modelo.
- Resumen automatico de reuniones o clases grabadas: la compresion de segmentos ancla facilita condensar horas de audio y video en representaciones manejables para generar actas o resumenes.
- Moderacion de contenido audiovisual: el modelo puede evaluar secuencias de video con audio para detectar contenido inapropiado, apoyandose en la consolidacion de segmentos para cubrir clips largos.
- Indexado y busqueda semantica de archivos de video: la representacion comprimida de tokens permite generar embeddings o descripciones que alimenten un motor de busqueda sobre videotecas.
- Investigacion en eficiencia multimodal: sirve como referencia para comparar el coste de tokens de ASC frente a metodos de muestreo de frames convencionales en tareas de video QA.
- Prototipado de asistentes que interpretan video en tiempo casi real: con el pipeline ASC, un asistente podria describir o responder preguntas sobre una retransmision o grabacion de camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 31.700 millones de parametros en safetensors (63,5 GB en el repositorio), la inferencia en precision completa requiere del orden de 60-70 GB de VRAM; en cuantizacion de 8 bits, alrededor de 32-35 GB; en 4 bits, alrededor de 16-20 GB. Estas cifras son estimaciones por tamano y no estan confirmadas para este checkpoint.
- GPU recomendadas: A100 80 GB o H100 para precision completa; A100 40 GB o dos GPU de 24 GB para 8 bits; RTX 4090 (24 GB) podria alojar versiones cuantizadas a 4 bits, sujeto a soporte del pipeline ASC.
- Cabe en GPU de consumo: probablemente solo en cuantizaciones agresivas (4 bits) y siempre que el codigo de inferencia ASC lo permita; no confirmado.
- Opciones de despliegue: no disponible. El autor exige usar el codigo de inferencia ASC, por lo que vLLM, llama.cpp, Ollama o TGI no estan verificados con este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ASC-Qwen3-Omni-30B-A3B | 31,7 B (MoE, ~3 B activos) | no disponible | no disponible (hereda licencia Qwen upstream) | Hugging Face, 0 descargas |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 31,7 B (MoE, ~3 B activos) | no disponible en esta ficha | licencia Qwen upstream | Hugging Face, modelo base publico |
| Alternativas de video-LLM de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros modelos de comprension de video no puede completarse con la informacion proporcionada; el unico contraste fiable es con su modelo base, del que solo se diferencia por el ajuste ASC y el fichero adicional de embeddings de frames.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones que validen la calidad del ajuste ASC frente al modelo base.
- La licencia no aparece en los metadatos de Hugging Face; la model card remite al fichero LICENSE, que reproduce la licencia upstream de Qwen. Es imprescindible revisarla antes de cualquier uso comercial.
- El checkpoint requiere el codigo de inferencia ASC, no enlazado en la model card; sin el, los pesos pueden no funcionar correctamente.
- Es necesario conservar `frame_embeddings.safetensors` junto a los shards y el procesador; su omision puede romper la inferencia.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, no cuantificado para este checkpoint.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian los del modelo base.
- Idiomas soportados no declarados; el rendimiento multilingue no esta verificado.
- Repositorio sin descargas ni interacciones: no hay evidencia de uso en produccion ni de soporte por parte del autor.
- Fecha de creacion en diciembre de 2026: verificad la vigencia del modelo base y de sus dependencias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonWg/ASC-Qwen3-Omni-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
