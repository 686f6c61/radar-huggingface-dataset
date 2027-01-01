# jke-kang/showme-1.5b-v7

## Resumen

ShowMe-1.5B-v7 es un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct (1.543.714.304 parametros) especializado en generacion y reparacion de formulas de hoja de calculo (Excel/DSL de ShowMe). Lo desarrolla el usuario jke-kang como componente opcional del proyecto ShowMe v0.5.0, un motor de propuestas y reparacion de formulas guiado por contraejemplos.

El modelo resuelve un problema concreto: proponer formulas correctas y, especialmente, repararlas cuando fallan. La novedad de la version v7 es la reparacion guiada por relaciones metamorficas ciegas: el usuario solo indica "Same" o "Different" tras una edicion en la tabla, sin introducir numeros, y el modelo debe proponer una formula coherente con esa decision. Tambien aprende a abstenerse (devolver `[]`) ante consultas fuera de alcance.

Se entrena exclusivamente con 8.400 ejemplos sinteticos procedurales originales (mas 600 de validacion), sin datos externos de benchmarks como WikiTableQuestions o WikiSQL. Esta disponible en pesos fp16 (safetensors) y en una build GGUF Q8_0 separada. Su licencia Apache-2.0 y su tamano de 1.5B lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con `--max-len 2560`) |
| Tipos de cuantizacion | fp16 (pesos fusionados); GGUF Q8_0 en repo separado |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en `jke-kang/showme-1.5b-v7-gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct y se ajusta mediante LoRA de rango 32 y alpha 64, con tasa de aprendizaje 2e-4, enmascarado de perdida solo en turnos de asistente, una epoca con schedule coseno, batch 4 y acumulacion de gradiente 4, longitud maxima 2560 y semilla 707. El entrenamiento se ejecuto en una A100-80GB (job_189) sobre 8.400 ejemplos de entrenamiento y 600 de validacion de 24 y 6 dominios sinteticos disjuntos respectivamente. El checkpoint seleccionado es step_0522 (1.0 epoca, `val_loss=0.0090`), seleccionado exclusivamente sobre dev de WTQ-train antes de cualquier evaluacion ciega, y fusionado en pesos fp16 independientes (job_193) con coincidencia exacta 5/5 en recarga greedy frente al adaptador sin fusionar.

La composicion del dataset de entrenamiento es: 45% (3.780 ejemplos) de propuesta inicial con cobertura completa del DSL de ShowMe v0.3/v0.4 y abstencion inicial fuera de alcance; 25% (2.100) de reparacion con contraejemplos de valor via `build_repair_messages`; 20% (1.680) de reparacion guiada por relacion ciega (`kind="relation"`), generada ejecutando `showme.audit.audit()` sobre 8 familias sinteticas de fragilidad (filtros ausentes o incorrectos, `count` frente a `count_distinct`, comparaciones de frontera `>`/`>=`, `lookup` frente a `agg`, dependencias de columna omitidas, orden de filas frente a lookup por fecha, sensibilidad a celdas en blanco y mutaciones de edicion unica); y 10% (840) de abstencion contrastiva fuera de alcance (consultas posicionales, comparaciones entre columnas, rachas, segundo mayor/menor, totales acumulados, percentiles, desviacion estandar, correlacion, pronosticos, fechas relativas y columnas ausentes). Cada programa dentro de alcance se verifica con `dsl.validate`, `dsl.to_excel`, `generate.reads_table` y, en ejemplos de reparacion, `repair_neural.passes_all_tests`.

## Capacidades

- Generacion de formulas de hoja de calculo en el DSL de ShowMe, con cobertura del DSL v0.3/v0.4.
- Reparacion multi-turno mediante contraejemplos de valor (`expect`/`reject`).
- Reparacion guiada por relaciones metamorficas ciegas: el usuario solo responde Same/Different a una edicion Before/After y el modelo propone formulas compatibles con esa decision.
- Abstimacion explicita ante consultas fuera de alcance: devuelve `[]` en lugar de inventar formulas.
- Deteccion de familias de fragilidad: filtros ausentes o incorrectos, `count` frente a `count_distinct`, comparaciones de frontera, `lookup` frente a `agg`, dependencias de columna omitidas, orden de filas frente a fecha, sensibilidad a blancos.
- Integracion con un motor de auditoria: funciona junto a reparacion local AST de 1 edicion mediante `combine="union"` o `combine="fallback"`.
- Capacidad conversacional (heredada del modelo base Instruct).
- Soporte de tool calling y capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue: solo ingles (`en`).

## Casos de uso

- Reparacion automatica de formulas en Excel: en una hoja donde una formula da el resultado correcto para los datos actuales pero falla al cambiar la tabla, el modelo propone una revision coherente con la respuesta Same/Different del usuario, sin necesidad de introducir valores numericos.
- Auditoria metamorfica en un complemento de hoja de calculo: integrado en ShowMe v0.5 con `repair_session(..., fallback=fallback, combine="union")`, cuando la auditoria de 13 comprobaciones deterministas pasa pero la relacion metamorfica se rompe, el modelo neural entra como fallback.
- Asistente de escritura de formulas en streaming: al tratarse de 1.5B en fp16 o Q8_0, se puede servir con latencia baja en una sola GPU consumer; el modelo devuelve formulas en el DSL de ShowMe que luego se transforman a Excel con `dsl.to_excel`.
- Generacion de formulas a partir de especificacion en lenguaje natural: el modelo produce una propuesta inicial con filtros de fecha y listas `in`, en dominios cubiertos por el DSL.
- Filtro de seguridad ante consultas fuera de alcance: en producto, si el usuario pide cosas como "la 3a fila", "el segundo mayor", totales acumulados o percentiles, el modelo devuelve `[]` en lugar de una formula plausible pero incorrecta, evitando alucinaciones en el editor.
- Deteccion guiada de regresiones en plantillas: en pipelines de generacion de informes Excel, las pruebas metamorficas basadas en las familias de fragilidad (filtrar, cambiar bordes `>`/`>=`, anadir filas) sirven para validar formulas antes de distribuirlas.
- Base de investigacion para reparacion guiada por relaciones: el dataset sintetico de 8.400 ejemplos y sus verificadores (`dsl.validate`, `generate.reads_table`, `repair_neural.passes_all_tests`) se pueden reutilizar para estudiar reparacion neural guiada por feedback binario.

## Benchmarks y rendimiento

La model card reporta una evaluacion ciega sobre WikiSQL-500 (estudio secundario, `job_207`/`job_208`, commit `db3d2d5980b838982cb5467d6190d42d4869db1b`). Configuracion predeclarada: fp16 fusionado (`four_bit=False`), greedy mas 8 muestras (`temperature=0.8`, `seed=0`, `k=6`, `expand_variants=False`), `combine="union"` con reparacion local CPU; las respuestas Same/Different son simuladas con un oraculo perfecto, no usuarios humanos. La info proporcionada solo incluye parcialmente la primera tabla:

| Accion | Match 13/13 | Wrong on change only | Wrong today | Abstain | Limit | Extra value previews |
|---|---:|---:|---:|---:|---:|---:|
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Dato adicional reportado: de 500 tareas WikiSQL test, la generacion de sesiones con ShowMe-1.5B-v5 devolvio formula en 348 sesiones; una auditoria Same/Different ordenada produjo 94 capturas (51 de 107 errores solo al cambiar, 19 de 37 errores hoy, y 24 de 204 formulas que pasaron las 13 comprobaciones deterministas). No se reportan MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible, ni evaluacion del build GGUF cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3.1 GB de pesos mas overhead de contexto; la longitud de entrenamiento fue `--max-len 2560`.
- Build GGUF Q8_0 en repo separado: disenada para CPU (`jke-kang/showme-1.5b-v7-gguf`), sin evaluacion publicada en la informacion disponible.
- GPU recomendadas: entrenada en A100-80GB (job_189). Para inferencia no se publican requisitos, pero el tamano de 1.5B permite ejecucion en GPU consumer; no se detalla que modelos concretos (RTX 4090, etc.) se hayan probado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (tags del Hub), llama.cpp o Ollama para el build GGUF. vLLM no aparece en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v7 | 1.543.714.304 | no disponible | evaluacion parcial WikiSQL-500; ver seccion de benchmarks | Apache-2.0 | Hugging Face + GGUF Q8_0 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B clase | no disponible | no disponible en la info proporcionada | Apache-2.0 | Hugging Face |
| ShowMe-1.5B-v6 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ShowMe-1.5B-v5 (generador primario por defecto) | no disponible | no disponible | participa en la evaluacion WikiSQL-500 como proponente inicial | no disponible | Hugging Face |

## Limitaciones y advertencias

- Disenado como componente opcional y desactivado por defecto en ShowMe v0.5.0; el generador primario por defecto sigue siendo ShowMe-1.5B-v5 y el motor de reparacion por defecto es reparacion local AST CPU de 1 edicion.
- La evaluacion ciega usada un oraculo perfecto para Same/Different y anade hasta 3 previsualizaciones de valor por reparacion, por lo que no refleja el comportamiento con usuarios humanos.
- Solo soporta ingles (`en`).
- El entrenamiento usa datos sinteticos; el modelo puede no generalizar a tablas reales con distribuciones distintas a las 24 familias sinteticas usadas.
- Los datos externos de benchmarks no se usaron en el fine-tune, pero el pretraining del modelo base puede incluir tablas publicas.
- La evaluacion no cubre el build GGUF Q8_0; su comportamiento puede diferir del fp16.
- Riesgo de alucinacion: no hay datos cuantitativos publicados de tasas de error fuera de la evaluacion WikiSQL parcial; el mecanismo de abstencion (`[]`) mitiga consultas fuera de alcance, pero su cobertura exacta no se detalla.
- La licencia Apache-2.0 permite uso comercial sin restricciones conocidas en la informacion proporcionada.
- La model card advierte de que ciertos tipos de consulta (posicionales, comparaciones entre columnas, rachas, segundo mayor/menor, totales acumulados, percentiles, desviacion estandar, correlacion, pronosticos, fechas relativas, columnas ausentes) estan fuera de alcance y el modelo devuelve `[]`.
- Repo con 0 descargas y 0 likes en la fecha de la informacion; comunidad y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v7
- Build GGUF Q8_0: https://huggingface.co/jke-kang/showme-1.5b-v7-gguf (rev `e2a943000b199e834f91b4fdd9cc80af5b8175df`)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- ShowMe-1.5B-v5: https://huggingface.co/jke-kang/showme-1.5b-v5
- ShowMe-1.5B-v6: https://huggingface.co/jke-kang/showme-1.5b-v6
- Documentacion de evaluacion ciega: `eval/audit/results/README.md` (en el repositorio del proyecto ShowMe)
