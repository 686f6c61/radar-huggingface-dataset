# AgitByte/rg-osc-patches

## Resumen

RG-OSC Certified `.rgpatch` Artifacts no es un modelo de lenguaje en sentido estricto, sino una coleccion de parches de pesos (weight patches) compilados por la herramienta RG-OSC (Reasoning-Guided Orthogonal Subspace Compilation), publicada por el usuario AgitByte. Cada parche modifica un porcentaje muy pequeno de los tensores del modelo base (entre el 0,246% y el 0,292% por parche, con acumulados de hasta el 1,455% en las pilas completas) y se distribuye junto a un manifiesto con hashes SHA-256 y un certificado de auditoria de regresion determinista.

El repositorio contiene pilas de parches para tres modelos base distintos: Qwen/Qwen3.5-4B (dos variantes, `pure-0kl` y `chatkl-4p`) y microsoft/Phi-4-mini-instruct. El objetivo declarado es la adaptacion modular y reversible de modelos mediante parches de bajo rango que preservan el comportamiento original (bit-exact) y permiten aplicar o revertir ajustes de politica, transformacion de esquemas, razonamiento matematico estricto, tool calling y guardas de abstencion sin reentrenar el modelo completo.

La relevancia de esta publicacion es metodologica: propone un flujo de aprendizaje continuo basado en parches certificados con metricas de regresion (dPPL, dGSM8K, dIFEval y "bleed") en lugar de fine-tuning convencional. No obstante, el propio autor marca la mayoria de los parches como REJECTED, y solo unos pocos aparecen como CERTIFIED, lo que indica que el artefacto es experimental y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (parches de pesos sobre modelos base transformer) |
| Parametros totales | No disponible (depende del modelo base: Qwen3.5-4B o Phi-4-mini-instruct) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`patch.safetensors`), mas `manifest.json` y `certificate.json` |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura propia: son parches de pesos esparcidos (sparse tensor records) que se aplican sobre los tensores de un modelo base. La herramienta RG-OSC compila estos parches mediante "Reasoning-Guided Orthogonal Subspace Compilation", una tecnica que, segun la model card, genera modificaciones de bajo rango orientadas a objetivos concretos (override de politica, transformacion de esquema, GSM8K estricto, tool calling estricto, guarda de abstencion). Cada parche se acompania de un manifiesto con hashes SHA-256 del modelo base y del parche resultante, lo que permite verificar la integridad y la reversibilidad bit-exact.

El proceso de "entrenamiento" no se detalla en la informacion disponible: no se especifican tokens, composicion del dataset, ni si hay RLHF o DPO. Lo que si se documenta es el mecanismo de evaluacion: cada parche se audita con un "deterministic zero-ML regression audit" que mide el cambio en perplejidad (dPPL), en GSM8K (dGSM8K), en IFEval (dIFEval) y un indicador de "bleed" (numero de tareas colaterales afectadas). Los resultados muestran que la mayoria de los pasos degradan GSM8K (hasta -9,4pp en un caso) y solo algunos se certifican.

## Capacidades

- Aplicacion modular de ajustes de comportamiento sobre modelos base Qwen3.5-4B y Phi-4-mini-instruct.
- Parches especificos para: override de politica, transformacion de esquema, razonamiento GSM8K estricto, tool calling estricto y guarda de abstencion.
- Reversibilidad bit-exact: cada parche incluye hashes SHA-256 del estado anterior y posterior.
- Verificacion de integridad mediante `manifest.json` y auditoria de regresion mediante `certificate.json`.
- Composicion en pilas (stacks) de hasta cinco parches con porcentaje de modificacion acumulado documentado.
- No se documentan capacidades de generacion, vision, audio ni multilingues propias; estas dependen integramente del modelo base.

## Casos de uso

- Investigacion en aprendizaje continuo: aplicar y revertir parches sobre Qwen3.5-4B para estudiar como afecta cada modificacion de bajo rango a metricas como GSM8K o IFEval, con trazabilidad por hash.
- Auditoria de cambios de comportamiento: usar `certificate.json` para verificar que un parche no introduce regresiones en tareas colaterales antes de desplegarlo en un pipeline.
- Prototipado de guardas de abstencion: el parche `rg_osc_pure_step5_abstention_guard` (CERTIFIED) permite experimentar con politicas de rechazo de respuesta sin reentrenar el modelo base.
- Ajuste de tool calling en Phi-4-mini-instruct: la pila `phi-4-mini-instruct-chatkl` incluye un parche de tool calling estricto certificado con dGSM8K de +0,0pp y dIFEval de -3,1pp.
- Reproducibilidad de experimentos: los hashes SHA-256 permiten reconstruir exactamente el estado de un modelo en cada paso de una pila de parches, util para publicaciones y revisiones por pares.
- Formacion y docencia: ilustrar tecnicas de weight patching y evaluacion de regresion determinista con artefactos pequenos (aproximadamente 124-134 MB por parche) que no requieren GPU de gran capacidad.

## Benchmarks y rendimiento

Los datos disponibles son las metricas de regresion por parche, no benchmarks absolutos del modelo base. Se presentan a continuacion los resultados de las pilas certificadas y rechazadas segun la model card.

| Pila | Parche | dPPL | dGSM8K | dIFEval | Bleed | Estado |
|---|---|---:|---:|---:|---:|---|
| qwen3.5-4b-pure-0kl | step1_policy_override | +0,051 | -3,1pp | +0,0pp | 0 | REJECTED |
| qwen3.5-4b-pure-0kl | step2_schema_transform | +0,181 | -1,6pp | -3,1pp | 1 | REJECTED |
| qwen3.5-4b-pure-0kl | step3_gsm8k_strict | +0,175 | -4,7pp | +0,0pp | 0 | REJECTED |
| qwen3.5-4b-pure-0kl | step4_tool_call_strict | +0,159 | -9,4pp | +0,0pp | 0 | REJECTED |
| qwen3.5-4b-pure-0kl | step5_abstention_guard | +0,163 | +0,0pp | +0,0pp | 0 | CERTIFIED |
| qwen3.5-4b-chatkl-4p | step1_policy_override | +0,056 | -3,1pp | +0,0pp | 0 | REJECTED |
| qwen3.5-4b-chatkl-4p | step2_schema_transform | +0,189 | -1,6pp | -3,1pp | 1 | REJECTED |
| qwen3.5-4b-chatkl-4p | step3_gsm8k_strict | +0,195 | -3,1pp | +0,0pp | 0 | REJECTED |
| qwen3.5-4b-chatkl-4p | step4_tool_call_strict | +0,178 | +0,0pp | +0,0pp | 0 | CERTIFIED |
| phi-4-mini-instruct-chatkl | step1_policy_override | +0,056 | -1,6pp | +3,1pp | 0 | CERTIFIED |
| phi-4-mini-instruct-chatkl | step2_schema_transform | +0,181 | +0,0pp | +0,0pp | 0 | CERTIFIED |
| phi-4-mini-instruct-chatkl | step3_gsm8k_strict | +0,376 | +1,6pp | +0,0pp | 0 | CERTIFIED |
| phi-4-mini-instruct-chatkl | step4_tool_call_strict | +0,409 | +0,0pp | -3,1pp | 0 | CERTIFIED |
| phi-4-mini-instruct-chatkl | step5_abstention_guard | +0,500 | -1,6pp | +0,0pp | 0 | REJECTED |

No se han publicado resultados absolutos de MMLU, HumanEval u otros benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base (Qwen3.5-4B o Phi-4-mini-instruct); los parches en si ocupan entre 123,9 MB y 134,4 MB cada uno, por lo que el coste adicional de memoria es minimo.
- GPU recomendadas: para Qwen3.5-4B en FP16 se estiman aproximadamente 8-9 GB de VRAM; para Phi-4-mini-instruct, un rango similar. Cabe en RTX 4090, RTX 3090, A100 y H100.
- Cabe en GPU de consumo: si, siempre que el modelo base quepa; un modelo de 4B en cuantizacion de 4 bits ocupa aproximadamente 2,5-3 GB.
- Opciones de despliegue: la herramienta RG-OSC se instala via `pip install git+https://github.com/UfukCetinkaya11/rg-osc.git`; los parches se aplican sobre el modelo base y este puede servirse con vLLM, llama.cpp, Ollama o TGI una vez parcheado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada artefactos comparables de weight patching certificado con las mismas caracteristicas (reversibilidad bit-exact, auditoria de regresion determinista y pilas composicionales). Los modelos base subyacentes (Qwen3.5-4B y Phi-4-mini-instruct) son alternativas de inferencia, pero no equivalentes funcionales del artefacto.

## Limitaciones y advertencias

- La mayoria de los parches publicados estan marcados como REJECTED por el propio autor (9 de 14 en la tabla), lo que indica que no superan la auditoria de regresion.
- Varios parches degradan GSM8K de forma significativa (hasta -9,4pp en `qwen3.5-4b-pure-0kl/step4_tool_call_strict`).
- El parche `qwen3.5-4b-pure-0kl/step2_schema_transform` presenta bleed=1, es decir, afecta a una tarea colateral no objetivo.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones idiomaticas del artefacto; estas dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto es experimental y no se recomienda su uso en produccion sin una validacion independiente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se especifican requisitos de version de PyTorch, compatibilidad con cuantizaciones ni procedimiento de merge con modelos ya cuantizados.
- La fecha de creacion (2026-12-09) es posterior a la fecha actual de referencia habitual, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AgitByte/rg-osc-patches
- Repositorio GitHub de RG-OSC: https://github.com/UfukCetinkaya11/rg-osc
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
