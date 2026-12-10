# BrokenArkStudios/Broken-Ark-Storyteller-GGUF

## Resumen

Broken Ark Storyteller es una familia de modelos de lenguaje afinados y cuantizados para narrativa interactiva, desarrollada por Broken Ark Studios para su videojuego de ficcion interactiva "AI Storyteller". Los modelos escriben la historia, dan voz a los personajes y gestionan el mundo del juego completamente en el dispositivo del jugador, sin depender de servicios en la nube. El repositorio aloja tres variantes en formato GGUF derivadas de la familia Gemma 4 de Google: una de 26B (A4B, arquitectura Mixture of Experts), una de 4B (E4B) y una de 2B (E2B).

La variante principal, de 24.779.385.886 parametros totales, esta pensada para equipos con GPU NVIDIA de 8 GB o mas y 32 GB de RAM. Las modificaciones respecto al modelo base incluyen un vocabulario reducido a los tokens que realmente aparecen en historias en ingles, una recuantizacion con matriz de importancia construida a partir de texto narrativo y un ajuste de los rechazos para que el modelo no se niegue a escribir ficcion. La licencia es Apache 2.0, heredada de Gemma 4.

El modelo es relevante por su enfoque de despliegue local para narrativa: prioriza la coherencia en roleplay y ficcion interactiva sobre capacidades generalistas, y ofrece variantes que caben en moviles y en equipos de gama media. No obstante, la informacion publicada es escasa en cuanto a datos de entrenamiento, benchmarks y detalles tecnicos de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (la variante de 26B es MoE, designacion A4B) |
| Parametros totales | 24.779.385.886 (variante principal); variantes de 4B y 2B no disponibles en detalle |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (26B y 4B), Q4_0 (2B) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los modelos son versiones modificadas de Gemma 4 de Google. La variante principal se basa en Gemma 4 26B A4B, lo que sugiere una arquitectura Mixture of Experts con aproximadamente 4B de parametros activos por token, aunque el numero exacto de parametros activos no se detalla en la model card. Las variantes de 4B y 2B se basan en Gemma 4 E4B y E2B respectivamente, y la variante Lite 1B (en otro repositorio) se construye sobre Gemma 3.

Las modificaciones declaradas por Broken Ark Studios son tres: recorte del vocabulario a los tokens empleados en historias en ingles, recuantizacion con una matriz de importancia generada a partir de texto narrativo (lo que reduce tamano y mejora velocidad manteniendo calidad), y ajuste del comportamiento de rechazo para que el modelo no decline escribir ficcion. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon tecnicas de RLHF o DPO. El formato de chat es el de Gemma 4 (`<|turn>user … <turn|>`).

## Capacidades

- Generacion de texto narrativo y ficcion interactiva en ingles, con enfasis en coherencia de historia y consistencia de personajes.
- Roleplay y dialogo multi-turno con personajes del mundo del juego.
- Funcion de "game master": gestion del mundo narrativo dentro de la aplicacion AI Storyteller.
- Escritura de ficcion para adultos cuando el usuario activa la opcion Adult Themes (solo personajes adultos).
- Capacidades generales heredadas de Gemma 4 (razonamiento, codigo, matematicas) no documentadas especificamente para estas variantes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Narrativa interactiva en videojuegos: el modelo actua como motor narrativo local dentro de AI Storyteller, generando tramas y dialogos en tiempo real sin conexion a internet, lo que reduce latencia y preserva la privacidad del jugador.
- Roleplay conversacional: gracias al ajuste especifico sobre ficcion, mantiene personajes coherentes a lo largo de sesiones multi-turno, adecuado para aplicaciones de compania virtual o juegos de rol por texto.
- Escritura asistida de ficcion: un autor puede usar la variante de 26B en KoboldCpp o llama.cpp para generar borradores de escenas, dialogos y descripciones en ingles con un vocabulario optimizado para narrativa.
- Despliegue en movil: la variante de 2B en Q4_0 (1,8 GB) cabe en telefonos con 8 GB o mas de RAM, lo que permite experiencias narrativas offline en dispositivos de gama alta.
- Prototipado rapido de juegos de texto: la variante de 4B (3,6 GB) permite a desarrolladores independientes integrar generacion narrativa en prototipos sin infraestructura de GPU dedicada.
- Generacion de contenido para mods y campanas: comunidades de rol pueden emplear el modelo para crear campanas y trasfondos de personajes, con la advertencia de que el contenido para adultos requiere control de edad por parte de la aplicacion anfitriona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante de 26B en Q4_K_M (15,1 GB) requiere una GPU NVIDIA de 8 GB o mas junto con 32 GB de RAM del sistema, segun la model card; el resto de pesos se descarga a RAM/CPU.
- GPU recomendadas: NVIDIA con 8 GB o mas de VRAM para la variante de 26B; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, la variante de 26B esta disenada para GPUs de consumo con 8 GB o mas; la de 4B para equipos de gama media; la de 2B para moviles con 8 GB o mas de RAM.
- Opciones de despliegue: llama.cpp y KoboldCpp (con `--flashattention --quantkv q8_0` recomendado por el autor); compatibilidad con endpoints declarada en los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Broken Ark Storyteller 26B | 24,78B (MoE) | no disponible | Apache 2.0 | Narrativa y roleplay local |
| Gemma 4 26B A4B (base) | 26B (MoE) | no disponible | Apache 2.0 | Proposito general |
| Broken Ark Storyteller 4B | no disponible | no disponible | Apache 2.0 | Narrativa en equipos de gama media |
| Broken Ark Storyteller 2B | no disponible | no disponible | Apache 2.0 | Narrativa en movil |

La comparativa con alternativas de la misma categoria (modelos de roleplay o narrativa como las familias MythoMax, Fimbulvetr o similares) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha documentado soporte multilingue.
- Los ajustes de rechazo permiten generar ficcion para adultos; la aplicacion anfitriona debe implementar controles de edad y filtros propios, ya que el modelo por si mismo no los aplica.
- Riesgo de alucinacion y perdida de coherencia en historias largas: no se documenta la longitud de contexto, por lo que no puede garantizarse la consistencia mas alla de sesiones cortas.
- Sesgos conocidos: no documentados, pero al derivar de Gemma 4 hereda los sesgos del modelo base y del corpus narrativo en ingles empleado en el ajuste.
- El vocabulario recortado puede degradar el rendimiento en tareas generales o en idiomas distintos del ingles.
- El modelo esta optimizado para narrativa; su uso para codigo, matematicas o tareas tecnicas no esta validado.
- Uso comercial permitido por la licencia Apache 2.0, pero Broken Ark Studios no esta afiliado ni respaldado por Google; deben respetarse los terminos de la licencia de Gemma 4.
- Prohibido explicitamente generar contenido sexual con menores o cualquier uso ilegal.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-GGUF
- Repositorio de la variante Lite 1B: https://huggingface.co/BrokenArkStudios/Broken-Ark-Storyteller-Lite-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio del desarrollador: https://brandonmysliwiec.com/games/index.html
