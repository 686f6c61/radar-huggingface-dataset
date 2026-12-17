# dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2

## Resumen

`semsimula-ladder-live-code-d384-l4-none-norc-sr2` (L4-CODE) es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia "semsimula", un linaje de modelos conservativos (energy-based) no transformer y sin atención. El modelo aborda una pregunta experimental concreta: si aumentar la profundidad de la red, manteniendo fijo el tiempo total de integración (T = L · Δt = 8), mejora el modelado de código Python respecto a la variante de dos capas (SO-CODE). Cada capa avanza los estados de los tokens mediante un paso Δt de un flujo amortiguado de segundo orden en un potencial aprendido, de modo que la profundidad añade pasos de integración y no capacidad paramétrica.

Con 76.625.361 parámetros y cuatro capas (Δt = 2), L4-CODE alcanza una perplejidad de validación asentada de 5,48 sobre CodeParrot clean (Python), frente a 6,00 de SO-CODE, una mejora del 8,5% que cierra aproximadamente el 47% de la brecha respecto a un GPT-2 emparejado (4,96). Es relevante porque documenta, con pre-registro y control de presupuesto de tokens (315.392.000), que la profundidad en un modelo conservativo libre de atención mejora de forma generalizada el modelado de código, incluso en tokens sin nada que copiar del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based) no transformer, sin atención, con flujo amortiguado de segundo orden en un potencial escalar aprendido (potencial gaussiano anisotrópico, integrador BAOAB, geometría riemanniana) |
| Parametros totales | 76.625.361 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

L4-CODE es un modelo conservativo de lenguaje basado en mecánica lagrangiana: en lugar de capas de atención, cada una de las cuatro capas aplica un paso Δt = 2 de un flujo de segundo orden amortiguado sobre un potencial escalar aprendido V_θ, con un banco de pozos compartido entre capas, canales de contexto compartidos y un potencial gaussiano anisotrópico. El integrador es BAOAB y el modelo se describe como plenamente conservativo, con geometría riemanniana y geodésicas de Jacobi. La inferencia tiene memoria constante al no requerir atención. Las capas comparten el banco de pozos de V_θ, V_φ y los canales de contexto; los 53.252 parámetros adicionales respecto a SO-CODE corresponden al código de profundidad de las dos capas nuevas (3.840), las escalas de V_φ (2) y las puertas de destrucción de registro (49.410), que no tienen camino hacia los tokens en esta variante solo conservativa.

El entrenamiento se realizó sobre exactamente 315.392.000 tokens de `codeparrot/codeparrot-clean-train` (19.250 pasos × 32 × 512), con el schedule WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate suelo. SO-CODE y L4-CODE parten del paso 0 con semilla 0 sobre los mismos lotes, lo que permite evaluaciones emparejadas paso a paso. La ejecución completa duró 10,9 horas en una sesión (2,04 s por paso, sin checkpointing de capas en entrenamiento), con 0 activaciones del watchdog, norma de gradiente mediana de 0,38 tras el paso 2.000 (máximo 2,06 en el paso 550) y monitor de fuga SCAF limpio en las 4 auditorías. El estudio está pre-registrado (entrada `p-so-code` en `Code_Depth_Runs.md`), con hipótesis L4a (asentarse más de un 5% por debajo de SO-CODE, por debajo de 5,70, probabilidad declarada del 60%): acierto con 5,48 (−8,5%); e hipótesis L4b (mayor ganancia en rango largo, probabilidad del 55%): acierto literal de +2,9 puntos pero no distinguible de cero (intervalo del 95% de −1,8 a +7,9 puntos).

## Capacidades

- Generación de texto en inglés, orientada específicamente a código Python.
- Modelado de lenguaje autorregresivo con perplejidad de validación de 5,48 en bloque de 512 tokens sobre CodeParrot clean.
- Inferencia con memoria constante, al carecer de mecanismo de atención.
- Modelo de investigación para ablaciones de mecanismo y estudios de escalera de profundidad; no se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés (etiqueta `en`).
- No se documenta soporte de etiquetas think ni de razonamiento explícito.

## Casos de uso

- Estudio de ablación de profundidad en modelos conservativos: usar L4-CODE junto a SO-CODE (2 capas) y L8-CODE (8 capas) para medir el efecto de dividir un tiempo de integración fijo T = 8 en más pasos más cortos, con evaluaciones emparejadas por paso.
- Investigación en modelos energy-based y libres de atención: servir como referencia reproducible (semilla 0, mismos lotes, pre-registro) para comparar flujos de segundo orden frente a transformers emparejados en presupuesto de tokens.
- Evaluación de perplejidad en código Python: emplear el checkpoint para medir perplejidad en bloque de 512 sobre los primeros 2M tokens de los ficheros de validación de CodeParrot clean, con partición a nivel de fichero.
- Validación de integradores y potenciales físicos: el modelo permite probar variantes de integrador (BAOAB), potencial gaussiano anisotrópico y métricas riemannianas en un caso de código con línea base publicada.
- Reproducción de resultados pre-registrados: replicar las hipótesis L4a y L4b registradas el 2026-10-27 y comparar contra los valores asentados reportados (5,37, 5,50 y 5,59 en los pasos 18.000, 18.500 y 19.000).
- Docencia y divulgación sobre modelos no transformer: ilustrar con un checkpoint pequeño (76,6M de parámetros, repositorio de 0,3 GB) cómo un flujo conservativo modela lenguaje sin atención y con memoria constante.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| text-generation | CodeParrot clean (Python), validation | Perplejidad de validación en bloque 512, asentada (media de las tres últimas evaluaciones de 500 pasos) | 5,4847 |

Comparativas reportadas en la model card sobre los mismos tokens de código y schedule:

| Modelo | Capas | Paso Δt | Perplejidad asentada | Frente a SO-CODE |
|---|---:|---:|---:|---:|
| SO-CODE (línea base) | 2 | 4 | 6,00 | — |
| L4-CODE (este modelo) | 4 | 2 | 5,48 | −8,5% |
| L8-CODE | 8 | 1 | 5,35 | −10,7% |
| GPT-2 emparejado (no en el Hub) | 8 | no disponible | 4,96 | −17,3% |
| FOCK-CODE (no en el Hub) | no disponible | no disponible | 5,66 | −5,6% |
| FO-b-CODE | 2 | no disponible | 6,55 | +9,2% |

Diferencias emparejadas por paso (diferencia media en log-perplejidad, nats, con desviación estándar entre evaluaciones):

| Pasos | L4-CODE − SO-CODE | L4-CODE − FOCK-CODE |
|---|---:|---:|
| 2.000–4.000 (5 evals) | −0,293 (SD 0,066), −25,4% | −0,095 (SD 0,040), −9,1% |
| 8.000–13.000 (11 evals) | −0,098 (SD 0,007), −9,3% | −0,025 (SD 0,003), −2,5% |
| 16.000–19.000 (7 evals) | −0,088 (SD 0,004), −8,4% | −0,030 (SD 0,003), −3,0% |

Mejor perplejidad reportada: 5,37 en el paso 18.000. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6M de parámetros, el peso en fp32 ocupa aproximadamente 0,31 GB y en fp16 unos 0,15 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es suficiente para inferencia.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,3 GB de repositorio).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo se distribuye como pesos PyTorch y requiere el código de la familia semsimula para su ejecución.
- Latencia y throughput: no disponibles. El único dato de cómputo es de entrenamiento: 2,04 s por paso con lote de 32 × 512 tokens, sin checkpointing de capas en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Perplejidad (CodeParrot clean, bloque 512) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| L4-CODE (este modelo) | 76.625.361 | 4 | no disponible | 5,48 | cc-by-4.0 | Hugging Face |
| SO-CODE | 76.572.109 | 2 | no disponible | 6,00 | cc-by-4.0 (misma familia) | Hugging Face |
| L8-CODE | no disponible | 8 | no disponible | 5,35 | cc-by-4.0 (misma familia) | Hugging Face |
| GPT-2 emparejado (8 capas, d = 384) | no disponible | 8 | no disponible | 4,96 | no disponible | No en el Hub |
| FOCK-CODE | no disponible | no disponible | no disponible | 5,66 | no disponible | No en el Hub |
| FO-b-CODE | no disponible | 2 | no disponible | 6,55 | no disponible | Hugging Face (variante `-fob`) |

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción ni para tareas fuera del modelado de lenguaje en código Python.
- Solo inglés y solo código Python (CodeParrot clean); no hay evidencia de generalización a otros idiomas o dominios.
- Perplejidad de validación (5,48) aún por encima del GPT-2 emparejado (4,96): la brecha no se cierra por completo con cuatro capas.
- La hipótesis L4b (ganancia en rango largo) no es distinguible de cero según el propio autor (intervalo del 95% de −1,8 a +7,9 puntos).
- Los resultados del model-index están marcados como no verificados (`verified: false`).
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Longitud de contexto máxima no documentada; las evaluaciones usan bloques de 512 tokens.
- Licencia cc-by-4.0: permite uso comercial con atribución, pero el modelo es un artefacto experimental sin garantías de calidad.
- No se documentan formatos de cuantización ni soporte en runtimes estándar (llama.cpp, vLLM, Ollama, TGI), lo que dificulta su despliegue fuera del código original de la familia semsimula.
- Los resultados de búsqueda web proporcionados no guardan relación con el modelo (tratan sobre TikTok Live) y no aportan información adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2
- Línea base SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante L8-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2
- Variante FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Colección "depth on code": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e
- Notas de pre-registro (Code_Depth_Runs.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Depth_Runs.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
