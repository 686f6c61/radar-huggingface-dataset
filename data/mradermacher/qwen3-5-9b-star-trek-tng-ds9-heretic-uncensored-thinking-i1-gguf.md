# mradermacher/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-i1-GGUF

## Resumen

Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-i1-GGUF es una cuantizacion GGUF, realizada por mradermacher, del modelo afinado DavidAU/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking. Se trata de un fine-tune sobre una base Qwen3.5 de 9B (8.953.803.264 parametros segun safetensors), orientado a escritura creativa de ficcion, generacion de tramas y roleplaying, con un ajuste tematico centrado en los universos de Star Trek: The Next Generation y Deep Space Nine. El modelo ha sido "abliterated" y marcado como "heretic" y "uncensored", lo que implica que se ha reducido o eliminado parte de los mecanismos de rechazo del modelo original.

El interes practico de esta ficha es doble: por un lado, documenta un caso de uso muy concreto (generacion de narrativa y ficcion de larga duracion con estilo "vivid prosing"); por otro, ilustra el flujo habitual de publicacion de cuantizaciones GGUF con fichero imatrix para modelos de 9B, con un abanico de cuantizaciones desde IQ1_S (2,8 GB) hasta Q6_K y superiores. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque con las salvedades propias de un modelo derivado y afinado.

Es relevante ahora porque combina tres tendencias del ecosistema open source: los fine-tunes especializados en escritura creativa, las tecnicas de "abliteration" para eliminar el alineamiento de rechazo, y la distribucion mediante cuantizaciones i1/imatrix optimizadas para inferencia local en hardware de consumo. El contexto, la composicion exacta del dataset y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), no se detalla la variante exacta |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-IQ4_NL, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, entre otras; incluye fichero imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de una derivacion de Qwen3.5 con aproximadamente 8,95B de parametros. No se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones propias de la familia Qwen3.5. El modelo base (DavidAU/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking) ha sido afinado sobre los datasets DavidAU/TNG-TNG2 y DavidAU/DS9, presumiblemente compuestos por material textual relacionado con las series Star Trek: The Next Generation y Deep Space Nine.

El proceso de "abliteration" y el etiquetado "heretic" indican que se ha aplicado una intervencion sobre los pesos o sobre el comportamiento de rechazo para reducir las negativas del modelo ante contenido sensible. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La cuantizacion i1 con fichero imatrix sigue el metodo habitual de mradermacher: uso de una matriz de importancia para preservar los pesos mas relevantes en cuantizaciones agresivas.

## Capacidades

- Generacion de texto narrativo y de ficcion en multiples generos (ciencia ficcion, romance, etc.), con enfasis declarado en "vivid prosing" y escritura descriptiva.
- Generacion de tramas y subtramas, continuacion de escenas y construccion de historias.
- Roleplaying y escritura conversacional creativa.
- Modo "thinking": el nombre del modelo incluye "Thinking", lo que sugiere soporte de etiquetas think para razonamiento explicito, aunque no se detalla su funcionamiento.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Fine-tune tematico sobre Star Trek: The Next Generation y Deep Space Nine, lo que probablemente mejora el estilo y las referencias en ese dominio.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso.
- No se documenta vision ni audio.

## Casos de uso

- Generacion de ficcion de larga duracion: el modelo puede continuar escenas y mantener coherencia de personajes y tramas en relatos de ciencia ficcion, aprovechando el fine-tune tematico sobre TNG y DS9.
- Escritura creativa asistida: util para autores que necesitan borradores rapidos de prosa descriptiva ("vivid prosing") en generos como space opera o romance.
- Roleplaying narrativo: adecuado para partidas de rol por texto o chatbots de personajes, dado su entrenamiento en escritura conversacional y ficcion.
- Generacion de subtramas y arcos argumentales: puede proponer giros y lineas secundarias a partir de un planteamiento inicial, gracias a su orientacion a "plot generation" y "sub-plot generation".
- Prototipado de videojuegos narrativos: integrable en motores de dialogo o generacion de contenido para juegos con tematica Star Trek, siempre que se respeten los derechos de propiedad intelectual correspondientes.
- Experimentacion con modelos "uncensored" en investigacion: util para estudiar el comportamiento de modelos abliterated en tareas creativas sin restricciones de rechazo, con las cautelas eticas del caso.
- Despliegue local en hardware de consumo: las cuantizaciones IQ2/IQ3 permiten ejecutar el modelo en GPUs con 4-8 GB de VRAM para pruebas de escritura creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con cuantizaciones IQ1/IQ2 (calidad muy baja), 4-6 GB con IQ3/Q3, 5-7 GB con IQ4/Q4, 7-9 GB con Q5, y 10-12 GB con Q6_K o superiores (estimaciones basadas en el tamano de los ficheros GGUF publicados).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones medias y altas; A100 o H100 para despliegue en bfloat16 o para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizaciones IQ3/IQ4; las cuantizaciones IQ1/IQ2 permiten incluso 4 GB de VRAM, a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base en bfloat16.
- Latencia y throughput: no disponibles; dependeran de la GPU, la cuantizacion y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-i1-GGUF (este) | 8,95B | no disponible | Ficcion creativa, Star Trek, uncensored | Apache 2.0 | GGUF en HF |
| DavidAU/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking | 8,95B | no disponible | Modelo base del anterior, bfloat16 | Apache 2.0 | HF |
| Cuantizaciones GGUF de Qwen3.5-9B estandar (otras) | 8,95B | no disponible | Uso general | Apache 2.0 | GGUF en HF |
| Fine-tunes de escritura creativa de 7-9B (p. ej. variantes de Mistral o Llama) | 7-9B | variable | Escritura creativa y roleplay | variable | HF |

La comparativa se limita a modelos de la misma familia o categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta "abliterated" y "uncensored": puede generar contenido sensible, ofensivo o inapropiado sin los filtros habituales. No es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, citas o referencias, especialmente en contextos de ficcion donde la verosimilitud no equivale a veracidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- El fine-tune tematico sobre Star Trek puede sesgar el estilo y las referencias hacia ese universo, reduciendo la diversidad creativa fuera de el.
- Posibles sesgos heredados del dataset de entrenamiento (TNG, DS9) y de la base Qwen3.5; no se documentan evaluaciones de sesgo.
- La licencia Apache 2.0 facilita el uso comercial, pero el contenido generado con tematica Star Trek puede infringir derechos de propiedad intelectual de terceros; el usuario debe evaluar el riesgo legal.
- No se dispone de informacion sobre la longitud de contexto real, lo que limita la planificacion de casos de uso que requieran ventanas largas.
- Las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para produccion se recomienda IQ4 o superior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.5-9B-Star-Trek-TNG-DS9-Heretic-Uncensored-Thinking-i1-GGUF
- Dataset TNG-TNG2: https://huggingface.co/datasets/DavidAU/TNG-TNG2
- Dataset DS9: https://huggingface.co/datasets/DavidAU/DS9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
