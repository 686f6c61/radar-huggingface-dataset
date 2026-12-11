# danieltombay/siliconshield-rtl-contract-1

## Resumen

SiliconShield-RTL Contract-1 es un modelo de decisión especializado en evaluación de seguridad de código RTL (Verilog y SystemVerilog) condicionada por especificación. Lo desarrolla el autor danieltombay y se distribuye bajo licencia Apache 2.0. El modelo recibe una región RTL junto con un requisito de seguridad en inglés y un conjunto de supuestos de ejecución explícitos, y devuelve una decisión estructurada entre tres etiquetas: `satisfies_requirement`, `violates_requirement` o `insufficient_context`.

El modelo resuelve un problema concreto de la verificación de hardware: priorizar qué regiones de un diseño merecen simulación, verificación formal o revisión manual, sin sacar los diseños sensibles de la máquina local. Se presenta como un especialista en guardas de seguridad (rutas de escritura protegidas por lock, controles de privilegio antes de actualizar registros, exenciones de reset) y no como un verificador general de RTL.

Arquitectura y tamaño: el checkpoint contiene 436.031.238 parámetros en safetensors (aproximadamente 436 millones), con un repositorio de 1,7 GB. Es un fine-tune de `convaiinnovations/laya`, una librería de agentes que combina un modelo de lenguaje con cabezas de clasificación por pregunta. La longitud de contexto no está publicada; el ejemplo de la model card usa `max_len=1536` para el estado y `head_max_len=256` para la cabeza de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tune de `convaiinnovations/laya` (modelo de lenguaje con cabezas de clasificación por pregunta, librería `laya`) |
| Parametros totales | 436.031.238 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso fija `max_len=1536` para el estado y `head_max_len=256` para la cabeza |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible; los requisitos de seguridad se expresan en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 1,7 GB |
| Modelo base | convaiinnovations/laya |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `convaiinnovations/laya`, una librería de agentes que carga un checkpoint y expone un método `predict_batch` sobre un contrato de preguntas (`question_contract.json`). Cada pregunta define instrucciones, criterios y orden de opciones; el modelo devuelve probabilidades por etiqueta, que se redondean a cuatro decimales. La decisión final es la etiqueta con mayor probabilidad. No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La model card describe el modelo como un especialista estrecho en guardas: rinde mejor cuando el requisito nombra un elemento de estado visible o una ruta de escritura y las guardas relevantes están presentes en el RTL, con supuestos que definen reset y muestreo con precisión. El entrenamiento se evaluó sobre poblaciones de desarrollo revisadas y disjuntas por familia (group-disjoint), con poblaciones selladas de calificación y test que, según el autor, nunca se abrieron. No se documentan innovaciones de decodificación ni mecanismos de atención alternativos.

## Capacidades

- Clasificación de seguridad de regiones RTL en tres clases: cumple, viola o contexto insuficiente.
- Evaluación condicionada por requisito: el mismo fragmento RTL puede recibir decisiones distintas según el requisito y los supuestos aportados.
- Razonamiento sobre guardas de seguridad: rutas de escritura con lock, controles de privilegio o autorización antes de actualizar registros, exención explícita de reset y tratamiento diferenciado de rutas normales y de depuración.
- Soporte de inferencia local: los diseños no salen del hardware del usuario.
- Procesamiento por lotes (`predict_batch` con `batch_size` configurable).
- Integración con la familia SiliconShield: se combina con Contract-2 (FIFO, contadores, arbitraje) mediante un router que consulta cada modelo en su ámbito cualificado.
- No cubre razonamiento a nivel de IP completa, SoC, FSM, dominios de reloj, protocolos de bus, criptografía ni interfaces de firmware.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Triaje de revisión de seguridad en RTL: dado un fragmento de Verilog o SystemVerilog y un requisito de seguridad, el modelo prioriza qué regiones revisar primero, reduciendo el espacio de búsqueda antes de lanzar simulación o verificación formal.
- Verificación de rutas de escritura privilegiada: comprueba si una escritura a registro está protegida por una guarda de privilegio o autorización antes de la actualización, un patrón en el que el modelo rinde especialmente bien según la model card.
- Detección de escrituras de depuración sin guarda: evalúa si las rutas de debug respetan las mismas restricciones que las rutas normales, con la advertencia de que puede devolver "cumple" con alta confianza si solo se ha comprobado una ruta correcta.
- Análisis de seguridad con datos que no pueden salir de la organización: al ejecutarse en local, es adecuado para diseños propietarios donde no se permite enviar código a servicios en la nube.
- Filtrado previo en pipelines de CI de hardware: integrado como paso de clasificación que marca regiones candidatas a revisión humana o a verificación formal adicional, sin sustituir estas comprobaciones.
- Evaluación de exenciones de reset: comprueba si una región exime explícitamente del requisito de retención durante reset, un patrón que la model card cita entre sus fortalezas.
- Enrutado por ámbito con Contract-2: en un flujo SiliconShield, Contract-1 atiende guardas y Contract-2 atiende FIFO, contadores y arbitraje; el router consulta cada modelo en su ámbito y marca el resto como evidencia insuficiente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre poblaciones de desarrollo revisadas:

| Metrica | Contract-1 |
|---|---:|
| Decisiones completamente especificadas | 191 de 192 (99,48 %) |
| Casos que cumplen | 96 de 96 (100 %) |
| Casos que violan | 95 de 96 (98,96 %) |
| Falsos "seguros" | 0 de 96 |
| Exactitud completa de tres vías | 257 de 288 (89,24 %) |
| Calificación contrapesada | 249 de 288 (86,46 %), 0 falsos "seguros" sobre 96 violaciones |
| Evaluación con requisitos reformulados | 330 de 756 (43,65 %), 25 falsos "seguros" |
| Retención amplia | 3682 de 4095 |

Comparativa pública en el SiliconShield RTL benchmark (5.589 filas, 11 áreas), con el prompt fijado:

| Area | Contract-1 | Contract-2 |
|---|---:|---:|
| fifo | 36/108 | 97/108 |
| counter | 41/108 | 92/108 |
| arbitration | 14/18 | 14/18 |
| interrupt-wake | 158/234 | 145/234 |
| input-filter | 91/162 | 94/162 |
| ot-access-control | 108/108 | 77/108 |
| local-safety-cwe | 2601/2610 | 933/2610 |
| transfer-pairs | 606/621 | 275/621 |
| write-paths | 179/432 | 244/432 |
| guard-semantics | 171/432 | 268/432 |
| requirement-clarity | 346/756 | 271/756 |
| Total | 4351/5589 | 2510/5589 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 436 millones de parámetros, en fp16 el peso ocupa aproximadamente 0,87 GB; a eso hay que sumar la memoria del runtime de `laya` y del estado de entrada (hasta 1536 tokens por ejemplo), pero no se publican cifras medidas.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPU de consumo, pero la información no especifica modelos concretos ni requisitos mínimos.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del checkpoint (1,7 GB de repositorio), aunque no se confirma en la información disponible.
- Opciones de despliegue: la vía documentada es la librería `laya` (`from laya.agent import load` y `agent.predict_batch`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo usa `batch_size=16` y `sort_by_length=False`, pero no se publican medidas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliconShield-RTL Contract-1 | 436 M | no disponible | Guardas de seguridad en RTL | Apache 2.0 | Hugging Face |
| SiliconShield-RTL Contract-2 | no disponible | no disponible | FIFO, contadores y arbitraje | no disponible | Hugging Face (`debjyotikm/siliconshield-rtl-contract-2`) |
| Modelos generales de análisis de código | no disponible | no disponible | Revisión de código software | variable | no disponible |

La comparación directa con modelos generalistas de análisis de código no está documentada en la información proporcionada, y los dos modelos SiliconShield son complementarios más que alternativas: Contract-1 cubre guardas y Contract-2 cubre comportamiento temporal. En el benchmark compartido, Contract-1 obtiene 4351/5589 y Contract-2 2510/5589, con perfiles de área muy distintos.

## Limitaciones y advertencias

- Especialista estrecho en guardas: FIFO, contadores y arbitraje quedan fuera de su ámbito; esos ámbitos deben enrutarse a Contract-2.
- Puede pasar por alto violaciones en rutas múltiples: la model card documenta un caso de escritura de depuración sin guarda de privilegio devuelto como "cumple" con 99,74 % de confianza. Una ruta correcta no prueba que se hayan comprobado todas.
- Fragilidad ante reformulaciones: la evaluación con requisitos y contexto reformulados cae a 330/756 con 25 falsos "seguros".
- Errores sobreconfiados: las respuestas incorrectas suelen llevar puntuaciones muy altas; las probabilidades no son estimaciones de riesgo calibradas.
- Ámbito de fragmento pequeño: evalúa regiones RTL acotadas contra un requisito cada vez; no razona sobre IP completa, SoC, FSM, dominios de reloj, protocolos de bus, criptografía ni interfaces de firmware.
- La decisión del modelo por sí sola no demuestra la violación ni acepta la reparación: el flujo SiliconShield combina la evaluación del modelo, comprobaciones ejecutables, una propuesta de reparación y verificación posterior al parche.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modo de fallo documentado es la sobreconfianza en clasificaciones erróneas.
- Uso comercial: permitido por la licencia Apache 2.0, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danieltombay/siliconshield-rtl-contract-1
- Modelo complementario Contract-2: https://huggingface.co/debjyotikm/siliconshield-rtl-contract-2
- Dataset de benchmark SiliconShield RTL: https://huggingface.co/datasets/debjyotikm/siliconshield-rtl-benchmark
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio SiliconShield (reproducción del benchmark): no disponible como URL en la información proporcionada
