# furiosa-ai/medgemma-27b-it

## Resumen

medgemma-27b-it es la variante multimodal de MedGemma 27B de Google, un Gemma 3 adaptado a texto e imagen médica. Este repositorio de furiosa-ai empaqueta los pesos originales de `google/medgemma-27b-it` junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. El modelo combina un codificador visual SigLIP con un decodificador transformer denso de 62 capas.

La relevancia de esta ficha radica en que permite ejecutar un modelo médico de 27B con ventana de contexto de 131.072 tokens sobre hardware RNGD, manteniendo los pesos y activaciones en BF16 sin cuantización. El modelo base está pensado para comprensión de imagen médica (radiografía de tórax, patología, dermatología, fondo de ojo) y generación de informes radiológicos.

Al tratarse de un empaquetado para un backend concreto, el repositorio no aporta datos nuevos de entrenamiento ni benchmarks propios; toda la información técnica procede de la model card upstream de Google.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 3 densa (`Gemma3ForConditionalGeneration`), decodificador de 62 capas con atención deslizante de 1.024 tokens intercalada cada 5 capas + 1 capa de atención completa, más codificador visual SigLIP |
| Parámetros totales | 27B (según nomenclatura del modelo; no se detalla desglose en la información disponible) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (`max_position_embeddings`) |
| Tipos de cuantización | Sin cuantización: pesos, activaciones y KV cache en BF16 / 16 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Health AI Developer Foundations terms of use (`license: other`) |
| Formato de pesos | Pesos originales del modelo base más Furiosa Executable Bundle (FXB) para RNGD; tamano del repo 1,5 GB |

## Arquitectura y entrenamiento

El modelo es un Gemma 3 denso de 62 capas configurado como `Gemma3ForConditionalGeneration`. La atención alterna capas de ventana deslizante de 1.024 tokens con capas de atención completa, lo que reduce el coste computacional manteniendo el contexto efectivo de 131.072 tokens. El componente visual es un codificador SigLIP que procesa cada imagen redimensionada a 896×896 y la convierte en 256 tokens de imagen.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset médico, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El empaquetado de furiosa-ai no modifica el entrenamiento: solo añade un ejecutable FXB para RNGD, con paralelismo tensorial de 32 PEs repartidos en cuatro tarjetas RNGD (8 PEs por tarjeta).

## Capacidades

- Comprensión de imagen médica y texto: entrada imagen + texto, salida texto.
- Generación de informes radiológicos y descripción de hallazgos en radiografía de tórax.
- Clasificación de imagen y clasificación zero-shot de imagen (según tags del repositorio).
- Extracción de características de imagen y embeddings médicos.
- Dominios cubiertos según tags: radiología (chest-x-ray), patología, dermatología y fondo de ojo (fundus).
- Razonamiento y respuesta sobre texto médico en inglés.
- Servidor con API compatible con OpenAI a través de `furiosa-llm serve`, incluyendo soporte de `image_url` (URL remota, base64 inline o `file://` local).
- Límite configurable de imágenes por prompt (`--image-limit-per-prompt`).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Generación de informes radiológicos asistida: el modelo recibe una radiografía de tórax y produce un borrador de informe estructurado, aprovechando su entrenamiento específico en chest-x-ray y su ventana de 131.072 tokens para incluir historial clínico extenso en el prompt.
- Triaje de imágenes dermatológicas: clasificación zero-shot de lesiones cutáneas para priorizar revisiones, usando el codificador SigLIP y las capacidades de image-classification del modelo.
- Análisis de fondo de ojo: descripción y clasificación de retinografías en flujos de cribado, con el modelo actuando como primer filtro antes de la revisión oftalmológica.
- Búsqueda semántica sobre archivos médicos: extracción de embeddings de imagen y texto para construir índices de recuperación sobre estudios radiológicos y notas clínicas.
- Asistente de formación médica: preguntas de texto sobre diagnóstico diferencial (por ejemplo, diferenciar neumonía bacteriana de viral) servidas vía API OpenAI-compatible.
- Despliegue en infraestructura on-premise con RNGD: servir el modelo en cuatro tarjetas FuriosaAI RNGD con `furiosa-llm serve`, útil en entornos hospitalarios que requieren procesamiento local de datos sensibles.
- Pipeline de control de calidad de imagen: clasificación y descripción automática de lotes de imágenes para detectar estudios mal etiquetados o incompletos antes de archivarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio de furiosa-ai no incluye métricas propias; para resultados del modelo base habría que consultar la model card de `google/medgemma-27b-it`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los pesos se sirven en BF16 sin cuantización, lo que implica un requisito de memoria elevado para un modelo de 27B.
- GPU recomendadas: el backend documentado es FuriosaAI RNGD, con paralelismo tensorial de 32 PEs en cuatro tarjetas RNGD (8 PEs por tarjeta).
- Compatibilidad con GPU de consumo: no disponible; el repositorio está orientado a RNGD. El modelo base puede ejecutarse en otros frameworks (vLLM, SGLang, Transformers) según la model card upstream, pero no se detallan requisitos de VRAM para GPU NVIDIA.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`, API compatible con OpenAI en el puerto 8000); alternativas indicadas para el modelo base: vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/medgemma-27b-it | 27B (denso) | 131.072 tokens | Imagen + texto | Health AI Developer Foundations | Repositorio abierto (base gated en HF) |
| google/medgemma-27b-it | 27B (denso) | 131.072 tokens | Imagen + texto | Health AI Developer Foundations | Gated en Hugging Face |
| Gemma 3 27B (base) | 27B (denso) | 131.072 tokens | Imagen + texto | Términos Gemma | Público en Hugging Face |

La comparativa se limita a estos tres porque la información disponible no incluye otros modelos médicos multimodales. La diferencia clave entre el repositorio de furiosa-ai y el de Google es el empaquetado FXB y el backend RNGD; los pesos y la licencia son los mismos.

## Limitaciones y advertencias

- Licencia restrictiva: Health AI Developer Foundations terms of use, con condiciones específicas para uso en salud; revisar los términos antes de cualquier despliegue comercial o clínico.
- El repositorio upstream `google/medgemma-27b-it` está gated: es necesario aceptar los términos en Hugging Face antes de descargar los pesos.
- Solo inglés: no se documenta soporte multilingüe.
- Riesgo de alucinación en contextos clínicos: como todo modelo generativo, puede producir hallazgos o recomendaciones incorrectas; no debe usarse como sustituto del juicio clínico.
- Procesamiento de imagen limitado: una sola recorte de 896×896 por imagen; pan-and-scan no está soportado (`do_pan_and_scan` debe omitirse o mantenerse en `false`).
- Sin cuantización: el despliegue en BF16 exige memoria elevada y no se ofrecen variantes GGUF o cuantizadas en este repositorio.
- Dependencia de hardware específico: el FXB está orientado a FuriosaAI RNGD; para otros backends hay que acudir al repositorio upstream.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/medgemma-27b-it
- Modelo base: https://huggingface.co/google/medgemma-27b-it
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- FuriosaAI: https://furiosa.ai
- Documentación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guía de modelos visión-lenguaje: https://developer.furiosa.ai/latest/en/furiosa_llm/vision-language.html
- Referencia del servidor Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Instalación de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
