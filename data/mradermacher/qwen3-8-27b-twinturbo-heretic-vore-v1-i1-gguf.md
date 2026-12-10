# mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF

## Resumen

Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF es una cuantizacion GGUF, generada con el metodo imatrix de mradermacher, del modelo comunitario applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1. Se trata de un modelo de 27.320.697.856 parametros (unos 27,3 mil millones) orientado a roleplay, escritura creativa y conversacion sin censura, construido a partir de la familia Qwen3 y afinado mediante LoRA fusionada sobre una base etiquetada como "heretic" (es decir, con las capas de rechazo reducidas o eliminadas).

El modelo original declara bfloat16 como formato de pesos y una licencia Apache 2.0, y esta pensado para su uso en front-ends conversacionales tipo SillyTavern. La version que nos ocupa es la variante cuantizada i1 (imatrix), que ofrece desde ficheros de 8,3 GB (i1-IQ1_S) hasta las cuantizaciones de mayor calidad, lo que permite ejecutar un modelo de este tamano en hardware de consumo ajustando la precision.

La relevancia de esta ficha es doble: por un lado, documenta un caso tipico de modelo comunitario derivado y sin benchmarks publicados; por otro, advierte de que el contenido esta marcado como no apto para todas las audiencias (nsfw, vore) y de que las capacidades tecnicas declaradas (tool calling, contexto, idiomas) no estan verificadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; variante no confirmada en la informacion disponible) |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S y superiores (lista truncada en la informacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3 y de su naturaleza transformer. Los tags indican que se trata de una LoRA fusionada (lora-merged) sobre una base afinada para roleplay y escritura creativa, con el calificativo "heretic", que en la practica suele implicar un proceso de ablacion o ajuste fino destinado a reducir las respuestas de rechazo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion concreta es el uso de cuantizacion imatrix (i1), que emplea una matriz de importancia para ponderar la cuantizacion de los tensores y mejorar la calidad respecto a las cuantizaciones estaticas del mismo tamano. El autor proporciona ademas el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. La model card menciona que el modelo es de vision y que los ficheros mmproj, si existen, se alojan en el repositorio estatico; no se confirma en la informacion disponible que dichos ficheros esten presentes.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis declarado en roleplay.
- Generacion de texto sin censura (uncensored, heretic): el modelo esta disenado para reducir rechazos en contenido sensible.
- Soporte de conversaciones multi-turno orientadas a personajes y narrativa (uso previsto en SillyTavern).
- Capacidad de vision potencialmente disponible segun la model card, supeditada a la existencia de ficheros mmproj en el repositorio estatico; no confirmada.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles (en).
- Modo thinking: no disponible en la informacion (no se mencionan etiquetas think).

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo esta afinado especificamente para mantener personajes coherentes en conversaciones largas; su naturaleza "heretic" evita interrupciones por rechazo en tramas adultas, lo que lo hace adecuado para narrativa interactiva sin restricciones.
- Escritura creativa de ficcion adulta: la combinacion de ajuste para creative-writing y ausencia de censura permite generar relatos y dialogos en generos que los modelos alineados suelen rechazar, con control de estilo mediante prompting.
- Prototipado de chatbots de personaje: gracias a las cuantizaciones ligeras (i1-IQ1_S de 8,3 GB), se puede desplegar un prototipo funcional en una GPU de consumo para iterar sobre prompts y personalidad antes de pasar a un modelo mayor.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de un modelo "heretic" para analizar como la ablacion de rechazos afecta a la utilidad y al riesgo, comparandolo con la base Qwen3 original.
- Generacion de dialogos para videojuegos narrativos: la ventana de contexto (no confirmada) y el ajuste conversacional permiten generar arboles de dialogo ramificados con consistencia de personaje, siempre que el contenido adulto sea aceptable en el producto.
- Experimentacion con cuantizacion imatrix: el fichero imatrix publicado permite a investigadores generar sus propias cuantizaciones y medir la perdida de calidad frente a las estaticas, un caso de uso metodologico.
- Despliegue local en hardware modesto: las variantes Q4_K_S (16,0 GB) y Q4_K_M (17,3 GB) permiten ejecutar el modelo en GPUs de 24 GB o en configuraciones con offload a CPU, util para entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): i1-IQ1_S ~8,3 GB; i1-IQ2_M ~11,0 GB; i1-IQ3_S ~13,2 GB; i1-IQ4_XS ~15,9 GB; i1-Q4_K_S ~16,0 GB; i1-Q4_K_M ~17,3 GB; i1-Q5_K_S ~19,3 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: para cuantizaciones Q4 en adelante, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q5 y superiores conviene una A100 40 GB, H100 o una configuracion multi-GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con cuantizaciones IQ3/IQ4; las variantes de 8-11 GB caben incluso en GPUs de 12 GB con contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles (dependen de la GPU, la cuantizacion y la longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF (este) | 27,3 B | no disponible | Apache 2.0 | GGUF | Roleplay sin censura, cuantizacion imatrix |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1 (base) | 27,3 B | no disponible | Apache 2.0 | bfloat16 | Modelo original sin cuantizar |
| Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF (estatico) | 27,3 B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo autor |
| Modelos Qwen3 de ~27B (familia oficial) | ~27 B | no disponible | Apache 2.0 | safetensors, GGUF | Base alineada, con rechazos; sin benchmarks comparables en la informacion |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Contenido no apto para todas las audiencias: el modelo esta etiquetado como nsfw y vore, con contenido sexual y potencialmente perturbador; no debe desplegarse en entornos generalistas sin filtros.
- Modelo "heretic": la reduccion de rechazos implica mayor probabilidad de generar contenido danino, ilegal o eticamente problematico; requiere moderacion externa en produccion.
- Riesgo de alucinacion: al ser un modelo afinado para roleplay, no esta optimizado para precision factual; no debe usarse como fuente de verdad.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar conversaciones largas con garantias.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el uso previsto (nsfw) pueden incumplir las politicas de las plataformas de despliegue; revisar terminos de servicio.
- Sin benchmarks: no hay evaluaciones publicadas que respalden las capacidades declaradas (tool calling, vision, etc.).
- Procedencia: modelo comunitario derivado, sin garantias de mantenimiento ni soporte; el repositorio base puede desaparecer o cambiar.
- Cuantizaciones muy bajas (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate".

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF
- Modelo base: https://huggingface.co/applesauce33/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-TwinTurbo-Heretic-Vore-v1-i1-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
