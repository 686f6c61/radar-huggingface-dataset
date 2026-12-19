# LogicalKeizaiMan/Ming-Image-0.2-Tachie-Turbo

## Resumen

Ming-Image-0.2-Tachie-Turbo es un conjunto de modelos cuantizados y adaptadores LoRA derivados de inclusionAI/Ming-Image-0.2-Design-Layer, orientados a la descomposicion en capas RGBA con relleno de oclusion de ilustraciones 2D de personajes (tachie), un flujo de trabajo tipico para rigging Live2D, VTuber y produccion de PSD. El autor, LogicalKeizaiMan, publica dos generaciones complementarias: Clean V2 (Rank=32, alpha=16, 30 personajes auditados a nivel de pixel, 360 muestras) y Classic V1 (Rank=16, alpha=16, 13 personajes, 195 muestras), junto con variantes destiladas Turbo y Ultra-Turbo para 2-6 pasos con CFG=1.0.

El pipeline es image-to-image: a partir de una ilustracion de cuerpo entero se generan capas transparentes separadas (piel de la cara, brazos, ropa, pelo delantero y trasero, alas, etc.) en las que las zonas ocultas por oclusion se reconstruyen de forma coherente. La relevancia practica esta en que sustituye el trabajo manual de recorte y pintado de partes ocultas en PSD, reduciendo el coste de preparar assets para animacion. El repositorio ocupa 25,6 GB e incluye checkpoints INT8 con rotacion de canales (convrot), LoRA y flujos de trabajo para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de difusion/edicion de imagen inclusionAI/Ming-Image-0.2-Design-Layer; el repositorio aporta LoRA y checkpoints cuantizados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 con rotacion de canales (convrot); BF16 y FineQuant en el modelo base; LoRA en safetensors |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints INT8 y LoRA); flujos de trabajo JSON para ComfyUI |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ming-Image-0.2-Design-Layer, un modelo de edicion de imagen orientado a descomposicion en capas de diseno. Sobre el se entrenan adaptadores LoRA de dos generaciones: Clean V2 con rango 32 y alpha 16, entrenado sobre 30 personajes auditados con 7 puertas de calidad a nivel de pixel (360 muestras), y Classic V1 con rango 16 y alpha 16 sobre 13 personajes (195 muestras). La diferencia de rango es deliberada: V2 esta mas especializado en la estructura canonica de 10 capas y frases de prompt fijas, mientras que V1 conserva mayor flexibilidad de vocabulario abierto del VLM base.

Se publican variantes destiladas Turbo y Ultra-Turbo que permiten inferencia en 2-6 pasos con CFG=1.0, frente a los 12 pasos y CFG=2.0 del modelo Teacher sin destilar (24 NFE, con un 74,70% de Alpha-IoU en kimono held-out segun la model card). El ajuste recomendado de shift es 3,16. En ComfyUI, para CFG mayor que 1.0, la model card indica conectar un TextEncodeMingImageEdit vacio a la entrada negative de KSampler en lugar de ConditioningZeroOut. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Descomposicion de ilustraciones 2D de cuerpo entero en capas RGBA transparentes con relleno de oclusion: reconstruye piel y ropa ocultas tras pelo y brazos.
- Separacion en hasta 10-11 capas (piel de la cara, pelo delantero, brazos, ropa con piernas completas, pelo trasero, alas, halo, etc.) segun el prompt estructurado.
- Generacion de PSD por capas para rigging Live2D, VTuber y assets de juego.
- Flujo image-to-image con control por prompt de nombres de capa; soporta prompts libres en la variante Classic V1.
- Modo Turbo y Ultra-Turbo: 2-6 pasos con CFG=1.0; modo Teacher de 12 pasos con CFG=2.0 para maxima fidelidad.
- Integracion con ComfyUI mediante flujos de trabajo JSON incluidos en el repositorio.
- Capacidades multilingues limitadas a japones e ingles en prompts y documentacion.
- No se documentan tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Rigging Live2D y VTuber: descomponer una ilustracion de cuerpo entero en capas RGBA con relleno de oclusion permite montar un modelo articulado sin pintar manualmente las zonas ocultas tras el pelo o los brazos; la variante Clean V2 Ultra-Turbo INT8 es la opcion por defecto para mangas complejas y vestidos claros.
- Produccion de PSD para juegos: generar capas separadas de ropa, pelo y cuerpo listas para exportar a PSD acelera la preparacion de sprites de personaje; el flujo hibrido de dos pasadas (Clean V2 para cuerpo y piernas, Classic V1 para pelo delantero y alas) permite obtener 11 capas sin retoque manual.
- Personajes con alas o accesorios flotantes grandes: la variante Classic V1 Turbo INT8 separa alas y flequillo sin duplicar el torso en la capa de pelo delantero, un fallo documentado en V2 con prompts libres.
- Vestuario fantasia fuera de distribucion (velos, armaduras, tocados grandes): aplicar el LoRA Classic V1 Turbo con strength 0,65-0,8 sobre el modelo base BF16 o FineQuant y subir a 8-10 pasos con CFG=1.5 mantiene el reconocimiento generico del modelo base.
- Acabado de alta fidelidad: usar Clean V2 Teacher INT8 o LoRA a 12 pasos y CFG=2.0 cuando la precision de bordes y detalle importa mas que la velocidad, por ejemplo en entregables finales de PSD.
- Segmentacion de tarjetas de interfaz web o de aplicacion: para material UI plano conviene usar el modelo base sin LoRA (Ming-Image-0.2 o FineQuant) a 12 pasos y CFG=2.0, ya que los LoRA de tachie tienden a agrupar tarjetas de forma similar en una sola imagen.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Alpha-IoU en kimono held-out | 74,70% | Clean V2 Teacher, 24 NFE, 12 pasos, CFG=2.0 |
| Tasa de relleno de head_base sin huecos en la cara | 99,95-100% | Clean V2 Ultra-Turbo INT8, 6 pasos, CFG=1.0 |
| Pasos de inferencia Turbo / Ultra-Turbo | 2-6 pasos, CFG=1.0 | Variantes destiladas |
| Pasos de inferencia Teacher | 12 pasos, CFG=2.0 | Referencia sin destilar |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas frente a modelos de descomposicion de capas alternativos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 25,6 GB, por lo que los checkpoints INT8 completos requieren un entorno con memoria suficiente para cargar el modelo base de edicion de imagen. Las variantes LoRA (75,8 MiB en el caso de Classic V1 Turbo) se aplican sobre el modelo base y no anaden requisitos propios significativos.
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo base y el uso de INT8, se espera que sea necesario al menos una GPU de gama alta con VRAM amplia; no se confirma compatibilidad con GPU de consumo concretas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (flujos de trabajo JSON incluidos en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de edicion de imagen.
- Latencia y throughput: la model card indica aproximadamente 1-2 minutos para la ejecucion hibrida de dos pasadas (Clean V2 Ultra mas Classic V1 Turbo, ambas a 6 pasos y CFG=1.0); no se dan cifras de latencia por paso ni throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Tachie-Turbo (Clean V2 / Classic V1) | No disponible | No disponible | 74,70% Alpha-IoU en kimono held-out (Teacher); 99,95-100% de relleno facial (Ultra-Turbo) | MIT | Hugging Face, repo de 25,6 GB |
| inclusionAI/Ming-Image-0.2-Design-Layer (modelo base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| inclusionAI/Ming-Image-0.2 (modelo base sin LoRA) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos base ni de alternativas de descomposicion de capas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Clean V2 (Rank=32) esta fuertemente especializado en la fraseologia canonica de su prompt de 10 capas; con prompts libres puede duplicar un torso fantasma dentro de la capa de pelo delantero.
- Classic V1 tiende a desplazar las piernas por debajo de la rodilla hacia la capa de pelo trasero, por lo que no es adecuado para mantener el cuerpo inferior completo en una sola pasada.
- Los LoRA de tachie agrupan tarjetas de interfaz planas en una sola imagen; para material UI conviene usar el modelo base sin LoRA.
- Los modelos estan entrenados sobre ilustraciones de anime de cuerpo entero; el rendimiento en vestuario fantasia fuera de distribucion (velos, armaduras, tocados grandes) requiere mezcla parcial de LoRA con strength 0,65-0,8.
- Los idiomas soportados son japones e ingles; no se documenta soporte de castellano en prompts ni en documentacion.
- La licencia MIT permite uso comercial, pero el modelo base inclusionAI/Ming-Image-0.2-Design-Layer tiene condiciones propias no detalladas en la informacion disponible; conviene verificar su licencia antes de uso en produccion.
- Riesgo de alucinacion en la reconstruccion de zonas ocultas: el relleno de oclusion es generativo y puede introducir detalles de piel o ropa no presentes en la ilustracion original.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Las imagenes de demostracion del repositorio se generaron exclusivamente a partir de ilustraciones propias del autor, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/LogicalKeizaiMan/Ming-Image-0.2-Tachie-Turbo
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
