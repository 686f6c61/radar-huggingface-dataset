# H8ng/AskData-3B

## Resumen

AskData-3B es un adaptador LoRA (PEFT) sobre el modelo base Nanbeige/Nanbeige4.3-3B, desarrollado por el usuario H8ng, orientado a la generación de planes de consulta estructurados en JSON a partir de preguntas en lenguaje natural en chino. Su dominio de aplicación es el análisis de datos en el sector público y gubernamental: distinción entre personas y solicitudes, interpretación de rangos de fechas, ordenación y ranking por distritos, conteo de entidades distintas y cálculo de proporciones sobre registros confirmados.

El adaptador transforma una pregunta en chino y un catálogo de métricas, dimensiones y valores autorizados en un plan de consulta JSON que la aplicación anfitriona valida y ejecuta. Según la model card, con el prompt de entrenamiento alcanza 159 de 160 ejecuciones correctas (99,38 %) en el conjunto sintético B, y mejora la precisión de ejecución en el conjunto A del 23,75 % al 35 % (+11,25 puntos porcentuales). También identifica correctamente las 16 preguntas ambiguas de cada conjunto y solicita aclaración.

Es relevante porque demuestra que un adaptador LoRA de bajo coste sobre un modelo de 3B puede convertir un modelo base incapaz de cumplir un contrato de interfaz JSON (0/192 planes válidos en el conjunto B) en un generador fiable de planes de consulta estructurados, con un formato de salida estricto y verificación previa a la ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) con adaptador LoRA/PEFT |
| Parametros totales | 3B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh); la precisión en inglés no se ha medido |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

AskData-3B es un adaptador LoRA entrenado con PEFT sobre el modelo base Nanbeige4.3-3B, un transformer de 3.000 millones de parámetros. El adaptador se distribuye como pesos safetensors y se carga junto con el modelo base mediante la librería PEFT. La model card indica que la ronda final de entrenamiento utilizó 864 ejemplos sintéticos repartidos de forma uniforme entre cuatro dominios (216 ejemplos por dominio, procedentes de cuatro catálogos por dominio): servicios públicos (subvenciones de prácticas, revisiones de asistencia social), sanidad (registro de derivaciones, citas de enfermería), recursos naturales (solicitudes de uso temporal de suelo, revisiones de títulos) y supervisión de medicamentos y dispositivos médicos (muestreo de fármacos, informes de incidentes de dispositivos).

La evaluación se realizó sobre el conjunto B, formado por ocho catálogos sintéticos nuevos (dos por dominio), con 40 peticiones ejecutables por dominio y un límite de salida de 1.024 tokens. No se especifican en la información disponible detalles sobre el proceso de ajuste (número de épocas, hiperparámetros, uso de RLHF o DPO, ni composición completa del dataset de preentrenamiento del modelo base). La innovación principal es el ajuste para cumplir un contrato de interfaz JSON estricto con un campo `route` de nivel superior, algo que el modelo base no lograba ni siquiera con 2.048 tokens de salida.

## Capacidades

- Generación de planes de consulta estructurados en JSON a partir de preguntas en chino y un catálogo de métricas, dimensiones y valores autorizados.
- Distinción entre conteo de personas y conteo de solicitudes (por ejemplo, "多少人" frente a número de solicitudes).
- Interpretación de rangos de fechas y reglas de conteo.
- Selección de la entrada de mayor rango y devolución de las dos primeras entradas.
- Conteo de entidades distintas y cálculo de la proporción de registros confirmados.
- Ordenación de todas las entradas por número de registros.
- Detección de preguntas ambiguas y solicitud de aclaración (16/16 en ambos conjuntos).
- Cumplimiento estricto del contrato de interfaz JSON: 192/192 planes válidos en el conjunto B.
- Soporte de salida estructurada orientada a ejecución de consultas por parte de la aplicación anfitriona.
- Capacidad multilingüe no medida: solo se ha evaluado en chino; la precisión en inglés no está cuantificada.
- No se menciona soporte de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Atención al ciudadano en portales de subvenciones: el modelo recibe la pregunta en chino y el catálogo de métricas autorizadas del organismo, y devuelve un plan JSON con filtros de fecha, agrupación por distrito y orden descendente; la aplicación valida permisos y ejecuta la consulta contra la base de datos.
- Cuadros de mando de servicios sociales: para preguntas como "cuántas personas solicitaron la subvención de prácticas en septiembre de 2026 por distrito", el adaptador distingue solicitantes únicos de solicitudes y genera el plan de conteo de entidades distintas.
- Analítica sanitaria: interpretación de rangos de fechas y reglas de conteo en consultas sobre derivaciones y citas de enfermería, con planes que la aplicación comprueba antes de ejecutar.
- Gestión de recursos naturales: generación de planes para consultas sobre solicitudes de uso temporal de suelo y revisiones de títulos, con selección de la entrada de mayor rango o devolución de las dos primeras.
- Supervisión de medicamentos y dispositivos médicos: cálculo de la proporción de registros confirmados y ranking de entradas por número de registros en informes de incidentes y muestreos.
- Asistente interno de datos para funcionarios: el modelo actúa como capa de traducción entre lenguaje natural y el esquema de datos del organismo, solicitando aclaración cuando la pregunta es ambigua en lugar de producir una consulta silenciosamente errónea.
- Verificación previa a ejecución: la aplicación puede comprobar que la agrupación, las dimensiones y los campos de ordenación del plan coinciden con la petición antes de lanzar la consulta, reduciendo errores silenciosos (0 errores silenciosos en peticiones ejecutables del conjunto B frente a 31 del modelo base en el conjunto A).

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto B, límite de salida de 1.024 tokens, prompt de entrenamiento):

| Tarea | Ejecuciones correctas |
|---|---:|
| Distinguir candidatos con nombres similares | 16/16 |
| Interpretar rangos de fechas y reglas de conteo | 16/16 |
| Seleccionar la entrada de mayor rango | 16/16 |
| Devolver las dos primeras entradas | 8/8 |
| Contar entidades distintas | 8/8 |
| Calcular la proporción de registros confirmados | 8/8 |
| Ordenar todas las entradas por número de registros | 15/16 |

Comparativa base frente a LoRA (mismas preguntas y prompt dentro de cada fila, 1.024 tokens):

| Métrica | Base 3B | Con LoRA | Cambio |
|---|---:|---:|---|
| Conjunto B · planes válidos | 0/192 | 192/192 | Todos conformes a la interfaz |
| Conjunto B · ejecuciones correctas | 0/160 | 159/160 | 159 resultados nuevos correctos |
| Conjunto A · ejecuciones correctas | 38/160 | 56/160 | +11,25 puntos porcentuales |
| Conjunto A · errores silenciosos en peticiones ejecutables | 31 | 0 | 17 corregidos, 14 sin respuesta |
| Aclaraciones requeridas en cada conjunto | 0/16 | 16/16 | Todas las peticiones ambiguas identificadas |

Desglose por dominio en el conjunto B (40 peticiones ejecutables por dominio, prompt de entrenamiento, 1.024 tokens):

| Dominio | Ejemplos de entrenamiento | Escenarios nuevos en conjunto B | Correctos |
|---|---:|---|---:|
| Servicios públicos | Subvenciones de prácticas, revisiones de asistencia social | Reservas de sala de lectura, solicitudes de stand comunitario | 40/40 |
| Sanidad | Registro de derivaciones, citas de enfermería | Repeticiones de función pulmonar, evaluaciones de enfermería | 40/40 |
| Recursos naturales | Solicitudes de uso temporal de suelo, revisiones de títulos | Préstamos de testigos geológicos, estudios de nivel de embalse | 40/40 |
| Supervisión de medicamentos y dispositivos | Muestreo de fármacos, informes de incidentes | Inspecciones de embalaje de dispositivos, revisiones de almacenamiento de reactivos | 39/40 |

El único error de ejecución del conjunto B se produjo cuando la pregunta pedía entradas individuales en orden ascendente y el modelo devolvió un total. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 3B con adaptador LoRA, la inferencia en precisión completa requiere del orden de 6-8 GB de VRAM, y en cuantización de 4 bits del orden de 2-3 GB (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4060 Ti, RTX 4070 o RTX 4090, y para GPU de datacenter como A100 o H100 si se despliega en producción a mayor escala.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en cuantización de 4 bits (no confirmado por el autor).
- Opciones de despliegue: la model card indica instalación de PyTorch con soporte CUDA y las dependencias listadas; se distribuye como adaptador PEFT cargado sobre Nanbeige4.3-3B. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La única comparación publicada es frente al propio modelo base Nanbeige4.3-3B sin adaptador:

| Modelo | Parámetros | Contexto | Ejecuciones correctas (conjunto B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 3B | No disponible | 0/160 | No disponible | Hugging Face |
| AskData-3B (LoRA) | 3B + adaptador | No disponible | 159/160 | Apache 2.0 | Hugging Face |

No se han identificado en la información disponible alternativas de la misma categoría (modelos de generación de planes de consulta estructurados para el sector público en chino) con las que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La evaluación cubre exclusivamente preguntas de un solo turno en chino; la precisión en inglés no se ha medido.
- Los conjuntos A y B usan preguntas, catálogos y prompts distintos, por lo que cada resultado del adaptador debe compararse con su propia línea base.
- Los despliegues reales requieren comprobaciones separadas contra las definiciones de métricas, esquemas y reglas de acceso propias de cada organización.
- El modelo base no cumplía el contrato de interfaz JSON (0/192 planes válidos en el conjunto B); la mejora incluye el aprendizaje del formato de salida, no solo del razonamiento sobre consultas.
- Riesgo de errores silenciosos en el conjunto A: aunque el adaptador los reduce a 0 en peticiones ejecutables, 14 peticiones quedaron sin respuesta en lugar de resolverse.
- En el conjunto B se produjo un error de ejecución (15/16 en ordenación por número de registros) cuando la pregunta pedía entradas individuales en orden ascendente y el modelo devolvió un total; se recomienda validar agrupación, dimensiones y campos de ordenación antes de ejecutar.
- El modelo no ejecuta consultas ni aplica permisos: la aplicación anfitriona debe validar y ejecutar el plan generado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Nanbeige4.3-3B, no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y un tamaño de 0.0 GB, lo que sugiere un despliegue muy reciente o poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/H8ng/AskData-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Código del modelo base (revisión fijada): https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/e
- Prompt del sistema: training_prompt.txt (referenciado en la model card)
- Ejemplo de uso: with_training_prompt.py (referenciado en la model card)
- Datos de evaluación: eval_results.json (referenciado en la model card)
- Script de verificación: check_results.py (referenciado en la model card)
- README en chino: ./README.zh-CN.md (referenciado en la model card)
