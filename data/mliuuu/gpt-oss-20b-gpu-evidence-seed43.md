# mliuuu/gpt-oss-20b-gpu-evidence-seed43

## Resumen

`mliuuu/gpt-oss-20b-gpu-evidence-seed43` es un adaptador LoRA de atencion (PEFT) entrenado sobre el modelo base `openai/gpt-oss-20b` para una tarea muy concreta: responder preguntas sobre evidencia ficticia de alquiler de GPU preservando proveedor, VRAM, region, contrato, unidad de facturacion y elegibilidad temporal, citando los fragmentos suministrados o absteniendose cuando la evidencia no lo permite. Lo publica el usuario `mliuuu` en el contexto de la White Circle Halo Competition, con `@howdymary` como lider de equipo, y forma parte de un lanzamiento de tres adaptadores (semillas de optimizador 17, 29 y 43) que comparten receta de entrenamiento.

El adaptador no es un modelo generalista ni un predictor de precios de GPU: es un artefacto de investigacion orientado a medir *evidence grounding* y abstencion controlada sobre un benchmark sintetico de 160 preguntas y 40 familias ficticias, presentadas en 480 formatos. Su interes tecnico esta en que documenta de forma inusualmente detallada el protocolo experimental (semillas fijas, hashes de pesos, intervalos bootstrap, controles con reglas y two-shot) y en que el propio autor advierte que un parser de solo mensaje alcanza el 100% en la gramatica final estructurada, por lo que los adaptadores no demuestran superioridad frente a reglas ni que un LLM sea necesario.

La relevancia practica es limitada fuera de ese contexto: el repositorio tiene 0 descargas y 0 likes, el tamano reportado es 0.0 GB (probablemente los pesos no estan subidos o el indice aun no los refleja) y la licencia es `apache-2.0-weights-with-halo-template`, una variante con plantilla Halo que conviene revisar antes de cualquier uso. Aun asi, sirve como referencia metodologica para experimentos de grounding con abstenccion y para evaluar el comportamiento del base `gpt-oss-20b` bajo fine-tuning supervisado ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atencion (rank 16, alpha 32) sobre transformer `openai/gpt-oss-20b`; atencion eager en BF16 nativo |
| Parametros totales | No disponible (adaptador PEFT; el base `gpt-oss-20b` no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens de prompt + 2048 tokens generados por peticion (configuracion de inferencia del estudio) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en BF16 nativo) |
| Idiomas soportados | No disponible |
| Licencia | `apache-2.0-weights-with-halo-template` (categoria `other`; ver THIRD_PARTY_NOTICES) |
| Formato de pesos | safetensors (adaptador PEFT); SHA256 del adaptador de la semilla 43: `aff079c913a8e6b04074746c5e7a2c6955af867cab501d...` (truncado en la model card) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado a las capas de atencion del base `openai/gpt-oss-20b` (revision `6cee5e81ee83917806bbde320786a8fb61efebee`), con rank 16, alpha 32 y learning rate 0.0001. El entrenamiento consistio en una epoca, batch 1, acumulacion de gradientes 8 y 90 updates por semilla de optimizador, sobre un dataset sintetico con semilla fija 17 y semillas de optimizador/data-loader 17, 29 y 43 (este adaptador corresponde a la 43). Se uso BF16 nativo, atencion eager, *live frozen sinks*, sin packing, supervision de completado en el canal final y prefill final de Harmony. La inferencia es greedy, con 120 segundos por peticion y sin reparacion de JSON ni truncado de fuente u oro.

La tarea de entrenamiento preserva cinco atributos estructurados (proveedor, GPU/VRAM, region, contrato, unidad de facturacion y tiempo de elegibilidad) y exige responder con citas literales del material suministrado o abstenerse. El benchmark consta de 160 preguntas en 40 familias ficticias, presentadas en 480 formatos; cada reporte conserva las 480 presentaciones. Los controles congelados incluyen reglas (100%), abandono siempre (50%), respuesta al primer registro (17.5%) y base nativo two-shot (65.2%). No se reportan detalles sobre la composicion del corpus mas alla de su caracter sintetico y ficticio.

## Capacidades

- Generacion de texto conversacional con salida estructurada en JSON (esquema, decision y valores).
- *Evidence grounding*: responde citando fragmentos literales del material suministrado.
- Abstenccion controlada: se niega a responder cuando la evidencia no cubre la pregunta (falsas abstencciones reducidas de 16/240 a cero en las filas respondibles).
- Razonamiento multi-paso limitado a la tarea: seleccion de evidencia, verificacion de elegibilidad y composicion de la respuesta.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente: no disponible; el alcance documentado es una unica tarea de grounding.
- Capacidades multilingues: no disponible.
- Modo *thinking* explicito: no disponible; la model card menciona prefill final de Harmony pero no etiquetas think.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluacion de grounding y abstenccion: usar el adaptador como referencia para medir si un modelo cita correctamente la evidencia suministrada y se abstiene cuando falta, replicando el protocolo de 480 presentaciones y el control con reglas al 100%.
- Investigacion sobre fine-tuning ligero: comparar el efecto de un LoRA de atencion (rank 16, 90 updates) frente al base en tareas de extraccion estructurada, usando las tres semillas publicadas para estimar varianza entre semillas.
- *Benchmarking* de robustez a formato: las 480 presentaciones por pregunta permiten estudiar como varia el exito al cambiar el formato de presentacion de la misma evidencia, con el caveat de que un parser de solo mensaje ya alcanza el 100% en la gramatica final.
- Construccion de pipelines de extraccion con abstenccion: el adaptador ilustra un patron (esquema + decision + valores + prueba) reutilizable en sistemas que deban responder solo con base en documentos aportados, aunque para produccion conviene validar con datos reales.
- Docencia y reproducibilidad: el bundle incluye hashes SHA256 de pesos, semillas, intervalos bootstrap y controles congelados, lo que lo hace util como ejemplo de reporte experimental riguroso en un curso o articulo.
- Analisis de regresiones de formato: los datos de transferencia de la semilla 17 (13 respuestas no JSON frente a 0 del base) sirven para estudiar como el SFT puede degradar el cumplimiento de formato fuera de distribucion.

## Benchmarks y rendimiento

Resultados del estudio controlado sobre 480 presentaciones (160 preguntas, 40 familias ficticias):

| Semilla | Base (exitos) | SFT (exitos) | Grounding balanceado SFT | Ganancia pareada |
|---|---:|---:|---:|---:|
| 17 | 374/480 | 458/480 | 95.42% | +17.50 pp |
| 29 | 374/480 | 469/480 | 97.71% | +19.79 pp |
| 43 | 374/480 | 453/480 | 94.38% | +16.46 pp |

Media de los tres checkpoints fijos: 77.92% antes del SFT y 95.83% despues; ganancia pareada de 17.92 pp con intervalo bootstrap del 95% (40 familias, 10.000 remuestreos, semilla 20261207) de [11.46, 24.38] pp.

Controles finales congelados: reglas 100%, abandono siempre 50%, respuesta al primer registro 17.5%, base nativo two-shot 65.21%.

Coste de inferencia realizado (tokens generados y segundos de evaluacion, base / SFT):

| Semilla | Tokens generados | Segundos de evaluacion | Citas exactas |
|---|---:|---:|---:|
| 17 | 23.092 / 49.952 | 575,0 / 1721,5 | 100,00% / 99,38% |
| 29 | 23.092 / 50.058 | 502,3 / 1444,2 | 100,00% / 100,00% |
| 43 | 23.092 / 49.947 | 540,7 / 1646,8 | 100,00% / 99,38% |

Transferencia (solo semilla 17): 172/240 (71.67%) antes del SFT y 194/240 (80.83%) despues, en 20 familias ficticias nuevas y 20 formatos narrativos; intervalo pareado de la diferencia de 9.17 pp: [-1.25, 19.17] pp, que incluye cero, por lo que no se establece mejora por transferencia. Aserciones no soportadas: de 50/480 a 9/480, 10/480 y 12/480 segun semilla. Diagnostico general de 24 tareas: de 20 correctas a 21, 22 y 23.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el entrenamiento se realizo en una H200 por trabajo emparejado (BF16 nativo).
- GPU recomendadas: H200 para entrenamiento segun la model card; para inferencia del base `gpt-oss-20b` en BF16 se requiere hardware de clase数据中心 (A100/H100) o cuantizacion, pero la informacion no aporta cifras concretas.
- Cabe en GPU de consumo: no disponible; depende del base y de la cuantizacion elegida, no documentada en esta ficha.
- Opciones de despliegue: la model card menciona la ruta de inferencia con adaptador nativo sin fusionar (native unmerged adapter path); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: los tiempos de evaluacion reportados incluyen la ruta con adaptador sin fusionar; por ejemplo, la semilla 43 tardo 540,7 s en base y 1646,8 s tras SFT para el conjunto evaluado, con 120 s maximos por peticion. No se reportan tokens por segundo.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion proporcionada. La comparacion mas directa es con el propio base `openai/gpt-oss-20b` y con los otros dos adaptadores del mismo lanzamiento:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mliuuu/gpt-oss-20b-gpu-evidence-seed43` | LoRA sobre base 20B | 4096 + 2048 (inferencia) | 453/480 (94.38% balanceado) | apache-2.0-weights-with-halo-template | Publico, 0 descargas |
| `mliuuu/gpt-oss-20b-gpu-evidence-seed17` | LoRA sobre base 20B | idem | 458/480 (95.42% balanceado) | idem | Referenciado en la model card |
| `mliuuu/gpt-oss-20b-gpu-evidence-seed29` | LoRA sobre base 20B | idem | 469/480 (97.71% balanceado) | idem | Referenciado en la model card |
| `openai/gpt-oss-20b` (base) | No disponible | No disponible | 374/480 (77.92%) | No disponible en la informacion | Publico |

## Limitaciones y advertencias

- El propio autor advierte que un parser de solo mensaje alcanza el 100% en la gramatica final estructurada: los adaptadores no demuestran superioridad frente a reglas ni que un LLM sea necesario.
- La tarea es sobre evidencia ficticia de alquiler de GPU; no es un predictor de precios ni se entrena con cuerpos reales de noticias ni etiquetas historicas de mercado.
- La transferencia a familias y formatos nuevos no esta establecida: el intervalo pareado incluye cero y se midio solo en la semilla 17.
- Se observo degradacion de formato fuera de distribucion: 13 respuestas no JSON en SFT frente a 0 en el base (semilla 17).
- La exactitud de citas literales cayo en las semillas 17 y 43 (99.38% frente a 100% del base); la cobertura de prueba requerida no equivale a precision sobre citas extra.
- El diagnostico general de 24 tareas (20 a 21-23 correctas) no certifica preservacion amplia de capacidades.
- El intervalo bootstrap excluye incertidumbre de semilla de entrenamiento y de dominio natural.
- Licencia no estandar (`apache-2.0-weights-with-halo-template`): revisar THIRD_PARTY_NOTICES antes de uso comercial.
- Repositorio con 0 descargas, 0 likes y tamano reportado de 0.0 GB; el SHA256 del adaptador aparece truncado en la model card, lo que dificulta la verificacion integra.
- Idiomas soportados no documentados; no se han publicado resultados de sesgos ni de alucinacion fuera del benchmark controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed43
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Adaptador semilla 17: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed17
- Adaptador semilla 29: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed29
- Avisos de terceros y licencia: https://huggingface.co/mliuuu/gpt-oss-20b-gpu-evidence-seed43/blob/main/THIRD_PARTY_NOTICES.md
