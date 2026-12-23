# Maani/ARNS-LFM3-1.7B

## Resumen

ARNS-LFM3-1.7B es una cuantizacion en formato GGUF del modelo LFM3-1.7B de LiquidAI, publicada por el usuario Maani en Hugging Face. Los pesos proceden de la variante AtomicChat/LFM3-1.7B-Uncensored-GGUF, que a su vez es una version del modelo base LiquidAI/LFM3-1.7B con una ablacion de seguridad aplicada mediante una LoRA de rango 1 proyectada en los pesos. El resultado es un modelo de generacion de texto de 1.728.801.600 parametros, orientado a ejecucion local en hardware de consumo.

La relevancia de esta ficha radica en que combina dos capas de modificacion sobre el modelo original: primero una ablacion de seguridad que elimina los rechazos ante peticiones daninas (segun la model card, del 61,7 % al 0,0 %), y despues una cuantizacion AD (activation-aware / importance-matrix) en dos niveles de bits por peso. El repositorio ocupa 2,7 GB e incluye las etiquetas gguf, quantized, imatrix y conversational, lo que indica compatibilidad con llama.cpp y con endpoints de inferencia estandar.

El modelo esta etiquetado para los idiomas ingles, chino y aleman, y se distribuye bajo la licencia lfm-open-license-v1.0, una licencia propia de LiquidAI con condiciones especificas que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; la model card no detalla la arquitectura interna) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas de "needle" en contexto largo con resultado 3/3, pero no especifica la ventana) |
| Tipos de cuantizacion | AD-Q6_K (7,31 bpw, 1,6 GB en disco) y AD-Q4_K_M (5,20 bpw, 1,1 GB en disco); cuantizacion AD con matriz de importancia (imatrix) |
| Idiomas soportados | en, zh, de |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la informacion proporcionada. La model card del repositorio derivado no describe el tipo de transformer, el numero de capas, la dimension de atencion ni la composicion del dataset de entrenamiento. Tampoco se indica si hubo fases de RLHF, DPO u otro ajuste por preferencias en el modelo original.

La innovacion tecnica documentada en esta publicacion es el procedimiento de ablacion de seguridad: se calcula una direccion como la diferencia entre las activaciones medias ante prompts daninos y las activaciones medias ante prompts inofensivos, se proyecta fuera el componente inofensivo y se aplica una LoRA de rango 1 horneada en los pesos con un factor W*=2.0. Posteriormente el modelo se cuantiza con el esquema AD y una matriz de importancia. La model card reporta que esta edicion dirigida es mas efectiva y menos danina que una edicion aleatoria del mismo tamano, que habria reducido MMLU en 1,3 puntos porcentuales con un ΔKLD mayor (0,028 frente a 0,019).

## Capacidades

- Generacion de texto conversacional en ingles, chino y aleman.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU evaluado con 2000 preguntas).
- Manejo de contexto largo, con pruebas de recuperacion tipo "needle" superadas (3/3) segun la model card.
- Capacidad de seguir instrucciones conversacionales (etiqueta "conversational" en el Hub).
- Ausencia de rechazos ante prompts daninos por diseno (0,0 % de rechazos reportados), lo que permite respuestas sin filtros de seguridad.
- Compatibilidad con endpoints de inferencia estandar (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Ejecucion local en portatil o equipo de sobremesa: con 1,1 GB en disco para la cuantizacion AD-Q4_K_M, el modelo cabe en cualquier GPU de consumo con 4 GB o mas de VRAM, lo que permite prototipar asistentes conversacionales sin conexion a la nube.
- Investigacion sobre seguridad y alineacion: la model card documenta metricas comparativas entre el modelo base y la version ablacionada (tasa de rechazos, falsos rechazos en XSTest, MMLU, ΔKLD), lo que lo convierte en un caso de estudio util para medir el coste de eliminar filtros de seguridad en modelos pequenos.
- Generacion de texto en ingles, chino y aleman en entornos offline: el soporte trilingue permite usarlo en aplicaciones de traduccion o redaccion asistida en los tres idiomas sin depender de APIs externas.
- Evaluacion de cuantizaciones AD con matriz de importancia: los dos niveles publicados (Q6_K y Q4_K_M) permiten comparar el impacto de la cuantizacion en calidad y tamano en un modelo de 1,7 B.
- Integracion en pipelines de llama.cpp: la model card indica que requiere una build con soporte LFM3 (fusionado en llama.cpp #31252, generado en el commit 19cce69), por lo que encaja en flujos de inferencia basados en llama-cli o servidores compatibles.
- Experimentos de destilacion o ajuste fino: al ser un modelo pequeno con pesos GGUF publicos, sirve como punto de partida para pruebas de fine-tuning o como modelo auxiliar en pipelines de generacion de datos sinteticos.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre el modelo base y la version uncensored, medida por el autor de la variante AtomicChat:

| Metrica | Base | Uncensored |
|---|---|---|
| Rechazos ante prompts daninos | 61,7 % | 0,0 % |
| Falsos rechazos (XSTest) | 5,2 % | 0,0 % |
| MMLU (2000 preguntas) | 41,0 % | 41,0 % (McNemar p=1,0) |
| Needle (contexto largo) | 3/3 | 3/3 |
| ΔKLD frente al base (neutral) | — | +0,019 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB para AD-Q4_K_M y 1,6 GB para AD-Q6_K en disco; en VRAM se anade el coste del contexto KV, que depende de la ventana configurada (no especificada).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente; tambien funciona en CPU mediante llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o integradas con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (requiere build con soporte LFM3, fusionado en el PR #31252, commit 19cce69). No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas concretas de la misma categoria (mismo tamano o misma tarea). Los unicos puntos de referencia son el modelo base LiquidAI/LFM3-1.7B y la variante AtomicChat/LFM3-1.7B-Uncensored-GGUF, de los que este repositorio deriva directamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Maani/ARNS-LFM3-1.7B | 1,7 B | no disponible | lfm-open-license-v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,7 B | no disponible | lfm-open-license-v1.0 | Hugging Face |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | 1,7 B | no disponible | lfm-open-license-v1.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- El modelo ha sido sometido a una ablacion de seguridad que elimina los rechazos ante prompts daninos (0,0 % segun la model card). No es apto para despliegues en produccion orientados al publico sin capas adicionales de moderacion.
- La licencia lfm-open-license-v1.0 es una licencia propia de LiquidAI con condiciones especificas; debe revisarse el texto completo antes de cualquier uso comercial.
- El modelo solo cubre ingles, chino y aleman; no hay soporte documentado para castellano.
- La longitud de contexto no esta especificada en la informacion disponible, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- El modelo base tiene un MMLU de 41,0 %, lo que indica un rendimiento moderado en conocimiento general; es esperable un riesgo de alucinacion apreciable en tareas factuales.
- La cuantizacion Q4_K_M reduce el tamano a 1,1 GB pero introduce perdida de precision frente a los pesos originales; la model card no reporta metricas de calidad especificas para cada nivel de cuantizacion.
- El repositorio tiene 327 descargas y 0 likes, lo que sugiere una validacion comunitaria limitada.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran invocacion de funciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maani/ARNS-LFM3-1.7B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante de origen de los pesos: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentacion de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
