# cooler8/gpt-oss-120b-yejintuning17

## Resumen
`cooler8/gpt-oss-120b-yejintuning17` es un ajuste fino de razonamiento e instrucciones en coreano del modelo abierto `openai/gpt-oss-120b`, desarrollado por el usuario `cooler8` y publicado el 29 de diciembre de 2026 en Hugging Face. El modelo base es un mixture-of-experts de 116,8 mil millones de parametros totales con 5,1 mil millones activos, 36 capas y 128 expertos MoE, distribuido en 15 shards nativos MXFP4 (`~60,77 GiB`).

El ajuste se orienta a tareas de razonamiento y seguimiento de instrucciones en coreano e ingles mediante RLVR (reinforcement learning with verifiable rewards) y destilados de profesores autorizados. La version `yejintuning17` introduce una segunda ronda de SAPO RLVR on-policy con proteccion de capas inferiores (`L16..L35`), preservando las capas `L0..L15` del modelo `yejintuning16` y repackando los pesos en una unica pasada MXFP4 desde `openai/gpt-oss-120b`.

El interes tecnico del modelo reside en su metodologia de entrenamiento: enrutadores MoE congelados (`router_scale = 0.00`), actualizacion selectiva por capas, descontaminacion verificada (0/1.170.030 coincidencias de 13-gramas) y compliance de formato harmony del 98,29 % en KoBALT-700. La licencia Apache-2.0 y su base abierta lo hacen directamente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 36 capas, 128 expertos MoE |
| Parametros totales | 116,8 mil millones |
| Parametros activos | 5,1 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (15 shards), 8-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MXFP4) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del `openai/gpt-oss-120b`: 36 capas, 128 expertos y 5,1B parametros activos sobre 116,8B totales, con cuantizacion MXFP4 nativa. El ajuste `yejintuning17` se construye sobre `yejintuning16`, que a su vez integra `M7` (29.819 trazas verificadas en coreano de profesores Apache-2.0/MIT) y tres pilares RLVR ortogonales: `G78-R` (CISPO-GSPO con forking-token), `G79` (CISPO con amortiguacion POPO) y `G85` (SAPO por token de primera ronda). Los 36 enrutadores MoE permanecen estrictamente congelados.

La innovacion de la ronda 2 es un adaptador SAPO (Soft Adaptive Policy Optimization) per-token entrenado sobre rollouts on-policy fresh (`tau_pos = 1.2`, `tau_neg = 2.2`, `r = 24`, `alpha = 64`), anclado con un lock Reference-KL cuadrado por buckets RECAP. Los ablations diagnosticos mostraron que actualizar todas las capas mejora el razonamiento y el seguimiento de instrucciones en capas superiores pero degrada la representacion de conocimiento en capas inferiores; por ello el update se restringe a `L16..L35` (`w = 0.85`), dejando `L0..L15` identicas a `yejintuning16`. El repacking se hace en una sola pasada MXFP4 desde el modelo base, evitando doble cuantizacion. El `chat_template.jinja` fija `reasoning_effort = "medium"`.

## Capacidades
- Generacion de texto, razonamiento multi-paso y seguimiento de instrucciones en coreano e ingles.
- Razonamiento verificado sobre dominios STEM, matematicas y tareas de restricciones multiples (`IFEval-Ko`, `Ko-MuSR`, `Hard-STEM-500`).
- Compliance de formato harmony, con telemetria de canales finales registrada (`final_rate = 0.9829` en KoBALT-700).
- Capacidad de continuacion de conversacion multi-turno.
- Razonamiento simulado con etiquetas think (el template fija effort medium; no se menciona tool calling explicito en la model card).
- Soporte de evaluacion en el leaderboard K-AI (etiqueta `k-ai-leaderboard`).
- No se documenta soporte de vision, audio ni tool/function calling en la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada en coreano: el modelo esta afinado sobre trazas conversacionales multitema y compliance de formato harmony del 98,29 %, con razonamiento de effort medio fijado por template, lo que reduce la variabilidad de salida en produccion.
- Evaluacion y benchmarking de modelos coreanos: su inclusion en `k-ai-leaderboard` y metricas detalladas de KoBALT-700, SNU Ko-IFEval y Ko-MuSR permiten compararlo directamente con alternativas en el mismo panel.
- Generacion de respuestas con restricciones verificables: el entrenamiento RLVR sobre `IFEval-Ko` y 7 dominios de razonamiento lo hace apropiado para pipelines que exigen seguir instrucciones de formato o restricciones multi-constraint en coreano.
- Razonamiento matematico y STEM en coreano: `Ko-MuSR = 0.7400` y `Hard-STEM-500 = 0.7840` lo posicionan para resolucion de problemas simbolicos y algebraicos en entornos educativos o de investigacion.
- Investigacion en ajuste fino RLVR y MoE: la receta documentada (SAPO on-policy, proteccion de capas inferiores, enrutador congelado) sirve como referencia reproducible para otros equipos que ajusten modelos MoE con cuantizacion MXFP4.
- Servicio de generacion con contexto coreano-ingles: su balance de idiomas y su compliance de formato lo habilitan para asistentes tecnicos bilingues en empresas que operan en ambos mercados.
- Analisis linguistico y evaluacion de sesgos en coreano: los subtasks de KoBALT (morfologia, sintaxis, pragmatica, fonetica) permiten usarlo como sujeto de pruebas en auditorias linguisticas.

## Benchmarks y rendimiento

Evaluacion interna `eval8` (8.209 items, `reasoning_effort="medium"`, `max_tokens=8192`, `temperature=0.0`):

| Metrica | `openai/gpt-oss-120b` | `yejintuning15` | `yejintuning16` | `yejintuning17` |
|---|---:|---:|---:|---:|
| K-AI 7-Axis Strict (`kai7_strict`) | 0,5857 | 0,6142 | 0,6146 | 0,6148 |
| K-AI 7-Axis Mean4 (`kai7_mean4`) | 0,5899 | 0,6168 | 0,6173 | 0,6176 |
| K-AI 5-Axis (`kai5`) | 0,5605 | 0,5774 | 0,5795 | 0,5755 |
| Target-4 Mean (`CL+MU+KB+IF`) | 0,6929 | 0,7330 | 0,7373 | 0,7425 |
| KoBALT-700 (`strict`) | 0,4571 | 0,5114 | 0,5071 | 0,5143 |
| SNU Ko-IFEval (`prompt_strict`) | 0,8596 | 0,9064 | 0,8977 | 0,9123 |
| SNU Ko-IFEval (`mean4`) | 0,8891 | 0,9241 | 0,9168 | 0,9316 |
| Ko-MuSR (750) | 0,7200 | 0,7227 | 0,7333 | 0,7400 |
| CLIcK (1.995) | 0,7138 | 0,7529 | 0,7469 | 0,7484 |
| KMMLU-Pro (2.822) | 0,6187 | 0,6212 | 0,6194 | 0,6134 |
| Com2-Ko (500) | 0,7180 | 0,7300 | 0,7380 | 0,7180 |
| Hard-STEM-500 | 0,7760 | 0,7740 | 0,7920 | 0,7840 |
| Multi-Marker-600 | 0,6967 | 0,7067 | 0,6833 | 0,7033 |

Desglose KoBALT-700 (`360/700 = 0,5143`, `format_compliance = 0,9829`, 12/700 truncaciones, media 2010,9 tokens): por dificultad L1 0,8571 (182), L2 0,6182 (220), L3 0,2282 (298); por categoria Syntax 0,5833 (300), Semantics 0,6093 (215), Pragmatics 0,3580 (81), Morphology 0,2857 (42), Phonetics/Phonology 0,2097 (62). Subtasks Ko-MuSR: Murder Mysteries 0,6840 (171/250), Object Placements 0,7360 (184/250), Team Allocation 0,8000 (200/250).

## Requisitos de hardware
- VRAM estimada para inferencia: el bundle de pesos ocupa 65,3 GB en el repositorio (aprox. 60,77 GiB en MXFP4 nativo, 15 shards). No se dispone de tablas de VRAM por cuantizacion alternativas.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, un H100 80GB o A100 80GB en una unica GPU deberian acomodar el modelo en MXFP4, pero este dato no esta verificado por el autor.
- Cabe en GPU consumer: no confirmado. Un A100/H100 80GB es la referencia practica habitual para modelos de ~60 GiB; las RTX 4090 (24 GB) no tienen VRAM suficiente para el modelo completo en una sola tarjeta.
- Opciones de despliegue: no se documentan en la model card. El formato safetensors MXFP4 es compatible con stacks que soportan MXFP4 (vLLM, TGI), pero no hay confirmacion del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cooler8/gpt-oss-120b-yejintuning17` | 116,8B / 5,1B | no disponible | `kai7_strict` 0,6148; KoBALT-700 0,5143 | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| `openai/gpt-oss-120b` (base) | 116,8B / 5,1B | no disponible | `kai7_strict` 0,5857; KoBALT-700 0,4571 | Apache-2.0 | Hugging Face, modelo oficial |
| `cooler8/gpt-oss-120b-yejintuning16` | 116,8B / 5,1B | no disponible | `kai7_strict` 0,6146; KoBALT-700 0,5071 | Apache-2.0 | Hugging Face |
| `cooler8/gpt-oss-120b-yejintuning15` | 116,8B / 5,1B | no disponible | `kai7_strict` 0,6142; KoBALT-700 0,5114 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Modelo de investigacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa independiente de las metricas reportadas.
- Idioma principal el coreano; el rendimiento en ingles no se reporta por separado, solo a traves de la metrica compuesta `kai7`.
- `KMMLU-Pro` (0,6134) y `Com2-Ko` (0,7180) muestran una ligera regresion frente a `yejintuning16` (-0,0060 y -0,0200 respectivamente), lo que indica un compromiso entre rendimiento linguistico y conocimiento.
- `KoBALT-700` en dificultad L3 (0,2282) y en fonetica/fonologia (0,2097) son debiles, por lo que no se recomienda para tareas linguisticas avanzadas de esas categorias.
- El template fija `reasoning_effort = "medium"`; no hay evaluacion para niveles low o high, y el readme reporta un 0,29 % de truncaciones adicionales en IFEval-Ko.
- La licencia Apache-2.0 permite uso comercial con atribucion, pero el modelo hereda sesgos y riesgos del `gpt-oss-120b` original sobre los que no se documenta mitigacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El tamano de pesos (~60,77 GiB) exige hardware de gama alta; no se ofrecen variantes cuantizadas adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cooler8/gpt-oss-120b-yejintuning17
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
