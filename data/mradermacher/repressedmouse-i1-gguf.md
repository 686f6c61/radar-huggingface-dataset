# mradermacher/RepressedMouse-i1-GGUF

## Resumen

RepressedMouse-i1-GGUF es un repositorio de cuantizaciones GGUF con pesos ponderados por imatrix del modelo Eas00000n/RepressedMouse, publicado por mradermacher el 24 de diciembre de 2026. El modelo subyacente es un VLM (modelo de lenguaje con vision) de arquitectura etiquetada como gemma4, con 11.907.350.576 parametros segun los metadatos del Hub, orientado a conversacion con una persona o personaje de estilo anime y con soporte declarado para chino e ingles.

El problema que resuelve este repositorio es la ejecucion local del VLM original en hardware sin GPU de gran memoria: los pesos se distribuyen en 25 variantes GGUF desde 3,1 GB (IQ1_S) hasta 9,9 GB (Q6_K), lo que permite ejecutar un modelo de casi 12.000 millones de parametros en tarjetas de consumo mediante llama.cpp. Es relevante ahora porque el repositorio ya acumula 2.773 descargas en tres dias y ofrece tambien un fichero imatrix (0,1 GB) para que otros generen sus propias cuantizaciones.

No se dispone de informacion sobre la longitud de contexto, datos de entrenamiento ni resultados de benchmarks, ni en la ficha de Hugging Face ni en la model card del cuantizador, que no incluye ninguna descripcion tecnica del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM); etiqueta de familia "gemma4" segun tags; detalles de la arquitectura interna no disponibles |
| Parametros totales | 11.907.350.576 (metadatos de pesos del Hub) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF ponderados por imatrix i1: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Chino (zh) e ingles (en), segun la model card |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repositorio estatico equivalente ofrece los ficheros mmproj para la parte de vision |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo base pertenece a la familia "gemma4" y que es multimodal (tags multimodal, vlm, gguf, llama.cpp), con un total de 11.907.350.576 parametros de pesos. No hay datos publicados sobre tipo de atencion, capas, dimension oculta, tokenizador, numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

El proceso aplicado por mradermacher es exclusivamente de cuantizacion: conversion desde el formato Hugging Face/transformers del modelo original a GGUF con cuantizacion de tensores (quantize_version 2, output_tensor_quantised 1) y calibracion mediante matriz de importancia (imatrix), lo que en la practica produce variantes i1 con mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes. El repositorio separa los ficheros mmproj (proyector multimodal) en el repositorio estatico, por lo que quien use la parte de vision debe descargarlos de alli.

## Capacidades

- Generacion de texto conversacional y roleplay con persona de estilo anime, segun los tags persona, anime y conversational.
- Capacidad multimodal de vision (imagen + texto) con el proyector mmproj correspondiente; el alcance concreto de tareas visuales no esta documentado.
- Multilinguee: chino e ingles declarados en la model card.
- Ejecucion local via llama.cpp y runtimes compatibles con GGUF.
- Aptitud para despliegue tras endpoints compatibles con la API de Hugging Face (tag endpoints_compatible).
- El resto de capacidades (razonamiento de varios pasos, tool calling, codigo, matematicas, modo think) no estan documentadas en la informacion disponible.

## Casos de uso

- Chatbot de personaje para aplicaciones de roleplay: el modelo esta orientado a persona y conversacion, por lo que encaja en frontends conversacionales que necesitan una personalidad fija en chino o ingles, ejecutandose en local con llama.cpp.
- Despliegue en estaciones de trabajo sin GPU dedicada de gran VRAM: las variantes Q4_K_M (7,5 GB) o IQ3_S (5,6 GB) permiten servir el modelo en equipos de desarrollador con 8-12 GB de memoria disponible.
- Pruebas de inferencia multimodal con imagenes: combinando un GGUF i1 de tamano medio con el mmproj del repositorio estatico se puede construir un pipeline imagen-texto local sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el fichero imatrix y el rango de quants (de IQ1_S a Q6_K) sirven para medir la perdida de calidad frente al modelo original en una tarea concreta antes de comprometerse con un tamano de despliegue.
- Generacion de cuantizaciones propias: el imatrix.gguf de 0,1 GB permite reproducir calibracion de importancia en modelos derivados o ajustados por el usuario.
- Prototipado de asistentes bilingues zh/en en entornos con requisitos de privacidad: al ejecutarse integramente en local, el modelo permite procesar conversaciones que no deben salir de la infraestructura.
- Integracion en pipelines de investigacion sobre modelos de rol: el repositorio permite comparar el comportamiento del modelo base con sus versiones cuantizadas usando siempre la misma interfaz GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas la memoria de la KV cache y el buffer de contexto. De forma orientativa: IQ1_S (3,1 GB) y IQ2_XXS (3,7 GB) caben en GPU de 4-6 GB; IQ3_XS/IQ3_S (5,4-5,6 GB) y Q4_K_S/Q4_K_M (7,1-7,5 GB) en GPU de 8-10 GB; Q5_K_M (8,6 GB) y Q6_K (9,9 GB) en GPU de 12 GB o superiores.
- El proyector mmproj del repositorio estatico consume memoria adicional, no cuantificada en la tabla de tamanos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti / 4080 / 4090 para las variantes Q4-Q6; A100 y H100 para servido en produccion con contexto largo o lotes multiples (no hay datos de contexto publicado, por lo que la memoria de KV cache debe medirse en cada caso).
- Cabe en GPU de consumo: si, desde tarjetas de 4 GB con las variantes IQ1/IQ2 hasta 12 GB con Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere despliegue tras endpoints de tipo Hugging Face.
- Latencia y throughput estimados: no disponible; dependeran de la variante de cuantizacion, la GPU y la longitud de contexto no documentada.

## Comparativa con modelos similares

No se dispone de datos publicados sobre el modelo base mas alla de su tamano y licencia, y no hay benchmarks para comparar. Se indica "no disponible" para cualquier comparacion de rendimiento con otros VLM de ~12.000 millones de parametros.

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse-i1-GGUF | 11.907.350.576 (metadatos) | No disponible | No disponible | apache-2.0 | GGUF en Hugging Face (i1 y estatico) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay datos sobre sesgos del modelo; al ser un modelo orientado a persona anime y roleplay, es esperable una deriva hacia registros coloquiales o de ficcion en usos generales, aunque no esta documentado.
- Riesgo de alucinacion no cuantificado: sin benchmarks publicados no se puede estimar la fiabilidad factual.
- Las cuantizaciones IQ1 e IQ2 (3,1-4,5 GB) estan marcadas por el propio cuantizador como "for the desperate" o "lower quality"; su uso en produccion no esta recomendado.
- Los ficheros mmproj, necesarios para la parte de vision, no estan en este repositorio sino en el estatico (mradermacher/RepressedMouse-GGUF); descargar solo este repo deja la capacidad multimodal incompleta.
- La licencia apache-2.0 cubre el repositorio de cuantizacion y figura tambien en la model card del base; conviene verificar las condiciones de uso comercial en el repositorio original Eas00000n/RepressedMouse.
- No se documentan longitud de contexto, idiomas mas alla de zh/en ni capacidades de tool calling; no asumir estas funciones en produccion.
- El repositorio pesa 140,4 GB en total al incluir todas las variantes; descargar el fichero concreto requerido, no el repo completo.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/RepressedMouse-i1-GGUF
- Repositorio de cuantizaciones estaticas y mmproj: https://huggingface.co/mradermacher/RepressedMouse-GGUF
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Pagina de resumen de descargas del cuantizador: https://hf.tst.eu/model#RepressedMouse-i1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelo de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Perfil de nicoboss: https://huggingface.co/nicoboss
- Empresa del cuantizador: https://www.nethype.de/
