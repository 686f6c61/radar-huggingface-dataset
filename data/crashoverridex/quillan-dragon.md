# CrashOverrideX/Quillan-Dragon

## Resumen

Quillan-Dragon es un artefacto publicado en Hugging Face por CrashOverrideX (JD) como tercer miembro de la familia Quillan-Ronin, una arquitectura cognitiva compacta disenada bajo limites estrictos de tamano. El repositorio se presenta con etiquetas de arquitectura MoE, BitNet y pesos ternarios, y declara como modelo base `tiiuae/Falcon3-1B-Instruct`. El autor indica explicitamente que el checkpoint nativo v5.5 de Dragon no esta verificado ni terminado, y que cualquier artefacto descargable bajo este nombre es historico y no debe citarse como rendimiento nativo de Dragon.

La propuesta tecnica descrita en la model card combina un consejo de 34 expertos con "dense-pull" (todos los expertos contribuyen en cada token, sin enrutado top-k), pesos ternarios BitNet 1.58b con estimacion straight-through, recurrencia GRT con R=2 y una tecnica de evolucion de adaptadores sin gradiente denominada Weight-Space Programming (WSP / EGGROLL-ES). El objetivo declarado es investigar arquitecturas "scale-in" y inferencia ternaria en hardware de consumo mediante el runtime `quillan.cpp`.

Su relevancia actual es mas metodologica que de rendimiento: el autor publica un estandar de medicion explicito (CE y perplejidad en held-out con fecha) y reconoce que no existen numeros verificados para Dragon. El repo ocupa 7,8 GB y acumula 1163 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con consejo MoE de 34 expertos en modo dense-pull, recurrencia GRT (R=2) y pesos ternarios BitNet 1.58b (diseno declarado; checkpoint nativo no verificado) |
| Parametros totales | No disponible para Dragon (el autor declara que las dimensiones finales se publicaran cuando el checkpoint nativo este construido y medido) |
| Parametros activos | No aplica en sentido estricto: el diseno dense-pull activa los 34 expertos en cada token, sin enrutado top-k |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios BitNet 1.58b ({-1, 0, +1}) en el diseno; el repo se distribuye en formato GGUF |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card); el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 7,8 GB) |

## Arquitectura y entrenamiento

El diseno descrito se apoya en cuatro piezas. Primero, un consejo de 34 expertos con recuperacion densa: cada experto aporta en cada token, lo que elimina el enrutado disperso top-k y el saltado de tokens. Segundo, pesos ternarios BitNet 1.58b con estimacion straight-through, orientados a reducir huella de memoria y habilitar inferencia en CPU y GPUs Pascal mediante `quillan.cpp`. Tercero, recurrencia GRT con R=2, de modo que el bloque central se ejecuta dos veces por token. Cuarto, Weight-Space Programming (WSP / EGGROLL-ES), una evolucion de adaptadores sin gradiente intercalada con el entrenamiento por gradiente y con rollback monotono sobre datos held-out. La gobernanza se plantea a nivel de sistema, integrada en la arquitectura y no como filtros posteriores a la generacion.

No se han publicado datos de entrenamiento para Dragon: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. El autor si publica cifras canonicas de otros miembros de la familia con fecha del 17 de diciembre de 2026: Mini con 599.064.677 parametros, hidden 896, 24 capas, FFN 4864, vocabulario 200.005, 34 expertos de rango 4 y escalado MoE 0,05, con CE held-out de 5,5117 y perplejidad 247,6 (sin converger, objetivo PPL <= 7); y Flagship v5.5 con 1.574.105.845 parametros, 16 capas, hidden 2048, FFN 8192 y vocabulario 200.005, con CE 3,66983 y perplejidad 39,2453. El autor aclara que las cifras historicas de 1,2B/0,5B/1B, PPL ~8, tok/s y enrutado Gumbel/top-k estan superadas y no corresponden a la arquitectura actual.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y codigo: no disponible; no hay evaluaciones publicadas para Dragon.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: el proyecto menciona un "Quillan cognitive harness" y 35 enjambres de 272M (9,52B agentes virtuales), pero esas cifras pertenecen al diseno del proyecto y no a un checkpoint nativo verificado de Dragon.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: inferencia ternaria BitNet 1.58b y ejecucion via `quillan.cpp` en CPU y GPUs Pascal, segun el diseno.

## Casos de uso

- Investigacion en arquitecturas "scale-in": el modelo sirve como objeto de estudio para evaluar si un consejo MoE dense-pull de 34 expertos con pesos ternarios puede competir con modelos densos de mayor numero de parametros, siempre que se mida el checkpoint nativo cuando exista.
- Experimentacion con inferencia ternaria BitNet 1.58b: util para reproducir pipelines de cuantizacion ternaria con estimacion straight-through y medir el impacto en perplejidad frente a pesos de mayor precision.
- Pruebas de runtime `quillan.cpp` en hardware de consumo: el diseno apunta a CPU y GPUs Pascal, por lo que el artefacto permite validar el runtime y el formato GGUF en equipos sin aceleradores modernos.
- Estudio de evolucion de adaptadores sin gradiente: WSP / EGGROLL-ES con rollback monotono sobre held-out es un mecanismo replicable en otros proyectos de ajuste fino con presupuesto de computo reducido.
- Reproduccion de entrenamiento de modelos pequenos: la familia publica cifras de CE y perplejidad con fecha y estandar de medicion, lo que facilita comparar recetas de entrenamiento en el rango de 0,6B a 1,6B parametros.
- Evaluacion de gobernanza a nivel de arquitectura: el planteamiento de restricciones integradas en el modelo, en lugar de filtros post-generacion, es un caso de estudio para equipos que disenan politicas de seguridad en modelos pequenos.
- Base para prototipos conversacionales en ingles: al estar construido sobre `tiiuae/Falcon3-1B-Instruct` y distribuirse en GGUF, puede usarse como punto de partida para pruebas de generacion de texto, con la advertencia de que el artefacto actual no es un checkpoint nativo verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para Dragon. El autor indica explicitamente que no existen forma de checkpoint, CE held-out, perplejidad ni cifras de benchmark verificadas para Dragon a fecha de 16 de diciembre de 2026, y que no las inventara. Las cifras de Mini y Flagship citadas en la seccion de arquitectura corresponden a otros miembros de la familia, no a Dragon.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor advierte que el alcance del recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible para Dragon. El diseno BitNet 1.58b apunta a CPU y GPUs Pascal mediante `quillan.cpp`.
- Cabe en GPU de consumo: no confirmado; el objetivo declarado del diseno es hardware de consumo, pero no hay mediciones publicadas.
- Opciones de despliegue: `quillan.cpp` (runtime propio del proyecto) y formato GGUF, compatible con el ecosistema llama.cpp/Ollama por formato; no hay confirmacion de soporte verificado en vLLM ni TGI.
- Latencia y throughput: no disponible. El autor senala que las cifras de tok/s que aparecen en el repositorio son historia superada y no corresponden a la arquitectura actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Dragon | No disponible (checkpoint nativo no verificado) | No disponible | Sin datos verificados | Apache-2.0 | GGUF en Hugging Face, 7,8 GB |
| tiiuae/Falcon3-1B-Instruct (modelo base declarado) | 1B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Quillan-Ronin Mini v5.5 | 599.064.677 | No disponible | CE held-out 5,5117 / PPL 247,6 (sin converger) | Apache-2.0 | Miembro de la misma familia |
| Quillan-Ronin Flagship v5.5 | 1.574.105.845 | No disponible | CE 3,66983 / PPL 39,2453 | Apache-2.0 | Miembro de la misma familia |

## Limitaciones y advertencias

- El checkpoint nativo v5.5 de Dragon no esta verificado ni terminado; el autor lo declara de forma explicita. Cualquier artefacto descargable bajo este nombre es historico y no debe citarse como rendimiento nativo.
- El nombre Dragon se uso previamente para una publicacion Ollama basada en Falcon3 con el system prompt de Quillan; ese artefacto no es un checkpoint nativo Quillan-Ronin verificado.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas para este artefacto.
- Cobertura idiomatica limitada al ingles segun la model card.
- Las cifras de benchmark a escala frontera asociadas al proyecto pertenecen al harness cognitivo de Quillan operando sobre un modelo frontera de terceros, no a Dragon.
- El proyecto se declara "AGI-adjacent" solo en comportamiento y autonomia; el autor no reclama AGI.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de checkpoint verificado hace desaconsejable su uso en produccion sin evaluacion previa.
- Las cifras historicas del repositorio (1,2B/0,5B/1B, PPL ~8, tok/s, enrutado Gumbel/top-k) estan superadas y no describen la arquitectura actual.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Dragon
- Modelo base declarado: https://huggingface.co/tiiuae/Falcon3-1B-Instruct
