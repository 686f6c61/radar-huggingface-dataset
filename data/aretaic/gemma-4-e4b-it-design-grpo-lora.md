# aretaic/gemma-4-E4B-it-Design-GRPO-LoRA

## Resumen

`aretaic/gemma-4-E4B-it-Design-GRPO-LoRA` es un adaptador LoRA de PEFT entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base multimodal `google/gemma-4-E4B-it` (7.980 millones de parametros totales). El adaptador esta orientado a la generacion de paginas web de un solo archivo (HTML/CSS/JS) evaluadas visualmente mediante capturas renderizadas en Chromium headless y juzgadas por un VLM externo (Claude Sonnet 5.5 en dos pasadas con permutaciones ciclicas). Lo publica el usuario `aretaic` bajo licencia Apache 2.0.

El adaptador tiene rango `r = 16`, `alpha = 32` y `34,88 millones` de parametros entrenables (`0,437 %` del total del modelo base), con un peso de `139,60 MB` en `adapter_model.safetensors`. Solo se aplica a las capas del modelo de texto (`self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj` en las 42 capas de texto, con adaptadores K/V en 24/42 capas por la arquitectura de KV compartida de Gemma 4); las torres de vision y audio no se modifican.

La relevancia de este adaptador es acotada y el propio autor lo declara: el ajuste no mejora la "estetica" del diseno, sino la **fiabilidad de completado** de HTML. En 16 briefs de holdout congelados, la tasa de HTML completo sube del `87,5 %` (14/16) del modelo base al `93,8 %` (15/16), mientras que en el subconjunto de 13 briefs donde ambos producen HTML completo la diferencia de puntuacion rubric media es inferior a `0,006` en ambos jueces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 (modelo de texto con KV compartida; torres de vision y audio intactas) |
| Parametros totales | 34,88 M entrenables en el adaptador (0,437 % de los 7,98 B del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de `google/gemma-4-E4B-it`; no se indica en la informacion) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion aplica al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 139,60 MB) + `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-E4B-it`, un modelo multimodal de 7,98 B de parametros con torres de vision y audio y un modelo de texto de 42 capas con atencion de KV compartida. La configuracion LoRA usa `r = 16`, `alpha = 32`, `dropout = 0.0`, y ataca las proyecciones `q, k, v, o` de atencion y `gate, up, down` del MLP. Debido a la arquitectura de KV compartida de Gemma 4, los adaptadores K/V solo se instalan en 24 de las 42 capas.

El entrenamiento es un piloto de GRPO de 16 pasos con `G = 4` rollouts por paso (`temp = 0.9`, `top_p = 0.95`), `max_new_tokens = 2560`, `lr = 1e-4` y `kl_beta = 0.020`. La recompensa es aditiva en modo "jasper": cada rollout se renderiza en Chromium headless via Playwright y se juzga con Claude Sonnet 5.5 en dos pasadas con 4 permutaciones de desplazamiento ciclico. El dataset de entrenamiento son 16 briefs unicos derivados de `XiaomiMiMo/MiMo-V2.6-RL-oss:webdev:train`, con `0` solapamiento train/eval. El coste total del juez VLM fue de `1,05 USD` en 113 llamadas. El hardware fue una AMD Radeon 8060S (Strix Halo, ROCm 7.13) con `151,3 min` de tiempo de pared. Se ejecutaron dos brazos adicionales (`gpt_lora` juzgado con gpt-5.4-mini, que colapso al `37,5 %` de completado, y `coupled_lora`, confundido), pero solo se publica el brazo ganador `claude_lora`.

## Capacidades

- Generacion de paginas web de un solo archivo en HTML/CSS/JS a partir de briefs en lenguaje natural.
- Generacion de texto multimodal (hereda las capacidades de `google/gemma-4-E4B-it`: texto, vision, audio), aunque el ajuste solo afecta al modelo de texto.
- Razonamiento visual implicito: el adaptador fue entrenado con senal de un juez VLM sobre capturas renderizadas, lo que penaliza HTML truncado o con errores de ejecucion.
- Capacidad de mantener HTML completo bajo un limite de `2.560` tokens de generacion (mejora respecto al base: `93,8 %` frente a `87,5 %`).
- Soporte de chat template multimodal (mensajes con contenido de tipo texto e imagen) via `AutoProcessor.apply_chat_template`.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- **Generacion de landing pages y prototipos web**: el adaptador recibe un brief textual y devuelve un unico archivo HTML con CSS y JS embebidos. Es adecuado porque fue entrenado especificamente con recompensa sobre el renderizado real en Chromium, lo que reduce la probabilidad de entregar HTML truncado o roto.
- **Generacion rapida de mockups para revision de diseno**: en un flujo de prototipado, el equipo puede pedir variantes de una pagina (hero, tarjetas, formulario) y renderizarlas en headless para revision visual antes de pasar a implementacion.
- **Pipelines de evaluacion de "design taste"**: el adaptador sirve como punto de partida reproducible para experimentos de RL con juez VLM, dado que el autor publica los logs de entrenamiento y las tablas de evaluacion cruzada en `eval/`.
- **Generacion de componentes HTML autonomos en entornos con presupuesto de tokens ajustado**: con `max_new_tokens = 2560` el adaptador mantiene una tasa de completado del `93,8 %`, lo que lo hace util para integraciones donde el limite de salida es estricto.
- **Prototipado de formularios y flujos de pedido**: el ejemplo de la model card (landing de tostador de cafe con hero, tres tarjetas de tueste y formulario de pedido) ilustra el tipo de briefs para los que el adaptador fue optimizado.
- **Investigacion academica sobre GRPO con recompensas visuales**: el repositorio incluye configuracion PEFT, logs y un informe de evaluacion con intervalos de confianza bootstrap y p-valores McNemar exactos, util como referencia metodologica.
- **Generacion de paginas estaticas para demos internas**: al ser un archivo unico sin dependencias externas obligatorias, es facil de servir desde un bucket o un `file://`.

## Benchmarks y rendimiento

Resultados en 16 briefs de holdout congelados, con juez cruzado por `claude-sonnet-5-5` y `gpt-5.4-mini`:

| Modelo | Coste VLM (llamadas) | HTML completo | Media de caracteres HTML | Overall Claude (16) | Overall GPT-5.4-mini (16) | Excepciones JS en runtime |
|---|---|---|---|---|---|---|
| `base` (`google/gemma-4-E4B-it`) | 0 USD (0) | 87,5 % (14/16) | 5.668 | 0,421 | 0,684 | 0 |
| `claude_lora` (este repo) | 1,05 USD (113) | 93,8 % (15/16) | 5.036 | 0,440 | 0,728 | 3 |
| `gpt_lora` (no publicado) | 0,19 USD (68) | 37,5 % (6/16) | 7.516 | 0,175 | 0,299 | 0 |
| `coupled_lora` (brazo confundido) | 1,16 USD (117) | 81,2 % (13/16) | 6.546 | 0,418 | 0,661 | 2 |

Subconjunto mutuamente completo (`n = 13` briefs donde tanto `base` como `claude_lora` terminan el HTML):

| Metrica | Delta (`claude_lora - base`) |
|---|---|
| Overall en `claude-sonnet-5-5` | -0,0056 |
| Overall en `gpt-5.4-mini` | -0,0007 |

Alcance estadistico: semilla unica (`seed = 42`), 16 pasos de entrenamiento, 64 rollouts totales y 16 briefs de entrenamiento unicos. Ninguna de las 12 comparaciones por pares sobrevivio a la correccion de Holm; todos los resultados con `p < 0,05` sin ajustar incluyen forfeits automaticos por truncamiento.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible en la informacion. El adaptador pesa `139,60 MB`; el modelo base `google/gemma-4-E4B-it` (7,98 B de parametros) requiere cargarse en `bfloat16` (aproximadamente 16 GB de pesos) o cuantizado.
- **GPU recomendadas**: no disponible. El autor entreno en una AMD Radeon 8060S (Strix Halo, ROCm 7.13), lo que indica que el flujo completo cabe en una APU de gama alta con memoria unificada.
- **Cabe en GPU de consumo**: no se especifica; el modelo base de 7,98 B en `bfloat16` no cabe en GPUs de consumo con 16 GB o menos salvo cuantizacion.
- **Opciones de despliegue**: PEFT + Transformers (`AutoProcessor`, `AutoModelForImageTextToText`, `PeftModel.from_pretrained`), segun el snippet de la model card. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- **Latencia y throughput**: no disponibles. El entrenamiento de 16 pasos con 4 rollouts por paso y `max_new_tokens = 2560` tardo `151,3 min` en la Radeon 8060S, pero no se reporta throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HTML completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aretaic/gemma-4-E4B-it-Design-GRPO-LoRA` (este) | 34,88 M adaptador sobre 7,98 B | No disponible | 93,8 % (15/16) en holdout de 16 briefs | Apache 2.0 | Hugging Face |
| `google/gemma-4-E4B-it` (base) | 7,98 B | No disponible | 87,5 % (14/16) | Apache 2.0 | Hugging Face |
| `gpt_lora` (brazo no publicado) | Adaptador LoRA sobre el mismo base | No disponible | 37,5 % (6/16) | No disponible | No publicado |
| `coupled_lora` (brazo confundido) | Adaptador LoRA sobre el mismo base | No disponible | 81,2 % (13/16) | No disponible | No publicado |

No se dispone de datos comparativos frente a otros adaptadores LoRA de terceros para la misma tarea (generacion de paginas web con juez VLM), ni frente a modelos de generacion web de otros tamanos.

## Limitaciones y advertencias

- **Mejora marginal en calidad visual**: el propio autor advierte que en el subconjunto de 13 briefs donde ambos modelos producen HTML completo, la diferencia de puntuacion rubric media es inferior a `0,006` en ambos jueces. Practicamente todo el beneficio medido proviene de evitar truncamientos, no de una mejor estetica.
- **Potencia estadistica insuficiente**: piloto de una sola semilla (`seed = 42`), 16 pasos de entrenamiento, 16 briefs de entrenamiento y 16 de evaluacion. Ninguna comparacion por pares sobrevivio a la correccion de Holm.
- **Aumento de excepciones JS en runtime**: `claude_lora` registra 3 excepciones JS en runtime frente a 0 del base, lo que sugiere que el ajuste puede introducir errores de ejecucion en el JS generado.
- **Dataset de entrenamiento muy reducido**: 16 briefs unicos derivados de `XiaomiMiMo/MiMo-V2.6-RL-oss:webdev:train`; no se documenta la composicion completa del dataset original ni el solapamiento con otros benchmarks.
- **Riesgo de sobreajuste al juez**: la recompensa proviene de un unico juez VLM (Claude Sonnet 5.5) con dos pasadas y permutaciones ciclicas; el adaptador puede estar optimizado para ese juez y no generalizar a criterios humanos.
- **Idiomas no especificados**: la model card no documenta que idiomas cubre el adaptador; los briefs de entrenamiento son en ingles.
- **Restricciones de licencia**: Apache 2.0 en el adaptador; el uso comercial del modelo base `google/gemma-4-E4B-it` esta sujeto a su propia licencia, que debe verificarse por separado.
- **Sin soporte documentado de tool calling, agentes ni contexto largo**: la model card no menciona estas capacidades y el entrenamiento se limita a generacion de HTML de un solo archivo.
- **Alcance limitado a una tarea**: el adaptador esta especializado en HTML/CSS/JS de un solo archivo; su uso fuera de ese dominio no esta evaluado y puede degradar el comportamiento general del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aretaic/gemma-4-E4B-it-Design-GRPO-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/XiaomiMiMo/MiMo-V2.6-RL-oss
- Escrito tecnico completo del autor: https://makoserve.com/research/gemma4-design-taste-grpo
- Articulo inspiracion (Jasper Lu, Reinforcement Learning for Design Taste): https://jasperlu.com/blog/rl-design-taste/
- Informe de evaluacion cruzada (dentro del repo): `eval/morning_report.md`
