# mradermacher/hinglish2english-qwen2.5-1.5b-GGUF

## Resumen

El modelo `hinglish2english-qwen2.5-1.5b-GGUF` es una distribucion en formato GGUF del modelo `adityamangal98/hinglish2english-qwen2.5-1.5b`, un ajuste fino (LoRA) sobre Qwen2.5-1.5B orientado a la traduccion y reescritura de texto en hinglish (mezcla de hindi e ingles) hacia ingles estandar. La cuantizacion la ha realizado mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos open source, y esta pensada para ejecucion local en CPU y GPU de consumo mediante llama.cpp y sus derivados.

El modelo resuelve un problema concreto: el texto code-mixed (hinglish) es muy frecuente en redes sociales, foros y mensajeria en India, pero resulta problematico para pipelines de NLP entrenados con ingles limpio. Este ajuste convierte ese texto a ingles formal, preservando el significado, lo que facilita tareas posteriores como analisis de sentimiento, moderacion o busqueda.

Con 1.543.714.304 parametros (1.5B) y licencia Apache 2.0, es un modelo pequeno y ligero que cabe en practicamente cualquier hardware moderno. La relevancia actual radica en su tamano reducido, su licencia permisiva y la disponibilidad de cuantizaciones desde Q2_K (0.8 GB) hasta f16 (3.2 GB), lo que permite desplegarlo en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B, no confirmada) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, hi (entrada hinglish, salida en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repo | 14.2 GB (incluye todas las cuantizaciones) |
| Pipeline | translation |
| Etiquetas | hinglish, code-mixed, translation, text-rewriting, lora, qwen2.5 |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activacion SwiGLU, propio de la familia Qwen2.5 de Alibaba. Sobre esta base se aplico un ajuste fino mediante LoRA (Low-Rank Adaptation), segun indican las etiquetas del modelo. El autor del ajuste es adityamangal98, y mradermacher se limita a generar las cuantizaciones GGUF estaticas (sin versiones imatrix/pesadas, segun la model card).

Los datos de entrenamiento declarados son dos datasets: `findnitai/english-to-hinglish` y `adityamangal98/hinglish-english-everyday-synthetic`. El primero parece un corpus de pares ingles-hinglish; el segundo es un dataset sintetico de conversacion cotidiana. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo RLHF o DPO. La model card no documenta hiperparametros del ajuste ni innovaciones tecnicas adicionales (no hay decodificacion especulativa ni atencion lineal). La cuantizacion se realizo con `quantize_version: 2` y `output_tensor_quantised: 1`, segun los metadatos del README.

## Capacidades

- Traduccion y reescritura de texto hinglish (code-mixed hindi-ingles) a ingles estandar.
- Normalizacion de texto informal: conversion de expresiones coloquiales, abreviaturas y mezclas de idioma a ingles formal.
- Generacion de texto conversacional (etiqueta `conversational`), aunque el foco es la reescritura, no el dialogo abierto.
- Soporte multilingue limitado a en e hi; no se declaran capacidades en otros idiomas.
- No se documenta soporte de tool calling, function calling ni agentes multi-step.
- No se documenta modo thinking, vision ni audio.
- Capacidad de razonamiento y codigo: no verificada ni documentada en la informacion disponible; al ser un ajuste especializado, es probable que estas capacidades del base se hayan degradado.

## Casos de uso

- Normalizacion de comentarios en redes sociales: convertir comentarios en hinglish a ingles antes de pasarlos a un clasificador de sentimiento o moderacion, evitando que el code-mixing degrade el rendimiento del pipeline.
- Preprocesado para busqueda y recuperacion: indexar en ingles textos originalmente en hinglish para mejorar el recall de un motor de busqueda o un sistema RAG entrenado con corpus ingleses.
- Atencion al cliente en mercados indios: reescribir mensajes de usuarios en hinglish a ingles para que un agente o un clasificador de intenciones (entrenado en ingles) los procese correctamente.
- Generacion de datasets paralelos: producir pares hinglish-ingles para entrenar o evaluar otros modelos de traduccion o de normalizacion de texto.
- Analisis de opiniones de producto: unificar en ingles resenas escritas en hinglish para agregarlas junto a resenas en ingles en un mismo cuadro de mando.
- Despliegue en edge o entornos con pocos recursos: con cuantizaciones de 0.8-1.1 GB (Q2_K a Q4_K_M) puede ejecutarse en CPU o en GPUs de gama baja dentro de un servicio de preprocesado de bajo coste.
- Traduccion asistida en documentacion interna: convertir notas o mensajes de equipos indios escritos en hinglish a ingles para documentacion corporativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (1.1 GB de fichero, mas overhead de contexto); ~0.8 GB con Q2_K; ~1.7 GB con Q8_0; ~3.2 GB con f16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Para f16, una RTX 3060 de 12 GB o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de endpoints (la etiqueta `endpoints_compatible` lo indica). Para el modelo base en safetensors, transformers con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 1.5B, en GPU de consumo se espera un throughput alto (decenas a cientos de tokens por segundo), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hinglish2english-qwen2.5-1.5b (este) | 1.5B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en hinglish a ingles |
| Qwen2.5-1.5B (base) | 1.5B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo general; no especializado en hinglish |
| Modelos de traduccion genericos (p. ej. NLLB-200) | variable | variable | variable | safetensors | Traduccion multilingue; no especifico de code-mixing hinglish |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para hinglish a ingles; su rendimiento en otras tareas (codigo, matematicas, razonamiento general) probablemente sea inferior al del Qwen2.5-1.5B original.
- Riesgo de alucinacion y de "sobre-normalizacion": puede reescribir el contenido mas alla de lo que el texto original expresa, o inventar matices al convertir expresiones coloquiales.
- Sesgos: al entrenarse con datasets concretos (uno sintetico), puede reflejar sesgos de esos corpus y no cubrir variedades regionales de hinglish.
- Limitaciones de idioma: solo declara en e hi; no se garantiza calidad con otras mezclas de idiomas.
- Contexto: la longitud de contexto no se documenta en la informacion disponible; conviene verificar la del Qwen2.5-1.5B base antes de usarlo con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantizacion no ofrece garantias; revisar los terminos del modelo base y de los datasets de entrenamiento.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No hay garantias de soporte ni mantenimiento; el modelo tiene 0 likes y pocas descargas (592), lo que sugiere poca validacion por la comunidad.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/hinglish2english-qwen2.5-1.5b-GGUF
- Modelo base (ajuste LoRA): https://huggingface.co/adityamangal98/hinglish2english-qwen2.5-1.5b
- Pagina de overview del autor de cuantizaciones: https://hf.tst.eu/model#hinglish2english-qwen2.5-1.5b-GGUF
- Dataset: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Dataset: https://huggingface.co/datasets/adityamangal98/hinglish-english-everyday-synthetic
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
