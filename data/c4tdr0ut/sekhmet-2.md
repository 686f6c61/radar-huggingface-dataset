# c4tdr0ut/Sekhmet-2

## Resumen
Sekhmet-2 es un modelo multimodal de la familia Gemma 3, afinado por el usuario c4tdr0ut a partir de su predecesor Sekhmet-2-SFT. El pipeline declarado es image-text-to-text, por lo que acepta texto e imagenes y devuelve texto; tambien aparece indexado como modela de generacion de texto conversacional. La model card es un formulario generado por Unsloth, lo que indica que el ajuste se realizo con Unsloth y la libreria TRL de Hugging Face siguiendo un flujo de entrenamiento supervisado.

El repositorio pesa 77,1 GB e incluye pesos en safetensors (formato usado por transformers) junto con conversiones GGUF para inferencia en llama.cpp, Ollama y despliegues ligeros. El autor no ha publicado la arquitectura detallada ni la configuracion, solo la etiqueta gemma3 y el modelo base c4tdr0ut/Sekhmet-2-SFT; no se indica numero de parametros ni contexto.

Es relevante para quienes necesitan un modelo multimodal pequeno-mediano desplegable en local con cuantizaciones GGUF y licencia Apache 2.0, pero conviene tratarlo como un experimento personal: no hay benchmarks ni documentacion de entrenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Gemma 3 (nombre "gemma3"; detalles de capas, cabezas y atencion no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF incluido en el repositorio (niveles concretos no disponibles) |
| Idiomas soportados | ingles (en); multilingue no documentado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (repo de 77,1 GB) |
| Pipeline | image-text-to-text |
| Modelo base | c4tdr0ut/Sekhmet-2-SFT |
| Librerias | transformers, text-generation-inference, unsloth |

## Arquitectura y entrenamiento
El modelo parte de c4tdr0ut/Sekhmet-2-SFT, que a su vez desciende de la familia Gemma 3. La etiqueta gemma3 indica un transformer multimodal con encoder de vision y decoder de texto, pero el autor no publica numero de parametros, tamano de contexto, configuracion de atencion ni esquema de capas.

El finetuning se realizo con Unsloth y TRL segun la model card. No se documentan el conjunto de datos, el numero de tokens, la composicion del dataset, la duracion del entrenamiento ni si hubo RLHF, DPO o etapas de preferencias. Tampoco se indican innovaciones tecnicas propias; las capacidades multimodales provienen del modelo base de Gemma 3, no de nuevas tecnicas descritas por el autor.

## Capacidades
- Generacion de texto conversacional en ingles.
- Comprension de imagenes junto con texto (pipeline image-text-to-text): descripcion, preguntas sobre imagenes y razonamiento multimodal dentro de los limites del modelo base.
- Razonamiento y codigo solo en la medida en que lo herede del modelo base Gemma 3; no hay datos propios.
- Multilingue: no documentado; la etiqueta de idioma solo recoge ingles.
- Tool calling y function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado en la model card.
- Integracion con text-generation-inference y transformers, ademas de GGUF para llama.cpp y Ollama.

## Casos de uso
- Atencion al cliente en ingles: un modelo Gemma 3 acepta conversaciones multi-turno y permite respuestas en ingles con el finetuning conversacional; el contexto real debe medirse en produccion porque no esta documentado.
- Analisis de imagenes en aplicaciones web: el pipeline image-text-to-text permite describir capturas, etiquetas o fotografias subidas por el usuario desde un backend con transformers o TGI.
- Despliegue local con GGUF: al incluir pesos GGUF en el repo, se puede ejecutar en equipos sin GPU dedicada con llama.cpp u Ollama para demos o prototipado en ingles.
- Asistentes de accesibilidad que describen imagenes: utiles en clientes que necesitan alt-text o resumenes de imagenes, aunque conviene validar sesgos y alucinaciones antes de ofrecerlo a usuarios finales.
- Extraccion de informacion de documentos escaneados sencillos: el modelo puede leer texto en imagenes y devolver respuestas estructuradas en ingles; el limite de contexto y la precision real deben evaluarse.
- Base para nuevos finetuning: al ser Apache 2.0 y estar publicado en safetensors, un equipo puede partir de este checkpoint para tareas especificas de visión-lenguaje sin restricciones de uso comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor no ofrece datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales para este checkpoint.

## Requisitos de hardware
- VRAM: no disponible con precision; el repo pesa 77,1 GB, lo que sugiere pesos sin cuantizar de una variante de varios billions de parametros y conversiones GGUF. La VRAM exacta depende de la variante y de la cuantizacion utilizada, datos que el autor no publica.
- GPU recomendadas: no disponible; no hay mediciones para A100, H100, RTX 4090 ni otras.
- Consumer GPU: estableciendo como referencia una variante de 12B de Gemma 3 (no confirmado por el autor), cabria en GPU de 24 GB con cuantizacion 4 bits (Q4_K_M) para texto e imagen; con modelos mas grandes o sin cuantizar haria falta 40-80 GB. Al no estar confirmado el tamano, tratar cualquier cifra como preliminar.
- Despliegue: transformers (safetensors), text-generation-inference (TGI) por tipologia del repo, llama.cpp y Ollama con las conversiones GGUF incluidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| c4tdr0ut/Sekhmet-2 | no disponible | no disponible | Apache 2.0 | Finetuning personal de Gemma 3 con Unsloth; sin benchmarks |
| c4tdr0ut/Sekhmet-2-SFT | no disponible | no disponible | no disponible | Checkpoint base del que deriva Sekhmet-2 |
| Gemma 3 (familia, referencia) | varias (no disponible para esta ficha) | no disponible | Gemma/Google | Modelo original de Google; se usa como referencia por la etiqueta gemma3 |

No se dispone de datos suficientes para comparar rendimiento, contexto ni parametros con exactitud; la unica comparativa defendible es con el checkpoint base Sekhmet-2-SFT y con la familia original Gemma 3.

## Limitaciones y advertencias
- Sin documentacion de entrenamiento: se desconocen datos, tokens y etapas, por lo que el riesgo de sobreajuste, deriva o alucinaciones es dificil de evaluar.
- Riesgo de alucinacion en tareas multimodales: al ser un finetuning personal sin eager numericos, puede producir detalles erroneos en imagenes y texto, sobre todo fuera del ingles.
- Solo en ingles: no hay soporte documentado para castellano ni otros idiomas; el uso multilingue puede degradar la calidad.
- Sesgos desconocidos: no se han publicado evaluaciones de sesgo, toxicidad ni robustez.
- Contexto y parametros sin confirmar: no se puede dimensionar el despliegue en produccion sin medir el modelo real.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la familia Gemma 3 subyacente antes de desplegar en productos.
- Repo de 77,1 GB: el espacio de almacenamiento y el ancho de banda de descarga son relevantes; conviene elegir solo la variante GGUF necesaria.
- Poca validacion comunitaria: 0 descargas y 0 likes; el modelo acaba de publicarse y no tiene ecosistema conocido.

## Enlaces
- Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-2
- Modelo base: https://huggingface.co/c4tdr0ut/Sekhmet-2-SFT
- Unsloth: https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Gemma 3 (referencia de familia): https://ai.google.dev/gemma/docs/core/model_card_3
