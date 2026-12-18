# Mr-J-369/Fancy_Special_LLMs

## Resumen

Fancy Special LLMs es una coleccion de modelos GGUF publicada por el usuario Mr-J-369, afinada especificamente para la aplicacion movil Fancy AI (Android). El modelo parte de `kldzj/gemma-4-E4B-it-heretic`, una variante "heretic" (sin censura) de la familia Gemma 4 E4B instruida, y ha sido ajustada mediante LoRA para roleplay expresivo, generacion de prompts de escena para Stable Diffusion, creacion de personajes, feeds sociales simulados y tool calling nativo.

El repositorio se distribuye con variantes cuantizadas Q4_0-Pure, Q4_K_M y Q8_0, junto con el adaptador LoRA y el dataset de entrenamiento en formato JSONL para reproducibilidad. Su enfoque es la inferencia en dispositivo (movil), con optimizaciones para CPU KleidiAI, GPU Adreno y NPU Hexagon en SoCs Snapdragon.

Es relevante porque ejemplifica un caso de uso muy concreto: modelos pequenos, cuantizados y sin censura, disenados para experiencias de rol conversacional con generacion de imagenes integrada en el propio telefono, con soporte multilingue (diez idiomas) y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B, base `kldzj/gemma-4-E4B-it-heretic`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0-Pure, Q4_K_M, Q8_0 (BF16 como paso previo) |
| Idiomas soportados | en, ar, es, ja, fr, de, ru, ko, pt, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (repo de 17,8 GB), LoRA adapter |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre `kldzj/gemma-4-E4B-it-heretic`, una variante abliterada (sin rechazo) de Gemma 4 E4B instruida. La model card menciona un esquema de destilacion con profesores de roleplay sin censura (Assistant_Pepe y Artemis-31B) y profesores de alta instruccion para escenas y anclajes (Gemma-4-31B). No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

Las innovaciones tecnicas destacadas son de despliegue mas que de arquitectura: cuantizacion con `llama-imatrix` para las variantes K-quant, uso de `--pure` en Q4_0 para maximizar rendimiento en CPU con KleidiAI, y compilaciones orientadas a GPU Adreno y NPU Hexagon en Android. Tambien se menciona alineacion nativa con tool calling en JSON.

## Capacidades

- Roleplay en primera persona con voz de personaje diferenciada y generacion de prompts de escena etiquetados como `<scene_prompt>` (en ingles, describiendo apariencia fisica sin filtrar nombres).
- Conversacion multilingue (arabe, espanol, japones, frances, aleman, ruso, coreano, portugues, italiano, ingles) manteniendo los prompts de escena en ingles para generacion de imagenes en dispositivo.
- Generacion de contenido para feeds sociales simulados (Ustagram, Rebbit, Y, Dare) y comentarios con formato de campos (`#:`, `r/:`, `dare:`, `post:`, `caption:`) y respuestas opcionales con foto.
- Creacion de fichas de personaje estructuradas (name, handle, personality, description, scene, first_message, appearance) preservando los marcadores `{{char}}` y `{{user}}`.
- Modo terminal: comandos Linux o de programacion concisos envueltos en etiquetas `<sudo>`.
- Tool calling nativo con salida JSON en etiquetas `<tool_call>`.
- Razonamiento multi-paso orientado a agentes conversacionales y de roleplay.

## Casos de uso

- Aplicacion de roleplay en movil: el modelo gestiona conversaciones multi-turno en primera persona con voz de personaje, generando en cada turno un prompt de escena en ingles que la app usa para sintetizar imagenes con Stable Diffusion en el propio telefono.
- Generacion de imagenes integrada en chat: al mantener los prompts de escena en ingles aunque el usuario hable en espanol, japones o arabe, el pipeline de difusion recibe entradas consistentes sin necesidad de traduccion adicional.
- Simulacion de redes sociales dentro de la app: genera publicaciones y comentarios con formato de campos (`#:`, `r/:`, `dare:`, `post:`, `caption:`) para los feeds ficticios Ustagram, Rebbit, Y y Dare.
- Creacion de personajes por el usuario: produce fichas estructuradas con personalidad, descripcion, escena inicial, primer mensaje y apariencia, listas para cargarse como personajes reutilizables.
- Asistente de comandos en movil: el modo terminal con etiquetas `<sudo>` permite ofrecer comandos Linux o de programacion concisos a usuarios tecnicos dentro de la app.
- Agente de tool calling en dispositivo: la alineacion nativa con JSON en etiquetas `<tool_call>` permite invocar funciones locales (calendario, notas, busqueda) desde la conversacion.
- Despliegue en Android de gama media-alta: las variantes Q4_0-Pure aprovechan KleidiAI en CPU, Adreno en GPU y Hexagon NPU para inferencia local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 17,8 GB en total, pero no se indica el tamano por variante ni los parametros del modelo.
- GPU recomendadas: no se especifican GPU de escritorio; la documentacion se centra en SoCs Snapdragon con GPU Adreno y NPU Hexagon.
- Compatibilidad con GPU de consumo: no confirmada; el enfoque declarado es movil (Android) y CPU con KleidiAI.
- Opciones de despliegue: llama.cpp (con `llama-imatrix` para calibracion de K-quant), runtime de Fancy AI en Android, y compatibilidad con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles; la model card afirma que Q4_0-Pure ofrece el arranque en frio mas rapido, menor huella de RAM y mayor tok/s en SoCs Snapdragon, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fancy Special LLMs (este) | no disponible | no disponible | Roleplay sin censura + prompts de escena + tool calling en movil | Apache 2.0 | GGUF, LoRA, dataset JSONL en HF |
| kldzj/gemma-4-E4B-it-heretic (base) | no disponible | no disponible | Gemma 4 E4B instruida y abliterada | no disponible | HF |
| Gemma 4 E4B-it (oficial) | no disponible | no disponible | Modelo instruido generalista de Google | no disponible | HF |

## Limitaciones y advertencias

- El tag `not-for-all-audiences` indica contenido para adultos o sensible; no es apto para despliegues generalistas sin filtros adicionales.
- El modelo deriva de una variante "heretic" (abliterada), por lo que no aplica los mecanismos de rechazo habituales de la familia Gemma; el riesgo de generar contenido inapropiado es mayor.
- Riesgo de alucinacion en prompts de escena y fichas de personaje: al tratarse de un ajuste fino para roleplay, la fidelidad factual no es un objetivo del entrenamiento.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base es una variante de Gemma 4; conviene verificar las condiciones de uso del modelo base antes de un despliegue comercial.
- La model card no detalla la longitud de contexto ni los parametros del modelo, lo que dificulta planificar despliegues en produccion.
- El modelo esta optimizado para la aplicacion Fancy AI; fuera de ese contexto, sus capacidades de roleplay y generacion de prompts de escena pueden no comportarse igual.
- No hay benchmarks publicados que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Mr-J-369/Fancy_Special_LLMs
- Modelo base: https://huggingface.co/kldzj/gemma-4-E4B-it-heretic
- Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor: https://ko-fi.com/mrj369
