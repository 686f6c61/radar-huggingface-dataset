# antony-pk/LFM3-1.7B-erpnext-sql-v1-merged

## Resumen

LFM3-1.7B-erpnext-sql-v1-merged es un ajuste fino supervisado del modelo LiquidAI/LFM3-1.7B, publicado por el usuario antony-pk en Hugging Face. El objetivo declarado es la traduccion de lenguaje natural a SQL especifico del ERP de codigo abierto ERPNext, que opera sobre MariaDB. El modelo se ha entrenado con QLoRA de 4 bits sobre una GPU de consumo GTX 1650 con 4 GB de VRAM y posteriormente se han fusionado los adaptadores en los pesos base, de ahi el sufijo "merged".

El modelo base, LFM3-1.7B, pertenece a la familia Liquid Foundation Models de LiquidAI, una arquitectura propia orientada a eficiencia en inferencia. El ajuste parte de 1.728.801.536 parametros reales segun los tensores safetensors, lo que lo situa en la categoria de modelos pequenos desplegables en hardware modesto. La relevancia practica del modelo es acotada: se trata de un experimento de ajuste fino de un unico autor, con cero descargas y cero likes en el momento de redactar esta ficha, y con resultados de evaluacion muy limitados.

Los datos publicados por el autor son escasos y el rendimiento medido es bajo: exact match de 0.0 tanto en el modelo base como en el ajustado, y similitud media de 0.2068 frente a 0.0244 del base. Esto indica que el ajuste mejora la cercania lexica a la consulta de referencia pero no produce coincidencias exactas. El modelo debe tratarse como una prueba de concepto, no como una solucion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de LiquidAI); detalles internos no disponibles |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 157) |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA de 4 bits; pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Metodo de ajuste | QLoRA 4 bits, r=16, alpha=16, fusionado (merged) |
| Tamano del repositorio | 3.5 GB |
| Tags | lfm3, text-generation, erpnext, text-to-sql, qlora, merged, conversational, custom_code |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint LiquidAI/LFM3-1.7B, que emplea la arquitectura Liquid Foundation Model de tercera generacion. Los detalles internos de esa arquitectura (tipo de capas, mecanismo de atencion, si incorpora componentes de espacio de estados o hibridos) no se detallan en la informacion disponible. El tag "custom_code" indica que la carga requiere codigo personalizado del repositorio, por lo que no es un transformer estandar de la libreria transformers sin mas.

El entrenamiento consistio en un ajuste QLoRA de 4 bits sobre 2.700 filas de datos de entrenamiento, con longitud maxima de secuencia de 157 tokens, 338 pasos, learning rate de 0.0002, rango y alpha de LoRA de 16, y una perdida de evaluacion final de 0.2434152066707611. El autor indica que el entrenamiento se realizo en una GTX 1650 de 4 GB. El prompt de sistema usado durante el entrenamiento instruye al modelo a actuar como asistente de base de datos de ERPNext y a proporcionar consultas SQL concisas. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni la composicion exacta del dataset mas alla del numero de filas.

## Capacidades

- Generacion de texto conversacional orientada a la tarea de text-to-SQL.
- Traduccion de preguntas en lenguaje natural a consultas SQL para el esquema de ERPNext sobre MariaDB.
- Respuesta concisa siguiendo un prompt de sistema especifico del dominio ERPNext.
- Formato de pesos compatible con la libreria transformers y con el pipeline text-generation.
- Capacidad multilingue: no disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de consultas de informes en ERPNext: el modelo recibe una pregunta en lenguaje natural sobre datos de ERPNext y devuelve una consulta SQL sobre MariaDB, util para acelerar la creacion de informes personalizados por parte de administradores del ERP.
- Asistente interno para usuarios de ERPNext: integrado en un chat de soporte, traduce preguntas de negocio (por ejemplo, sobre pedidos o facturas) en SQL que el usuario o un sistema puede ejecutar, reduciendo la dependencia de conocimiento SQL.
- Prototipado de interfaces text-to-SQL en herramientas de BI: sirve como primer eslabon para validar un flujo de pregunta-respuesta sobre la base de datos de ERPNext antes de invertir en un modelo mayor.
- Educacion y formacion en SQL: dado su tamano reducido, puede desplegarse en un portatil con GPU de consumo para demostrar como se mapea una pregunta de negocio a una consulta SQL sobre un esquema ERP concreto.
- Experimentacion con QLoRA en hardware limitado: el repositorio documenta el proceso completo (pasos, learning rate, rango LoRA, perdida final), por lo que sirve como referencia reproducible para ajustar modelos de 1.7B en GPUs de 4 GB.
- Base para un ajuste posterior con mas datos: al estar fusionado en safetensors, puede reutilizarse como punto de partida para un segundo ciclo de ajuste con un dataset mayor o con datos de otros esquemas ERP.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los siguientes:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0.0 | 0.0 |
| Similitud media | 0.0244 | 0.2068 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD u otros) en la informacion disponible. La perdida de evaluacion final reportada es de 0.2434152066707611.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 3.5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1-1.5 GB para pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para cuantizacion 4 bits puede caber en GPUs de 4 GB como la GTX 1650 usada en el entrenamiento.
- Cabe en GPU de consumo: si, especialmente en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada, con codigo personalizado); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas y su compatibilidad no esta confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-erpnext-sql-v1-merged | 1.73B | no disponible | Text-to-SQL para ERPNext | no disponible | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1.73B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Modelos text-to-SQL especializados de mayor tamano | no disponible | no disponible | Text-to-SQL generico | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otros modelos text-to-SQL en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Exact match de 0.0 en la evaluacion publicada: el modelo no genera consultas identicas a las de referencia, lo que limita su uso directo en produccion sin revision humana.
- Dataset de entrenamiento pequeno (2.700 filas) y longitud de secuencia corta (157 tokens), lo que restringe la complejidad de las consultas y del esquema que puede manejar.
- Rendimiento especifico del esquema de ERPNext sobre MariaDB: no es un modelo text-to-SQL general y probablemente falla fuera de ese dominio.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor o revisar la licencia del modelo base antes de cualquier despliegue comercial.
- Idiomas soportados no documentados; el prompt de sistema esta en ingles, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion en nombres de tablas, columnas y sintaxis SQL, agravado por el bajo exact match reportado.
- Requiere codigo personalizado (tag custom_code) para cargarse con transformers, lo que puede complicar el despliegue en infraestructuras estandar.
- Modelo con cero descargas y cero likes: no ha sido validado por la comunidad y no hay evidencia de uso en produccion.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antony-pk/LFM3-1.7B-erpnext-sql-v1-merged
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Perfil del autor: https://huggingface.co/antony-pk
