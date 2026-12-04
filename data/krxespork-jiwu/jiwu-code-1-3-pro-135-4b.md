# KRxEspork-JiWu/JiWu-code-1.3-Pro-135.4b

## Resumen

JiWu-code-1.3-Pro-135.4b es un modelo de lenguaje de gran tamano (135.400 millones de parametros) especializado en codigo y orientado al chino tradicional, publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se presenta como un fine-tune del modelo JiWu-code-1.2-Ultra-120.4b, sobre el que anade aproximadamente 15.000 millones de parametros adicionales, lo que sugiere una expansion del backbone respecto a la version anterior. La model card lo etiqueta explicitamente con los identificadores `Traditional-Chinese`, `Taiwan` y `zh`, lo que lo posiciona como una propuesta regional para tareas de programacion en ese idioma.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato compatible con la libreria `transformers` y acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargarlo. A pesar de su tamano, la informacion publica disponible es muy limitada: no se detallan arquitectura interna, composicion del dataset de entrenamiento, numero de tokens vistos ni resultados de benchmarks, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

Por su volumen de parametros (135,4B) y su enfoque en generacion de codigo en chino tradicional, el modelo se situa en la categoria de LLMs de codigo de gran escala, comparable en orden de magnitud a modelos como Qwen2.5-Coder-32B o DeepSeek-Coder-V2, aunque con un perfil linguistico mucho mas restringido y una trazabilidad tecnica practicamente nula. Es relevante principalmente para equipos que necesiten evaluar alternativas de codigo en zh-TW y esten dispuestos a asumir el coste de inferencia de un modelo de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda del base JiWu-code-1.2-Ultra-120.4b; no se especifica transformer denso ni MoE) |
| Parametros totales | 135.400 millones (135.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en formato transformers; no se documentan GGUF ni AWQ) |
| Idiomas soportados | chino (zh), con etiqueta explicita de chino tradicional y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`; no se confirma explicitamente en la informacion) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La unica referencia tecnica disponible es que se trata de un fine-tune del modelo base `KRxEspork-JiWu/JiWu-code-1.2-Ultra-120.4b`, del mismo autor, y que el salto de 120,4B a 135,4B parametros implica una modificacion estructural respecto al base (expansion de capas, del vocabulario o del ancho del modelo), aunque no se detalla cual. No se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida SSM o mezcla de expertos.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del corpus (proporcion de codigo, texto natural, datos sinteticos), ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning supervisado. La model card no incluye informacion sobre decodificacion especulativa, modos de razonamiento extendido ni optimizaciones de inferencia. Toda esta seccion debe considerarse, por tanto, como no disponible.

## Capacidades

- Generacion de codigo: el nombre y las etiquetas del modelo indican especializacion en tareas de programacion, aunque no se detallan lenguajes cubiertos ni calidad por lenguaje.
- Comprension y generacion de texto en chino tradicional: unica lengua declarada en las etiquetas (`zh`, `Traditional-Chinese`, `Taiwan`).
- Fine-tune sobre un modelo de codigo previo (JiWu-code-1.2-Ultra), lo que sugiere continuidad en tareas de autocompletado y generacion de funciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al chino segun la metadata; no se declara soporte de ingles ni de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistencia a desarrolladores en Taiwan: generacion y explicacion de codigo con comentarios y documentacion en chino tradicional, aprovechando la etiqueta regional del modelo para mantener terminologia tecnica coherente con el uso local.
- Migracion de bases de codigo con documentacion en zh-TW: el modelo puede resumir y reescribir fragmentos manteniendo el idioma de los comentarios, util en equipos cuyo estandar interno exige chino tradicional.
- Generacion de tests unitarios: a partir de funciones existentes, producir casos de prueba con nombres y mensajes de error en chino tradicional, integrable en pipelines de CI si se despliega con un servidor de inferencia compatible con `transformers`.
- Educacion y formacion interna: explicar algoritmos y patrones de diseno a desarrolladores junior taiwaneses en su idioma nativo, con ejemplos de codigo adaptados.
- Prototipado rapido de scripts de automatizacion: generacion de utilidades de linea de comandos y scripts de procesamiento de datos con salida en zh-TW.
- Traduccion tecnica bidireccional asistida: conversion de documentacion de API y mensajes de commit entre ingles y chino tradicional, siempre con revision humana dado el riesgo de alucinacion.
- Evaluacion comparativa de modelos de codigo en zh-TW: uso como referencia en estudios internos sobre calidad de generacion de codigo en chino tradicional frente a modelos multilingues genericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 270 GB solo para pesos (135,4B x 2 bytes), mas overhead de activaciones y cache KV; se requieren multiples GPU.
- VRAM estimada en cuantizacion de 8 bits: en torno a 135 GB, lo que exige al menos dos GPU de 80 GB o una configuracion equivalente.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 68-75 GB, viable en una unica GPU de 80 GB (A100 80GB, H100 80GB) si se generan pesos GGUF/AWQ, que no se distribuyen oficialmente.
- GPU recomendadas: H100 80GB, A100 80GB, H200; en consumer GPU no cabe en ninguna configuracion practica (ni siquiera una RTX 4090 de 24 GB en 4 bits, dado que los pesos cuantizados superan esa cifra).
- Opciones de despliegue: `transformers` con `accelerate` para sharding multi-GPU; vLLM y TGI son compatibles en teoria con pesos safetensors, pero no hay configuraciones publicadas ni confirmadas. llama.cpp/Ollama requeririan conversion a GGUF, no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JiWu-code-1.3-Pro-135.4b | 135,4B | no disponible | zh (tradicional) | Apache 2.0 | Gated en HF, 0 descargas |
| JiWu-code-1.2-Ultra-120.4b (base) | 120,4B | no disponible | zh | no disponible | Repositorio del mismo autor |
| Qwen2.5-Coder-32B | 32B | 128K | multilingue | Apache 2.0 | Abierto, ampliamente adoptado |
| DeepSeek-Coder-V2 | 236B (MoE, 21B activos) | 128K | multilingue | codigo abierto con condiciones | Abierto |

La comparacion con Qwen2.5-Coder-32B y DeepSeek-Coder-V2 es orientativa por categoria (LLM de codigo de gran escala); no existen datos publicos de rendimiento de JiWu-code-1.3-Pro que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: sin arquitectura, dataset, tokens de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma objetiva.
- Riesgo elevado de alucinacion: al no haber datos de alineacion ni evaluaciones publicadas, no puede descartarse la generacion de APIs, funciones o librerias inexistentes.
- Sesgos desconocidos: no se documenta el corpus de entrenamiento, por lo que no es posible identificar sesgos linguisticos, culturales o de dominio.
- Cobertura idiomatica restringida al chino tradicional: no se declara soporte de ingles ni de otros idiomas, lo que limita su uso en equipos multilingues.
- Longitud de contexto no especificada: no puede planificarse su uso en tareas de repositorio completo o conversaciones largas sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y el autor no ofrece garantias ni soporte; conviene revisar los terminos del repositorio antes de integrarlo en produccion.
- Modelo practicamente sin adopcion (0 descargas, 0 likes) y con fecha de creacion futura en la metadata (2026-11-27), lo que anade incertidumbre sobre su mantenimiento y procedencia.
- Coste de inferencia muy alto: 135,4B parametros exigen infraestructura multi-GPU, lo que lo hace inviable para despliegues en edge o en una sola GPU consumer.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.3-Pro-135.4b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.2-Ultra-120.4b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
