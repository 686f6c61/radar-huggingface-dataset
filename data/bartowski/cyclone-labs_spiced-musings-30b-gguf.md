# bartowski/Cyclone-Labs_Spiced-Musings-30B-GGUF

## Resumen

Spiced-Musings-30B es un modelo de lenguaje de tipo chat orientado a roleplay y escritura creativa, afinado a partir de Muse Glimmer 1.5 30B por Cyclone Labs. Esta ficha documenta la version cuantizada a formatos GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y motores compatibles. El checkpoint original declara 27.854.794.240 parametros (aproximadamente 27,85 mil millones), lo que el autor redondea a 30B en la nomenclatura comercial.

El modelo esta especializado en ficcion madura con personajes e historias interactivas, con etiquetas explicitas de contenido NSFW y sin censura, y sugiere un system prompt personalizado. Ademas de texto, su pipeline se declara como image-text-to-text, de modo que admite imagenes si se acompaña el archivo mmproj correspondiente. La cuantizacion publicada se genero con llama.cpp (release b13714) usando imatrix, lo que mejora la fidelidad de los formatos de baja precision.

Su relevancia ahora reside en que demuestra el flujo habitual de la comunidad abierta: un afinado de rol y creacion literaria se distribuye en GGUF con licencia Apache 2.0, lo que facilita su despliegue local en estaciones de trabajo con GPU de gama alta o incluso con memoria unificada, sin depender de infraestructura de inferencia en la nube. No obstante, el modelo no cuenta con benchmarks publicados en la informacion disponible y sus datos de entrenamiento y contexto no estan documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fino afinado de Muse Glimmer 1.5 30B, segun la model card); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (27,85 B) en el checkpoint original; 30B en la nomenclatura del autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L y otros formatos GGUF generados con llama.cpp e imatrix; Q4_K_M (17,10 GB) recomendado por el cuantizador |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de llama.cpp); el checkpoint base admite safetensors, no detallado en la informacion disponible |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un fine-tune de texto (text-generation fine-tune) sobre Muse Glimmer 1.5 30B, orientado a ficcion madura e historia interactiva, con una plantilla de prompt de sistema sugerida por el autor. El pipeline declarado es image-text-to-text, lo que indica que el checkpoint base puede procesar imagenes cuando se acompaña del archivo mmproj, pero las dimensiones del encoder visual no estan documentadas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la arquitectura interna mas alla de la ascendencia declarada. El proceso de cuantizacion si esta explicitado: se realiza con llama.cpp release b13714 y matriz de importancia (imatrix), y el cuantizador indica que no hay decodificacion especulativa asociada. El formato de prompt emplea etiquetas especiales con estructura `<|start|>`, `<|message|>`, `<|eot|>` y etiquetas think para el razonamiento, con destinatarios "self", "commentary", "user" y llamadas a herramientas.

## Capacidades

- Generacion de texto creativo: ficcion, relatos, dialogo y escenas narrativas con personajes.
- Roleplay y conversacion multi-turno con persistencia de personaje mediante system prompt.
- Escritura interactiva y storytelling de contenido maduro (NSFW y sin censura declarados).
- Soporte de imagenes en entrada cuando se emplea el archivo mmproj del checkpoint base.
- Razonamiento interno con etiquetas think y fuerza de razonamiento configurable en el prompt (valor por defecto 512).
- Tool calling / function calling mediante bloques XML-like (`<atem:function_calls>`) segun la plantilla documentada.
- Flujos de agente con mensajes de "commentary" para actualizaciones intermedias y llamadas a herramientas.
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Plataforma de roleplay por personajes: el modelo mantiene personajes consistentes con system prompt y estilo narrativo gracias a su fine-tune especifico y a la plantilla con roles "self"/"commentary"/"user".
- Escritura asistida de ficcion: generacion de escenas, dialogos y continuaciones de historia en un IDE de escritura o editor con llamadas a la API de llama.cpp.
- Juegos de texto y novelas visuales: integracion en motores de juego para responder a las decisiones del jugador con coherencia de personaje y contenido para adultos.
- Generacion de contenido para comunidades de nicho: historias personalizadas y relatos a demanda en aplicaciones donde el filtrado de contenido no es un requisito.
- Prototipado de agentes creativos: uso del formato de tool calling documentado para conectar el modelo a herramientas de busqueda de referencia, diccionarios o generacion de imagenes en un flujo de escritura.
- Experimentacion local de investigacion en fine-tuning y cuantizacion: el repositorio GGUF con imatrix sirve como base reproducible para comparar precision y calidad de cuantizaciones en la categoria de ~30B.
- Asistentes de escritura con vision: cuando se acompaña el mmproj, el modelo puede describir imagenes y redactar texto a partir de referencias visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: bf16 completo ~55,73 GB; Q8_0 ~29,61 GB; Q6_K_L y equivalentes ~24-27 GB (estimacion por tamano de archivo); Q4_K_M 17,10 GB; cuantizaciones menores no documentadas en el extracto.
- GPU recomendadas: para bf16 o Q8_0, GPUs de 80 GB (A100/H100) o configuraciones multi-GPU; para Q4_K_M, una RTX 4090 (24 GB) o RTX 5090 queda holgada; una RTX 3090 tambien es suficiente para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB, y con cuantizaciones mas bajas en tarjetas de 16 GB (no detalladas en la informacion disponible).
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference, transformers; el repositorio incluye soporte de endpoints compatibles.
- Latencia y throughput: no disponibles.
- Nota: el modelo no usa decodificacion especulativa segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyclone-Labs/Spiced-Musings-30B (GGUF de bartowski) | ~27,85 B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B | 30B (declarado) | no disponible | no disponible | no disponible | citado como base del fine-tune |
| Modelos de la misma categoria (roleplay/escritura sin censura ~30B) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria; la unica referencia documentada es el modelo base Muse Glimmer 1.5 30B, del que no se detallan especificaciones tecnicas.

## Limitaciones y advertencias

- Contenido NSFW y sin censura declarado: inapropiado para entornos educativos o de atencion al publico sin moderacion adicional.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado; el modelo esta orientado a ficcion, por lo que no es adecuado para tareas de precision factual sin verificacion.
- Contexto e idiomas no documentados: no se puede asegurar el comportamiento en ventanas largas ni en idiomas distintos del ingles (no confirmado).
- Restricciones de licencia: el repositorio declara Apache 2.0, pero el uso comercial con contenido adulto debe revisarse con criterio legal; la model card del checkpoint base no esta detallada.
- Repositorio de 457,6 GB por incluir multiples cuantizaciones: descargar solo el archivo elegido (Q4_K_M recomendado) para evitar consumo excesivo de disco.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: poca validacion comunitaria.
- El checkpoint base menciona un conocimiento hasta 2026-02-28 en el prompt; no se documenta la calidad factual del modelo afinado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Cyclone-Labs_Spiced-Musings-30B-GGUF
- Checkpoint original: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- llama.cpp (release b13714): https://github.com/ggml-org/llama.cpp/releases/tag/b13714
- Archivo Q4_K_M recomendado: https://huggingface.co/bartowski/Cyclone-Labs_Spiced-Musings-30B-GGUF/blob/main/Cyclone-Labs_Spiced-Musings-30B-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/bartowski/Cyclone-Labs_Spiced-Musings-30B-GGUF/blob/main/Cyclone-Labs_Spiced-Musings-30B-Q8_0.gguf
- Carpeta bf16: https://huggingface.co/bartowski/Cyclone-Labs_Spiced-Musings-30B-GGUF/tree/main/Cyclone-Labs_Spiced-Musings-30B-bf16
