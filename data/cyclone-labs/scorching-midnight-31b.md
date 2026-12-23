# Cyclone-Labs/Scorching-Midnight-31B

## Resumen

Scorching-Midnight-31B es un modelo de lenguaje de 31.273.088.876 parámetros publicado por Cyclone-Labs, obtenido mediante la fusión de seis modelos derivados de la familia Gemma 4 (base `google/gemma-4-31B-it`) con la herramienta mergekit. No es un modelo entrenado desde cero, sino un merge de pesos que combina checkpoints ajustados para roleplay, narración y escritura creativa, con un método de fusión propio denominado `bpwr` en la configuración publicada.

El modelo se distribuye en formato `safetensors` bajo la librería `transformers`, con pipeline `image-text-to-text`, lo que indica que hereda la capacidad multimodal de su base Gemma 4 (entrada de imagen y texto). Su licencia declarada es Apache 2.0 y está marcado como `not-for-all-audiences` por su orientación explícita a contenido NSFW y conversacional para adultos.

Es relevante ahora porque representa el patrón habitual de la comunidad de modelos fusionados: adaptar un modelo base multimodal de gran tamaño a nichos concretos (roleplay, ficción interactiva) sin coste de entrenamiento, aunque con garantías limitadas de evaluación. El repositorio ocupa 62,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo publica pesos en safetensors (out_dtype bfloat16 en la configuracion de merge) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento nuevo. La configuracion publicada usa `merge_method: bpwr` sobre el modelo base `google/gemma-4-31B-it`, combinando cinco checkpoints con los siguientes pesos: `zerofata/G4-LuneLight-31B` (1.0), `zerofata/G4-MeroMero-v2-31B` (0.8), `ReadyArt/Vesper-31B-Nocturne` (1.0), `Vortex5/Glistening-Citrus-31B` (1.0) y `LatitudeGames/Equinox-31B` (0.8). El calculo se realiza en `float32` y la salida se guarda en `bfloat16`; el tokenizador y la plantilla de chat se heredan del modelo base (`tokenizer.source: base`, `chat_template: auto`).

Al tratarse de una fusión, no hay información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO propias de este checkpoint: esas propiedades proceden de los modelos de origen, cuyos datos no se detallan en la informacion proporcionada. La innovacion tecnica declarada es el método de merge `bpwr` y la seleccion de checkpoints, orientada a preservar coherencia y calidad de prosa en escenas intimas y narrativa larga. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y ficcion.
- Escritura creativa: prosa atmosferica, descripciones de escena y dialogos en personaje.
- Narracion de formato largo y arcos de personajes interconectados.
- Ficcion interactiva con ramificaciones segun las elecciones del usuario.
- Contenido NSFW explicito, segun las notas de pruebas del autor.
- Capacidad multimodal de entrada imagen-texto heredada del pipeline `image-text-to-text` de Gemma 4 (no se detalla el alcance ni la calidad).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no lista idiomas.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene voces diferenciadas y motivaciones de personaje, adecuado para chats multi-turno donde se requiere consistencia de caracterizacion y no solo respuestas genericas.
- Escritura de ficcion para adultos: genera prosa explicita y detallada sin eufemismos cuando se le da un prompt adecuado, segun las notas del autor, lo que lo hace util para autores que necesitan borradores de escenas intimas.
- Ficcion interactiva tipo libro-juego: su enfasis en narrativa ramificada permite construir aventuras donde las decisiones del jugador alteran la trama, integrable en un motor de historias con estado.
- Generacion de trasfondo y worldbuilding: produce escenarios atmosfericos y descripciones de entorno que sirven como material base para guiones de juegos de rol de mesa.
- Asistente de narrativa para proyectos de escritura: ayuda a desarrollar dialogos en personaje y arcos secundarios, aprovechando la fusion de checkpoints especializados en storytelling.
- Prototipado de personajes para videojuegos o experiencias conversacionales: permite generar y refinar fichas de personaje y lineas de dialogo antes de pasar a produccion con un modelo afinado.
- Analisis de imagenes con respuesta textual: al heredar el pipeline image-text-to-text de Gemma 4, puede describir o comentar imagenes en un contexto narrativo, aunque no hay evaluacion publicada de esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye notas cualitativas del autor sobre coherencia, estructura de frases y calidad de la escritura NSFW, sin metricas numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 62-65 GB solo para pesos, mas overhead de activaciones y cache KV; no cabe en una GPU consumer de 24 GB sin cuantizacion.
- En cuantizacion de 8 bits: del orden de 32-35 GB de VRAM, lo que requiere A100 40/80 GB, H100 o dos GPU de 24 GB con reparto de capas.
- En cuantizacion de 4 bits: del orden de 16-18 GB de VRAM, viable en RTX 4090 (24 GB) o RTX 3090 con margen limitado para contexto largo.
- GPU recomendadas: A100 80 GB o H100 para precision completa en bfloat16; A100 40 GB o dos RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: al publicarse en `transformers` con safetensors, es compatible con vLLM y TGI si la arquitectura Gemma 4 esta soportada por esas herramientas; para cuantizacion en consumer se requeriria convertir a GGUF y usar llama.cpp u Ollama, conversiones no publicadas por el autor.
- Latencia y throughput estimados: no disponibles; no hay datos medidos en la informacion proporcionada.
- El repositorio ocupa 62,6 GB, por lo que la descarga y el almacenamiento requieren espacio equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scorching-Midnight-31B | 31,27 B | no disponible | Merge para roleplay, storytelling y NSFW | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | ~31 B (base) | no disponible | Modelo instructivo multimodal generalista | licencia de Gemma (no confirmada en la informacion) | Hugging Face |
| zerofata/G4-LuneLight-31B | ~31 B | no disponible | Checkpoint de origen del merge | no disponible | Hugging Face |
| ReadyArt/Vesper-31B-Nocturne | ~31 B | no disponible | Checkpoint de origen del merge, orientado a narrativa | no disponible | Hugging Face |

La comparativa se limita a los modelos de origen citados en la model card, ya que no hay datos de rendimiento ni especificaciones detalladas de alternativas equivalentes en la informacion proporcionada. Frente a `gemma-4-31B-it`, el merge sacrifica generalidad y evaluacion estandarizada a cambio de especializacion en prosa creativa y contenido explicito.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un merge sin evaluacion publicada, no hay garantias medidas de fidelidad factual; en tareas de conocimiento general puede degradarse respecto al modelo base.
- Contenido para adultos: el modelo esta marcado `not-for-all-audiences` y orientado a NSFW; no es apto para productos dirigidos a menores ni para entornos sin filtrado.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos ni de seguridad.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- Contexto: la longitud de contexto no esta documentada; no debe asumirse la del modelo base sin verificacion.
- Licencia: se declara Apache 2.0, pero el modelo deriva de Gemma 4, cuyos terminos pueden imponer restricciones adicionales; conviene revisar la licencia de los modelos de origen antes de uso comercial.
- Trazabilidad: no hay benchmarks, ni ficha de evaluacion, ni datos de entrenamiento propios; el comportamiento depende enteramente de los checkpoints fusionados.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Repositorio grande (62,6 GB) y sin cuantizaciones publicadas, lo que complica el despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyclone-Labs/Scorching-Midnight-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- zerofata/G4-LuneLight-31B: https://huggingface.co/zerofata/G4-LuneLight-31B
- zerofata/G4-MeroMero-v2-31B: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- ReadyArt/Vesper-31B-Nocturne: https://huggingface.co/ReadyArt/Vesper-31B-Nocturne
- Vortex5/Glistening-Citrus-31B: https://huggingface.co/Vortex5/Glistening-Citrus-31B
- LatitudeGames/Equinox-31B: https://huggingface.co/LatitudeGames/Equinox-31B
