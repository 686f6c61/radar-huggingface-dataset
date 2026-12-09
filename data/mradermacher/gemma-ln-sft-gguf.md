# mradermacher/Gemma-LN-SFT-GGUF

## Resumen

Gemma-LN-SFT-GGUF es la recopilación de cuantizaciones estáticas en formato GGUF del modelo Delta-Vector/Pascal-12B, publicada por mradermacher, un cuantizador independiente conocido en el ecosistema de Hugging Face por adaptar modelos a formatos ligeros para inferencia local. El modelo base es un ajuste fino (finetune) de la familia Gemma orientado a roleplay, escritura creativa y contenido para adultos, entrenado con la librería Unsloth y con un total de 11.766.034.176 parámetros (aproximadamente 11,8 mil millones).

El interés de esta ficha radica en que ofrece el modelo en múltiples niveles de cuantización (desde Q2_K de 4,9 GB hasta Q8_0 de 12,6 GB), lo que permite ejecutarlo en hardware de consumo, además de incluir un suplemento multimodal (mmproj) que sugiere capacidades de visión heredadas del modelo base Gemma. Es relevante para desarrolladores que quieran desplegar un modelo de escritura creativa/roleplay en local con llama.cpp u Ollama sin depender de infraestructura en la nube.

No obstante, se trata de un modelo con licencia no declarada, orientado exclusivamente al inglés y etiquetado como no apto para todas las audiencias (not-for-all-audiences), lo que condiciona su uso en producción. Esta ficha documenta sus especificaciones técnicas, capacidades y limitaciones a partir de la información disponible en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma, según la etiqueta del modelo base); detalles no disponibles |
| Parametros totales | 11.766.034.176 (11,8 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Delta-Vector/Pascal-12B es un ajuste fino de la familia Gemma, según las etiquetas del repositorio (gemma, finetune, unsloth). El entrenamiento se realizó con Unsloth, una librería que optimiza el ajuste fino de modelos de lenguaje reduciendo el uso de memoria y acelerando el entrenamiento mediante kernels personalizados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este repositorio es la disponibilidad de cuantizaciones estáticas en GGUF (sin versiones ponderadas/imatrix, según indica el autor), lo que facilita la inferencia en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles. La presencia de archivos mmproj (multi-modal projection) indica que el modelo base conserva capacidades de visión heredadas de Gemma, aunque no se detalla su funcionamiento en la model card.

## Capacidades

- Generación de texto orientada a escritura creativa y roleplay, según las etiquetas del repositorio.
- Contenido para adultos (nsfw), etiquetado explícitamente como no apto para todas las audiencias.
- Capacidades multimodales potenciales: el repositorio incluye suplementos mmproj-Q8_0 y mmproj-f16, lo que sugiere soporte de visión heredado del modelo base.
- Conversación multi-turno (etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (en).
- Modo de razonamiento (thinking mode): no disponible.

## Casos de uso

- Roleplay conversacional en local: el modelo puede gestionar diálogos multi-turno con personajes, adecuado por su ajuste fino específico para roleplay y su despliegue en GGUF con llama.cpp u Ollama en hardware de consumo.
- Escritura creativa asistida: generación de narrativa, ficción y guiones donde el ajuste fino orientado a creative writing aporta un estilo más natural que un modelo base genérico.
- Prototipado de chatbots de entretenimiento para adultos: uso en entornos controlados y con las advertencias de contenido pertinentes, aprovechando la cuantización Q4_K_M (7,4 GB) para iterar rápido en una RTX 4090 o similar.
- Investigación sobre ajuste fino y cuantización: comparación de la degradación de calidad entre Q2_K (4,9 GB) y Q8_0 (12,6 GB) para estudiar el impacto de la cuantización en tareas creativas.
- Despliegue en entornos sin conexión: al estar en GGUF, puede ejecutarse en estaciones de trabajo aisladas o en el borde (edge) sin depender de APIs externas, útil para demos privadas.
- Experimentación multimodal: si se confirma el soporte de visión mediante los archivos mmproj, podría emplearse para tareas de descripción de imágenes combinadas con generación de texto creativo, aunque esto requiere validación empírica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,9 GB; Q4_K_M ~7,4 GB; Q5_K_M ~8,5 GB; Q6_K ~9,8 GB; Q8_0 ~12,6 GB. Añadir margen para el contexto y el suplemento mmproj (~0,7-1,0 GB) si se usa visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K/Q8_0; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 8 GB hasta Q8_0 en GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio está etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-LN-SFT-GGUF (este) | 11,8 mil M | No disponible | No disponible | GGUF | Ajuste fino para roleplay/NSFW, solo inglés |
| Delta-Vector/Pascal-12B (base) | 11,8 mil M | No disponible | No disponible | Safetensors | Modelo original sin cuantizar |
| Gemma 2 9B (referencia de familia) | 9 mil M | 8K (típico) | Gemma Terms of Use | Safetensors, GGUF | Modelo base oficial de Google, uso general |
| Modelos roleplay 12B comparables | ~12 mil M | Variable | Variable | GGUF | No disponible comparación directa |

La comparación cuantitativa con alternativas de la misma categoría (roleplay 12B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; consultar el modelo base Delta-Vector/Pascal-12B antes de cualquier despliegue en producción.
- Contenido NSFW y no apto para todas las audiencias: el modelo está etiquetado como not-for-all-audiences y orientado a contenido para adultos; requiere moderación y políticas de uso claras.
- Solo inglés: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste fino para roleplay puede aumentar la generación de contenido ficticio presentado como real.
- Sesgos conocidos: no documentados en la información disponible; se recomienda evaluar sesgos antes de usar en producción.
- Cuantizaciones estáticas sin imatrix: el autor indica que no hay versiones ponderadas, lo que puede implicar una calidad inferior en cuantizaciones bajas (Q2_K, Q3_K) frente a alternativas con imatrix.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones con ventanas largas.
- Modelo de nicho con pocas descargas (165) y sin likes: menor validación comunitaria que modelos mainstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-LN-SFT-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Pascal-12B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Gemma-LN-SFT-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de comparación de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
