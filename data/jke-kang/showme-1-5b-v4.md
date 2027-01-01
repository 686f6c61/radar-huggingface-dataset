# jke-kang/showme-1.5b-v4

## Resumen

ShowMe-1.5B-v4 es un ajuste fino por LoRA de Qwen2.5-Coder-1.5B-Instruct desarrollado por jke-kang para ShowMe (Null Labs), una herramienta de hoja de calculo que traduce preguntas ambiguas en ingles a formulas verificables y compilables en Excel/LibreOffice. En lugar de adivinar silenciosamente la interpretacion de la pregunta, el modelo emite formulas candidatas que se validan mediante pequenas previsualizaciones contrafactuales de la tabla.

El modelo tiene 1.543.714.304 parametros (1.5B), arquitectura transformer Qwen2 derivada del modelo base y esta especializado en generacion de formulas de hoja de calculo, desambiguacion de consultas y filtros de patron de texto. Se entreno con 6.000 ejemplos sinteticos procedurales y alcanza 61/121 tareas numericas y 12/31 tareas de texto en evaluacion estricta con un maximo de una previsualizacion.

Su relevancia radica en ser un modelo pequeno (1.5B) con licencia Apache-2.0 que demuestra un enfoque de desambiguacion interactiva para generacion de formulas, ejecutable en hardware de consumo y orientado a un caso de uso concreto de productividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), derivado de Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 en pesos publicados; existe build GGUF para CPU (no probado en la evaluacion GPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct (Apache-2.0) y se ajusta mediante LoRA de rango 32 y alpha 64 con enmascaramiento de perdida solo en tokens del asistente. El checkpoint seleccionado es `step_0374` (1,0 epoca, `val_loss=0.0085`), elegido frente a `step_0187` (0,5 epocas) y `step_0561` (1,5 epocas) a partir de barridos de desarrollo (`job_080`, `job_088`), y posteriormente fusionado en pesos fp16 independientes (`job_089`).

El entrenamiento se realizo sobre 6.000 ejemplos de entrenamiento y 400 de validacion, generados de forma 100% procedural y sintetica por `scripts/build_training_data_v4.py` (semilla 404, commit `5dbb1e4`), repartidos en 30 dominios procedurales disjuntos (24 de entrenamiento, 6 de validacion retenida) y 28 arquetipos. Cada programa emitido se verifico con `dsl.validate`, `dsl.evaluate`, `dsl.to_excel` (fijo y columna completa), `generate.reads_table` y deduplicacion por sondas de comportamiento. No se incluyo ningun dato de WikiTableQuestions en el conjunto de ajuste fino; no hubo RLHF ni DPO segun la informacion disponible. La ejecucion de entrenamiento fue `job_077` en una RTX 4070 Ti local, con lr `2e-4`, tamano de lote efectivo 16 y 2 epocas totales.

## Capacidades

- Generacion de formulas de hoja de calculo compilables en Excel y LibreOffice (modo array y columna completa).
- Consultas de busqueda en una sola fila (`lookup`) con `first`, `last`, `max` y `min`, devolviendo celdas numericas o de texto (`#N/A` si no hay coincidencia).
- Consultas de grupo "cual" (`group` con `argmax`/`argmin`) que devuelven el nombre del grupo ganador.
- Filtros de patron de texto insensibles a mayusculas: `contains`, `not_contains`, `starts`, `ends`.
- Agregacion `median` (compila a `IFERROR(MEDIAN(...),1/0)`).
- Manejo de tablas desordenadas: columnas de cantidad ("how many <col>"), filas de resumen/pie (`Total`/`Career`), polaridad de rangos y consultas implicitas sobre el sujeto de la tabla.
- Emision de multiples lecturas (multi-reading emission) para desambiguar interpretaciones.
- Abstencion calibrada fuera de alcance (`[]`) ante fechas relativas, aritmetica de fechas, rachas consecutivas, totales acumulados, listas/top-N, segundo mayor, estadisticas no soportadas (desviacion tipica, percentil, correlacion), graficos/ediciones, uniones entre hojas y columnas ausentes.
- Generacion de texto conversacional en ingles (heredada del modelo base).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion asistida de formulas en Excel/LibreOffice: el modelo convierte preguntas en ingles como "Which customer spent the most?" en una formula `group argmax` compilable, validable con `dsl.to_excel` en pipelines de hoja de calculo.
- Desambiguacion interactiva con previsualizaciones contrafactuales: el sistema pide al modelo candidatas y compara interpretaciones sobre tablas de prueba, reduciendo la tasa de formulas erroneas frente a responder a ciegas (40/121 frente a 61/121 con una previsualizacion).
- Automatizacion de informes con filtros de texto: filtros `contains`/`starts`/`ends` permiten construir formulas que segmentan datos por patrones de texto en tablas de clientes o productos.
- Limpieza y agregacion de tablas con filas de resumen: el modelo detecta filas `Total`/`Career` y aplica polaridad correcta de rangos, util en tablas exportadas de sistemas ofimaticos.
- Asistente integrado en herramientas de hoja de calculo de codigo abierto: con 1.5B de parametros y licencia Apache-2.0, puede desplegarse en local para sugerir formulas sin enviar datos a la nube.
- Investigacion sobre generacion neurosimbolica de formulas: proporciona un protocolo de evaluacion con 12 cambios de transferencia sintetica y comprobaciones de equivalencia en LibreOffice (`18.000/18.000` acuerdos en `job_071`).
- Deteccion de peticiones fuera de alcance: la abstencion calibrada evita generar formulas inexistentes en casos como fechas relativas o uniones entre hojas.

## Benchmarks y rendimiento

Evaluacion retenida con protocolo congelado (v0.2, commit `a6c4a21`) sobre dos muestras nuevas de tablas de test de WikiTableQuestions: 200 preguntas numericas (121 con formula de referencia ejecutable) y 58 de texto (31 con referencia ejecutable). La definicion de exito estricto exige que la formula devuelta coincida con la interpretacion de referencia en la tabla original y en los 12 cambios de transferencia sintetica, incluidos los tipos de error exactos. Las propuestas vacias y las abstenciones cuentan como fallos.

| Politica de seleccion | Numerico estricto (/121) | Texto estricto (/31) |
|---|---:|---:|
| Primera propuesta del modelo, sin preguntas | 40 | 8 |
| Preguntar la respuesta exacta de hoy (tabla original) | 50 | 11 |
| Una previsualizacion con edicion aleatoria (media de 20 pruebas) | 50,3 | 11 |
| ShowMe, maximo 1 previsualizacion | 61 (61/200 total) | 12 (12/58 total) |
| ShowMe, maximo 3 previsualizaciones | 71 (71/200 total) | 12 (12/58 total) |
| Techo del conjunto expandido (cualquier coincidencia estricta) | 74 | 12 |

Sensibilidad por remuestreo emparejado de tareas (rango descriptivo sobre 10.000 remuestreos, no cotas poblacionales), con hasta 1 previsualizacion:

| Comparacion | Numerico estricto | Texto estricto |
|---|---|---|
| Frente a primera propuesta | 23 mejor / 2 peor, +17,4 pp [9,9; 24,8] | no reportado |
| Frente a preguntar la respuesta de hoy | 13 mejor / 2 peor, +9,1 pp [3,3; 15,7] | 1 mejor / 0 peor, +3,2 pp [0; 9,7] (evidencia debil) |
| Frente a previsualizacion aleatoria con maximo 1 | 18 mejor / 8 peor, +8,8 pp [3,1; 14,9] | no reportado |

Los fallos devueltos siguen siendo sustanciales: incluso con respuestas simuladas perfectas y hasta 1 previsualizacion, el modelo devolvio una formula que fallo al menos una comprobacion en 44/121 tareas numericas y 11/31 de texto, y se abstuvo (incluidas propuestas vacias) en 16/121 numericas y 8/31 de texto. Con hasta 3 previsualizaciones en numerico, 33 formulas devueltas fallaron y 17 fueron abstenciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas estado de inferencia (el repositorio ocupa 3,1 GB); no se publican cifras de huella total.
- GPU recomendadas para el ajuste fino: RTX 4070 Ti (usada en `job_077`); para inferencia cabe en cualquier GPU con al menos ~4 GB de VRAM.
- Cabe en GPU de consumo: si, con el modelo en fp16; existe un build GGUF cuantizado para CPU, aunque la evaluacion GPU no probo esa build.
- Opciones de despliegue: transformers (libreria principal), TGI (tag `text-generation-inference`), endpoints compatibles con el Hub y llama.cpp/Ollama mediante la build GGUF mencionada; vLLM no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v4 | 1,54B | No disponible | 61/121 numerico y 12/31 texto (estricto, max. 1 previsualizacion) en WikiTableQuestions | Apache-2.0 | Hugging Face (260 descargas, 1 like) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | No disponible | No evaluado en este protocolo | Apache-2.0 | Hugging Face |
| ShowMe-1.5B-v3 (version anterior) | No disponible | No disponible | Protocolo v0.1, sin datos comparables publicados | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion utilizo respuestas simuladas perfectas; no hay estudio con personas, por lo que el rendimiento en uso real puede ser inferior.
- Las tablas de evaluacion son tablas de Wikipedia, no hojas de calculo ofimaticas; las formulas de referencia son interpretaciones propias que coinciden con las respuestas publicadas, no verificadas por los autores.
- Las sondas sinteticas pueden ser poco realistas y la evaluacion GPU no probo la build GGUF cuantizada para CPU.
- Tasa de fallo elevada: con hasta 1 previsualizacion, 44/121 formulas numericas y 11/31 de texto fallaron al menos una comprobacion.
- Solo soporta ingles; las consultas en otros idiomas no estan cubiertas.
- No hay datos de contexto maximo ni de requisitos de memoria total publicados.
- Riesgo de alucinacion en consultas fuera de alcance si la abstencion no se implementa correctamente; el modelo se entreno para devolver `[]` en casos no soportados, pero no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial; el modelo base tambien es Apache-2.0. El conjunto de datos de ajuste fino es 100% sintetico, pero los datos de preentrenamiento del modelo base pueden incluir tablas publicas de Wikipedia, fuera del control del autor.
- La evaluacion solo cubre el caso de generacion de formulas; el soporte de tool calling y agentes no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio ShowMe (Null Labs): no disponible en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
