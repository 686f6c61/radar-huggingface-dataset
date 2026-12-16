# monushar/qwen2.5-coder-3b-text2sql-gguf

## Resumen

`monushar/qwen2.5-coder-3b-text2sql-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba, especializado en la tarea de text2sql (conversion de lenguaje natural a consultas SQL). Lo publica el usuario monushar en Hugging Face y se distribuye en formato GGUF cuantizado para su uso con llama.cpp y Ollama.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 3.085.938.688 parametros en total (aproximadamente 3,1 mil millones), y ha sido entrenado y convertido a GGUF mediante Unsloth, una libreria de fine-tuning optimizada para reducir el consumo de memoria y acelerar el entrenamiento. El repositorio ocupa 1,9 GB e incluye un unico archivo cuantizado en Q4_K_M.

Su relevancia practica radica en que ofrece una solucion ligera y desplegable en local para generar consultas SQL a partir de instrucciones en lenguaje natural, un caso de uso frecuente en pipelines de datos, asistentes de BI y herramientas de analitica conversacional. Al estar en formato GGUF, puede ejecutarse en hardware de consumo sin necesidad de GPU dedicada de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (~3,1 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors no publicado en este repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only con atencion completa, entrenado originalmente por Alibaba sobre un corpus masivo de codigo y texto. Sobre esa base, el autor ha realizado un fine-tuning especifico para text2sql y ha convertido los pesos a GGUF mediante Unsloth, que segun la model card permitio entrenar "2x mas rapido".

No se proporcionan en la informacion disponible detalles sobre el dataset de fine-tuning (numero de ejemplos, esquemas de bases de datos, composicion), ni sobre si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se especifica la longitud de contexto utilizada durante el ajuste ni si se modifico la ventana de contexto original del modelo base.

## Capacidades

- Generacion de consultas SQL a partir de descripciones en lenguaje natural (text2sql), que es la capacidad principal del ajuste.
- Generacion de texto y codigo general, heredada del modelo base Qwen2.5-Coder-3B-Instruct.
- Razonamiento sobre esquemas de bases de datos y estructuras de tablas, en la medida en que el fine-tuning lo haya reforzado.
- Conversacion multi-turno (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido (thinking mode) en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistentes de analitica conversacional: el modelo traduce preguntas de negocio ("cuales fueron las ventas del ultimo trimestre por region") a consultas SQL ejecutables, integrandose en interfaces de chat sobre bases de datos relacionales.
- Generacion de consultas en pipelines de BI: permite a usuarios no tecnicos obtener datos sin escribir SQL, reduciendo la dependencia del equipo de datos.
- Automatizacion de informes: el modelo puede generar consultas parametrizadas a partir de plantillas en lenguaje natural para alimentar dashboards o procesos ETL.
- Educacion y formacion en SQL: sirve como herramienta de apoyo para que estudiantes comparen su consulta manual con una generada automaticamente a partir de la descripcion del problema.
- Prototipado rapido de consultas: en fases de exploracion de datos, el modelo acelera la escritura de consultas complejas (joins, agregaciones, subconsultas) a partir de requisitos informales.
- Despliegue en local con Ollama: al incluir un Modelfile de Ollama, puede ejecutarse en estaciones de trabajo sin conexion a internet, util en entornos con requisitos de privacidad de datos.
- Integracion en herramientas de desarrollo: mediante llama.cpp y el flag `--jinja`, puede incorporarse a scripts CLI o a servicios internos que necesiten generar SQL bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M de un modelo de ~3,1 B parametros ocupa aproximadamente 1,9 GB en disco; en memoria durante la inferencia se requiere del orden de 2-3 GB de VRAM/RAM, dependiendo del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) es suficiente para el archivo Q4_K_M. Para mayor velocidad y contextos largos, se recomiendan RTX 4090, A100 o H100, aunque el modelo esta claramente orientado a hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf monushar/qwen2.5-coder-3b-text2sql-gguf --jinja`), Ollama (incluye Modelfile), y cualquier runtime compatible con GGUF (por ejemplo, LM Studio o servidores basados en llama.cpp). No se menciona soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| monushar/qwen2.5-coder-3b-text2sql-gguf | ~3,1 B | No disponible | Text2SQL (fine-tune) | No disponible | GGUF Q4_K_M |
| Qwen2.5-Coder-3B-Instruct (base) | ~3,1 B | 32.768 tokens (segun documentacion publica del modelo base) | Codigo general | Apache 2.0 (segun documentacion publica del modelo base) | Safetensors, GGUF |
| CodeLlama-7B-Instruct | ~6,7 B | 16.384 tokens (segun documentacion publica) | Codigo general | Llama 2 Community License | Safetensors, GGUF |
| sqlcoder-7b-2 | ~7 B | 4.096 tokens (segun documentacion publica) | Text2SQL | No comercial (segun documentacion publica) | Safetensors, GGUF |

Nota: los datos de los modelos comparativos provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen como referencia orientativa. Para el modelo objeto de la ficha, la mayoria de especificaciones no estan disponibles en el repositorio.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base Qwen2.5-Coder-3B-Instruct (Apache 2.0 segun documentacion publica) antes de un despliegue comercial.
- No se documenta el dataset de fine-tuning, por lo que no es posible evaluar sesgos introducidos durante el ajuste ni la calidad de las consultas SQL generadas en dominios no cubiertos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir nombres de tablas, columnas o sintaxis SQL inexistentes; se recomienda validar las consultas generadas contra el esquema real antes de ejecutarlas.
- Longitud de contexto no disponible: se desconoce si el fine-tuning preservo la ventana original del modelo base, lo que limita el uso con esquemas de bases de datos extensos.
- Idiomas soportados no disponibles: aunque el modelo base Qwen2.5-Coder tiene soporte multilingue, no se confirma que el fine-tuning lo mantenga.
- Un unico archivo cuantizado (Q4_K_M): no se ofrecen otras precisiones (Q5, Q6, Q8, FP16) en el repositorio, lo que limita el ajuste fino de la relacion calidad/rendimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay evidencia publica de validacion por la comunidad.
- La model card no incluye ejemplos de prompts, formato de entrada esperado ni resultados de evaluacion, lo que dificulta su integracion directa en produccion sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/monushar/qwen2.5-coder-3b-text2sql-gguf
- Unsloth (herramienta de fine-tuning y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-Coder-3B-Instruct (referencia): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
