# antony-pk/Llama-3.2-1B-Instruct-erpnext-sql-v1-merged

## Resumen

Llama-3.2-1B-Instruct-erpnext-sql-v1-merged es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario antony-pk en Hugging Face. El modelo está especializado en la traducción de preguntas en lenguaje natural a consultas SQL sobre bases de datos ERPNext, que internamente utiliza MariaDB como motor de base de datos. El ajuste se realizó con QLoRA de 4 bits sobre una GPU de consumo GTX 1650 con solo 4 GB de VRAM, lo que demuestra que es posible especializar un modelo pequeño en un dominio concreto con recursos muy limitados.

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros de Meta, un transformer decoder-only con 1.235.814.400 parámetros reales según los pesos en safetensors. El entrenamiento se realizó sobre 2.700 filas de datos con una longitud máxima de secuencia de 167 tokens y 338 pasos de entrenamiento, con un learning rate de 0.0002 y LoRA con r=16 y alpha=16. El resultado reportado por el autor es un exact match de 1.0 en el conjunto de evaluación, frente al 0.1667 del modelo base.

La relevancia de este modelo radica en su carácter de demostración práctica: un fine-tune de dominio muy específico (text-to-SQL para ERPNext) sobre hardware de consumo. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de redactar esta ficha, con licencia no especificada y sin información sobre idiomas soportados, lo que limita su uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max_seq_length de 167) |
| Tipos de cuantizacion | no disponible en el repo; el entrenamiento usó QLoRA de 4 bits |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Tamano del repo | 2.5 GB |
| Metodo de ajuste | QLoRA 4 bits, LoRA r=16, alpha=16 |
| Datos de entrenamiento | 2.700 filas, max_seq_length 167, 338 pasos |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 1.235.814.400 parámetros. Se ha obtenido mediante un ajuste fino supervisado con QLoRA de 4 bits sobre el modelo base meta-llama/Llama-3.2-1B-Instruct. El entrenamiento se llevó a cabo en una GTX 1650 con 4 GB de VRAM, lo que condiciona tanto el tamaño del lote como la longitud máxima de secuencia empleada (167 tokens). Se realizaron 338 pasos con un learning rate de 0.0002, LoRA con r=16 y alpha=16, y se reporta una pérdida final de evaluación de 0.22714905440807343.

El dataset de entrenamiento consta de 2.700 filas orientadas a la generación de SQL para ERPNext sobre MariaDB. El prompt de sistema utilizado durante el entrenamiento instruye al modelo a actuar como asistente de base de datos ERPNext, proporcionando consultas SQL precisas y eficientes sin información adicional salvo que se solicite explícitamente. No se dispone de información sobre la composición detallada del dataset, el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El resultado es un modelo "merged", es decir, los pesos LoRA se han fusionado con los del modelo base para producir un checkpoint autónomo en safetensors.

## Capacidades

- Generación de consultas SQL para el esquema de ERPNext sobre MariaDB a partir de preguntas en lenguaje natural.
- Generación de texto conversacional heredada del modelo base Llama-3.2-1B-Instruct.
- Respuesta a instrucciones en formato conversacional (chat), con soporte de prompt de sistema.
- Especialización en un dominio acotado: preguntas sobre tablas y relaciones de ERPNext.
- No se ha documentado soporte de tool calling ni function calling en la información disponible.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se ha documentado modo thinking, visión ni audio.

## Casos de uso

- Asistente de consultas internas para ERPNext: un equipo de operaciones puede plantear preguntas en lenguaje natural ("¿cuántos pedidos de venta se cerraron el mes pasado?") y obtener la consulta SQL correspondiente para ejecutarla sobre MariaDB, reduciendo la dependencia de conocimiento SQL especializado en el esquema de ERPNext.
- Aceleración del onboarding de analistas: nuevos miembros del equipo pueden explorar el esquema de ERPNext formulando preguntas en lenguaje natural y revisando el SQL generado, lo que sirve como herramienta de aprendizaje del modelo de datos.
- Prototipado de informes personalizados: un desarrollador puede generar borradores de consultas SQL para informes de ERPNext y refinarlos manualmente, agilizando la creación de dashboards y extracciones de datos.
- Automatización de tareas de soporte interno: integrado en un chatbot interno, el modelo puede responder consultas sobre datos de ERPNext traduciéndolas a SQL y devolviendo resultados, siempre con validación humana previa a la ejecución en producción.
- Generación de consultas para migraciones y auditorías: el modelo puede ayudar a redactar consultas de extracción y verificación de datos durante procesos de migración o auditoría del ERP.
- Base para fine-tunes posteriores: dado su tamaño reducido (1B) y su entrenamiento en hardware de consumo, sirve como punto de partida para especializaciones adicionales en otros esquemas o dominios ERP con recursos limitados.
- Experimentación educativa en text-to-SQL: útil en entornos docentes para ilustrar el ajuste fino con QLoRA en GPUs de 4 GB.

## Benchmarks y rendimiento

El autor reporta en la model card los siguientes resultados de evaluación, comparando el modelo base con el ajuste fino:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0.1667 | 1.0 |
| Similitud media | 0.9468 | 1.0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de exact match y similitud media proceden de la evaluación interna del autor sobre su propio conjunto de datos y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 3-4 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en secuencias cortas; el propio autor entrenó en una GTX 1650 de 4 GB. Para mayor comodidad, una RTX 3060 (12 GB) o superior.
- Cabe en GPU de consumo: sí, en GTX 1650 (4 GB) y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: transformers (librería indicada en el repo), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-erpnext-sql-v1-merged | 1,24 B | no disponible | Text-to-SQL ERPNext | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128k tokens (modelo base) | Generalista | Llama 3.2 Community License | Hugging Face |
| Modelos text-to-SQL generalistas de 1-3B | variable | variable | Text-to-SQL genérico | variable | variable |

No se dispone de información sobre modelos comparables específicos de text-to-SQL para ERPNext en la información proporcionada. La comparación con el modelo base es la más directa: el ajuste fino mejora el exact match de 0.1667 a 1.0 en el conjunto de evaluación del autor, a costa de especializarse en un dominio muy concreto.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo, lo que impide determinar si el uso comercial está permitido. El modelo base Llama 3.2 tiene su propia licencia comunitaria que podría aplicar.
- Idiomas no especificados: no se documenta qué idiomas soporta el ajuste fino; probablemente herede el multilingüismo del base, pero no está confirmado.
- Sesgos conocidos: no documentados, pero al derivar de Llama 3.2 puede heredar sesgos del modelo base.
- Riesgo de alucinación: alto en la generación de SQL, ya que el modelo puede inventar tablas, columnas o sintaxis no válida para el esquema real de ERPNext. El exact match de 1.0 reportado es sobre el conjunto de evaluación del autor y no garantiza generalización.
- Limitación de contexto: el entrenamiento usó max_seq_length de 167 tokens, lo que sugiere que el modelo puede degradarse con prompts largos o esquemas de base de datos extensos.
- Dataset pequeño: 2.700 filas de entrenamiento es un volumen reducido, lo que limita la cobertura de casos y aumenta el riesgo de sobreajuste.
- Sin validación externa: cero descargas y cero likes, sin evaluaciones independientes; el rendimiento reportado no ha sido verificado por terceros.
- Caveat para producción: no se recomienda ejecutar SQL generado directamente en producción sin revisión humana y validación contra el esquema real.
- Fecha de creación futura (2026-12-10) en los metadatos, lo que puede indicar un error de registro o una fecha manipulada.

## Enlaces

- Hugging Face: https://huggingface.co/antony-pk/Llama-3.2-1B-Instruct-erpnext-sql-v1-merged
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
