# flintglass/PrismSQL-9B-GGUF

## Resumen

PrismSQL-9B-GGUF es la colección de cuantizaciones GGUF oficiales del modelo PrismSQL-9B, un especialista en text-to-SQL desarrollado por Flintglass Labs y publicado bajo licencia Apache 2.0. El modelo base parte de Qwen3.5-9B y ha sido afinado específicamente para traducir lenguaje natural a consultas SQL válidas, con especial énfasis en SQLite. Esta versión GGUF está pensada para su ejecución con llama.cpp y Ollama, lo que permite desplegar el modelo en hardware de consumo.

Con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y un enfoque declarado en eficiencia de salida (28,6 tokens de media por consulta), el modelo se posiciona como una alternativa práctica para integrar generación de SQL en pipelines de datos, asistentes de bases de datos y herramientas de análisis. La relevancia actual radica en su combinación de licencia permisiva, formato cuantizado listo para producción y un rendimiento declarado de 82,00% de precisión de ejecución en SQLite en vivo.

La ficha se centra en la variante GGUF, aunque se referencian datos del modelo base cuando están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles especificos no disponibles) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuracion recomendada en el quickstart; maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles y multilingue (segun tags de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base dispone de BF16 y pesos LoRA |

## Arquitectura y entrenamiento

La informacion disponible indica que PrismSQL-9B deriva de Qwen/Qwen3.5-9B, un transformer de aproximadamente 9,2 mil millones de parametros, y que ha sido especializado mediante fine-tuning para text-to-SQL. La model card de la variante GGUF no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

El aspecto tecnico mas destacable es la optimizacion para outputs cortos: el modelo reporta 28,6 tokens de media por consulta, lo que reduce latencia y coste de inferencia en comparacion con aproximaciones que generan razonamiento extenso. Las cuantizaciones GGUF oficiales cubren desde 4 bits (Q4_K_M, ~5,5 GB) hasta 8 bits (Q8_0, ~9,2 GB), y el quickstart recomienda `llama-server` con `--jinja` y `--ctx-size 16384`.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural, con foco en SQLite.
- Especializacion declarada en consultas complejas: agregaciones, joins simples, multi-join y funciones de ventana.
- Salidas compactas (media de 28,6 tokens), adecuadas para entornos de baja latencia.
- Soporte multilingue segun los tags del modelo (ingles y multilingue).
- Ejecucion local mediante llama.cpp y Ollama en formato GGUF.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags).
- No se dispone de informacion sobre tool calling, function calling, modo thinking, vision o audio en la documentacion proporcionada.

## Casos de uso

- Asistentes de bases de datos: el modelo traduce preguntas en lenguaje natural a SQL ejecutable sobre SQLite, lo que permite a usuarios no tecnicos consultar datos sin escribir codigo.
- Generacion de SQL en pipelines de analitica: integrado via llama-server, puede recibir esquemas de tablas y preguntas para producir consultas que se ejecutan automaticamente en procesos ETL o informes.
- Herramientas de BI y dashboards: con 28,6 tokens de media por consulta, la latencia es baja y encaja en interfaces interactivas donde el usuario espera respuesta inmediata.
- Desarrollo y depuracion de consultas: util para generar variantes de una consulta (agregaciones, joins, window functions) y comparar resultados en entornos de prueba.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (~5,5 GB) permite ejecutar el modelo en GPU de 8 GB de VRAM o en Apple Silicon, lo que facilita prototipos locales sin infraestructura cloud.
- Educacion y formacion en SQL: el modelo puede explicar o generar consultas a partir de enunciados, sirviendo como apoyo en cursos y tutoriales.
- Automatizacion de informes sobre bases de datos SQLite embebidas: aplicaciones de escritorio o moviles que incorporan SQLite pueden usar el modelo para generar consultas dinamicas segun la peticion del usuario.

## Benchmarks y rendimiento

Los datos disponibles en la model card corresponden al modelo base PrismSQL-9B:

| Benchmark | PrismSQL-9B | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| Precision de ejecucion SQLite en vivo (1.000 consultas) | 82,00% | no disponible | no disponible |
| SQL complejo | 74,51% | no disponible | +5,66 pts |
| Agregacion | no disponible | no disponible | +7,1 pts |
| Join simple | no disponible | no disponible | +5,7 pts |
| Multi-join | no disponible | no disponible | +5,9 pts |
| Funciones de ventana | no disponible | no disponible | +4,6 pts |
| Tokens medios por consulta | 28,6 | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q4_K_M ~5,5 GB, Q5_K_M ~6,3 GB, Q6_K ~7,1 GB, Q8_0 ~9,2 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090; en el extremo inferior, Q4_K_M puede ejecutarse en 8 GB de VRAM.
- Apple Silicon: la model card indica compatibilidad con Apple Silicon para la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF. El quickstart recomienda `llama-server -hf flintglass/PrismSQL-9B-GGUF:Q4_K_M --jinja --ctx-size 16384 --port 8080`.
- Latencia y throughput: no disponibles en la informacion proporcionada; la media de 28,6 tokens por consulta sugiere respuestas cortas y rapidas, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismSQL-9B-GGUF | 9,2B | 16.384 (recomendado) | Text-to-SQL (SQLite) | Apache 2.0 | GGUF |
| Qwen3.5-9B | ~9B | no disponible | Generico | no disponible | BF16, safetensors |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | Text-to-SQL | no disponible | no disponible |

La unica comparacion documentada es frente a Qwen3.5-9B, del que deriva: PrismSQL-9B reporta +5,66 puntos en SQL complejo y mejoras de entre 4,6 y 7,1 puntos en agregaciones, joins y funciones de ventana. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en text-to-SQL y SQLite; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no esta documentado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de robustez fuera del benchmark de ejecucion SQLite.
- La longitud de contexto recomendada es de 16.384 tokens; esquemas de base de datos muy extensos podrian superar esa ventana.
- El soporte de idiomas se declara como ingles y multilingue, pero no se detalla el nivel de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B podria tener condiciones adicionales que no se detallan en la informacion disponible; se recomienda verificar la licencia del modelo base antes de un despliegue comercial.
- Las cuantizaciones de 4 y 5 bits pueden degradar ligeramente la precision respecto a Q8_0 o BF16; para evaluaciones de referencia se recomienda Q8_0.
- El modelo no debe usarse para generar SQL sobre bases de datos sin validacion previa en produccion, dado el riesgo de consultas incorrectas o destructivas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B-GGUF
- Modelo base PrismSQL-9B: https://huggingface.co/flintglass/PrismSQL-9B
- Modelo base de origen Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Flintglass Labs: no disponible
