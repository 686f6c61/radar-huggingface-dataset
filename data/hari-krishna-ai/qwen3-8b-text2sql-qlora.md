# hari-krishna-ai/qwen3-8b-text2sql-qlora

## Resumen

El modelo `hari-krishna-ai/qwen3-8b-text2sql-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen3-8B de Alibaba, especializado en la conversion de lenguaje natural a consultas SQL para PostgreSQL en un esquema empresarial concreto de 12 tablas (ventas, catalogo, logistica y recursos humanos). Lo desarrolla el usuario independiente hari-krishna-ai y resuelve el problema de la generacion automatica de consultas ejecutables a partir de preguntas de negocio, evaluadas por ejecucion real contra una base de datos PostgreSQL.

La relevancia del adaptador reside en su evaluacion estrictamente basada en ejecucion: cada prediccion se ejecuta contra una base de datos real y se compara el conjunto de resultados con el de la consulta de referencia, sin similitud de cadenas. Segun la model card, la precision de ejecucion estricta paso del 10,82 % al 50,99 % en 453 preguntas retenidas, y hasta el 52,10 % con un bucle de autocorreccion de un paso. El autor advierte que la mayor parte de la mejora proviene de que el modelo aprende las convenciones de columnas de esta base de datos concreta, no de una mejora dramatica en la logica SQL.

Se trata de un adaptador pequeno (0,2 GB en el repositorio) que requiere el modelo base Qwen3-8B. La model card indica que existe una segunda iteracion (`qwen3-8b-text2sql-qlora-v2`) que la supera con un 70,86 % de precision, por lo que este adaptador debe considerarse una version historica y reproducible mas que la opcion recomendada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 4.761.498.624 (modelo base); adaptador entrenable: 43.646.976 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (longitud de secuencia); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo en fp16 (usado en entrenamiento e inferencia de ejemplo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento fue QLoRA sobre una unica GPU Tesla T4 (nivel gratuito de Kaggle), durante una epoca y 4 horas y 53 minutos. Se cuantizo el modelo base en 4-bit NF4 con doble cuantizacion y computo en fp16, con rango LoRA 16, alpha 32 y dropout 0,05, aplicado a todos los modulos de atencion y MLP (`q,k,v,o,gate,up,down`). Los parametros entrenables fueron 43.646.976 de 4.761.498.624 (0,917 %). Se uso optimizador paged 8-bit AdamW, tasa de aprendizaje 2e-4 con decaimiento coseno y 3 % de warmup, batch efectivo 16 y 134 pasos de optimizacion, con semilla 20260808.

Una decision tecnica destacable es el uso de perdida solo en la completacion (completion-only loss), enmascarando el prompt con `-100`. Cada ejemplo consta de unos 1.490 tokens de prompt y unos 46 de completacion, y el prompt es aproximadamente un 97 % de esquema de base de datos, identico byte a byte en los 2.133 ejemplos. Entrenar sobre la secuencia completa habria dirigido casi todo el gradiente a memorizar un esquema que el modelo recibe en inferencia. La cuota de tokens supervisados fue del 3,01 %. La perdida de entrenamiento paso de 4,10 a 0,006 y la de evaluacion de 0,475 a 0,335. El dataset de entrenamiento y su composicion no se detallan en la informacion disponible.

## Capacidades

- Generacion de consultas SQL para PostgreSQL a partir de preguntas de negocio en ingles, limitadas a un esquema concreto de 12 tablas.
- Generacion de una unica sentencia SELECT (el prompt del sistema prohibe modificaciones de datos).
- Uso de sintaxis PostgreSQL, incluida la consideracion de LEFT JOIN cuando una clave foranea es anulable.
- Soporte de plantilla de chat conversacional con roles system y user.
- Modo de no razonamiento obligatorio: la inferencia requiere `enable_thinking=False` y el sufijo `/no_think` en el turno de usuario.
- Autocorreccion en un paso: la model card reporta un bucle de un paso que eleva la precision del 50,99 % al 52,10 %.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni matematicas generales; el adaptador esta especializado exclusivamente en text-to-SQL.

## Casos de uso

- Analitica de autoservicio interna: empleados de negocio formulan preguntas en lenguaje natural sobre ventas, catalogo, logistica o RR. HH. y el adaptador las traduce a SELECT ejecutables sobre el esquema empresarial de 12 tablas, reduciendo la dependencia del equipo de datos.
- Generacion de informes bajo demanda: integrado en un backend que recibe una pregunta y devuelve la consulta SQL para ejecutarla contra PostgreSQL, con el esquema inyectado en el prompt en cada peticion.
- Asistente para analistas junior: sugiere consultas SQL correctas sobre un esquema conocido, sirviendo como punto de partida que el analista revisa antes de ejecutar.
- Prototipado de interfaces de consulta: permite validar rapidamente una experiencia de pregunta-respuesta sobre base de datos antes de invertir en un modelo mayor o en ingenieria de prompts mas compleja.
- Evaluacion comparativa de tecnicas de ajuste: al documentar fingerprints de prompt y esquema, semilla y curvas de perdida, sirve como referencia reproducible para experimentos de QLoRA en text-to-SQL.
- Filtrado y preprocesado de datos: al generar solo SELECT, puede usarse en pipelines que necesitan construir consultas de lectura para extraer subconjuntos de datos a partir de descripciones en lenguaje natural.
- Base para iteraciones posteriores: util como punto de partida documentado para quien quiera reproducir el entrenamiento o comparar con la version v2 del mismo autor.

## Benchmarks y rendimiento

La evaluacion es de ejecucion estricta sobre 453 preguntas retenidas, con el mismo prompt, esquema, base de datos y ejecutor; solo cambian los pesos.

| Metrica | Modelo base Qwen3-8B | Adaptador iteracion 1 | Adaptador + autocorreccion 1 paso |
|---|---|---|---|
| Precision de ejecucion estricta | 10,82 % | 50,99 % | 52,10 % |

Nota del autor: al replicar las predicciones de este adaptador contra el benchmark de la version v2 se obtiene un 40,18 %, no un 52,10 %, y la diferencia se debe enteramente a convenciones de columnas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card carga el base en 4-bit NF4, lo que situa el modelo en torno a 5-6 GB de pesos; con contexto de 2048 y margen de activaciones, se recomienda al menos 8-10 GB de VRAM.
- GPU recomendadas: Tesla T4 (validada en entrenamiento), RTX 3090, RTX 4090, A100 y H100. Cabe en GPUs de consumo con 8 GB o mas en cuantizacion de 4 bits.
- Despliegue: transformers + PEFT + bitsandbytes segun el ejemplo oficial. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA, requeriria fusion con el base o soporte de adaptadores del servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-text2sql-qlora (este) | 8B base + 43,6M adaptador | 2048 en entrenamiento | Adaptador LoRA text-to-SQL para PostgreSQL | apache-2.0 | Hugging Face |
| qwen3-8b-text2sql-qlora-v2 | 8B base + adaptador | no disponible | Iteracion 2 del mismo autor, 70,86 % de precision | apache-2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible | Modelo generalista sin ajuste SQL | apache-2.0 | Hugging Face |

La comparativa con otros adaptadores text-to-SQL publicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado para un unico esquema de 12 tablas y 5.455 caracteres; con otros esquemas o convenciones de columnas el rendimiento cae drasticamente (40,18 % al cambiar de benchmark segun el propio autor).
- La mayor parte de la mejora procede de aprender convenciones de columnas de esta base de datos, no de una mejora general de la logica SQL; no debe extrapolarse el 50,99 % a otros dominios.
- Idioma: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Requiere `enable_thinking=False` y el sufijo `/no_think`; omitirlos produce prosa de razonamiento, etiquetas think sueltas, tokens basura y bucles de repeticion.
- El prompt y el renderizado del esquema deben coincidir con los fingerprints documentados; un prompt distinto no reproduce las cifras.
- Version superada: existe una iteracion v2 con 70,86 % de precision; esta version se mantiene por reproducibilidad, no como recomendacion de produccion.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes o JOINs incorrectos; se recomienda validar y limitar la ejecucion a consultas de solo lectura.
- Licencia apache-2.0 permisiva para uso comercial, pero el adaptador hereda las limitaciones y sesgos del modelo base Qwen3-8B, no documentados en esta informacion.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la model card.

## Enlaces

- [Hugging Face: hari-krishna-ai/qwen3-8b-text2sql-qlora](https://huggingface.co/hari-krishna-ai/qwen3-8b-text2sql-qlora)
- [Hugging Face: hari-krishna-ai/qwen3-8b-text2sql-qlora-v2](https://huggingface.co/hari-krishna-ai/qwen3-8b-text2sql-qlora-v2)
- [Hugging Face: Qwen/Qwen3-8B (modelo base)](https://huggingface.co/Qwen/Qwen3-8B)
