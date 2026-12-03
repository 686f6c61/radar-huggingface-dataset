# flintglass/PrismSQL-27B-GGUF

## Resumen

PrismSQL-27B es un modelo especializado en text-to-SQL desarrollado por flintglass, construido sobre la arquitectura Qwen3 y afinado específicamente para la generación de consultas SQL verificadas mediante ejecución real contra SQLite. Esta ficha cubre la versión GGUF del modelo, publicada por el mismo autor para facilitar su despliegue en entornos con llama.cpp y Ollama. El modelo cuenta con 27.320.697.856 parámetros totales y se distribuye bajo licencia Apache 2.0.

El modelo se presenta como un especialista "on-policy" verificado por ejecución en SQLite en vivo, lo que significa que las consultas generadas se validan ejecutándolas contra bases de datos reales durante el proceso de entrenamiento y evaluación. Según la model card, alcanza un 81,90% en la métrica global, un 73,86% en SQL complejo y un 65,03% en Macro, con una reducción media de 27 tokens por consulta respecto a la referencia.

La relevancia de esta publicación radica en su empaquetado GGUF listo para producción: ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q6_K) pensadas para GPUs de consumo de 24 GB en adelante y para Apple Silicon, con integración directa en llama-server y Ollama. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el quickstart sugiere `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 59,1 GB) |

## Arquitectura y entrenamiento

El modelo base es flintglass/PrismSQL-27B, un afinamiento de la familia Qwen3 con 27.320.697.856 parámetros. La model card lo describe como un especialista "Pure On-Policy Live-SQLite Execution-Verified Text-to-SQL", es decir, entrenado con un bucle on-policy en el que las consultas generadas se ejecutan contra bases SQLite reales y se verifican por su resultado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es la verificación por ejecución en vivo y la optimización de la longitud de salida: la model card reporta una reducción media de 27 tokens por consulta (un 27% menos), lo que indica un entrenamiento orientado a producir SQL limpio y conciso. Esta versión GGUF es una cuantización del modelo base y no introduce cambios arquitectónicos; su valor está en el empaquetado para llama.cpp y Ollama con pesos verificados.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural (text-to-SQL), incluyendo consultas complejas con joins, subconsultas y agregaciones.
- Verificación por ejecución: el modelo está entrenado para producir SQL que se ejecuta correctamente contra SQLite.
- Producción de SQL limpio y conciso, con una reducción media del 27% en tokens de salida.
- Conversación multi-turno (etiqueta `conversational` en el repo).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Integración con llama.cpp (llama-server con `--jinja`) y Ollama.
- Capacidades multilingües: solo inglés declarado.
- Tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de análisis de datos: el modelo traduce preguntas en lenguaje natural a consultas SQLite ejecutables, lo que permite a usuarios no técnicos consultar bases de datos sin escribir SQL.
- Herramientas de BI y dashboards: integración en pipelines que generan consultas bajo demanda sobre esquemas conocidos, aprovechando la verificación por ejecución para reducir errores en producción.
- Generación de SQL en aplicaciones internas: dado su enfoque en SQL limpio y conciso (27% menos tokens), reduce coste de inferencia y latencia en servicios con muchas peticiones.
- Automatización de tareas de reporting: generación de consultas de agregación y agrupación para informes periódicos sobre bases SQLite embebidas.
- Despliegue en local o en el borde: las cuantizaciones Q4_K_M (~16,5 GB) y Q5_K_M (~19,5 GB) permiten ejecutar el modelo en una GPU de 24 GB o en Apple Silicon, útil para entornos con requisitos de privacidad de datos.
- Prototipado rápido con Ollama: `ollama run hf.co/flintglass/PrismSQL-27B-GGUF:Q4_K_M` permite validar el comportamiento del modelo en minutos sin infraestructura compleja.
- Evaluación de esquemas y depuración de consultas: el modelo puede servir para generar consultas candidatas que luego se validan por ejecución, como paso previo a su revisión humana.

## Benchmarks y rendimiento

Datos reportados en la model card del modelo base:

| Metrica | Resultado | Variacion |
|---|---|---|
| Overall | 81,90% | +2,40 pts |
| Complex SQL | 73,86% | +5,01 pts |
| Macro | 65,03% | +4,02 pts |
| Raw Clean SQL | 88,5% | +84,5 pts |
| Tokens medios por consulta | 27,0 | -27% |

No se especifica en la información disponible la referencia contra la que se calculan las variaciones ni los conjuntos de evaluación empleados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~16,5 GB, Q5_K_M ~19,5 GB, Q6_K ~22,5 GB (según la model card).
- GPU recomendadas: 24 GB de VRAM para Q4_K_M y Q5_K_M; 32 GB o más para Q6_K; Apple Silicon como alternativa.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (por ejemplo, RTX 4090) con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-server con `--ctx-size 16384 --jinja`), Ollama (`ollama run hf.co/flintglass/PrismSQL-27B-GGUF:Q4_K_M`); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye una tabla comparativa con alternativas de la misma categoría (especialistas text-to-SQL o modelos de ~27B), por lo que no es posible establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismSQL-27B (GGUF) | 27,3B | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: solo se declara soporte para inglés; el rendimiento en otros idiomas no está documentado.
- Especialización estrecha: el modelo está afinado para text-to-SQL sobre SQLite; su uso fuera de ese dominio (generación de texto general, código no SQL, razonamiento abierto) no está validado.
- Riesgo de alucinación: como todo modelo generativo, puede producir consultas sintácticamente válidas pero semánticamente incorrectas; la verificación por ejecución reduce pero no elimina este riesgo.
- Contexto: la longitud de contexto no se especifica en la model card; el quickstart sugiere 16384 tokens, pero no se confirma como máximo oficial.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3 y del modelo base flintglass/PrismSQL-27B.
- Producción: no se publican datos de latencia ni throughput; conviene validar el rendimiento en el hardware objetivo antes de desplegar.
- Cuantización: las versiones GGUF pueden presentar ligeras pérdidas de precisión respecto al modelo en safetensors; la model card no reporta métricas por cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-27B
