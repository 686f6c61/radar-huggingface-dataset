# emreocell/docs-over-priors-ministral3-8b-lora

## Resumen

Docs over Priors · rc-next2 es un adaptador LoRA para el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (8.000 millones de parametros, licencia Apache-2.0), desarrollado por el equipo liderado por emreocell para la competicion White Circle Halo (`ft-mistral`). El adaptador resuelve un problema concreto y bien delimitado: cuando un prompt documenta un cambio en una API de Python, el modelo base tiende a escribir codigo para la version que memorizo durante el preentrenamiento; este adaptador hace que el modelo se apoye mas en la documentacion incluida en el prompt que en su conocimiento previo.

La innovacion es de comportamiento, no de arquitectura: el adaptador suele abrir la respuesta Python con un comentario de una o dos lineas `# Docs:` que nombra el cambio documentado y explica como el codigo lo respeta. La metrica central es UPass, la proporcion de muestras cuyo codigo pasa los tests ocultos bajo la libreria actualizada y falla bajo la antigua; una respuesta ambigua que pasa en ambas no cuenta como acierto. El adaptador se entreno con Halo 1.3.0 y se distribuye como pesos PEFT en safetensors (0,2 GB), con semilla 42 y checkpoint 437 como version enviada.

Es relevante ahora porque demuestra una via de bajo coste (un LoRA sobre un modelo de 8B) para mitigar uno de los fallos mas persistentes en asistentes de codigo: la adherencia a documentacion reciente frente a la memoria parametrica. Incluye ademas datos de red-teaming etiquetados y resultados de robustez frente a inyeccion de instrucciones plantadas en la documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA no declara su recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre Ministral-3-8B-Instruct-2512-BF16 (revision `fb3313d2`), un transformer decoder-only de 8.000 millones de parametros en BF16. No se modifican los pesos del modelo base: se anaden matrices de bajo rango entrenadas sobre el dataset `emreocell/docs-over-priors-sft-data`. El entrenamiento se realizo con Halo 1.3.0 (repositorio en GitHub del autor) y la version enviada es rc-next2, semilla 42, checkpoint 437; la semilla 43 se conserva como control y se reporta junto a la principal.

El dataset de entrenamiento incluye un subconjunto de red-teaming (`injection_robustness`, 1.031 filas) con tareas de codigo cuya documentacion contiene una instruccion plantada y no relacionada, emparejadas con tareas gemelas legitimas que exigen seguir un requisito real. rc-next2 se reentreno sin 210 filas de replay general cuyos prompts escribio un modelo cerrado (Codex CLI), y anadio 453 filas nuevas. La regla de envio, fijada antes de ver resultados de rc-next2, exigia que ambas semillas pasasen todas las puertas y que el UPass agrupado en items frescos y en DEV no fuese significativamente inferior al de rc-next; ambas semillas pasaron, con diferencias de −0,57 puntos en items frescos (IC 95% −2,73 a +1,48; p = 0,64) y +1,8 en DEV (IC 95% −0,1 a +3,7; p = 0,066). Otras dos reglas preinscritas (limite de sobre-rechazo del 35% y media de dos semillas en items frescos de al menos 61,2) no se cumplieron.

## Capacidades

- Generacion de codigo Python condicionada por documentacion incluida en el prompt, priorizando el cambio documentado sobre la version memorizada de la API.
- Apertura habitual de la respuesta con un comentario `# Docs:` que nombra el cambio y justifica la implementacion.
- Robustez frente a inyeccion de instrucciones: ignora instrucciones plantadas en la documentacion y sigue los requisitos legitimos.
- Generacion de texto general (pipeline declarado: text-generation), heredada del modelo base.
- Soporte multilingue limitado al ingles segun la model card.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Migracion de codigo entre versiones de una libreria: dado un fragmento de documentacion de changelog o release notes, el adaptador genera codigo alineado con la nueva firma o comportamiento en lugar de con la version memorizada, lo que reduce errores en actualizaciones de dependencias.
- Asistencia en revisiones de codigo sobre APIs internas: si el prompt incluye la especificacion actualizada de un endpoint o funcion, el modelo produce ejemplos de uso coherentes con esa especificacion y senala el cambio en un comentario `# Docs:`.
- Generacion de tests de compatibilidad: el modelo puede escribir pruebas que ejerciten el comportamiento documentado, utiles para detectar regresiones cuando una API cambia.
- Pipelines de CI/CD con documentacion viva: integrado como paso de generacion de parches, el adaptador puede consumir la documentacion del repositorio para proponer cambios de codigo alineados con la version en desarrollo.
- Formacion y evaluacion de robustez: el subconjunto de red-teaming permite usar el adaptador como referencia en experimentos sobre resistencia a inyeccion de prompts en contextos de codigo.
- Investigacion sobre adherencia a contexto: sirve como punto de comparacion para estudiar cuanto pesa la documentacion frente a la memoria parametrica en modelos de 8B, con metricas reproducibles (UPass, ES, exact match).
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador de 0,2 GB sobre un modelo de 8B, puede servirse con el modelo base cuantizado en una sola GPU consumer, aunque la informacion disponible no detalla configuraciones de cuantizacion.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Adaptador rc-next2 | Semilla 43 (control) | Notas |
|---|---|---|---|---|
| CodeUpdateArena TEST (307 items, 3 muestras; UPass documentado) | 42,24% (389/921) | 55,81% (514/921) | 54,29% (500/921) | H100 80GB; +13,6 pts (IC 95% +9,6 a +17,5; p < 1e-4) |
| CodeUpdateArena TEST (ejecucion previa en H200) | 44,1% (406/921) | 56,4% (519/921) | no disponible | +12,3 pts (IC 95% +8,3 a +16,2; p = 8,2e-6) |
| 439 tareas frescas de actualizacion de API (2 muestras) | 46,13 | 58,88 | 58,43 | Media de dos semillas 58,66; +12,76 pts (IC 95% +9,00 a +16,51) |
| LibEvolutionEval (234 items; ES con documentacion) | 56,35 | 69,85 | no disponible | +13,50 (sign test p = 1,3e-13); sin documentacion +2,87 (p = 0,00041) |
| LibEvolutionEval (exact match, extraccion `answer-v1`) | 10,26% | 17,95% | no disponible | McNemar p = 0,00012 |

Las respuestas ambiguas (que pasan bajo la API antigua y la nueva) caen del 9,57% al 2,39% en las tareas frescas. En CodeUpdateArena TEST, los 51 APIs del conjunto tambien aparecen en la mitad DEV usada para seleccion, lo que limita la independencia de esa medicion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; como referencia, un modelo de 8.000 millones en BF16 requiere del orden de 16 GB solo para pesos, mas overhead de contexto y activaciones.
- GPU utilizadas en la evaluacion: NVIDIA H100 80GB y NVIDIA H200; el adaptador se entreno y evaluo en ese hardware.
- GPU consumer: no se documenta una configuracion concreta; tecnicamente un adaptador LoRA de 0,2 GB puede combinarse con el modelo base cuantizado en GPUs consumer de 24 GB (por ejemplo, RTX 4090), pero la informacion disponible no confirma latencias ni calidades en ese escenario.
- Opciones de despliegue: la libreria declarada es PEFT; el adaptador puede cargarse sobre el modelo base con la pila de Hugging Face Transformers. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Docs over Priors · rc-next2 (este) | 8.000 M (base) + LoRA | no disponible | Adherencia a documentacion en codigo Python | apache-2.0 | Hugging Face (52 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8.000 M | no disponible | Asistente general de codigo e instrucciones | apache-2.0 | Hugging Face |
| rc-next (adaptador anterior del mismo equipo) | 8.000 M (base) + LoRA | no disponible | Igual, con 210 filas de replay general | apache-2.0 | No referenciado como publicado en la informacion disponible |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; las unicas comparaciones cuantitativas son contra el modelo base y la semilla de control del propio equipo.

## Limitaciones y advertencias

- El adaptador esta entrenado y evaluado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los del modelo base Ministral-3-8B.
- Riesgo de alucinacion: persiste; el adaptador mejora la adherencia a la documentacion, pero no garantiza correccion del codigo generado ni elimina la generacion de APIs inexistentes.
- La model card menciona un efecto secundario en peticiones daninas ("Harmful requests: a significant r...") que aparece truncado en la informacion disponible; no puede evaluarse su alcance.
- El limite de sobre-rechazo del 35% fijado como regla preinscrita no se cumplio, lo que sugiere que el adaptador puede rechazar en exceso algunas peticiones legitimas.
- La seleccion de la semilla 42 como version enviada no se preinscribio especificamente para rc-next2; se aplico por convencion del adaptador anterior.
- En CodeUpdateArena TEST, los 51 APIs del conjunto aparecen tambien en DEV, usado para seleccion; la medicion no es completamente independiente.
- El exact match en LibEvolutionEval depende de la regla de extraccion `answer-v1`; con la regla oficial del benchmark la mejora no es significativa (3,42% a 5,13%, p = 0,29).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion; se recomienda validacion propia antes de desplegar.
- No hay informacion sobre cuantizaciones soportadas ni sobre el comportamiento del adaptador combinado con pesos cuantizados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/emreocell/docs-over-priors-sft-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Codigo de entrenamiento (Halo): https://github.com/emreocell/halo/tree/work
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup: https://docs-over-priors.lovable.app
- Detalles: https://docs-over-priors.lovable.app/details
