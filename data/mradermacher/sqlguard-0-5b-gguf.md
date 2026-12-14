# mradermacher/sqlguard-0.5b-GGUF

## Resumen

SQLGuard 0.5B es un modelo de lenguaje especializado en seguridad de bases de datos, orientado a la deteccion de inyeccion SQL y a tareas de text-to-SQL con funciones de guardrail. El modelo base (`vennyvirtuoso/sqlguard-0.5b`) ha sido desarrollado por el usuario vennyvirtuoso y esta construido sobre la arquitectura Qwen2.5, con un ajuste fino mediante PEFT (adaptadores LoRA) sobre un dataset propio denominado SQLGuard. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos de inferencia local y edge.

Con aproximadamente 0,5 mil millones de parametros, el modelo esta pensado para ejecutarse en hardware modesto, incluyendo GPUs de consumo y dispositivos edge, lo que lo hace adecuado como capa de proteccion ligera en pipelines de consultas SQL o como componente de validacion en sistemas de generacion de SQL. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas. La relevancia actual radica en la creciente adopcion de modelos text-to-SQL en produccion, donde un guardrail especializado y de baja latencia puede filtrar consultas maliciosas antes de que lleguen a la base de datos.

La informacion disponible sobre el modelo base es limitada: la model card del repositorio GGUF solo documenta el proceso de cuantizacion y no incluye detalles sobre datos de entrenamiento, benchmarks ni contexto maximo. Esta ficha refleja esa escasez de datos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5, con ajuste fino PEFT/LoRA) |
| Parametros totales | Aproximadamente 0,5B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base original presumiblemente en safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5, una familia de transformers decoder-only con atencion causal estandar. Sobre ese backbone se aplico un ajuste fino mediante PEFT (tecnicas de adaptacion eficiente de parametros, probablemente LoRA), segun las etiquetas de la model card. El dataset de entrenamiento se denomina SQLGuard, aunque no se especifica su tamano, composicion ni el numero de tokens utilizados. No hay informacion sobre si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion.

La innovacion principal del modelo no es arquitectonica sino de dominio: esta especializado en tareas de seguridad SQL (deteccion de inyeccion, validacion de consultas) y text-to-SQL, con soporte para salidas estructuradas (structured outputs) y uso como guardrail. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Deteccion de inyeccion SQL y clasificacion de consultas maliciosas.
- Generacion de SQL a partir de lenguaje natural (text-to-SQL).
- Funcionamiento como guardrail: validacion de consultas antes de su ejecucion.
- Soporte de salidas estructuradas (structured outputs), segun las etiquetas del modelo.
- Conversacional: el modelo esta marcado como apto para uso conversacional.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Filtrado de inyeccion SQL en APIs: el modelo se situa como capa intermedia entre la entrada del usuario y la base de datos, clasificando cada consulta como segura o maliciosa antes de ejecutarla. Su tamano reducido permite latencias bajas en linea.
- Validacion en pipelines text-to-SQL: cuando un modelo generador produce una consulta SQL, SQLGuard actua como segundo modelo que verifica que la consulta no contiene patrones de inyeccion ni operaciones destructivas.
- Despliegue en edge y entornos con recursos limitados: al caber en cuantizaciones de 0,4-0,6 GB, puede ejecutarse en dispositivos con poca VRAM o incluso en CPU, lo que lo hace util en gateways perimetrales o proxies de bases de datos.
- Proteccion de chatbots con acceso a bases de datos: en asistentes conversacionales que traducen preguntas a SQL, el modelo filtra las consultas generadas antes de enviarlas al motor de base de datos.
- Auditoria de consultas en logs: el modelo puede procesar consultas historicas para etiquetar cuales presentan indicios de inyeccion, como parte de una herramienta de analisis forense.
- Componente de guardrail en frameworks de agentes: integrado como validador en un pipeline de agentes que ejecutan SQL, aportando una capa de seguridad adicional de bajo coste computacional.
- Clasificacion de prompts sospechosos: en sistemas donde el usuario introduce texto libre que luego se convierte en SQL, el modelo puede preclasificar entradas antes de pasar al generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en cuantizaciones Q2-Q5, y alrededor de 1,1 GB en f16 (segun los tamanos de fichero publicados).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre, y en la mayoria de CPUs modernas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base tambien puede servirse con transformers y, presumiblemente, con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles; por el tamano (0,5B) se espera una latencia muy baja en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| SQLGuard 0.5B (este) | ~0,5B | No disponible | Seguridad SQL / text-to-SQL | Apache 2.0 |
| Qwen2.5-0.5B | 0,5B | 32K (segun documentacion de Qwen2.5) | Generalista | Apache 2.0 |
| Qwen2.5-Coder-0.5B | 0,5B | 32K (segun documentacion de Qwen2.5) | Codigo | Apache 2.0 |

SQLGuard se diferencia de los modelos generalistas de Qwen2.5 por su ajuste fino especifico en seguridad SQL, pero no hay benchmarks que permitan afirmar que supere a los modelos base en esa tarea.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que el rendimiento real en deteccion de inyeccion SQL es desconocido.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso con consultas o esquemas extensos.
- Riesgo de alucinacion inherente a los modelos de 0,5B, especialmente en tareas de generacion de SQL complejo.
- Al ser un modelo especializado pequeno, puede tener sesgos derivados del dataset SQLGuard, cuya composicion no se ha publicado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original y de los adaptadores PEFT.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se dispone de informacion sobre el proceso de cuantizacion mas alla de los tipos ofrecidos; las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad en un modelo tan pequeno.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sqlguard-0.5b-GGUF
- Modelo base: https://huggingface.co/vennyvirtuoso/sqlguard-0.5b
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#sqlguard-0.5b-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
