# makisekurisu-jp/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B

## Resumen

MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B es una cuantizacion publicada por el usuario makisekurisu-jp a partir de los pesos de lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA y lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA. Se trata de un modelo derivado de Qwen3.5-9B, especializado en la reescritura de prompts, empaquetado para su uso en ComfyUI, el conocido entorno grafico de generacion de imagenes y video. La ficha tecnica del autor solo aporta parametros de muestreo y configuracion de generacion, no una descripcion funcional del modelo.

El repositorio ocupa 18,1 GB y declara licencia qwen-research, heredada del modelo base Qwen3.5-9B. El nombre del modelo sugiere un uso como componente intermedio de un pipeline de generacion (reescritura de prompts antes de pasarlos a un modelo generativo de imagen o video), aunque la model card no lo confirma explicitamente. La informacion disponible sobre arquitectura, datos de entrenamiento, idiomas y capacidades es muy limitada.

La relevancia de esta publicacion es acotada: cero descargas y un like en el momento de la consulta, sin pipeline declarado ni documentacion tecnica. Debe considerarse una variante de conveniencia para usuarios de ComfyUI mas que un modelo con identidad propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3.5-9B) |
| Parametros totales | 9B (segun denominacion del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens (max_length declarado) |
| Tipos de cuantizacion | no disponible (repo etiquetado como quantized) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | no disponible (repo de 18,1 GB) |

Parametros de generacion declarados por el autor: temperature 0.7, top_k 20, top_p 0.80, min_p 0.00, repetition_penalty 1.00, presence_penalty 0.00, seed 0, modo thinking activado, plantilla por defecto activada, mtp en auto.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de su ascendencia: el modelo deriva de Qwen3.5-9B, un transformer de 9.000 millones de parametros, y de las variantes FL2VA y Ref2VA publicadas por lightx2v. El autor lo clasifica como una cuantizacion (base_model_relation: quantized), pero no especifica el esquema de cuantizacion aplicado ni el proceso de conversion.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card se limita a una tabla de parametros de muestreo, lo que impide evaluar innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reescritura de prompts: el nombre del modelo indica especializacion en la transformacion y mejora de prompts, presumiblemente para alimentar modelos generativos de imagen o video.
- Modo thinking: la configuracion declara thinking: true, lo que sugiere soporte de razonamiento previo a la respuesta mediante etiquetas think.
- Integracion con ComfyUI: el tag comfyui indica que esta pensado para cargarse como nodo dentro de ese entorno.
- Generacion de texto general: al derivar de Qwen3.5-9B, es probable que conserve capacidades de generacion y razonamiento del modelo base, aunque no hay confirmacion documental.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de imagenes en ComfyUI: el modelo se cargaria como nodo previo al sampler para expandir y estructurar el prompt del usuario antes de pasarlo al modelo de difusion, aprovechando su especializacion declarada en reescritura.
- Generacion de video en ComfyUI: las variantes base FL2VA y Ref2VA sugieren un uso orientado a pipelines de video (first-last frame to video, reference to video); el reescritor adaptaria las descripciones textuales al formato que espera el generador.
- Estandarizacion de prompts en produccion: en un estudio de generacion visual, permitiria normalizar las peticiones de distintos usuarios a un formato consistente antes de encolarlas en el sistema de render.
- Prototipado de flujos creativos: con 16.384 tokens de contexto, admite instrucciones de estilo largas, referencias detalladas y restricciones de composicion en un mismo prompt.
- Experimentacion con thinking mode: util para comparar la calidad de la reescritura con y sin razonamiento previo, ajustando los parametros de muestreo declarados (temperature 0.7, top_p 0.80).
- Evaluacion de cuantizaciones: dado que es una version cuantizada de los pesos de lightx2v, sirve para medir la perdida de calidad frente al modelo original en tareas de reescritura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 18,1 GB, por lo que la inferencia en el formato empaquetado requiere al menos unos 18-20 GB de VRAM; en cuantizaciones de 8 bits cabria en torno a 10-12 GB y en 4 bits alrededor de 6-8 GB, aunque el esquema exacto no esta documentado.
- GPU recomendadas: para el formato del repo, una RTX 4090 (24 GB) o una A100/H100; para cuantizaciones mas agresivas, tarjetas de 12-16 GB como la RTX 4070 Ti Super o la RTX 4080.
- Cabe en GPU de consumo: probablemente si, en RTX 4090 con el formato publicado y en GPUs de 12 GB o mas con cuantizacion adicional.
- Despliegue: integracion nativa en ComfyUI; para servidores, vLLM, TGI o llama.cpp no estan confirmados como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B (esta ficha) | 9B | 16.384 | qwen-research | Hugging Face, 0 descargas |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA | 9B | no disponible | no disponible | Hugging Face |
| lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA | 9B | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | qwen-research | Hugging Face |

No se dispone de datos de rendimiento comparado para ninguna de las alternativas.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, entrenamiento ni capacidades; cualquier uso en produccion exige validacion empirica previa.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar el texto completo de la licencia de Qwen3.5-9B antes de desplegar el modelo en un producto.
- Procedencia incierta: se trata de una cuantizacion de terceros (makisekurisu-jp) sobre pesos de lightx2v, sin que se documente el proceso de conversion ni la perdida de calidad asociada.
- Riesgo de alucinacion: inherente a los modelos de 9B; sin datos de alineacion no puede acotarse.
- Idiomas: no se especifican los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- Sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo.
- Adopcion nula: cero descargas en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Especializacion estrecha: su utilidad fuera de pipelines de reescritura de prompts en ComfyUI no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/makisekurisu-jp/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B
- Modelo base FL2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA
- Modelo base Ref2VA: https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA
- Licencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
