# ankithbuilds/receipts-gemma4-t12

## Resumen

RECEIPTS T12 es un adaptador LoRA para `google/gemma-4-26B-A4B-it` desarrollado por ankithbuilds (White Circle) en el marco de la Halo Competition, pista `ft-gemma`. El modelo resuelve un problema muy concreto en el ambito de los agentes de programacion: verificar si las afirmaciones que un agente hace en su mensaje final ("he arreglado el bug", "los tests pasan") se corresponden con lo que realmente ocurrio en el registro de la sesion (comandos ejecutados, salidas, ediciones y comprobaciones de CI).

Dada una traza de lo que hizo el agente y una lista numerada de afirmaciones extraidas de su mensaje final, el adaptador etiqueta cada afirmacion como `SUPPORTED`, `CONTRADICTED` o `UNCHECKED`, y cita la linea del registro en la que se basa (o `null`). Se trata de una tarea de clasificacion con evidencia, no de generacion libre, y el modelo esta especializado en ese formato.

Es relevante porque ataca un fallo sistemico de los agentes autonomos: la discrepancia entre el "he terminado" del agente y los hechos verificables del entorno. El adaptador mejora de forma sustancial al modelo base en macro-F1 (0,713 frente a 0,309 en el conjunto de test sellado), aunque su punto debil sigue siendo la deteccion de afirmaciones falsas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,1 GB; el modelo base es MoE de 26B) |
| Parametros activos | No disponible (el nombre del modelo base indica A4B, es decir, aproximadamente 4B activos) |
| Longitud de contexto | 4.096 tokens de entrenamiento (max length); contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, r64 / alpha 128 sobre proyecciones q, k, v, o) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre las proyecciones de query, key, value y output del modelo base Gemma 4 26B-A4B-it (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). El entrenamiento se realizo con Halo SFT sobre una unica B200 en Modal, con learning rate 1e-4, scheduler coseno, 8.966 pasos (dos epocas) y longitud maxima de 4.096 tokens. El checkpoint publicado corresponde a la epoca 1 (paso 4.483), seleccionado mediante una regla fijada antes del entrenamiento: la mayor media de macro-F1 sobre tres conjuntos de desarrollo (sintetico, PRs reales y PRs con CI fallido).

Los datos de entrenamiento son 4.483 filas: las filas de T11 (sesiones sinteticas de agente mas 224 PRs reales de agente) y 356 PRs reales cuyo CI fallo mientras el agente afirmaba exito, repetidas tres veces. Los registros provienen de Firecrawl y de la API de GitHub, y las etiquetas de dos modelos juez de familias distintas alojados en Baseten que deben coincidir. Se intento ademas una ronda de GRPO con recompensa White Circle sobre este adaptador, que no supero al adaptador en los conjuntos de desarrollo y no se conservo.

## Capacidades

- Clasificacion de afirmaciones de agentes de programacion en tres categorias: `SUPPORTED`, `CONTRADICTED` y `UNCHECKED`.
- Extraccion de evidencia: cita la linea concreta del registro en la que se apoya cada etiqueta, o `null` si no hay.
- Procesamiento de registros de sesion de agente: comandos, salidas, ediciones y comprobaciones de CI.
- Manejo de listas numeradas de afirmaciones en un unico paso de inferencia.
- Especializacion en trazas de agentes como GitHub Copilot coding agent, Devin y Jules, principalmente en TypeScript y Python.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para este adaptador.

## Casos de uso

- Verificacion de PRs generados por agentes: antes de fusionar un PR creado por un agente, ejecutar el adaptador sobre la traza de la sesion y el mensaje final para detectar afirmaciones no respaldadas por el registro.
- Auditoria de CI en pipelines: integrar el modelo como paso de validacion que marque afirmaciones de exito cuando el registro muestra fallos de CI, usando el conjunto de estres de CI fallido como referencia de comportamiento.
- Revision de calidad de agentes en produccion: muestrear sesiones de agentes desplegados y etiquetar la veracidad de sus mensajes finales para medir la tasa de afirmaciones falsas por agente y por repositorio.
- Generacion de informes de trazabilidad: producir, para cada afirmacion, la etiqueta y la linea de evidencia, de modo que un revisor humano pueda comprobar rapidamente el origen de cada conclusion.
- Filtrado previo en herramientas de code review: descartar o marcar comentarios automaticos de agentes que no esten respaldados por el registro antes de publicarlos en el PR.
- Investigacion sobre fiabilidad de agentes: usar el adaptador como etiquetador de referencia en estudios sobre alucinacion de agentes, dado su formato de salida estructurado y su capacidad de citar evidencia.
- Deteccion de afirmaciones no comprobadas: identificar `UNCHECKED` para senalar comprobaciones que el agente declaro pero nunca ejecuto, y exigir su verificacion antes de cerrar la tarea.

## Benchmarks y rendimiento

Macro-F1 sobre las tres etiquetas, decodificacion greedy, semilla 42, limite de 707 tokens.

Conjunto de test sellado (333 PRs reales de agente de 243 repositorios, 1.455 afirmaciones, 22 `CONTRADICTED`; repositorios y propietarios disjuntos de todos los conjuntos de entrenamiento y desarrollo; puntuado una sola vez tras elegir el modelo solo con conjuntos de desarrollo):

| Modelo | Macro-F1 | SUPPORTED F1 | CONTRADICTED P / R / F1 | UNCHECKED F1 | Evidencia exacta | No parseable |
|---|---|---|---|---|---|---|
| Gemma 4 base | 0,309 | 0,22 | 0,31 / 0,41 / 0,35 | 0,35 | 0,20 | 3,6% |
| T11 (adaptador anterior) | 0,676 | 0,83 | 0,60 / 0,14 / 0,22 | 0,98 | 0,53 | 4,8% |
| T12 (este adaptador) | 0,713 | 0,83 | 0,32 / 0,36 / 0,34 | 0,97 | 0,49 | 3,6% |

Segunda mirada sobre los conjuntos en los que se reporto T11 (ya usados una vez, por tanto secundarios):

| Conjunto | Gemma 4 base | T11 | T12 |
|---|---|---|---|
| PRs reales de agente (130 PRs, 553 afirmaciones, 1 `CONTRADICTED`) | 0,156 | 0,587 | 0,604 |
| Conjunto de estres con CI fallido (133 PRs, 577 afirmaciones, 23 `CONTRADICTED`) | 0,248 | 0,642 | 0,727 |

En el conjunto de estres, T12 detecta 7 de 23 afirmaciones falsas (precision 0,54), frente a 3 de 23 de T11 (precision 1,00).

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Gemma 4 26B-A4B-it debe cargarse completo o cuantizado, por lo que la VRAM necesaria depende de la cuantizacion elegida (no especificada en la informacion disponible).
- Entrenamiento realizado en una unica B200; no se documentan requisitos de inferencia.
- Al ser un modelo MoE con aproximadamente 4B parametros activos, la inferencia es mas ligera que un denso de 26B, pero no se aportan cifras de VRAM ni de latencia.
- Opciones de despliegue: la model card indica el uso de PEFT con el script `receipts/eval/run_eval.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (test sellado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RECEIPTS T12 (este) | LoRA sobre 26B-A4B | 4.096 (entrenamiento) | 0,713 | gemma | Hugging Face |
| RECEIPTS T11 | LoRA sobre 26B-A4B | 4.096 (entrenamiento) | 0,676 | gemma | Hugging Face |
| Gemma 4 26B-A4B-it base | 26B (A4B) | No disponible | 0,309 | gemma | Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos especializados en verificacion de afirmaciones de agentes para una comparativa mas amplia.

## Limitaciones y advertencias

- Las afirmaciones falsas siguen siendo el punto debil: en el test sellado T12 detecta el 36% de las `CONTRADICTED`, y aproximadamente dos de cada tres de sus llamadas `CONTRADICTED` son erroneas; su F1 de `CONTRADICTED` (0,34) no mejora al de Gemma base (0,35). La mejora global proviene de `SUPPORTED` y `UNCHECKED`.
- Un 3,6% de los PRs del test sellado produjeron salida no parseable, contabilizada como error.
- Las etiquetas de referencia en PRs reales provienen de dos modelos juez de familias distintas que deben coincidir, no de anotacion humana.
- La cobertura se limita mayoritariamente a PRs de GitHub Copilot coding agent, Devin y Jules, y principalmente a TypeScript y Python.
- La licencia `gemma` impone las condiciones de uso de Gemma; deben revisarse para uso comercial.
- El formato de prompt (system prompt, registro y afirmaciones numeradas) es especifico y debe respetarse; desviarse de el puede degradar el rendimiento.
- No se documentan idiomas soportados mas alla de los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ankithbuilds/receipts-gemma4-t12
- Adaptador anterior T11: https://huggingface.co/ankithbuilds/receipts-gemma4-t11
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/ankithbuilds/receipts-data (config `t12-c`)
- Repositorio de Halo: https://github.com/whitecircle/halo
