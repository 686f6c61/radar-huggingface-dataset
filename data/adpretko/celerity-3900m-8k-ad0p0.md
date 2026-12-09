# adpretko/celerity-3900m-8k-ad0p0

## Resumen

Celerity 3.9B 8K — AD0 es un modelo de lenguaje de tipo transformer denso desarrollado por el usuario adpretko bajo la familia "Celerity". Se trata de un checkpoint corregido que sustituye a una ejecución de entrenamiento anterior, entrenado sobre una version expandida del dataset CommonPile preparada para una campana de entrenamiento sin repeticion de datos. El modelo cuenta con aproximadamente 3.882 millones de parametros, 40 capas transformer, un tamano oculto de 2048 y 16 cabezas de atencion, con una longitud maxima de secuencia de 8192 tokens.

El modelo se distribuye en formato PyTorch con codigo personalizado, lo que obliga a cargarlo con `trust_remote_code=True`. El repositorio ocupa 15,5 GB, coherente con pesos en precision de 32 bits o 16 bits para un modelo de este tamano. La model card documenta de forma detallada la procedencia del entrenamiento: 47.389 pasos con un tamano de lote global de 200, lo que arroja 77.642.137.600 tokens de entrenamiento, con una perdida de validacion de 1,752 y una perplejidad de validacion de 5,767.

La relevancia de esta ficha radica en que se trata de un modelo de investigacion con documentacion tecnica de entrenamiento poco habitual (tokens, pasos, perdida y perplejidad de validacion), pero sin informacion sobre licencia, idiomas, benchmarks o capacidades declaradas. Es un candidato para experimentacion en entornos controlados, no para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (40 capas, hidden size 2048, 16 cabezas de atencion) |
| Parametros totales | Aproximadamente 3.882 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con 40 capas, tamano oculto de 2048 y 16 cabezas de atencion, con una longitud maxima de secuencia de 8192 tokens. El dropout de atencion y el dropout residual estan ambos configurados a 0.0, lo que sugiere un entrenamiento con regularizacion minima y dependencia de un volumen alto de datos para evitar sobreajuste. No se documenta el uso de mezcla de expertos, atencion lineal ni mecanismos hibridos.

El entrenamiento se realizo sobre una version expandida del dataset CommonPile, preparada especificamente para una campana sin repeticion de datos. Se ejecutaron 47.389 pasos con un tamano de lote global de 200, alcanzando 77.642.137.600 tokens. Los resultados de validacion reportados son: perdida de 1,7521529825110185, perplejidad de 5,76699686050415 y exactitud de 0,6202145218849182. El checkpoint de origen es `checkpoint_47389.mdl` y el commit del conversor es `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada de un preentrenamiento estandar sobre CommonPile.
- Razonamiento y conocimiento general: no hay evaluacion publicada que lo confirme; la exactitud de validacion de 0,62 sugiere un rendimiento moderado en la tarea de validacion utilizada, cuya naturaleza no se especifica.
- Codigo y matematicas: no disponible; no se documenta entrenamiento especifico ni evaluacion en HumanEval, GSM8K u otros.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Capacidades de agente y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es exclusivamente de texto segun la informacion proporcionada.

## Casos de uso

- Experimentacion en investigacion sobre escalado de transformers: el modelo permite reproducir y comparar curvas de perdida y perplejidad con un checkpoint documentado (47.389 pasos, 77,6 mil millones de tokens), util para estudiar el efecto de campanas sin repeticion de datos.
- Fine-tuning supervisado en dominios acotados: con 3,9 mil millones de parametros y contexto de 8192 tokens, es viable ajustarlo en una sola GPU de 80 GB para tareas especificas como clasificacion de documentos largos o resumen extractivo.
- Generacion de texto en pipelines de investigacion: puede integrarse en entornos de evaluacion controlados donde se requiera un modelo base sin alineacion, por ejemplo para estudiar sesgos o comportamiento de modelos preentrenados.
- Prototipado de aplicaciones de contexto medio: la ventana de 8192 tokens permite procesar articulos, informes o hilos de documentacion completos en una sola pasada, adecuado para pruebas de concepto internas.
- Evaluacion comparativa de tecnicas de cuantizacion: al no publicarse cuantizaciones oficiales, sirve como banco de pruebas para medir degradacion de perplejidad al convertir los pesos a 8 o 4 bits con herramientas como llama.cpp o GPTQ.
- Analisis de datos textuales a escala moderada: tareas de etiquetado, extraccion de entidades o agrupamiento semantico en corpus de investigacion, siempre con validacion humana dado el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,7521529825110185 |
| Perplejidad de validacion | 5,76699686050415 |
| Exactitud de validacion | 0,6202145218849182 |
| Tokens de entrenamiento | 77.642.137.600 |
| Pasos de entrenamiento | 47.389 |

No se especifica la composicion del conjunto de validacion ni la tarea asociada a la exactitud, por lo que estos numeros no son comparables directamente con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para secuencias cortas y mas de 20 GB para contextos cercanos a 8192 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2 GB para pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y fine-tuning completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en FP16 con contexto completo; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM en cuantizacion, y en 24 GB en precision completa con contexto moderado.
- Opciones de despliegue: al requerir `trust_remote_code=True`, la carga directa con `transformers` es la via documentada; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI, y la conversion a GGUF requeriria trabajo adicional al no publicarse cuantizaciones.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 3.9B 8K — AD0 | 3.882 M | 8192 | No disponible | Hugging Face, custom_code |
| Modelos de ~3-4B de referencia (p. ej. familias abiertas tipo Llama o Qwen de ese rango) | 3.000-4.000 M | 4096-32768 | Variable (a menudo permisiva) | Hugging Face, amplio ecosistema |

No se dispone de datos de benchmarks del modelo Celerity que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, contexto y disponibilidad; el rendimiento relativo es no disponible.

## Limitaciones y advertencias

- Ausencia total de informacion sobre licencia: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- No se declaran idiomas soportados; el rendimiento fuera del ingles (idioma dominante en CommonPile) es incierto.
- No hay fase de alineacion documentada (RLHF/DPO), por lo que es esperable un comportamiento poco refinado en instrucciones, formato conversacional y rechazo de peticiones daninas.
- Riesgo de alucinacion elevado al tratarse de un modelo base de 3,9 mil millones de parametros sin ajuste instructivo.
- La exactitud de validacion de 0,62 y la perplejidad de 5,77 indican un modelo con margen de mejora; no debe asumirse calidad de produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; auditar el codigo antes de cargarlo en entornos sensibles.
- El repositorio pesa 15,5 GB y no ofrece cuantizaciones oficiales, lo que dificulta el despliegue en hardware limitado sin conversion manual.
- Sesgos conocidos: no documentados, pero previsibles los del corpus CommonPile (sesgos de genero, raza, idioma y dominio).
- Sin benchmarks publicados, no es posible validar afirmaciones de capacidad en codigo, matematicas o razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-3900m-8k-ad0p0
- Repositorio del modelo (mismo enlace, seccion de archivos y codigo): https://huggingface.co/adpretko/celerity-3900m-8k-ad0p0/tree/main
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
