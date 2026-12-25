# JoshMe1/zils-mini-r4-ep15

## Resumen

JoshMe1/zils-mini-r4-ep15 es un adaptador LoRA de rango 64 y alpha 128, almacenado en FP32, entrenado sobre el modelo base zils-ai/z3-mini-weekly (semana 2026-w52) y fusionado con scale=1.0. El autor lo publica bajo el identificador de repositorio JoshMe1/zils-mini-r4-ep15, con la etiqueta ep1.5 en la model card. Por los metadatos del Hub, los pesos completos una vez fusionados suman 4.539.265.536 parametros (unos 4,54 mil millones) y el repositorio ocupa 9,1 GB en formato safetensors.

El modelo emplea la arquitectura Qwen3.5 segun las etiquetas del Hub (qwen3_5), lo que implica un transformer denso de la familia Qwen con código personalizado (custom_code) cargado desde el repositorio. El entrenamiento se realizo sobre el conjunto de datos que el autor denomina clean v12, con un "9B MCPD K=2 teacher" derivado de zils-ai/z3-mini-weekly: es decir, una destilación o entrenamiento asistido por un profesor de mayor tamano, con lo que el ajuste busca transferir capacidades del modelo grande al modelo mini.

La relevancia practica es limitada pero concreta: se trata de un checkpoint experimental de un autor individual, con 0 descargas y 0 likes en el momento de la ficha, publicado el 25 de diciembre de 2026. Sirve como referencia para quien quiera reproducir el pipeline LoRA sobre la familia zils-ai/z3-mini-weekly o evaluar el efecto de un ajuste de rango 64 con datos propios, siempre bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag qwen3_5), con custom_code |
| Parametros totales | 4.539.265.536 (unos 4,54B) segun metadatos del Hub |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors, admite las cuantizaciones estandar de GGUF/AWQ/GPTQ fuera del repo |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA en FP32 ya fusionados, scale=1.0) |
| Modelo base | zils-ai/z3-mini-weekly |
| Tamano del repositorio | 9,1 GB |
| Metodo de ajuste | LoRA r=64, alpha=128, FP32, fusionado scale=1.0 |

## Arquitectura y entrenamiento

El modelo parte de zils-ai/z3-mini-weekly, un checkpoint de 4,54 mil millones de parametros de la familia Qwen3.5. La intervencion del autor consiste en un ajuste LoRA con rango 64 y alpha 128, con adaptadores almacenados en FP32 y posteriormente fusionados en los pesos base con un factor de escala de 1,0, de modo que el resultado es un checkpoint denso estandar listo para inferencia, no un adaptador separado. La model card no detalla configuracion de atencion, capas, dimensiones ocultas ni funciones de activacion, por lo que esos datos quedan como no disponibles.

El entrenamiento se realizo sobre un dataset propio denominado clean v12 y utiliza un profesor de 9 mil millones de parametros con configuracion MCPD K=2 derivado de zils-ai/z3-mini-weekly. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o RL. Tampoco se documenta si el ajuste incluyo datos de codigo, matematicas o conversacion, ni si se aplico decodificacion especulativa o tecnicas de atencion lineal. La unica innovacion destacable documentada es el esquema de destilacion con profesor de mayor tamano y el uso de LoRA de rango moderado (64) para conservar el comportamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen3.5; no se documentan capacidades especificas del ajuste.
- Razonamiento y matematicas: no documentado de forma explicita en la model card.
- Generacion de codigo: no documentado de forma explicita; depende de las capacidades del base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el campo de idiomas del Hub no esta informado.
- Capacidades especiales (modo pensamiento, vision, audio, etiquetas think): no documentadas. La model card no menciona etiquetas think ni modalidades adicionales.
- Parametros de contexto y ventana maxima: no disponibles.

## Casos de uso

- Reproduccion de experimentos LoRA: el checkpoint permite comparar resultados de un ajuste r=64 alpha=128 sobre zils-ai/z3-mini-weekly frente al modelo base, reutilizando la receta documentada y el dataset clean v12, para validar el impacto del profesor 9B.
- Fine-tuning continuado con nuevos datos: al ser un checkpoint denso en safetensors con licencia Apache 2.0, sirve como punto de partida para iniciar otro ciclo LoRA sobre dominios especificos (por ejemplo, atencion al cliente o documentacion tecnica) sin partir del modelo original.
- Evaluacion de destilacion de profesores grandes: util en investigacion para medir cuanto conocimiento transfiere un profesor de 9B con MCPD K=2 a un estudiante de 4,54B con un presupuesto de LoRA acotado.
- Pruebas comparativas de calidad de generacion de texto: el checkpoint permite correr baterias de prompts estandarizadas (MMLU, HumanEval, GSM8K) para medir el delta de rendimiento frente al base, aunque estos benchmarks no estan publicados.
- Generacion de codigo en pipelines internos: si el base soporta tool calling, el checkpoint puede integrarse en scripts de generacion de codigo o completado asistido en entornos de desarrollo, siempre tras validar el comportamiento real.
- Estudio de la fiabilidad de checkpoints de terceros: su uso como muestra de como evaluar modelos publicados sin pipeline declarado, con 0 descargas y metadata incompleta, para disenar protocolos de revision antes de adoptar modelos en produccion.
- Despliegue local en estaciones con una sola GPU consumer: con 4,54B de parametros y cuantizacion a 4-8 bits, cabe en tarjetas de 16-24 GB para pruebas de generacion de texto en un solo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K, MT-Bench ni comparaciones con otros checkpoints, y el repositorio no declara pipeline de inferencia ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia (4,54B de parametros, aproximaciones orientativas): en BF16/FP16 unos 9-10 GB de pesos mas estado KV; en cuantizacion INT8 unos 5 GB; en cuantizacion 4 bits (Q4_K_M o AWQ/GPTQ) unos 2,7-3,5 GB mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servidores; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobran en FP16; tarjetas de 16 GB como RTX 4080 o 4060 Ti 16 GB son suficientes en 8 bits o 4 bits con contexto moderado.
- Caben en GPU consumer: si, en tarjetas de 12-16 GB con cuantizacion de 4-8 bits; en 8 GB solo a 4 bits con contexto corto.
- Opciones de despliegue: llama.cpp / Ollama tras convertir a GGUF; vLLM y TGI requieren configuracion de arquitectura Qwen3.5 y capacidad de cargar custom_code, por lo que la compatibilidad no esta garantizada; transformers con trust_remote_code=true es la via natural.
- Latencia y throughput estimados: no disponibles. No hay datos publicados de tokens por segundo ni de tiempo a primer token.
- Nota de infraestructura: el repositorio ocupa 9,1 GB, coherente con pesos FP32 de 4,54B, de modo que la descarga completa exige ese espacio en disco antes de cuantizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JoshMe1/zils-mini-r4-ep15 | 4,54B | No disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | LoRA fusionado sobre zils-ai/z3-mini-weekly |
| zils-ai/z3-mini-weekly | No disponible (familia z3-mini) | No disponible | No disponible en la informacion | Hugging Face | Modelo base declarado del ajuste |
| Qwen3 4B / 8B (referencia de la familia) | 4B / 8B | Depende de variante | Generalmente Apache 2.0 en las variantes abiertas | Hugging Face y ecosistema amplio | Alternativa si se busca soporte oficial, benchmarks y despliegue garantizado |
| Llama 3.2 3B Instruct (referencia) | 3,2B | 128k en variantes publicadas | Licencia comunitaria Llama | Hugging Face | Comparativa de tamano, pero con licencia mas restrictiva |

Los datos de rendimiento del checkpoint no son comparables porque no hay benchmarks publicados. El modelo base zils-ai/z3-mini-weekly no muestra informacion de parametros, contexto ni licencia en la fuente proporcionada, por lo que la comparativa se apoya en identificadores y en la familia Qwen3.5 declarada en las etiquetas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser un ajuste sin carta de datos, los sesgos del modelo base persisten sin evaluacion reportada.
- Riesgo de alucinacion: no hay evaluacion de fidelidad ni tasas de alucinacion; tratandose de un checkpoint experimental sin benchmarks, el riesgo debe asumirse alto hasta validacion propia.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan informados, por lo que no se puede garantizar el rendimiento en textos largos ni en idiomas distintos del predominante en los datos de entrenamiento, que no se detalla.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base zils-ai/z3-mini-weekly tenga la misma licencia o una compatible, ya que la model card no aclara los terminos del base.
- Metadata incompleta: el repositorio no declara pipeline de inferencia, no documenta la configuracion de cuantizacion ni el numero de tokens de entrenamiento, y presenta 0 descargas y 0 likes, senal de que el checkpoint no ha sido validado por la comunidad.
- Dependencia de custom_code: las etiquetas indican custom_code, de modo que cargar el modelo puede requerir trust_remote_code=true o una version especifica de transformers con soporte Qwen3.5; sin eso la carga puede fallar en vLLM, TGI o servidores estandar.
- Repositorio de gran tamano: 9,1 GB de safetensors en FP32 multiplican el coste de descarga y almacenamiento frente a una version BF16 equivalente.
- No apto para produccion sin evaluacion: no hay informes de seguridad, red team ni pruebas de robustez; en usos sensibles debe considerarse experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoshMe1/zils-mini-r4-ep15
- Modelo base: https://huggingface.co/zils-ai/z3-mini-weekly
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
