# mradermacher/Attune-Au1-i1-GGUF

## Resumen

Attune-Au1-i1-GGUF es la colección de cuantizaciones GGUF (generadas con matrices de importancia, imatrix) del modelo base nivelatolabs/Attune-Au1, publicada por el usuario mradermacher. El modelo original emplea una arquitectura etiquetada como "cortical-qwen4" con mezcla de expertos (MoE), razonamiento latente (latent-reasoning) y mecanismos de cómputo adaptativo, según las etiquetas de la model card. Los pesos completos declarados en los metadatos del Hub suman 56.376.690.560 parámetros (aproximadamente 56,4 mil millones).

La relevancia de esta publicación es práctica: permite ejecutar un modelo de gran tamaño en hardware de consumo mediante llama.cpp y formatos GGUF cuantizados, con opciones que van desde ~20,8 GB (IQ1_S) hasta ~52,0 GB (Q6_K). La model card indica además que el modelo es multimodal (visión), con archivos mmproj disponibles en el repositorio estático hermano. La licencia es Apache 2.0 y el idioma declarado es inglés.

Conviene señalar que la información disponible sobre el modelo base es escasa: no se publican detalles de arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la documentación accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con "cortical-qwen4", razonamiento latente (latent-reasoning), cómputo adaptativo (según etiquetas de la model card) |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también versión estática en repositorio hermano |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivo imatrix incluido para generar cuantizaciones propias |

## Arquitectura y entrenamiento

La model card etiqueta el modelo base con los términos "qwen4", "cortical-qwen4", "moe", "latent-reasoning", "coconut", "engram" y "adaptive-compute". Esto sugiere una arquitectura de mezcla de expertos derivada de la familia Qwen con mecanismos de razonamiento latente (estilo COCONUT, cadena de pensamiento en espacio continuo) y módulos de memoria o representación tipo "engram", junto con cómputo adaptativo que ajusta el esfuerzo de inferencia según la tarea. No se dispone de detalles verificables sobre el número de expertos, la dimensión de las capas, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El trabajo de mradermacher consiste exclusivamente en la cuantización: genera cuantizaciones ponderadas con imatrix (marcadas como i1) a partir del modelo original en Hugging Face, con el objetivo de reducir el tamaño y preservar calidad. La model card indica que se trata de un modelo de visión y que los archivos mmproj, si existen, están en el repositorio estático Attune-Au1-GGUF.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Razonamiento latente y cómputo adaptativo, según las etiquetas del modelo base.
- Capacidades multimodales de visión (la model card indica "This is a vision model").
- Ejecución local mediante llama.cpp y compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo de pensamiento explícito: no disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse con llama.cpp en una estación de trabajo con GPU de 24-48 GB usando cuantizaciones Q4_K_M (~37 GB) o IQ4_XS (~32 GB), ofreciendo un asistente privado sin dependencia de la nube.
- Análisis de imágenes en local: al ser un modelo de visión, puede emplearse para descripción de imágenes, extracción de información de capturas o documentos escaneados, siempre que se descarguen los archivos mmproj del repositorio estático.
- Prototipado de razonamiento con cómputo adaptativo: investigadores interesados en mecanismos de razonamiento latente pueden evaluar el comportamiento del modelo en tareas de matemáticas o lógica con distintos presupuestos de cómputo.
- Evaluación de cuantizaciones: el archivo imatrix incluido permite a desarrolladores generar sus propias cuantizaciones y comparar la degradación de calidad entre niveles (IQ1 a Q6_K).
- Integración en pipelines de inferencia con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante servidores compatibles con la API de OpenAI, útil para entornos de desarrollo internos.
- Investigación sobre arquitecturas MoE híbridas: el modelo sirve como objeto de estudio para analizar el comportamiento de mezclas de expertos con módulos de memoria "engram" y razonamiento latente en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~21 GB (IQ1_M) y ~52 GB (Q6_K) solo para pesos; hay que añadir el espacio de contexto y el archivo mmproj si se usa visión. Las cuantizaciones recomendadas (Q4_K_M, ~37 GB; IQ4_XS, ~32 GB) requieren GPUs de 40-48 GB o configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090 (48 GB combinados) para cuantizaciones Q4/Q5; una RTX 4090 de 24 GB solo permite cuantizaciones de muy baja precisión (IQ1/IQ2, ~21-25 GB) con riesgo alto de degradación.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU (2x RTX 4090) para Q4; en una sola GPU de 24 GB solo con cuantizaciones IQ1/IQ2 de calidad muy reducida.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), servidores compatibles con endpoints (etiqueta endpoints_compatible); vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Attune-Au1 (i1-GGUF) | ~56,4 B (MoE) | no disponible | Apache 2.0 | GGUF en HF; base en nivelatolabs/Attune-Au1 | Visión, razonamiento latente, cómputo adaptativo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos de la misma categoría en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de parámetros y arquitectura equivalentes.

## Limitaciones y advertencias

- La información sobre el modelo base es muy limitada: no hay datos de entrenamiento, contexto, parámetros activos ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Las cuantizaciones IQ1 e IQ2 (20,8-24,9 GB) están marcadas por el propio autor como "for the desperate" o "very low quality"; su uso en producción no es recomendable.
- El modelo está declarado solo en inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de razonamiento latente sin benchmarks publicados, conviene validar sus salidas en tareas críticas.
- Sesgos conocidos: no disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de terceros (nivelatolabs) y no se detallan restricciones adicionales; conviene revisar la model card del modelo base.
- El repositorio ocupa 696,9 GB en total; la descarga de todas las cuantizaciones no es práctica y debe seleccionarse solo la variante necesaria.
- Para uso de visión es imprescindible descargar los archivos mmproj del repositorio estático hermano; sin ellos, el modelo solo funciona como modelo de texto.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Attune-Au1-i1-GGUF
- Modelo base: https://huggingface.co/nivelatolabs/Attune-Au1
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/Attune-Au1-GGUF
- Página de resumen del modelo: https://hf.tst.eu/model#Attune-Au1-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
