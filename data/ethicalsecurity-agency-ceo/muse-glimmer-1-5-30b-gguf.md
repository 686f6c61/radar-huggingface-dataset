# EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse Glimmer 1.5 es un modelo de lenguaje causal denso de unos 29,6B parámetros (27.854.794.240 parámetros en los metadatos del Hub) desarrollado por Meta Superintelligence Labs, con fecha de publicación en diciembre de 2026. Incorpora un codificador de percepción dedicado (ViT-G/14 de unos 1,8B parámetros) que le permite aceptar entradas multimodales de texto, imagen y vídeo, y está diseñado específicamente para flujos de trabajo agénticos y generación de código con énfasis en despliegue local eficiente.

Esta variante concreta, publicada por el usuario EthicalSecurity-Agency-ceo, contiene los ficheros GGUF para llama.cpp: el modelo INT4 en formato Q4_K, el proyector de visión (`mmproj`) y el borrador especulativo INT4 DFlash-2. La relevancia de la versión 1.5 frente a la 1.0 radica en la mejora de capacidades agénticas y de código sin aumentar el tamaño, con trazas de razonamiento y secuencias de llamadas a herramientas más concisas, manejo de contexto de 1M+ tokens y decodificación especulativa combinada con destilación consciente de cuantización (QAD) para acelerar la inferencia en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (atención [Local, Local, Local, Global] repetida, ventana deslizante de 2048, atención con compuerta, GQA 32:2, SwiGLU) |
| Parámetros totales | ~29,6B según la model card; 27.854.794.240 según los metadatos del Hub |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantización | NVFP4 y INT4 (INT4w/INT8a) en el modelo base; en este repo: Q4_K (INT4) para el LLM, `mmproj` para el proyector de visión y borrador DFlash-2 en INT4; Q4_1/Q8_0 en el encoder de percepción |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base también en BF16, NVFP4 e INT4 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimensión oculta 6656, 32 cabezas de consulta y 2 de clave/valor (ratio GQA 16:1), dimensión de cabeza 128 y FFN SwiGLU de 19.968 dimensiones intermedias. El patrón de atención alterna tres capas locales con ventana deslizante de 2048 con una capa global, y la codificación posicional RoPE (θ = 500.000) se aplica únicamente en las capas locales. El vocabulario alcanza los 202.048 tokens (200.000 tokens BPE más 2.048 especiales) y el encoder de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y patch de 14, con un máximo de 4.096 tokens visuales por imagen.

Sobre el entrenamiento, la model card indica datos multimodales procedentes de fuentes públicas, datos aportados por terceros e información de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta, con cierre de conocimiento en 2026-02-28. La versión 1.5 se apoya en entrenamiento de contexto extendido para soportar 1M+ tokens y en destilación consciente de cuantización (QAD) desde el modelo BF16 para producir los esquemas NVFP4 e INT4, que se acompañan de borradores especulativos DFlash-2 (~2,8B parámetros, 5 capas, QAT W4A16). No se especifica en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Entre las innovaciones destacables: decodificación especulativa con DFlash-2, atención con compuerta, patrón híbrido local/global y cuantización en la caché KV (global en NVFP4 o INT4 asimétrico; local en BF16/FP16).

## Capacidades

- Generación de texto, razonamiento, programación y tareas multi-paso de tipo agéntico.
- Entrada multimodal nativa: texto, imagen y vídeo (salida en texto), con hasta 4.096 tokens visuales por imagen.
- Soporte de tool calling y function calling, con secuencias de llamadas más concisas que en la versión 1.0.
- Soporte de agentes y razonamiento multi-paso con trazas de razonamiento más cortas.
- Manejo de contexto largo de 1M+ tokens para sesiones prolongadas de código y agentes.
- Decodificación especulativa acelerada en hardware compatible mediante el borrador DFlash-2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: modo de razonamiento prolongado y entrada de vídeo; la model card menciona etiquetas `think` para delimitar el razonamiento.

## Casos de uso

- Asistente de programación en local: el modelo puede actuar como copiloto de código en IDE o servidor local expuesto por HTTP mediante el motor capaz de ejecutar los GGUF, aprovechando las capacidades de tool calling y el contexto de 1M+ tokens para razonar sobre repositorios completos.
- Agentes autónomos multi-paso: con soporte de function calling y trazas de razonamiento más concisas, reduce el coste computacional de bucles de agente que encadenan decenas de llamadas a herramientas en tareas de automatización de desarrollo.
- Análisis de imágenes y vídeo en flujos locales: el proyector `mmproj` permite procesar capturas de pantalla, documentos escaneados o fotogramas de vídeo en un equipo de sobremesa sin enviar datos a la nube, útil para cumplimiento y privacidad.
- Atención al cliente sobre contexto muy largo: la ventana de 1M+ tokens permite mantener el historial completo de conversaciones multi-turno y bases de conocimiento extensas en una sola sesión.
- Asistencia técnica sobre documentación y código base: combinando la capacidad de agente y la ventana ampliada, el modelo puede navegar por un repositorio o corpus documental y responder con citas de las fuentes cargadas como contexto.
- Procesamiento de vídeo para extracción de información: la entrada de vídeo y los hasta 4.096 tokens visuales por imagen favorecen tareas de resumen de reuniones grabadas, control de calidad visual o etiquetado de contenido.
- Despliegue en estaciones de trabajo con GPU de consumo: los ficheros Q4_K y el borrador DFlash-2 reducen el requisito de memoria y latencia, permitiendo ejecutar el 30B en un PC con GPU de gama alta mediante llama.cpp.
- Generación de código verificado en pipelines de CI/CD: el tool calling permite invocar ejecutores de tests y validadores de forma secuencial, integrando el modelo como paso de corrección automática de parches.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica cuantitativa de calidad ofrecida en la model card es la pérdida media de precisión respecto al modelo BF16 por el esquema de cuantización: 1,3% con NVFP4 y 2,0% con INT4. No hay tablas de MMLU, HumanEval, GSM8K ni similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con Q4_K en aproximadamente 4 bits por peso, el modelo de ~29,6B parámetros requiere del orden de 16-19 GB de pesos, coherente con el tamaño del repositorio de 19,2 GB; añadiendo el proyector de visión y la caché KV (mayor con contextos largos), se necesitan más de 20 GB para uso multimodal con contexto moderado. Para contexto muy largo conviene planificar por encima de 32 GB. (Estimación derivada, no publicada en la model card.)
- GPU recomendadas: la model card menciona aceleración nativa NVFP4 en GPUs NVIDIA Blackwell; hardware con INT8 nativo como Neural Accelerators de Apple M5+, GPUs NVIDIA anteriores a Blackwell, GPUs AMD/Intel y CPUs pueden ejecutar el esquema INT4. Las GPUs de gama alta tipo RTX 4090 o 5090 son candidatas para la versión Q4_K; no se verifican requisitos específicos de serie en la información disponible.
- ¿Cabe en GPU de consumo? Sí, la cuantización INT4 está diseñada explícitamente para hardware de consumo y Apple Silicon, aunque los modelos de ~30B en 4 bits exigen tarjetas con 24 GB o más de VRAM o memoria unificada.
- Opciones de despliegue: llama.cpp con los ficheros GGUF de este repo (incluyendo `mmproj` para visión), vLLM/TGI con el modelo base BF16/NVFP4/INT4 (pendiente de soporte nativo de Muse Glimmer 1.5 en motores upstream según la guía temporal), y el motor `muse-inference` (PyTorch, ExecuTorch y Helion) que expone un servidor HTTP local con tool calling y multi-sesión.
- Latencia y throughput: no disponibles de forma numérica; la model card afirma aceleración por decodificación especulativa (draft DFlash-2) y mayor utilización de cómputo por fusión de kernels en `muse-inference`.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento que permitan comparaciones cuantitativas, pero a nivel estructural:

| Aspecto | Muse Glimmer 1.5 30B | Alternativas comparables |
|---|---|---|
| Parámetros | ~29,6B denso + 1,8B ViT | N/A en la información disponible |
| Contexto | 1M+ tokens | N/A |
| Multimodal | Texto, imagen y vídeo de entrada | N/A |
| Licencia | Apache 2.0 | N/A |
| Formato | GGUF, NVFP4, INT4, BF16 | N/A |

No disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explícita en la información proporcionada; como modelo entrenado con datos web, productos y servicios de Meta y proveedores externos, es esperable la presencia de sesgos en los datos de origen.
- Riesgo de alucinación: inherente a modelos causales generativos; no se ofrecen tasas concretas.
- Contexto e idioma: aunque la ventana es de 1M+ tokens, sostener contextos extremos incrementa el consumo de memoria (la caché KV global puede cuantizarse; la local permanece en BF16/FP16) y puede degradar la precisión. Los idiomas soportados no están especificados.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de uso de Meta y la atribución requerida; el repo GGUF es una derivación cuantizada del modelo base, por lo que conviene verificar la procedencia y la integridad de los ficheros.
- Madurez del ecosistema: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream (vLLM, TGI, llama.cpp) puede llegar más tarde; existe una guía temporal de inicio para configurar y ejecutar el modelo.
- Qualidad tras cuantización: la degradación esperada es de 2,0% de precisión media en INT4 y 1,3% en NVFP4; en tareas sensibles a la precisión (código crítico, matemáticas) conviene validar con el modelo BF16.
- Este repositorio concreto (EthicalSecurity-Agency-ceo) tenía 0 descargas y 0 likes en el momento de la consulta; su disponibilidad a largo plazo no está garantizada y conviene preferir la colección oficial de Meta si se busca soporte.
- Cierre de conocimiento en 2026-02-28: el modelo no conoce información posterior y puede responder de forma desactualizada en tareas de actualidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/EthicalSecurity-Agency-ceo/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Paper del encoder de percepción (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de KV cache (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
- Blog sobre QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Blog sobre DFlash-2 (Inco AI): https://inco.ai/blog/dflash2/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
