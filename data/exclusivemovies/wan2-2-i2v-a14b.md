# ExclusiveMovies/Wan2.2-I2V-A14B

## Resumen
Wan2.2-I2V-A14B es un modelo de difusion de video para generacion imagen-a-video (image-to-video) desarrollado por Wan-AI (Alibaba) y redistribuido en el repositorio de Hugging Face ExclusiveMovies/Wan2.2-I2V-A14B. Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de video de Wan que incorpora una arquitectura de mezcla de expertos (MoE) al proceso de difusion, separando el ruido a lo largo de los pasos temporales con expertos especializados para ampliar la capacidad del modelo sin incrementar el coste computacional. El repositorio ocupa aproximadamente 126,2 GB y esta etiquetado con la libreria wan2.2, formato safetensors y licencia Apache 2.0.

El modelo esta disenado para animar imagenes fijas generando videos coherentes en resoluciones de 480P y 720P. Segun la model card, la arquitectura MoE de Wan2.2-I2V-A14B logra una sintesis de video mas estable, con menos movimientos de camara irreales y mejor soporte para escenas estilizadas diversas. El modelo soporta los idiomas ingles y chino, y se distribuye con integraciones oficiales en ComfyUI y Diffusers, ademas de codigo de inferencia multi-GPU.

Su relevancia actual radica en que Wan2.2 es una de las familias de modelos de video generativo de codigo abierto con mejor rendimiento declarado, y la variante A14B representa el nivel alto de la gama (frente al modelo TI2V-5B, de menor tamano y orientado a GPU de consumo).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con arquitectura Mixture-of-Experts (MoE) |
| Parametros totales | 14B (denominacion A14B) |
| Parametros activos | no disponible (MoE por pasos temporales; numero de parametros activos no detallado) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; trabaja por pasos de difusion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no documentadas en la ficha) |
| Idiomas soportados | Ingles (en) y chino (zh) para las instrucciones de texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Resoluciones de video | 480P y 720P |
| Tamano del repositorio | 126,2 GB |
| Libreria | wan2.2 (con soporte en Diffusers y ComfyUI) |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento
Wan2.2 introduce una arquitectura Mixture-of-Experts en modelos de difusion de video. En lugar de emplear un unico modelo para todo el proceso de eliminacion de ruido, divide el proceso entre pasos temporales con expertos especializados y potentes. Esto permite ampliar la capacidad global del modelo manteniendo el mismo coste computacional que un modelo denso de menor tamano. La variante I2V-A14B esta especializada en generacion imagen-a-video y soporta resoluciones de 480P y 720P.

En cuanto a los datos de entrenamiento, la model card indica que Wan2.2 se entreno con un conjunto de datos significativamente mayor que Wan2.1: un 65,6 % mas de imagenes y un 83,2 % mas de videos. Tambien se incorporaron datos esteticos cuidadosamente seleccionados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color, lo que permite un control mas preciso del estilo cinematografico. La model card no detalla el numero exacto de tokens, la composicion completa del dataset ni el uso de tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades
- Generacion de video a partir de una imagen de entrada (image-to-video) en 480P y 720P.
- Control estetico de nivel cinematografico mediante etiquetas de iluminacion, composicion, contraste y tono de color.
- Generacion de movimiento complejo con mayor generalizacion en movimientos, semantica y estetica que Wan2.1.
- Sintesis de video mas estable con menos movimientos de camara irreales.
- Soporte para escenas estilizadas diversas.
- Instrucciones en ingles y chino.
- Integracion con ComfyUI y Diffusers para flujos de trabajo de generacion.
- Inferencia multi-GPU mediante el codigo oficial.
- No es un modelo de lenguaje: no dispone de tool calling, function calling ni capacidades de agente.

## Casos de uso
- Animacion de fotografia de producto: a partir de una imagen fija de un producto se genera un video corto en 720P con movimiento controlado de camara, util para publicidad y catalogos de comercio electronico.
- Creacion de contenido para redes sociales: convertir imagenes de portada o ilustraciones en clips animados de 480P o 720P, aprovechando el control estetico para mantener la coherencia de estilo con la marca.
- Previsualizacion de storyboards: los estudios pueden animar fotogramas clave de una secuencia para validar movimientos y composicion antes del rodaje o de la produccion final.
- Videojuegos y experiencias interactivas: generar transiciones o fondos animados a partir de arte conceptual estatico, incorporando el modelo en pipelines de preproduccion.
- Aplicaciones educativas y divulgativas: animar diagramas o ilustraciones tecnicas para explicar procesos, reduciendo la necesidad de rodaje.
- Archivo y restauracion creativa: dotar de movimiento a fotografias historicas o ilustraciones fijas para proyectos documentales o exposiciones.
- Estilizacion cinematografica: aplicar preferencias de iluminacion y tono de color etiquetadas para generar clips con una estetica concreta en flujos de postproduccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.2 alcanza un rendimiento "TOP" entre los modelos de codigo abierto y cerrado, pero no incluye metricas numericas (MMLU, FVD, VBench u otras) que permitan verificarlo.

## Requisitos de hardware
- El modelo tiene 14B parametros (denominacion A14B) y el repositorio ocupa 126,2 GB, por lo que la inferencia en precision completa requiere hardware de gama alta.
- La model card menciona explicitamente el soporte de inferencia multi-GPU mediante el codigo oficial, lo que indica que el uso en una sola GPU no es el escenario principal para la variante A14B.
- GPU recomendadas: no detalladas para la variante A14B; la model card solo menciona que el modelo TI2V-5B (no este) puede ejecutarse en GPU de consumo como la RTX 4090.
- Si cabe en GPU de consumo: no disponible para la variante A14B segun la informacion proporcionada.
- Opciones de despliegue: codigo oficial de Wan2.2 (GitHub), Diffusers (repositorio Wan-AI/Wan2.2-I2V-A14B-Diffusers) y ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P | "TOP" segun model card, sin metricas | Apache 2.0 | Hugging Face, ModelScope, Diffusers, ComfyUI |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P a 24fps | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | referencia base de Wan2.2 | no disponible en la ficha | GitHub Wan-Video/Wan2.1 |

La principal diferencia entre Wan2.2-I2V-A14B y Wan2.2-T2V-A14B es la tarea: el primero parte de una imagen (image-to-video) y el segundo de texto (text-to-video). El modelo TI2V-5B es una alternativa de menor tamano pensada para GPU de consumo y con soporte dual texto-a-video e imagen-a-video.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo de difusion entrenado con datos a gran escala, es probable que herede sesgos de representacion del dataset, aunque no se documentan.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir artefactos, incoherencias temporales o movimientos no realistas; la model card afirma reducirlos respecto a versiones previas, pero no cuantifica el grado.
- Limitaciones de idioma: solo se documentan ingles y chino para las instrucciones textuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia (incluir aviso de derechos de autor y licencia).
- Caveat de redistribucion: este repositorio (ExclusiveMovies/Wan2.2-I2V-A14B) es una copia de terceros con 56 descargas y 0 likes; para produccion se recomienda verificar la procedencia frente al repositorio oficial Wan-AI/Wan2.2-I2V-A14B.
- Requisitos de hardware elevados (126,2 GB de repositorio y 14B parametros) que limitan el despliegue a infraestructura de gama alta.
- No dispone de capacidades de lenguaje, tool calling ni agentes; no debe emplearse para tareas de texto o razonamiento.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/Wan2.2-I2V-A14B
- Repositorio oficial Wan-AI/Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Version Diffusers oficial: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub Wan2.2: https://github.com/Wan-Video/Wan2.2
- GitHub Wan2.1: https://github.com/Wan-Video/Wan2.1
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- ModelScope Wan2.2-I2V-A14B: https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B
- Organizacion en ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog de Wan: https://wan.video/welcome
- Sitio oficial: https://wan.video
- Documentacion ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentacion ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
