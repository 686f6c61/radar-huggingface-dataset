# Abdulahi4real/hyperagents-dgmh-repro

## Resumen

`Abdulahi4real/hyperagents-dgmh-repro` no es un modelo de lenguaje, sino un repositorio de reproduccion a escala reducida del bucle de agentes auto-mejorables DGM-Hyperagents (DGM-H) descrito en el articulo arXiv:2603.19461. El autor, Abdulahi4real, porta el codigo de `facebookresearch/Hyperagents` (commit `59a68f6`) a un entorno sin Docker y lo enruta integramente contra un endpoint local compatible con OpenAI servido por vLLM con el modelo Qwen2.5-14B-Instruct-AWQ, en lugar de los modelos fundacionales cerrados empleados en el paper.

El objetivo del repositorio es verificar las comparaciones internas del paper (DGM-H frente a agente estatico frente a ablacion sin metacognicion, mas transferencia entre dominios) en dos dominios: `paper_review` e `imo_grading`. El resultado reportado por el autor es negativo: tras 3 iteraciones de DGM-H, los agentes meta realizaron ediciones reales de codigo pero ningun nodo supero al agente inicial, con exact-match plano en 0,24 en entrenamiento y 0,31 en test, y una ablacion identica.

Es relevante ahora porque documenta de forma reproducible los limites de los bucles de auto-mejora de agentes cuando se trasladan a modelos abiertos de 14B en lugar de modelos frontera cerrados, y porque publica todos los artefactos de ejecucion y los splits procesados para permitir auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de codigo de agentes; el modelo de lenguaje subyacente es Qwen2.5-14B-Instruct-AWQ |
| Parametros totales | No disponible (el modelo subyacente Qwen2.5-14B-Instruct tiene 14B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ en el modelo subyacente (Qwen2.5-14B-Instruct-AWQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en la ficha de Hugging Face; el codigo upstream `facebookresearch/Hyperagents` @ `59a68f6` es CC BY-NC-SA |
| Formato de pesos | No aplica (repositorio de codigo); el modelo subyacente se sirve via vLLM |

## Arquitectura y entrenamiento

El repositorio implementa un bucle de agentes auto-mejorables en el que agentes meta editan el codigo de nodos del agente. La reconstruccion del nodo inicial (`dgmh/initial_repo/`) es determinista mediante `dgmh/build_initial.py`, que clona el commit fijado de `facebookresearch/Hyperagents` y aplica ediciones documentadas: constantes `MODEL` tomadas del entorno, enrutado local de `api_base`, un hook de mock, un limite `DGMH_MAX_TOOL_CALLS`, resolucion de rutas relativas en la herramienta de edicion y una compensacion del vocabulario de respuestas para el modelo fundacional mas pequeno.

Los splits de datos se reconstruyen de forma determinista con semilla 42 mediante `dgmh/prepare_data.py` para los dominios `paper_review` e `imo_grading`. No hay entrenamiento de pesos: el modelo subyacente Qwen2.5-14B-Instruct-AWQ se usa congelado a traves de un endpoint local compatible con OpenAI servido por vLLM (requiere `vllm==0.35.0`). Se ofrecen tres variantes: `dgmh` (completa), `static` (sin auto-mejora) y `no_meta` (metacognicion congelada). Existe un modo de validacion mecanica en CPU con `DGMH_LLM=mock` que recorre las 5 fases sin GPU.

## Capacidades

- Ejecucion del bucle DGM-H de auto-mejora de agentes sobre dos dominios: `paper_review` e `imo_grading`.
- Edicion de codigo de nodos por parte de agentes meta, con registro de ediciones reales.
- Comparacion controlada entre variantes `dgmh`, `static` y `no_meta`.
- Evaluacion de transferencia entre dominios.
- Enrutado contra endpoints locales compatibles con OpenAI (vLLM) o modo mock sin GPU.
- Reconstruccion determinista de codigo y de splits de datos (semilla 42).
- Publicacion de artefactos de ejecucion completos en un bucket de Hugging Face.

## Casos de uso

- Reproduccion academica de resultados de auto-mejora de agentes: permite ejecutar el bucle DGM-H con un modelo abierto de 14B y comparar los resultados internos del paper sin depender de modelos frontera cerrados.
- Auditoria de claims en articulos de agentes: los splits procesados y los artefactos de ejecucion permiten verificar por iteracion los numeros reportados (exact-match 0,24 train / 0,31 test).
- Estudio de escalado de auto-mejora: sirve como punto de referencia empirico sobre si los bucles de auto-edicion de codigo funcionan con modelos de 14B cuantizados en AWQ.
- Validacion de pipelines de agentes en CPU: el modo `DGMH_LLM=mock` permite probar las 5 fases del suite sin GPU, util en CI.
- Investigacion sobre metacognicion en agentes: la variante `no_meta` aisla el efecto de congelar la metacognicion frente al bucle completo.
- Transferencia entre dominios en agentes: los dominios `paper_review` e `imo_grading` permiten medir si las mejoras obtenidas en un dominio generalizan al otro.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| Exact-match en entrenamiento (DGM-H, 3 iteraciones) | 0,24 |
| Exact-match en test (DGM-H, 3 iteraciones) | 0,31 |
| Mejora sobre el agente inicial | Ninguna (ningun nodo supero al inicial) |
| Ablacion sin metacognicion | Identica al bucle completo |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. El autor advierte que los numeros absolutos difieren del paper porque el modelo fundacional es distinto (Qwen2.5-14B-Instruct-AWQ frente a modelos cerrados); las afirmaciones que se contrastan son las comparaciones dentro de la misma ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo subyacente Qwen2.5-14B-Instruct-AWQ en cuantizacion AWQ requiere aproximadamente 10-12 GB de VRAM, aunque la cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponibles; el repositorio asume un endpoint vLLM local (`http://127.0.0.1:8000/v1`) con `vllm==0.35.0`.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 16 GB o mas en AWQ, aunque no se especifica en la informacion disponible.
- Opciones de despliegue: vLLM (unica via documentada para el modelo real); modo `DGMH_LLM=mock` para validacion en CPU sin GPU.
- Latencia y throughput: no disponibles. El script `dgmh.run_experiments` acepta `--time_budget_s` (9000 s en el ejemplo con GPU, 1800 s en el ejemplo mock).

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje y no se han encontrado alternativas comparables en la informacion proporcionada. Como referencia del modelo subyacente, Qwen2.5-14B-Instruct es un transformer denso de 14B parametros con licencia Apache 2.0, pero no se dispone de datos comparativos en este contexto.

## Limitaciones y advertencias

- Los resultados negativos del autor (sin mejora sobre el agente inicial) indican que el bucle DGM-H no reproduce sus claims centrales a esta escala con un modelo de 14B cuantizado en AWQ.
- Los numeros absolutos no son comparables con el paper original, que uso modelos fundacionales cerrados.
- La licencia del repositorio no esta declarada en la ficha de Hugging Face; el codigo upstream es CC BY-NC-SA, lo que restringe el uso comercial.
- El repositorio depende de un commit fijado (`59a68f6`) y de `vllm==0.35.0`; cambios en el upstream o en vLLM pueden romper la reproducibilidad.
- El enrutado requiere un endpoint compatible con OpenAI levantado localmente; no hay integracion con APIs remotas documentada.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo subyacente en esta ficha.
- El modo `mock` solo valida la mecanica de las 5 fases, no el comportamiento real del agente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Abdulahi4real/hyperagents-dgmh-repro
- Bucket de artefactos de ejecucion: https://huggingface.co/buckets/Abdulahi4real/hyperagents-repro-artifacts
- Splits procesados: https://huggingface.co/datasets/Abdulahi4real/hyperagents-repro-datasets
- Codigo upstream: https://github.com/facebookresearch/Hyperagents
- Articulo de referencia: arXiv:2603.19461
