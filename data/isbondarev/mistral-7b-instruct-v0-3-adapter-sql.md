# isbondarev/mistral-7b-instruct-v0.3-adapter-sql

## Resumen

`isbondarev/mistral-7b-instruct-v0.3-adapter-sql` es un adaptador LoRA (PEFT) publicado por el usuario isbondarev sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.3`. Su propósito declarado, a juzgar por el nombre del repositorio y la etiqueta `sql`, es especializar el modelo base en tareas de generación de consultas SQL, aunque la model card no documenta explícitamente el dataset ni el objetivo de entrenamiento más allá de mencionar un genérico "user_dataset".

El artefacto es un adaptador de bajo rango, no un modelo completo: pesa aproximadamente 0,1 GB y debe cargarse junto con el modelo base de 7 mil millones de parámetros de Mistral AI. El entrenamiento se realizó con Llama Factory, usando una tasa de aprendizaje de 1e-4, optimizador AdamW fused, scheduler coseno con warmup del 10 % y una única época.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo típico de adaptador comunitario sin evaluación publicada, sin documentación de datos y con licencia heredada "other" del modelo base. Resulta útil como referencia para quienes quieran replicar el flujo de Llama Factory sobre Mistral Instruct v0.3, pero no debe considerarse un modelo listo para producción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Mistral |
| Parametros totales | Adaptador de bajo rango; el modelo base tiene 7,25 mil millones (dato del modelo base, no verificado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral 7B Instruct v0.3 soporta 32 768 tokens, dato externo no verificado en esta ficha) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Framework de entrenamiento | Llama Factory (PEFT 0.18.1, Transformers 4.57.1, PyTorch 2.11.0+cu126) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA sobre el transformer decoder-only de Mistral 7B Instruct v0.3. No se especifican en la informacion proporcionada ni el rango (r), ni el alpha, ni los módulos objetivo del adaptador, ni el número de parámetros entrenables. El modelo base emplea atención con sliding window y RoPE, pero estos detalles pertenecen al modelo base y no se documentan aquí de forma explícita.

El entrenamiento se realizó con Llama Factory durante una única época, con learning rate 1e-4, batch size 4 (evaluación 8), semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler coseno con warmup del 10 %. No se documenta el número de tokens de entrenamiento, la composición del dataset ("user_dataset" sin más detalle), ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto conversacional heredada del modelo base Mistral 7B Instruct v0.3.
- Especialización presumible en generación de consultas SQL (por el nombre del repositorio y la etiqueta `sql`), aunque no se documenta formalmente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para este adaptador (el modelo base lo soporta, pero el adaptador no lo declara).
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación asistida de consultas SQL en herramientas internas: el adaptador puede emplearse para transformar preguntas en lenguaje natural en sentencias SQL dentro de un IDE o chatbot de datos, siempre que se valide contra el esquema real de la base de datos.
- Prototipado rápido de asistentes de bases de datos: al ser un adaptador de 0,1 GB sobre Mistral 7B, permite experimentar con bajo coste de almacenamiento y sustituir el adaptador sin recargar el modelo base.
- Investigación sobre ajuste fino con Llama Factory: sirve como ejemplo reproducible de pipeline LoRA con hiperparámetros documentados para quienes quieran replicar el flujo.
- Evaluación comparativa de adaptadores SQL: útil como baseline comunitario frente a otros adaptadores o modelos especializados en text-to-SQL.
- Docencia y formación: ejemplo didáctico de cómo se publica un adaptador PEFT con su model card mínima.
- Filtrado o generación de consultas en pipelines ETL internos: con validación humana y tests automáticos antes de ejecutar cualquier sentencia generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara `results: []`, es decir, sin métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Mistral 7B. En fp16 requiere aproximadamente 14-16 GB; en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4) baja a unos 4-6 GB, más el pequeño overhead del adaptador (0,1 GB).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16; RTX 3090/4080 o superiores para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior usando cuantización de 4 bits; en fp16 requiere GPU de 16 GB o más.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), TGI (soporte de adaptadores), llama.cpp/Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isbondarev/mistral-7b-instruct-v0.3-adapter-sql | Adaptador sobre 7B | No disponible | SQL (presunto) | other | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25B | 32 768 (dato externo) | Instrucciones generales | Apache 2.0 (modelo base) | Hugging Face |
| Adaptadores text-to-SQL comunitarios sobre Mistral/Llama | Variables | Variable | SQL | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativos para este adaptador. La comparación se limita a aspectos estructurales.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks, ni métricas de exactitud SQL, ni comparación con baselines.
- Dataset de entrenamiento no documentado ("user_dataset"): imposible conocer la distribución, el dialecto SQL cubierto ni posibles sesgos.
- Riesgo elevado de alucinación en SQL: puede generar tablas, columnas o funciones inexistentes; requiere validación contra el esquema real y ejecución en entorno controlado.
- Licencia "other": es necesario revisar los términos del modelo base Mistral 7B Instruct v0.3 (licencia Apache 2.0 según información pública, no verificada aquí) y los del propio adaptador antes de uso comercial.
- Idiomas soportados no declarados: el comportamiento multilingüe no está garantizado.
- Adaptador de bajo rango sin garantías de calidad: al entrenarse solo una época con learning rate 1e-4 y sin datos de validación reportados, el riesgo de sobreajuste o de ajuste insuficiente es real.
- Model card autogenerada y sin revisar: contiene secciones "More information needed", lo que indica falta de rigor documental.
- Fecha de creación futura en los metadatos (2026-12-09): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/isbondarev/mistral-7b-instruct-v0.3-adapter-sql
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Llama Factory (framework de entrenamiento): no se proporciona enlace en la informacion disponible
- PEFT: no se proporciona enlace en la informacion disponible
- Paper o blog del adaptador: no disponible
