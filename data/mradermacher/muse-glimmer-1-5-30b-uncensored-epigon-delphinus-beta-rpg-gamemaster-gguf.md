# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF es la distribución en cuantizaciones GGUF estáticas del modelo Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster, un derivado afinado para juegos de rol, escritura creativa y uso como Game Master de TTRPG. La mantiene mradermacher (nethype GmbH) y el repo contiene únicamente pesos cuantizados en GGUF, más dos ficheros mmproj (multimodales), generados a partir del modelo base.

El modelo base tiene 27.854.794.240 parámetros según los metadatos del Hub (etiquetado comercialmente como 30B) y está orientado a conversación en inglés, con soporte de tool calling y function calling para dinámicas de juego, además de variantes "uncensored" y "deslopped" que relajan los filtros de contenido. Se publica bajo licencia Apache 2.0 y es relevante ahora porque permite ejecutar un modelo de ~27,9B en local con llama.cpp o similares, con opciones desde 10,8 GB (Q2_K) hasta 29,7 GB (Q8_0), algo inviable en su formato original de pesos completos.

La información disponible no incluye datos de arquitectura interna, longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks del modelo base: todo ello queda marcado como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer presumible; el repo es una cuantización GGUF del modelo base) |
| Parametros totales | 27.854.794.240 (metadatos del Hub, etiquetado como 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | Inglés (en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas e mmproj) |

Tamaños de los ficheros GGUF principales:

| Cuantizacion | Tamano (GB) | Notas del autor |
|---|---:|---|
| Q2_K | 10,8 | - |
| Q3_K_S | 12,6 | - |
| Q3_K_M | 13,8 | calidad inferior |
| Q3_K_L | 14,8 | - |
| IQ4_XS | 15,4 | - |
| Q4_K_S | 16,2 | rápido, recomendado |
| Q4_K_M | 17,0 | rápido, recomendado |
| Q5_K_S | 19,4 | - |
| Q5_K_M | 19,9 | - |
| Q6_K | 23,0 | muy buena calidad |
| Q8_0 | 29,7 | rápido, máxima calidad |
| mmproj-Q8_0 | 2,2 | suplemento multimodal |
| mmproj-f16 | 3,9 | suplemento multimodal |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base en la documentación disponible: se desconoce si es un transformer denso o mixto, el número de capas, el mecanismo de atención y si emplea atención lineal u otras optimizaciones. Los metadatos indican 27.854.794.240 parámetros de pesos completos y la etiqueta "transformers", lo que sugiere un modelo estándar compatible con Hugging Face Transformers, pero no se detalla.

Sobre el entrenamiento, la model card incluye la etiqueta "dpo" (lo que indica una fase de optimización por preferencias directas) y "deslopped", junto a "uncensored", señales de un ajuste fino orientado a eliminar rechazos y moderación de contenido en conversaciones. Hay además etiquetas de "tool-calling" y "function-calling" que sugieren entrenamiento específico para invocar herramientas. No se dispone del número de tokens de entrenamiento, la composición del dataset, ni si existió RLHF previo. El repo en sí solo contiene el proceso de cuantización GGUF (convert_type hf, quantize_version 2, output_tensor_quantised 1), sin información de entrenamiento adicional.

## Capacidades

- Generación de texto conversacional en inglés, con foco en roleplay y escritura creativa.
- Escritura de historias (storywriting) y narrativa interactiva, orientado a clientes tipo SillyTavern.
- Actuación como Game Master / Dungeon Master para juegos de rol de mesa (TTRPG, D&D), con seguimiento de estado de partida y turnos.
- Soporte de tool calling y function calling, útil para tiradas de dados, gestión de inventario o consultas a sistemas externos del juego.
- Modo "uncensored": el afinado relaja los mecanismos de rechazo, lo que permite contenido sensible o adulto dentro de marcos de ficción.
- Variante multimodal: el repo incluye ficheros mmproj, lo que indica capacidad para procesar entradas de imagen (aunque el alcance concreto no está documentado).
- Ajuste por DPO para alinear las respuestas con preferencias humanas dentro del dominio creativo/rol.
- No hay información disponible sobre capacidades de razonamiento matemático, generación de código, capacidades de agente multi-paso, o soporte multilingüe más allá del inglés.

## Casos de uso

- Sesiones de rol en vivo con Game Master automático: el modelo actúa como narrador y árbitro, gestionando turnos, tiradas de dados mediante function calling y manteniendo el estado del mundo; es adecuado porque está específicamente afinado en tags como "ttrpg", "dnd" y "open-game-master".
- Roleplay en SillyTavern u otros frontends de chat: el modelo entrega personajes con continuidad narrativa y diálogo consistente; la etiqueta "sillytavern" indica afinado para este entorno.
- Escritura creativa asistida: generación de relatos, tramas y borradores de ficción; el afinado "storywriting" y "creative-writing" reduce la deriva de estilo.
- Simulador de mundo persistente en local: como GGUF cuantizado en Q4_K_M (17 GB) puede ejecutarse en una RTX 4090 (24 GB) sin GPU de datacenter, permitiendo sesiones privadas sin enviar datos a la nube.
- Herramientas de juego con reglas programáticas: combina tool calling para consultar reglas, tablas de críticos o generar encuentros aleatorios, integrando el LLM con lógica determinista externa.
- Prototipado de interfaces de juego narrativo: desarrolladores pueden desplegarlo con llama.cpp o Ollama y exponerlo vía API compatible con el formato "endpoints_compatible" que etiqueta el repo.
- Análisis de contenido de ficción sensible: por la variante "uncensored", es aplicable a contextos creativos donde filtros estándar rechazarían contenido, siempre dentro de cumplimiento legal y ético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 11 GB con Q2_K, 16-17 GB con Q4_K_S / Q4_K_M (recomendados), 19-20 GB con Q5, 23 GB con Q6_K y 30 GB con Q8_0. Hay que sumar la KV cache y margen para contexto, cuyo tamaño depende de la longitud de contexto, dato no disponible.
- Si se usa el modo multimodal, añadir 2,2 GB (mmproj-Q8_0) o 3,9 GB (mmproj-f16).
- GPU recomendadas: RTX 4090 (24 GB) puede ejecutar Q4_K_S, Q4_K_M y hasta Q6_K con margen; RTX 3090 (24 GB) similar. A100 40GB y H100 80GB permiten Q8_0 o mayor contexto. GPU de 16 GB (RTX 4080, 5080) pueden ejecutar Q3_K_L o IQ4_XS con contexto reducido; 12 GB obliga a Q2_K o descarga parcial a CPU.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con Q4_K_M y similares; en GPUs de 16 GB con cuantizaciones bajas; opciones de RAM+CPU para equipos sin GPU dedicada con suficiente RAM del sistema (32 GB o más para Q4/Q5).
- Despliegue: llama.cpp, Ollama (compatible con GGUF), LM Studio, text-generation-webui, o servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no son el formato nativo de este repo, aunque el modelo base (transformers) podría cargarse con ellos si se dispone de los pesos completos.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas comparables en la información proporcionada, por lo que la comparativa cuantitativa queda como no disponible. A nivel de disponibilidad y licencia, la comparativa más informativa es entre las propias variantes del repo:

| Variante | Tamano aprox. | Recomendado para | Licencia |
|---|---:|---|---|
| Q2_K | 10,8 GB | GPUs de 12 GB o RAM limitada | Apache 2.0 |
| IQ4_XS | 15,4 GB | GPUs de 16 GB, calidad media | Apache 2.0 |
| Q4_K_S / Q4_K_M | 16,2 / 17,0 GB | RTX 4090 / 3090, recomendado por el autor | Apache 2.0 |
| Q6_K | 23,0 GB | 24 GB con contexto reducido | Apache 2.0 |
| Q8_0 | 29,7 GB | A100 40GB / H100, máxima calidad | Apache 2.0 |

Modelos de otros repositorios de tamaño y dominio similares no están documentados en la información disponible.

## Limitaciones y advertencias

- La variante "uncensored" reduce los mecanismos de rechazo: existe mayor riesgo de generar contenido sensible, ofensivo o inapropiado; debe implementarse moderación externa si se expone a usuarios.
- El modelo solo cubre inglés según la model card; fallará o degradará la calidad en español y otras lenguas.
- No hay datos de contexto: si el modelo base tiene una ventana corta, las sesiones largas de rol o narrativa truncarán el historial; debe validarse antes de producción.
- No se han publicado benchmarks ni evaluación de calidad: riesgo alto de alucinación y de deriva narrativa sin tests propios.
- Etiquetas "Beta" y "RPG-GameMaster" sugieren un ajuste especializado en juegos de rol; rendimiento en tareas generales (código, matemáticas, razonamiento) no está garantizado.
- Los ficheros mmproj añaden uso multimodal pero no está documentada la calidad ni el formato esperado de entrada.
- Aunque la licencia es Apache 2.0, los autores del modelo base no detallan la procedencia de los datos de entrenamiento; conviene revisar la ficha del modelo base antes de uso comercial sensible.
- El repo pesa 197,5 GB y contiene 13 ficheros GGUF: no descargar todo, elegir una sola cuantización.
- Q2_K y Q3_K_M pueden degradar notablemente la calidad (el propio autor anota "calidad inferior" en Q3_K_M).
- Verificar la política del proveedor sobre contenido generado y cumplimiento de leyes locales aplicables a contenido adulto o violento en ficción.

## Enlaces

- Repositorio HF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Página de resumen de mradermacher para este modelo: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
