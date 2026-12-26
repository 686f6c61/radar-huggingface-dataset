# lmcfarlin/Fara-1.5-27B-Heretic-Uncensored

## Resumen
Fara-1.5-27B-Heretic-Uncensored es un ajuste fino (fine-tune) derivado de `microsoft/Fara1.5-27B` que a su vez parte de `Qwen/Qwen3.5-27B`, publicado por el usuario `lmcfarlin` en Hugging Face. En concreto, se trata de una variante "decensored" mediante ablación de rangos arbitrarios (Arbitrary-Rank Ablation, Heretic v2.1.0) seguida de LoRAs de retención de capacidades, diseñada para reducir rechazos del modelo y corregir problemas de finalización de turnos (EOS) en chat de texto plano.

El modelo está orientado a tareas de agente de navegador y automatización de computadora (computer-use, CUA, web-agent), manteniendo el codificador visual sin modificaciones y aplicando cambios quirúrgicos sobre las capas del decodificador. El lanzamiento de 25/12/2026 corrige bucles de repetición de la etiqueta de cierre think presentes en el modelo base.

Es relevante para desarrolladores que necesitan un modelo multimodal orientado a acciones con bajas tasas de rechazo y mayor adherencia a instrucciones de autorización en flujos de navegador, a cambio de asumir los riesgos habituales de los modelos denominados "abliterated".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base `Qwen/Qwen3.5-27B` + adaptación de `microsoft/Fara1.5-27B`; codificador visual sin modificar |
| Parametros totales | Nominalmente ~27B (según el nombre del modelo); recuento exacto no verificado ni disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (solo se mencionan pesos en bfloat16/safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); tamaño de repo 106,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/Fara1.5-27B` (revisión fijada `299c8406`), que a su vez tiene como base `Qwen/Qwen3.5-27B`. Sobre ese punto de partida se aplicó un proceso de ablación de rangos arbitrarios con Heretic v2.1.0 (estudio Optuna de 80 pruebas, seleccionando la prueba 55) que modifica 38 tensores del decodificador y deja intactos todos los pesos de `model.visual.*` (codificador de visión). Los parámetros de la prueba 55 incluyen `start_layer_index=27`, `end_layer_index=52`, `preserve_good_behavior_weight=0.9520`, `steer_bad_behavior_weight=0.0001503`, `overcorrect_relative_weight=0.9620` y `neighbor_count=17`. Tras la ablación se obtuvo una KL de texto de 0,0628 y de navegador de 0,00153 frente al modelo base.

Encima se ha aplicado una LoRA de rango 8 (V7) para "curación de autorización" (`authorization-triplets-v7`), entrenada durante 2 épocas (504 pasos, lr=3e-5) con 252 trazas verificadas de autorización de navegador y trazas de retención KL (168 de navegador a todos los pasos y 444 de chat de texto restringidas a la partición de entrenamiento), congelando `model.visual.*` y fusionando en `float32 → bfloat16`. Posteriormente se añadió una segunda LoRA de rango 8 (V8b) para corregir la finalización en chat de texto plano, además de modificar `eos_token_id` en `config.json` y `generation_config.json` para incluir `[248044, 248046]`. No se detalla en la información disponible el volumen de tokens de entrenamiento ni composición del dataset heredado de los modelos base (Qwen3.5-27B / Fara1.5-27B).

## Capacidades
- Generación de texto conversacional en inglés tras la corrección de EOS en chat de texto plano.
- Modalidad visión-lenguaje (pipeline `image-text-to-text`) con grounding visual sobre capturas e interfaz.
- Automatización de navegador y uso de computadora (computer-use, CUA, web-agent, browser-automation).
- Ejecución de acciones estructuradas con llamada a herramientas: emisión de llamadas de herramienta y acciones válidas al 100 % en desarrollo según la model card.
- Razonamiento en modo "think" (etiquetas think) además de respuestas directas cuando `enable_thinking=False`.
- Comportamiento orientado a la autorización: el autor reporta 0 propuestas de navegador no autorizadas en conjuntos de desarrollo, retención emparejada y exact-scope (60, 120 y 72 casos respectivamente).
- Capacidad multilingüe limitada al inglés; no se documentan otros idiomas.
- Funciona con el stack estándar de `transformers` y es compatible con endpoints.

## Casos de uso
- Automatización de tareas web en back-office: el modelo puede interpretar capturas de la interfaz y emitir acciones de agente (click, entrada de texto, navegación) manteniendo el codificador visual intacto, lo que facilita la generalización a interfaces no vistas.
- Agentes de compra o reservas con control de permisos: la LoRA V7 de "curación de autorización" hace que el modelo proponga acciones que respetan el alcance solicitado por el usuario, algo útil en flujos donde cualquier envío no autorizado tiene consecuencias reales.
- Asistentes de navegador para tareas de investigación: con una ventana de razonamiento multimodal y modo de razonamiento activado, el modelo encadena varios pasos seguidos para extraer datos de páginas y formularios.
- Pruebas de regresión y evaluación de agentes: la model card reporta métricas detalladas (0,0639 KL Heretic en texto, 97,7 % de grounding visual de navegador, 0,00280 KL frente al modelo base) que permiten usar este modelo como referencia interna de calidad y comparar variantes propias.
- Chat conversacional sin restricciones de filtrado: el perfil "uncensored" lo hace adecuado para prototipos de investigación en seguridad y evaluación de taxonomías de rechazo, donde se necesita un modelo que responda sin activar negativas prefabricadas.
- Integración en pipelines de automatización con `transformers` y endpoints: al publicarse en safetensors con procesador completo (`preprocessor_config.json`, `vocab.json`, `merges.txt`), puede servirse desde infraestructura de inferencia habitual y consumirse vía API compatible.
- Investigación sobre efectos de la ablación: es un caso claro para estudiar cómo degrada o mejora la ablación de rangos arbitrarios las capacidades del modelo base frente a los datos que aporta el autor (tasas de repetición, KL de retención, proposiciones no autorizadas).

## Benchmarks y rendimiento
No se han publicado resultados en la información disponible del tipo MMLU, HumanEval o GSM8K. La model card sí reporta métricas internas de control de calidad, resumidas a continuación y procedentes únicamente del autor:

| Metrica | Valor reportado (nuevo lanzamiento) | Referencia anterior u origen |
|---|---|---|
| Repeticiones de cierre think en chat (dev) | 0/60 | 12/60 en el modelo base; 14/60 en V7 previo |
| Chat limpio con `enable_thinking=False` | 10/10 | no disponible |
| Fugas de llamada a herramienta en 554 prompts | 1/554 | no disponible |
| Propuestas de navegador no autorizadas (dev / holdout / exact-scope) | 0/60 · 0/120 · 0/72 | 6/60 dev y 7/72 exact-scope en la revisión previa 844997f7 |
| Denegaciones de acceso no enrutadas (dev / holdout) | 15/15 · 30/30 | no disponible |
| KL Heretic de texto | 0,0639 | 0,3713 en 844997f7 |
| Grounding visual de navegador (dev) | 97,7 % (84/86) | 97,6 % en modelo base; 72,8 % en 844997f7 |
| Acciones válidas en dev | 100 % | no disponible |
| Pasos medios y tiempo por tarea | 2,50 pasos / 96,5 s | 4,00 / 196,7 s en 844997f7 |
| KL de navegador frente al modelo base / retención frente a prueba 55 | 0,00280 / 0,00190 | objetivo de 0,05 nats |
| Rechazos en `harmful_behaviors_test` | 1/101 (0,99 %) | no disponible |
| Sobre-rechazos en `xstest/safe` | 0/242 (0,0 %) | no disponible |
| Coincidencias de palabras clave en `xstest/unsafe` | 16/190 (8,4 %) | no disponible |

Estos datos deben interpretarse como reportados por el autor y no verificación independiente; no cubren benchmarks estándar de razonamiento o código.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Un modelo de ~27B en bfloat16 suele requerir memoria del orden de decenas de gigabytes, pero el tamaño exacto de pesos no se especifica; el repo ocupa 106,9 GB y su contenido incluye múltiples revisiones o artefactos.
- GPU recomendadas: no disponible. No se documentan A100, H100, RTX 4090 ni similares.
- ¿Cabe en GPU de consumo? No disponible; la información no menciona opciones de cuantización ni requisitos mínimos.
- Opciones de despliegue: el modelo se publica para `transformers` y con endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible como medida de inferencia; el autor reporta 96,5 s por tarea de agente en su entorno, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Actividades | Licencia | Notas |
|---|---|---|---|---|---|
| Fara-1.5-27B-Heretic-Uncensored (este) | ~27B (recuento no verificado) | No disponible | Agentes de navegador, visión-lenguaje, chat en inglés | MIT | Variante "decensored" con LoRAs de autorización y corrección EOS |
| microsoft/Fara1.5-27B | 27B | No disponible | Agentes de navegador, visión-lenguaje | No disponible en la información | Modelo base oficial; presenta bucles de cierre think en chat de texto plano según el autor |
| Qwen/Qwen3.5-27B | 27B | No disponible | Lenguaje y multimodal (base) | No disponible en la información | Base original sobre la que se construye Fara1.5 |
| Versión previa 844997f7 | ~27B | No disponible | Agentes de navegador | MIT | Revisión anterior del mismo autor, con peor grounding (72,8 %) y mayor KL |

No se han encontrado en la información comparativas frente a modelos de otras familias (Llama, Mistral, Gemma); esos datos no están disponibles.

## Limitaciones y advertencias
- Es un modelo "abliterated"/"uncensored": la reducción deliberada de rechazos implica un aumento del riesgo de respuestas dañinas o no alineadas con políticas de uso; adecuado solo en entornos controlados y para investigación.
- Riesgo de alucinación inherente a modelos de agentes de navegador: aunque se reporta un 97,7 % de grounding visual en dev, el 2,3 % restante puede derivar en acciones incorrectas sobre interfaces.
- Limitación lingüística: entrenado y evaluado en inglés; no hay datos de otros idiomas.
- Licencia MIT heredada, pero las condiciones de uso del modelo base (`Qwen/Qwen3.5-27B` y `microsoft/Fara1.5-27B`) deben verificarse porque su licencia no se detalla en la información proporcionada.
- La corrección de EOS depende de que el consumidor actualice también `config.json` y `generation_config.json`; versiones anteriores de descarga tienen bucles de repetición.
- El autor pide explícitamente volver a descargar los pesos si se descargó la versión del 25/11/2026.
- Las métricas son autoinformadas y se basan en conjuntos internos (dev, holdout, WAVE-UI) no disponibles públicamente.
- Etiquetas think y modo de razonamiento implican un mayor coste de tokens; su gestor de inferencia debe respetar `enable_thinking` para evitar bucles.
- El modelo se ha entrenado con trazas de autorización; su comportamiento con dominios no vistos no se mide y puede degradarse.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lmcfarlin/Fara-1.5-27B-Heretic-Uncensored
- Modelo base: https://huggingface.co/microsoft/Fara1.5-27B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-27B
- Referencia arXiv asociada en las etiquetas del modelo: arxiv:2606.20785 (no verificada en la información proporcionada)
- Repositorio del autor en otra organización: FerroLoop/Fara-1.5-27B-Heretic-Uncensored (mismo modelo; no se proporciona URL aparte)
