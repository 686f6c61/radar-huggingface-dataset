# mradermacher/Dusk_Rainbow-GGUF

## Resumen

Dusk_Rainbow-GGUF es la colección de cuantizaciones en formato GGUF del modelo Dusk_Rainbow, un ajuste fino (fine-tune) de 8.030.277.632 parámetros (aproximadamente 8B) orientado a escritura creativa, ficción, generación de historias y roleplay, publicado por el usuario SicariusSicariiStuff y cuantizado por mradermacher. El modelo está etiquetado como "uncensored" y deriva de la familia Llama 3, según indica su licencia llama3.

El problema que resuelve es el de ofrecer una variante de 8B con sesgo hacia narrativa y conversación creativa sin las restricciones de contenido típicas de los modelos alineados estándar, empaquetada en múltiples niveles de cuantización para poder ejecutarse en hardware de consumo. Su relevancia radica en la disponibilidad de cuantizaciones desde 3,3 GB (Q2_K) hasta 16,2 GB (f16), lo que permite desplegarlo en GPU de gama media o incluso en CPU con llama.cpp.

La información disponible no detalla la arquitectura interna, la longitud de contexto ni los datos de entrenamiento del modelo base; los metadatos del Hub solo confirman el número de parámetros, el idioma inglés y la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Llama 3 según la licencia) |
| Parametros totales | 8.030.277.632 (aproximadamente 8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | llama3 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base se distribuye en formato transformers con pesos bfloat16 |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura en la información disponible. Los metadatos indican que el modelo base SicariusSicariiStuff/Dusk_Rainbow se distribuye con la librería transformers y pesos en bfloat16, y que la licencia es llama3, lo que sugiere que deriva de la familia Llama 3, pero no se confirma la arquitectura exacta ni el número de capas o cabezas de atención.

Tampoco se dispone de datos sobre el proceso de entrenamiento: no se indica el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas del modelo ("fine tune", "uncensored", "roleplay", "story generation", "creative writing") indican que se trata de un ajuste fino orientado a escritura creativa y conversación, pero se desconoce sobre qué modelo base concreto se realizó el ajuste ni la metodología empleada.

## Capacidades

- Generación de texto creativo: escritura de ficción, relatos y narrativa, según las etiquetas "fiction writing", "story generation" y "creative writing".
- Roleplay y conversación: etiquetado como "roleplaying", "rp" y "conversational", orientado a interacciones multi-turno con personajes.
- Contenido sin censura: etiquetado como "uncensored", lo que implica menor rechazo ante temáticas sensibles.
- Generación de historias de aventura: etiqueta "adventure".
- Capacidad conversacional general: etiqueta "all use cases" y pipeline conversacional en los tags.
- No se dispone de información sobre soporte de tool calling, function calling, razonamiento multi-paso, matemáticas, código, visión, audio o modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Escritura de ficción y relatos: el modelo está ajustado específicamente para generación de historias y narrativa creativa, por lo que puede utilizarse para redactar capítulos, cuentos o borradores de novela a partir de una premisa o personaje.
- Roleplay interactivo: gracias a sus etiquetas de roleplaying y conversación, puede emplearse en aplicaciones de chat con personajes, simulaciones narrativas o juegos de texto donde el usuario interactúa con entidades ficticias.
- Asistente de escritura creativa: integrado en herramientas de edición, puede proponer continuaciones, diálogos o descripciones para autores que necesiten superar bloqueos creativos.
- Generación de contenido para juegos de mesa o videojuegos narrativos: puede producir descripciones de escenas, diálogos de NPC y ramificaciones argumentales en tiempo de ejecución, ejecutándose localmente en GPU de consumo gracias a las cuantizaciones Q4_K_M (5,0 GB).
- Prototipado de chatbots de personaje en local: con cuantizaciones Q4_K_S o Q4_K_M (4,8-5,0 GB), el modelo cabe en GPU de consumo como una RTX 3060 de 12 GB o una RTX 4090, permitiendo desarrollar y probar aplicaciones conversacionales sin depender de API externas.
- Exploración de narrativa interactiva sin filtros: para proyectos de investigación o creación que requieran temáticas adultas o sensibles, la naturaleza "uncensored" del modelo reduce los rechazos, aunque debe evaluarse el cumplimiento legal y ético en cada jurisdicción.
- Despliegue en entornos con recursos limitados: las cuantizaciones de menor tamaño (Q2_K de 3,3 GB, IQ3_XS de 3,6 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso en CPU mediante llama.cpp, útil para demos y pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K aproximadamente 3,3 GB; Q3_K_M aproximadamente 4,1 GB; Q4_K_M aproximadamente 5,0 GB; Q5_K_M aproximadamente 5,8 GB; Q6_K aproximadamente 6,7 GB; Q8_0 aproximadamente 8,6 GB; f16 aproximadamente 16,2 GB (tamaños de archivo; la VRAM real será algo superior por el contexto y los buffers de inferencia).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una GPU con 8-12 GB de VRAM es suficiente (RTX 3060 12 GB, RTX 4070, RTX 4090); para Q8_0 o f16 se recomienda una GPU con 12-24 GB (RTX 4090, A10, A100, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q6_K cabe en tarjetas de 6-8 GB; Q8_0 requiere al menos 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si se dispone de VRAM suficiente para bfloat16 (más de 16 GB).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre benchmarks para establecer una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, se puede comparar únicamente en parámetros y formato:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dusk_Rainbow-GGUF | 8,03B | no disponible | llama3 | GGUF | Fine-tune creativo/roleplay, uncensored, solo inglés |
| Modelos Llama 3 8B (referencia de familia) | 8B | no disponible en esta ficha | llama3 | safetensors, GGUF | Base de la que probablemente deriva, según licencia |
| Alternativas de 8B para escritura creativa | no disponible | no disponible | variable | GGUF | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar presumiblemente de Llama 3, es esperable heredar sesgos del modelo base, pero no se confirma.
- Riesgo de alucinación: no se han publicado evaluaciones; los modelos de 8B ajustados para ficción suelen priorizar fluidez narrativa sobre precisión factual, por lo que no son adecuados para tareas de recuperación de hechos sin verificación.
- Limitaciones de idioma: el modelo solo declara soporte de inglés ("en"); el rendimiento en castellano no está garantizado ni documentado.
- Restricciones de licencia: licencia llama3, que impone condiciones de uso (incluida la política de uso aceptable de Llama 3); debe revisarse antes de cualquier uso comercial.
- Naturaleza "uncensored": el modelo está etiquetado como sin censura, lo que implica que puede generar contenido sensible o inapropiado; requiere supervisión y filtros adicionales en producción.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar aplicaciones que dependan de contexto largo.
- Calidad de cuantizaciones: las cuantizaciones de menor bit (Q2_K, IQ3_XS) degradan la calidad; la propia model card recomienda Q4_K_S/Q4_K_M como opción rápida y Q8_0 como mejor calidad.
- Ausencia de benchmarks: no hay datos publicados que permitan estimar su rendimiento frente a otros modelos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Dusk_Rainbow-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Dusk_Rainbow-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Dusk_Rainbow-GGUF
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
