# jawdwdhwywyda/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo multimodal Muse-Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs (publicado en diciembre de 2026). Se trata de un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un codificador de percepcion dedicado (ViT-G/14 de ~1,8B), disenado para flujos de trabajo agenticos y generacion de codigo, con enfasis en el despliegue local eficiente.

Este repositorio concreto, alojado por `jawdwdhwywyda`, contiene los pesos NVFP4 obtenidos mediante destilacion con cuantizacion consciente (QAD, quantization-aware distillation) desde el modelo BF16, empaquetados como checkpoint de ModelOpt junto con el codificador visual cuantizado. El formato NVFP4 esta pensado para las GPU NVIDIA Blackwell con Tensor Cores NVFP4 nativos, aunque puede servirse en modo W4A16 sobre hardware sin aceleracion NVFP4 nativa.

La relevancia del modelo reside en su combinacion de contexto de 1M+ tokens, soporte nativo de imagen y video como entrada, decodificacion especulativa mediante borradores DFlash-2 y una licencia Apache 2.0 permisiva para uso comercial, lo que lo posiciona como opcion para agentes de codigo de largo alcance ejecutados en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (patron de atencion [Local, Local, Local, Global], GQA 16:1, SwiGLU, RoPE en capas locales) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (este repositorio): pesos LLM NVFP4 1x16 con escalas FP8 por bloque y escala tensorial FP32; activaciones NVFP4 solo en capas FFN; KV cache global NVFP4, local BF16. Existe tambien una variante INT4 (INT4w/INT8a) en el mismo lanzamiento |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ModelOpt checkpoint (safetensors); el modelo base se distribuye tambien en variantes cuantizadas INT4/GGUF segun la model card |

Detalles adicionales del modelo base: dimension oculta 6656, 52 capas, ventana deslizante local de 2048, 32 cabezas Q y 2 KV, dimension de cabeza 128, dimension intermedia FFN 19.968, vocabulario 202.048 (200.000 tokens BPE + 2.048 especiales), maximo de 4.096 tokens visuales por imagen, fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un patron de atencion hibrido que alterna tres capas de atencion local con ventana deslizante de 2048 tokens por cada capa de atencion global, con atencion con compuerta (gated attention) y GQA con ratio 16:1. La codificacion posicional RoPE (theta = 500.000) se aplica solo en las capas locales. El codificador de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, de ~1,8B de parametros.

Los datos de entrenamiento son contenido multimodal procedente de datos publicamente disponibles, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. No se especifica el numero de tokens ni se detallan tecnicas de RLHF o DPO en la informacion disponible. La innovacion tecnica principal de esta variante es la destilacion con cuantizacion consciente (QAD) desde el modelo BF16: la model card reporta una perdida media de precision del 1,3% para NVFP4 frente al 2,0% para INT4. El LLM usa NVFP4 en pesos lineales, embeddings y lm_head, con activaciones NVFP4 solo en las capas FFN (las proyecciones de atencion y lm_head permanecen en BF16). Ademas se empareja con borradores DFlash-2 de ~2,8B y 5 capas (QAT W4A16) para decodificacion especulativa, y con un codificador visual cuantizado por PTQ mixto (W4A16 NVFP4 en la proyeccion ascendente del MLP + MXFP8 en atencion y proyeccion descendente).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con trazas de razonamiento mas cortas y secuencias de llamadas a herramientas mas concisas que la generacion 1.0.
- Generacion y edicion de codigo en tareas complejas, con soporte de flujos agenticos de larga duracion gracias al contexto de 1M+ tokens.
- Llamada a herramientas y funciones (tool calling) como parte del diseno para agentes.
- Multimodalidad nativa de entrada: texto, imagen y video; salida solo en texto.
- Manejo de contexto extendido para sesiones largas de codigo y agentes.
- Inferencia local acelerada mediante decodificacion especulativa con borradores DFlash-2.
- No se documentan en la informacion disponible capacidades de audio ni un modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Agentes de codigo de larga duracion: el contexto de 1M+ tokens permite mantener en memoria un repositorio completo y multiples iteraciones de edicion, mientras el soporte de tool calling y los borradores DFlash-2 reducen el coste computacional de sesiones extensas.
- Asistencia a revision de codigo asistida por imagen: la entrada multimodal permite analizar capturas de pantalla de fallos, diagramas de arquitectura o trazas visuales junto al codigo fuente, generando propuestas de parche en una sola conversacion.
- Automatizacion de flujos DevOps con agentes: con tool calling y contexto largo, el modelo puede encadenar consultas a APIs de CI/CD, lectura de registros y propuestas de cambio de configuracion en despliegues sobre infraestructura propia.
- Analisis de video para soporte tecnico: la entrada de video, hasta el limite de tokens visuales por imagen y con el codificador ViT-G/14, permite extraer pasos de reproduccion de errores a partir de grabaciones de pantalla y convertirselos en instrucciones o incidencias estructuradas.
- Despliegue local en estaciones de trabajo con GPU Blackwell: al ser un checkpoint NVFP4 para Tensor Cores NVFP4, la inferencia se puede ejecutar en una unica GPU con un pico de memoria inferior al del BF16, integrandose con el servidor HTTP local de muse-inference o con motores compatibles hasta que exista soporte nativo en los motores principales.
- Prototipado de asistentes conversacionales multimodales: el pipeline `image-text-to-text` y la licencia Apache 2.0 facilitan construir demos con entrada de imagen y video sin restricciones comerciales.
- Automatizacion de tareas de documentacion tecnica: el modelo puede generar documentacion a partir de diagramas y capturas, aprovechando el contexto largo para mantener coherencia entre secciones de un mismo documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por la model card es la perdida media de precision relativa al modelo BF16: 1,3% para la variante NVFP4 y 2,0% para la variante INT4, sin detallar el conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: la informacion disponible no da cifras numericas de VRAM; el tamano del repositorio (17,4 GB) agrupa pesos cuantizados y otros ficheros, por lo que no debe usarse para inferir consumo exacto. La model card indica que el esquema NVFP4 y el INT4 tienen un consumo de memoria similar.
- GPU recomendadas: NVIDIA Blackwell con Tensor Cores NVFP4 nativos para aprovechar el formato completo; en hardware sin NVFP4 nativo (Blackwell anterior, AMD/Intel, CPUs) se puede servir en W4A16 con activaciones BF16/FP16.
- GPU de consumo: la model card menciona aceleracion en hardware de consumo compatible (la variante INT4 apunta a Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell y GPUs AMD/Intel); no se confirma el encaje en GPU de consumo concretas para la variante NVFP4.
- Opciones de despliegue: el motor propio muse-inference (PyTorch, ExecuTorch y Helion) que expone un servidor HTTP local; hasta que exista soporte nativo de Muse Glimmer 1.5 en los motores principales, la guia de inicio recomienda seguir el documento GETTING_STARTED del modelo base. No se confirma disponibilidad de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa con DFlash-2 para acelerar la inferencia local, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 | ~29,6B (denso) | 1M+ | NVFP4 (LLM y KV global) + PTQ mixto del codificador | Apache 2.0 | Hugging Face (este repositorio) |
| Muse-Glimmer-1.5-30B (base BF16) | ~29,6B (denso) | 1M+ | BF16 | Apache 2.0 | Hugging Face (coleccion oficial) |
| Muse-Glimmer-1.5-30B INT4 (INT4w/INT8a) | ~29,6B (denso) | 1M+ | INT4 pesos / INT8 activaciones | Apache 2.0 | Hugging Face (coleccion oficial) |
| Muse-Glimmer 1.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona que la variante NVFP4 muestra menor degradacion media (1,3%) que la INT4 (2,0%), con consumo de memoria similar. No se dispone de comparativas frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo se entrena con datos publicos, de terceros y de productos de Meta, por lo que puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no se reporta ninguna evaluacion de alucinacion; al ser un modelo generativo con tool calling y contexto muy largo, conviene validar las salidas en produccion.
- Restricciones de idioma: la lista de idiomas soportados no esta disponible; no se confirma calidad en castellano ni en otros idiomas.
- La cuantizacion NVFP4 introduce una perdida media de precision del 1,3% frente al modelo BF16.
- El formato NVFP4 solo se aprovecha al maximo en NVIDIA Blackwell; en otro hardware se sirve en W4A16 con posibles diferencias de rendimiento y latencia.
- Hasta que los motores principales integren soporte nativo de Muse Glimmer 1.5, el despliegue requiere seguir la guia temporal de inicio y el motor muse-inference, lo que limita la portabilidad inmediata.
- El repositorio es una cuantizacion de terceros (autor `jawdwdhwywyda`) sin descargas ni likes en el momento de la consulta; conviene verificar la integridad de los pesos frente a la coleccion oficial de Meta.
- La cuantizacion del codificador visual es PTQ (post-entrenamiento), a diferencia del LLM, que uso QAD; es esperable una mayor degradacion en tareas visuales finas.
- Restricciones de licencia: Apache 2.0 permite uso comercial; debe conservarse el aviso de licencia y las atribuciones correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/jawdwdhwywyda/Muse-Glimmer-1.5-30B-NVFP4
- Coleccion oficial Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio (modelo base): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Articulo sobre QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre cuantizacion NVFP4 sin escala global: https://arxiv.org/abs/2609.19969
