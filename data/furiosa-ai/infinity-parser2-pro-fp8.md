# furiosa-ai/Infinity-Parser2-Pro-FP8

## Resumen

Infinity-Parser2-Pro-FP8 es una conversion cuantizada a FP8 del modelo infly/Infinity-Parser2-Pro, un modelo de lenguaje y vision con arquitectura Mixture-of-Experts (MoE) especializado en el analisis de documentos y OCR. Lo publica furiosa-ai, el equipo de FuriosaAI, y esta optimizado para ejecutarse en sus aceleradores RNGD mediante el motor de inferencia Furiosa-LLM. El modelo convierte imagenes de paginas de documentos en contenido estructurado: texto, tablas HTML, formulas en LaTeX y metadatos de maquetacion con cajas delimitadoras.

El modelo base emplea la arquitectura Qwen3.5-MoE (clase `Qwen3_5MoeForConditionalGeneration`), con aproximadamente 35.100 millones de parametros totales segun los pesos en safetensors, y una configuracion de tipo A3B (alrededor de 3.000 millones de parametros activos por token, segun la nomenclatura de la familia Qwen3.6-35B-A3B que el autor cita como referencia para los kernels). El checkpoint incluye el tokenizer, el processor y la plantilla de chat originales, pero no incluye el bundle ejecutable (FXB) necesario para servir el modelo.

La relevancia de esta publicacion es doble: por un lado, pone a disposicion un parser documental de alto rendimiento con licencia Apache 2.0; por otro, demuestra el flujo de cuantizacion FP8 sin calibracion sobre hardware no GPU (aceleradores RNGD de FuriosaAI), lo que interesa a quienes evaluan alternativas de inferencia fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-MoE (`Qwen3_5MoeForConditionalGeneration`, tipo `qwen3_5_moe`), vision-language |
| Parametros totales | 35.107.181.936 (~35,1 mil millones) |
| Parametros activos | No disponible de forma explicita; la configuracion de referencia citada es Qwen3.6-35B-A3B (aproximadamente 3 mil millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (pesos estaticos E4M3 en bloques 128x128, activaciones dinamicas FP8 en grupos de 128 elementos); KV cache en 16 bits |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `furiosa-llm`); requiere FXB compilado para servir |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal para tareas de image-text-to-text. La parte de lenguaje sigue la arquitectura Qwen3.5-MoE, con capas de expertos enrutados por routers MoE; la parte visual es un codificador de imagenes que procesa paginas de documentos. Segun la model card, el checkpoint cuantizado conserva en su precision original el codificador de vision, los embeddings, la cabeza de salida, las normalizaciones y los routers MoE; solo se convierten a FP8 determinadas proyecciones lineales.

La cuantizacion se realizo con `llmcompressor.model_free_ptq(FP8_BLOCK)` sin conjunto de calibracion, aplicando pesos FP8 estaticos en bloques de 128x128 y cuantizacion dinamica de activaciones FP8 por grupos de 128 elementos en tiempo de ejecucion. La cache KV permanece en 16 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card del modelo original infly/Infinity-Parser2-Pro, que no forma parte de la informacion proporcionada. La estrategia de paralelismo documentada usa un tamano de tensor-parallel de 16 PEs repartidos en dos tarjetas RNGD (8 PEs por tarjeta), con un FXB compatible con las dimensiones de imagen y secuencia previstas.

## Capacidades

- Analisis de documentos y OCR: extrae texto y estructura de imagenes de paginas.
- Salida estructurada: genera JSON de maquetacion con cajas delimitadoras, tablas en HTML y formulas en LaTeX, o Markdown directamente, usando las indicaciones (prompts) del modelo original.
- Peticiones multimodales: acepta una imagen de documento junto con un prompt de texto a traves de una API compatible con OpenAI.
- Modo de razonamiento configurable: la plantilla de chat admite `enable_thinking`; el ejemplo de parsing del autor lo desactiva.
- Idiomas: ingles y chino de forma nativa, con soporte multilingue adicional.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o audio.

## Casos de uso

- Digitalizacion masiva de archivos: procesar lotes de imagenes de paginas escaneadas y obtener Markdown o JSON estructurado, aprovechando la salida con cajas delimitadoras para reconstruir la maquetacion original.
- Extraccion de tablas financieras: solicitar tablas en HTML para conservar la estructura de filas y columnas en informes anuales o extractos, y volcarlas despues a hojas de calculo o bases de datos.
- Conversion de articulos cientificos: transformar PDFs renderizados a imagen en Markdown con formulas en LaTeX, util para alimentar repositorios de documentacion tecnica o sistemas de busqueda semantica.
- Enriquecimiento de pipelines RAG: usar el parser como etapa previa de ingestion documental, generando texto limpio y estructurado que despues se indexa en un motor de recuperacion.
- Procesamiento de facturas y formularios: extraer campos y disposicion mediante JSON con coordenadas, integrarlo en flujos de contabilidad automatizada y validar la salida contra esquemas predefinidos.
- Despliegue en infraestructura FuriosaAI: servir el modelo con Furiosa-LLM sobre tarjetas RNGD en entornos donde no se quiere depender de GPUs NVIDIA, usando la API compatible con OpenAI del servidor `furiosa-llm serve`.
- Accesibilidad documental: convertir documentos escaneados en texto estructurado y legible por lectores de pantalla, conservando el orden de lectura que aporta la informacion de maquetacion.

## Benchmarks y rendimiento

Los resultados FP8 estan pendientes de evaluacion. Los valores BF16 proceden de la model card del modelo original y son puntuaciones reportadas por el autor upstream, no reevaluadas en esta release.

| Benchmark | Metrica | BF16 original (reportado upstream) | FP8 | Delta (FP8 - BF16) |
|---|---|---:|---:|---:|
| olmOCR-bench | Puntuacion global (%) | 87,6 | Pendiente | No disponible |
| OmniDocBench v1.6 | Puntuacion global (%) | 93,95 | Pendiente | No disponible |

Escala 0-100; mayor es mejor. La configuracion de evaluacion FP8 y los enlaces a los informes se anadiran junto con los resultados, y puede diferir de la linea base upstream.

## Requisitos de hardware

- VRAM equivalente: el checkpoint ocupa 36,6 GB en disco en FP8; la memoria requerida en los aceleradores RNGD no se detalla en la informacion disponible.
- Hardware objetivo: FuriosaAI RNGD, con despliegue en dos tarjetas (8 PEs por tarjeta, tensor-parallel de 16 PEs).
- GPU de consumo: no aplica; el checkpoint esta preparado para Furiosa-LLM y RNGD, no para CUDA. No se documenta compatibilidad con RTX 4090, A100 o H100.
- Motor de despliegue: Furiosa-LLM (`furiosa-llm serve`), con un FXB compilado compatible con el checkpoint y las dimensiones de imagen y secuencia previstas. El repositorio no incluye el FXB.
- Cliente: cualquier cliente compatible con la API de OpenAI (`pip install openai`) apuntando a `http://localhost:8000/v1`.
- Latencia y throughput: no disponibles; la configuracion de servicio y validacion esta en progreso segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Infinity-Parser2-Pro-FP8 (este) | ~35,1 mil millones (MoE) | No disponible | OCR y parsing documental, FP8 para RNGD | Apache 2.0 | Hugging Face, requiere FXB para servir |
| infly/Infinity-Parser2-Pro | ~35,1 mil millones (MoE, BF16) | No disponible | OCR y parsing documental | Apache 2.0 | Hugging Face (modelo base) |
| Modelos OCR/VLM de proposito general | No disponible | No disponible | Vision-lenguaje general | Variable | No disponible |

No se dispone en la informacion proporcionada de resultados comparativos con alternativas de la misma categoria; la comparativa se limita al modelo base y a la ausencia de datos de terceros.

## Limitaciones y advertencias

- La evaluacion FP8 en olmOCR-bench y OmniDocBench v1.6 esta pendiente; no hay garantia publicada de que la cuantizacion preserve la precision del BF16.
- El repositorio no incluye el FXB necesario para servir el modelo; sin un bundle compatible no es posible el despliegue.
- El ejemplo de servicio de la model card se marca explicitamente como trabajo en curso y no validado.
- El checkpoint esta orientado a FuriosaAI RNGD y Furiosa-LLM; no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni GPUs convencionales.
- El modelo esta especializado en parsing documental; no se documentan capacidades de agente, tool calling ni audio, por lo que no debe asumirse un uso generalista.
- Idiomas: soporte nativo de ingles y chino; el rendimiento en castellano no esta documentado y podria degradarse.
- Riesgo de alucinacion en la transcripcion de texto, tablas y formulas, especialmente con documentos de baja calidad, manuscritos o maquetaciones complejas; conviene validar la salida en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de los componentes de terceros deben verificarse en la model card original.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Infinity-Parser2-Pro-FP8
- Modelo base: https://huggingface.co/infly/Infinity-Parser2-Pro
- Model card del modelo base (referencia de rendimiento): https://huggingface.co/infly/Infinity-Parser2-Pro/blob/2ccc5c6cffc9fcfd040909a5da0698b36538f47f/README.md
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Sitio de FuriosaAI: https://furiosa.ai
- Benchmark olmOCR-bench: https://github.com/allenai/olmocr/tree/main/olmocr/bench
- Benchmark OmniDocBench: https://github.com/opendatalab/OmniDocBench
