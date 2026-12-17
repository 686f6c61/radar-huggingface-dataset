# Giuliocc/tacitus-actors-base

## Resumen

`Giuliocc/tacitus-actors-base` es un modelo compacto de token classification (extracción de entidades nombradas por spans exactos) desarrollado por el usuario Giuliocc dentro del proyecto TACITUS. Su propósito es servir como línea base ligera para extracción de actores en inglés, ejecutable íntegramente en navegador o CPU, sin dependencias de GPU. Se publica con el formato de pesos propio del runtime de TACITUS (`model.json` en int16 little-endian con escalas y sesgo por fila), no en safetensors ni GGUF.

El modelo está explícitamente marcado por su autor como "diagnostic-only" y "demoted" para extracción de producto: la ruta recomendada en el toolkit Source Lab es la variante GLiNER fijada por revisión, no estos pesos compactos. Según la propia model card, el modelo compacto obtiene 0,185 de F1 exact-span en el Civic Benchmark (casos ficticios) y 0,264 en extractos de GOV.UK, frente a 0,602 y 0,525 del GLiNER sin ajustar. Su interés, por tanto, es como referencia reproducible, demo de navegador y smoke test offline, no como extractor de producción.

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni licencia en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor describe un runtime propio de features hasheadas y decodificación; no se detalla la topología) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos en int16 little-endian row-major con escalas y sesgo por fila |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | `model.json` (formato propietario del runtime de TACITUS); no safetensors ni GGUF |
| Tarea (pipeline) | token-classification |
| Dataset de entrenamiento | `Giuliocc/tacitus-actors-data` (configuración labeled Few-NERD, 174.936 filas, CC BY-SA 4.0) |
| Revision fijada en quickstart | `c8aa733e82b2d8b814926cbb6556030157b4df24` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: la model card únicamente indica que se apoya en un runtime propio de features hasheadas (feature-hashed) con decodificación incluida, y advierte explícitamente contra interpretar sus puntuaciones como probabilidades calibradas. No se especifica si es un transformer, un clasificador lineal sobre features hasheadas o un híbrido, ni el número de capas, dimensiones o parámetros.

El entrenamiento se apoya en el dataset `Giuliocc/tacitus-actors-data`, en su configuración labeled Few-NERD con 174.936 filas de texto bruto y spans exactos bajo licencia CC BY-SA 4.0. El procedimiento reproducible indicado por el autor es `python -m research.train actors PROCESSED TRAINED` desde el toolkit del Space Source Lab. No se documenta el número de tokens, la composición del dataset, ni si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Extracción de entidades nombradas por spans exactos (offsets en puntos de código) en pasajes en inglés.
- Clasificación de tokens orientada a "actores" (entidades de tipo actor) sobre texto nuevo.
- Ejecución en navegador mediante el Space TACITUS Source Lab, que carga el modelo localmente y analiza pasajes en inglés sin salida a servidor.
- Inferencia offline en CPU mediante `model.json` y el runtime `inference.js` incluido en el código del Space.
- Ejecución por lotes sobre ficheros JSONL mediante el portable runner del toolkit, con esquemas de petición y resultado que especifican la tarea y los offsets exactos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No soporta capacidades multilingües: el autor desaconseja explícitamente su uso para extracción cross-lingual o no inglesa.

## Casos de uso

- Demo interactiva en navegador: cargar `model.json` en el Space Source Lab o en `inference.js` para analizar pasajes en inglés localmente, sin GPU ni backend, útil para mostrar el flujo de extracción de actores a usuarios finales.
- Smoke test offline portable: usar el portable runner sobre pasajes sueltos o lotes JSONL para verificar que el pipeline de extracción y los offsets exactos funcionan en entornos sin red ni GPU.
- Comparación diagnóstica frente a GLiNER: ejecutar el modelo compacto y la ruta GLiNER fijada sobre el mismo conjunto (por ejemplo, el Civic Benchmark) para medir la brecha de calidad (0,185 frente a 0,602 en casos ficticios) y documentar decisiones de selección de modelo.
- Reproducción de entrenamiento: servir como referencia de línea base al ejecutar `python -m research.train actors PROCESSED TRAINED` sobre la configuración labeled Few-NERD, permitiendo comparar cambios en datos o hiperparámetros contra un punto de partida conocido.
- Validación de offsets en pipelines de anotación: comprobar que el decodificador devuelve offsets en puntos de código correctos antes de integrar un extractor de mayor capacidad en una herramienta de etiquetado.
- Educación y prototipado: ilustrar en talleres o documentación cómo se construye un extractor de spans exactos ejecutable en CPU y en navegador, con un formato de pesos compacto y un runtime mínimo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son del Civic Benchmark, con referencias provisionales y conjuntos pequeños según el propio autor:

| Modelo | F1 exact-span (casos ficticios) | F1 exact-span (extractos GOV.UK) |
|---|---|---|
| GLiNER sin ajustar (ruta recomendada) | 0,602 | 0,525 |
| `tacitus-actors-base` (compacto) | 0,185 | 0,264 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU y en navegador, por lo que no requiere GPU.
- GPU recomendadas: no aplica; el autor lo etiqueta explícitamente como `cpu` y `browser-inference`.
- Cabe en cualquier equipo con un navegador moderno o en CPU convencional; no se especifican requisitos mínimos de memoria.
- Opciones de despliegue: runtime `inference.js` del Space Source Lab (navegador), portable runner del toolkit (CPU, pasajes sueltos o lotes JSONL), y carga directa de `model.json` con el runtime propio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos no es safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 exact-span (Civic Benchmark, ficticios / GOV.UK) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Giuliocc/tacitus-actors-base` | no disponible | no disponible | 0,185 / 0,264 | no disponible | Hugging Face, formato `model.json` propio |
| GLiNER sin ajustar (ruta fijada en Source Lab) | no disponible | no disponible | 0,602 / 0,525 | no disponible | Vía toolkit Source Lab |
| Otros extractores NER en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a GLiNER sin ajustar dentro del propio proyecto TACITUS; no se proporcionan datos de alternativas externas.

## Limitaciones y advertencias

- El autor marca el modelo como "diagnostic-only" y "demoted": no debe usarse para extracción de entidades en producción donde importe la calidad de spans exactos.
- No apto para inventarios de actores legales, de cumplimiento normativo o de grado inteligencia.
- No sustituye a la ruta GLiNER fijada en el toolkit Source Lab; la brecha de F1 es de más de 0,3 puntos en ambos conjuntos del Civic Benchmark.
- Las puntuaciones del modelo no son probabilidades calibradas: el autor advierte explícitamente contra interpretarlas como tales, al provenir de features hasheadas.
- Solo inglés: no usar para extracción cross-lingual ni en idiomas distintos del inglés.
- Los conjuntos del Civic Benchmark son pequeños y sus referencias provisionales, por lo que las cifras deben tomarse como orientativas.
- Licencia no disponible: no puede confirmarse si se permite uso comercial; conviene consultar al autor antes de cualquier despliegue.
- Formato de pesos propietario (`model.json` int16 con escalas y sesgo por fila): requiere el runtime proporcionado y no es compatible con ecosistemas estándar como transformers, vLLM o llama.cpp.
- La revisión debe fijarse explícitamente (`c8aa733e82b2d8b814926cbb6556030157b4df24` en el quickstart) para reproducibilidad, dado que el autor indica que `main` cambió desde la escritura del quickstart.
- Riesgo de alucinación de spans y offsets no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-actors-base
- Dataset de entrenamiento y auditoría de splits: https://huggingface.co/datasets/Giuliocc/tacitus-actors-data
- Configuración labeled Few-NERD: https://huggingface.co/datasets/Giuliocc/tacitus-actors-data/viewer/labeled_few_nerd
- Civic Benchmark: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
- Space TACITUS Source Lab: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Toolkit (código de entrenamiento y evaluación): https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Portable runner (documentación): https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
