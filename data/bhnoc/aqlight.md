# bhnoc/AQLight

## Resumen

AQLight es un modelo de generación de texto especializado en traducción de lenguaje natural a SQL para Amazon Athena (motor Trino/Presto), desarrollado por el equipo del NOC de Black Hat (bhnoc) para su plataforma NOCgentic. Se trata de un fine-tuning mediante LoRA del modelo Qwen2.5-Coder-7B-Instruct, con el adaptador fusionado en los pesos base en bf16. Su función concreta es convertir preguntas en inglés planteadas por analistas de seguridad en una única consulta SQL válida sobre tablas de logs de red estilo Zeek/Corelight (conn, dns, http, ssl, files y alertas Suricata).

El modelo tiene 7.615.616.512 parámetros y una arquitectura transformer decoder-only heredada de Qwen2.5-Coder. Su rasgo distintivo es que no memoriza el esquema de tablas: requiere que el prompt de sistema incluya el esquema completo (unos 8.200 tokens) con los nombres de columnas, por lo que necesita una ventana de contexto de al menos 12.000 tokens (en producción se sirve a 32k). Sin ese esquema, o con uno distinto, genera columnas y tablas inventadas.

Es relevante ahora porque demuestra un patrón práctico de especialización vertical: un modelo de 7B ajustado con solo 907 pares pregunta/SQL, validados contra Athena real mediante `EXPLAIN`, alcanza un 95% de consultas que pasan el parser y referencian tablas y columnas existentes. Está publicado con licencia Apache-2.0 y disponible tanto en safetensors como en GGUF cuantizado q4_k_m (4,4 GB), lo que permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k en produccion; minimo recomendado 12k (esquema de ~8,2k tokens en el prompt) |
| Tipos de cuantizacion | bf16 (safetensors) y q4_k_m (GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (bf16) y GGUF (q4_k_m) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct (revision `c03e6d358207e414f1eca0bb1891e29f1db0e242`), un transformer decoder-only de 7B parámetros. Sobre él se aplicó QLoRA con Unsloth: rango 32, alpha 64, dropout 0, adaptadores en todas las proyecciones de atención y MLP, 3 épocas, tasa de aprendizaje 2e-4 con scheduler coseno y 3% de warmup, batch efectivo 16, longitud máxima 9216 y optimizador `paged_adamw_8bit` con semilla 42. El cálculo de la pérdida se restringió únicamente a la respuesta del asistente (`train_on_responses_only`); sin esa máscara, más del 90% del gradiente se dedicaba a recitar el bloque de esquema repetido y el modelo degradaba. El adaptador se fusionó en los pesos base bf16 mediante `W + (B·A)·alpha/r`.

El conjunto de entrenamiento consta de 907 pares de pregunta en lenguaje natural y consulta SQL que cubren unas 50 tablas, más un conjunto de validación reservado. Un LLM profesor (Google `gemini-3.5-flash-lite`) generó los candidatos contra el esquema real, y cada consulta se verificó contra Athena en vivo con `EXPLAIN`, descartando o reparando las inválidas. Los datos no se han publicado. El prompt de sistema de todos los ejemplos incluye el esquema completo de tablas e instruye al modelo a emitir nombres de tabla sin cualificador de base de datos, filtrar la partición `dt`, calcular fechas con `current_date`/`date_add` en lugar de literales y terminar siempre con `LIMIT`.

## Capacidades

- Generación de consultas SQL para Athena/Trino/Presto a partir de preguntas en inglés sobre logs de red Zeek/Corelight.
- Lectura del esquema desde el prompt de sistema para referenciar tablas y columnas reales (conn, dns, http, ssl, files, alertas Suricata).
- Aplicación de convenciones de consulta: filtrado de partición `dt`, fechas relativas con `current_date`/`date_add`, `LIMIT` obligatorio y nombres de tabla sin cualificador.
- Generación de una única consulta `SELECT` por petición (no conversacional multi-turno).
- Decodificación greedy recomendada para resultados deterministas.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Triaje de alertas de seguridad: un analista de un SOC pregunta en inglés "top 10 IPs origen por bytes enviados hoy" y el modelo devuelve la consulta Athena lista para ejecutar sobre tablas `conn`, reduciendo el tiempo de escritura manual de SQL.
- Investigación de amenazas (threat hunting): consultas sobre tablas `dns`, `http` y `ssl` para localizar dominios o certificados sospechosos, con filtrado automático de la partición `dt` para limitar el coste de escaneo.
- Automatización en la plataforma NOCgentic: integración como "carril local" que traduce preguntas de operadores a SQL ejecutable en un pipeline con rol de solo lectura, validación de que la salida es un único `SELECT` y reintento con el error devuelto.
- Análisis de tráfico en entornos de eventos (como el NOC de Black Hat): consultas ad hoc sobre logs de red capturados durante el evento para responder preguntas operativas en tiempo casi real.
- Despliegue en hardware modesto: la variante GGUF q4_k_m (4,4 GB) permite servir el modelo en estaciones de trabajo o portátiles con GPU de consumo para analistas que no tienen acceso a infraestructura en la nube.
- Generación de informes operativos: a partir de una pregunta de negocio o seguridad, obtener la consulta que alimente un panel o exportación de métricas de red.
- Formación de analistas: uso como asistente que muestra la consulta SQL equivalente a una pregunta, útil para aprender el esquema y las convenciones de Athena.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Conjunto reservado (48 preguntas) | 46/48 (95%) pasan `EXPLAIN` en Athena | Mide que la consulta parsea y referencia tablas/columnas reales; no prueba correccion del resultado |
| Version anterior v3 (100 casos, sin esquema en prompt, 9 tablas) | 0,962 | Benchmark con verificacion de resultados; v4.4 no re-evaluado en el |
| Consistencia bf16 vs GGUF produccion | 10/12 preguntas identicas a temperatura 0 | Las 2 restantes difieren solo en un alias de columna y en `ORDER BY count` vs `ORDER BY CAST(COUNT(*) AS bigint)` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15,2 GB de pesos, más overhead de activaciones y caché KV; se recomienda GPU con 24 GB o más.
- VRAM estimada en q4_k_m GGUF: unos 4,4 GB de pesos, más contexto; cabe en GPU de consumo de 8 GB o más.
- GPU recomendadas: A100, H100 o L40S para bf16 en producción; RTX 4090 (24 GB) para bf16 en estación de trabajo; RTX 3060/4060 (8-12 GB) o superiores para la variante GGUF.
- Cabe en GPU de consumo: sí, con la variante GGUF q4_k_m en GPUs de 8 GB o más.
- Opciones de despliegue: transformers (bf16), llama.cpp y Ollama (GGUF con Modelfile incluido), text-generation-inference (tag `text-generation-inference` en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AQLight | 7,6B | 32k en produccion (min. 12k) | Text-to-SQL Athena/Trino sobre logs Zeek | Apache-2.0 | HF: safetensors, GGUF, LoRA |
| Qwen2.5-Coder-7B-Instruct (base) | 7,6B | 32k (segun modelo base) | Codigo y texto general | Apache-2.0 | HF |
| Alternativas text-to-SQL de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos especializados en text-to-SQL no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen2.5-Coder-7B-Instruct, del que AQLight hereda arquitectura y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para SQL de Athena/Trino sobre tablas estilo Zeek/Corelight; no validado en otros dialectos ni esquemas.
- Requiere el esquema completo en el prompt de sistema (fichero `system_prompt.txt`); sin él o con un esquema distinto inventa columnas y tablas.
- No es un modelo conversacional ni de código general; puede haber perdido parte de su capacidad general tras el fine-tuning.
- Genera consultas más simples que un modelo de frontera en preguntas de threat hunting abiertas.
- El 95% de `EXPLAIN` correcto no garantiza que el resultado responda correctamente a la pregunta.
- Nunca ejecutar su salida con permisos de escritura: validar que es un único `SELECT`, usar rol de solo lectura, limitar el tamaño de escaneo y devolver errores para reintento. Un modelo que escribe SQL a partir de texto no confiable puede ser manipulado para generar SQL no deseado.
- Calidad medida solo con preguntas en inglés; no hay evaluación multilingüe.
- Los pesos bf16 y el GGUF de producción no son idénticos bit a bit (procedimientos de fusión distintos), aunque la divergencia observada en pruebas fue mínima.
- Riesgo de sesgo y alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhnoc/AQLight
- Repositorio GGUF: https://huggingface.co/bhnoc/AQLight-GGUF
- Repositorio LoRA: https://huggingface.co/bhnoc/AQLight-LoRA
- Prompt de sistema: https://huggingface.co/bhnoc/AQLight/blob/main/system_prompt.txt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
