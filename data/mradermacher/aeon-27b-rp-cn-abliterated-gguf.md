# mradermacher/AEON-27B-RP-cn-abliterated-GGUF

## Resumen

AEON-27B-RP-cn-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo don0ox1/AEON-27B-RP-cn-abliterated, un modelo de lenguaje de 27.320.697.856 parámetros (27,3 mil millones) especializado en roleplay en chino. El trabajo de cuantización lo firma mradermacher, un conocido publicador de quants estáticos y ponderados/imatrix en Hugging Face, que genera múltiples variantes de precisión para facilitar el despliegue en hardware de consumo.

El modelo base parte de la familia Qwen3.5 (según las etiquetas de la model card) y ha sido afinado mediante QLoRA para tareas de roleplay con diálogo a tres bandas y "first-time-realism". Además, incorpora la etiqueta "abliterated", lo que indica que se ha aplicado una técnica de ablación de direcciones de rechazo para eliminar el comportamiento de censura del modelo original, dando lugar a un modelo "uncensored" orientado a conversación sin restricciones temáticas.

La relevancia de esta ficha radica en que ofrece un paquete GGUF listo para usar con llama.cpp y derivados (Ollama, LM Studio, etc.), con cuantizaciones desde Q2_K (11,3 GB) hasta Q8_0 (29,1 GB), lo que permite ejecutar un modelo de 27B en GPUs de consumo de gama alta. El modelo está pensado exclusivamente para chino (idioma `zh`) y para casos de uso de narrativa interactiva y roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según etiquetas de la model card); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj Q8_0 y f16 (suplemento multimodal) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card, que apuntan a la familia Qwen3.5 y a un proceso de ajuste fino mediante QLoRA sobre el modelo base don0ox1/AEON-27B-RP-cn-abliterated. El tamaño de 27,3 mil millones de parámetros es coherente con un transformer denso de escala 27B, aunque no se confirma si emplea atención lineal, decodificación especulativa u otras innovaciones.

El entrenamiento del modelo base se orientó a roleplay en chino, con etiquetas que mencionan "three-way-dialogue" (diálogo a tres bandas) y "first-time-realism", lo que sugiere un dataset construido para conversaciones multi-personaje y realismo narrativo. La etiqueta "abliterated" indica que se aplicó una técnica de ablación de la dirección de rechazo en el espacio de activaciones para eliminar el comportamiento de censura, resultando en un modelo "uncensored". No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. La cuantización la realiza mradermacher con su pipeline habitual (quants estáticos y, en un repositorio separado, quants ponderados/imatrix).

## Capacidades

- Generación de texto conversacional en chino, orientada a roleplay y narrativa interactiva.
- Diálogo multi-personaje ("three-way-dialogue") según las etiquetas del modelo.
- Modo "uncensored" gracias a la ablación de rechazos: responde sin las restricciones temáticas habituales del modelo original.
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que indica capacidad de procesar entradas de imagen en llama.cpp, aunque no se detalla la naturaleza exacta de dicha capacidad.
- Capacidades multilingües: limitadas al chino según el campo `language: zh`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Roleplay conversacional en chino: el modelo está afinado específicamente para interpretar personajes y mantener conversaciones multi-turno con coherencia narrativa, gracias a su ajuste QLoRA sobre datos de roleplay.
- Narrativa interactiva multi-personaje: la etiqueta "three-way-dialogue" sugiere que puede gestionar escenas con tres interlocutores, útil para ficción interactiva y juegos de rol por texto.
- Creación de contenido sin restricciones temáticas: el carácter "abliterated/uncensored" lo hace adecuado para proyectos de escritura creativa que requieran temáticas que los modelos alineados rechazan.
- Prototipado local de asistentes de personaje: al estar en GGUF, puede desplegarse en llama.cpp u Ollama en una estación de trabajo con GPU de consumo para experimentar con personajes sin depender de APIs.
- Investigación sobre alineación y ablación: útil para estudiar el efecto de la ablación de direcciones de rechazo en modelos de 27B, comparando comportamiento con el modelo base alineado.
- Generación de diálogos para doblaje o videojuegos en chino: puede producir guiones de conversación entre varios personajes con un tono realista ("first-time-realism"), integrable en pipelines de preproducción.
- Evaluación de cuantizaciones: los distintos niveles (Q2_K a Q8_0) permiten medir el impacto de la cuantización en la calidad del roleplay en chino sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~11,3 GB; Q3_K_S ~12,4 GB; Q3_K_M ~13,8 GB; Q3_K_L ~15,0 GB; IQ4_XS ~15,8 GB; Q4_K_S ~15,9 GB; Q4_K_M ~17,1 GB; Q5_K_S ~19,1 GB; Q5_K_M ~19,7 GB; Q6_K ~22,5 GB; Q8_0 ~29,1 GB. Añadir entre 1 y 4 GB adicionales para la caché KV según la longitud de contexto.
- GPU recomendadas: para Q4_K_M y superiores, una RTX 4090 (24 GB) o RTX 3090 (24 GB) permite cargar hasta Q5_K_M con contexto moderado; Q6_K y Q8_0 requieren 32 GB o más (A100 40 GB, H100, RTX 6000 Ada, o partición en varias GPU).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con Q2_K/Q3_K_S y contexto reducido, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los ficheros `mmproj` permiten el modo multimodal en llama.cpp. Para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AEON-27B-RP-cn-abliterated-GGUF (este) | 27,3 B | no disponible | Apache 2.0 | GGUF | Roleplay en chino, uncensored, multimodal (mmproj) |
| don0ox1/AEON-27B-RP-cn-abliterated | 27,3 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF | 27,3 B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con quants ponderados/imatrix del mismo modelo |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría (roleplay en chino de ~27B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en chino (`language: zh`); su rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- La ablación de rechazos ("abliterated") elimina salvaguardas de seguridad: puede generar contenido sensible, ofensivo o inapropiado sin filtros, lo que exige revisión humana en cualquier despliegue público.
- Riesgo de alucinación inherente a los modelos de 27B, agravado en contextos de roleplay donde la coherencia narrativa prima sobre la veracidad factual.
- No se dispone de información sobre la longitud de contexto soportada, lo que impide planificar conversaciones largas con garantías.
- La licencia Apache 2.0 permite uso comercial, pero el carácter uncensored puede incumplir políticas de plataformas o normativas locales; la responsabilidad recae en el desplegador.
- Las cuantizaciones bajas (Q2_K, Q3_K_S) degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior.
- El repositorio tiene 192,3 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.
- No hay información sobre sesgos específicos más allá de los derivados del corpus de entrenamiento en chino.
- El modelo tiene 0 likes y fue creado en noviembre de 2026; se trata de un artefacto reciente con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-GGUF
- Modelo base: https://huggingface.co/don0ox1/AEON-27B-RP-cn-abliterated
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/AEON-27B-RP-cn-abliterated-i1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#AEON-27B-RP-cn-abliterated-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de los quants: https://www.nethype.de/
