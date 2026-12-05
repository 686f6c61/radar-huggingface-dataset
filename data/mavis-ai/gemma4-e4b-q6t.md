# mavis-ai/Gemma4-E4B-Q6T

## Resumen

mavis-ai/Gemma4-E4B-Q6T es una cuantización derivada del modelo multimodal Google Gemma 4 E4B-it, publicada por mavis-ai para su motor de inferencia propietario R.E.V.I.S., orientado a Apple Silicon. No es un fine-tune: se trata de una conversión data-free del checkpoint BF16 oficial (vía una copia MLX) en la que las proyecciones MLP se almacenan como tensores codificados en trellis (6 bits por peso) y el resto de pesos lineales en affine de 8 bits con grupo de tamaño 64. El resultado pesa 7,86 GB decimales (7,3 GiB) frente a los aproximadamente 11,8 GB del BF16 de origen.

El modelo base es un transformer denso multimodal de 42 capas con embeddings de entrada por capa, atención de ventana deslizante en 35 capas (ventana de 512 tokens) y atención completa en 7 capas, de las cuales las 18 últimas reutilizan las claves y valores de capas anteriores. Tiene tamaño oculto 2560, dimensión intermedia MLP de 10240, vocabulario de 262144 tokens y una longitud de contexto de 131072 tokens. El repositorio declara 5.878.329.674 parámetros reales en safetensors.

La relevancia de esta ficha es doble: por un lado documenta una receta de cuantización poco habitual (trellis K6 sobre MLP más affine 8-bit) y, por otro, advierte de una restricción crítica de compatibilidad: el pack no funciona en mlx-lm, mlx-vlm, transformers ni vLLM, y solo se ejecuta en R.E.V.I.S. v1.3.4 o posterior, cuyo motor incorpora los kernels de decodificación trellis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con embeddings de entrada por capa; 42 capas (35 de atención de ventana deslizante de 512 tokens y 7 de atención completa, con reutilización de K/V en las 18 últimas) |
| Parametros totales | 5.878.329.674 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q6T: MLP en trellis K6 (6 bits, codebook MCG estilo EXL3, receta v3-gss100, rotación Hadamard de 128 puntos y vectores de signo por canal); proyecciones de atención, embeddings de entrada por capa, proyecciones y puertas, embeddings de tokens y LM head en affine 8-bit con grupo 64; normas, layer_scalar, torres de visión y audio en BF16; caché KV en 8 bits en tiempo de ejecución |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Safetensors (un fichero core de 5,38 GB y seis ficheros trellis de 0,47 GB más uno de 0,12 GB), más un drafter MTP en `drafts/` de 0,09 GB |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B-it es un transformer denso con una particularidad estructural: incorpora una tabla de embeddings de entrada por capa, además de los embeddings de tokens habituales (atados a la cabeza de salida). La atención combina 35 capas de ventana deslizante de 512 tokens con 7 capas de atención completa; las 18 últimas reutilizan las claves y valores calculados en capas previas, lo que reduce el coste de memoria de la caché KV en contextos largos. El tamaño oculto es 2560 y la dimensión intermedia del MLP es 10240. El modelo es multimodal: acepta texto, imágenes y vídeo, y también audio (aunque el motor R.E.V.I.S. todavía no acepta audio).

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización de esta build: es una conversión data-free, sin calibración, sin redondeo tipo Hessian, sin importance matrix y sin quantization-aware training. Las 126 matrices MLP (gate, up y down de las 42 capas) se codifican en trellis de 6 bits minimizando el error cuadrático medio sobre los pesos rotados; el resto de tensores lineales se cuantizan con `mx.quantize` (redondeo al más cercano) a 8 bits affine con grupo 64. Existe una regla de respaldo (R1) que almacenaría en 8-bit cualquier tensor MLP cuyo error relativo superase 1,5 veces la mediana de su clase, pero ningún tensor de este pack la activa. El bundle incluye además un drafter de decodificación especulativa MTP (multi-token prediction) en 8 bits de 0,09 GB.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Procesamiento de vídeo según la model card del base; audio soportado por el modelo pero no por el motor R.E.V.I.S. actual.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Gemma 4 E4B-it, sin evaluación publicada en esta build.
- Generación de código: heredada del base, sin benchmarks publicados para esta cuantización.
- Decodificación especulativa mediante el drafter MTP incluido, que acelera la generación en el motor R.E.V.I.S.
- Contexto largo de hasta 131072 tokens, con caché KV cuantizada en 8 bits para reducir el consumo de memoria.
- Soporte multilingüe: no disponible en la documentación (el campo de idiomas del repo está vacío).
- Tool calling y uso como agente: no documentado explícitamente para esta build; depende de las capacidades del base y del soporte del motor.

## Casos de uso

- Asistente local en Mac con agentes múltiples: el pack está diseñado para R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Apple Silicon; el contexto de 131072 tokens permite mantener el estado de varias tareas y conversaciones sin truncar.
- Análisis de documentos e imágenes en local: al ser un modelo image-text-to-text con torre de visión en BF16, puede extraer información de capturas, diagramas o documentos escaneados sin enviar datos a la nube, algo relevante para entornos con requisitos de privacidad.
- Procesamiento de vídeo con descripción y resumen: la entrada de vídeo del base permite generar descripciones, resúmenes o respuestas sobre clips, con la ventana de contexto larga para concatenar transcripciones o fotogramas descritos.
- Generación asistida con decodificación especulativa: el drafter MTP incluido acelera la inferencia en el motor R.E.V.I.S.; útil en aplicaciones interactivas donde la latencia por token importa, como autocompletado o chat en tiempo real.
- Prototipado de investigación sobre cuantización trellis: el repositorio incluye manifiestos (`quantization_policy.json`, `q4t_manifest.json`, `dense_affine_manifest.json`) y sumas SHA-256 que permiten reproducir y auditar el proceso de conversión, útil para estudiar recetas de cuantización data-free.
- Despliegue en hardware con memoria unificada limitada: con 7,3 GiB de pesos más caché KV de 8 bits, el modelo cabe en Macs con 16 GB de memoria unificada, lo que permite ejecutar un modelo multimodal de 5,9 mil millones de parámetros en un portátil.
- Conversación multi-turno con contexto largo: atención al cliente o asistentes técnicos que necesiten mantener historiales extensos, aprovechando la ventana de 131072 tokens y la reutilización de K/V de las capas finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el checkpoint BF16 de origen.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 7,3 GiB de pesos en disco; en ejecución hay que sumar la caché KV en 8 bits, cuyo tamaño depende de la longitud de contexto (con 131072 tokens la caché puede ser considerable, aunque la reutilización de K/V en 18 capas y la ventana deslizante de 512 tokens en 35 capas reducen el coste frente a un transformer de atención completa).
- Hardware objetivo: Apple Silicon (Mac). El tag `apple-silicon` y la dependencia del motor R.E.V.I.S. lo confirman.
- GPU recomendadas: no disponible; el pack no está pensado para GPU NVIDIA ni para CUDA. No funciona en vLLM, transformers, mlx-lm ni mlx-vlm.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: no se ejecuta en GPUs de consumo con los runners estándar. En Mac, con 16 GB de memoria unificada debería caber; con 8 GB el margen es muy ajustado.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior en macOS sobre Apple Silicon. No hay soporte para llama.cpp, Ollama, TGI, vLLM ni MLX estándar.
- Latencia y throughput: no disponibles. La decodificación especulativa con el drafter MTP debería reducir la latencia respecto a la generación token a token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-E4B-Q6T | 5,88 mil millones | 131072 | Texto, imagen, vídeo (audio en el base) | Apache 2.0 | Solo R.E.V.I.S. v1.3.4+ en Apple Silicon |
| google/gemma-4-E4B-it (BF16) | 5,88 mil millones | 131072 | Texto, imagen, vídeo, audio | Licencia Gemma 4 | Ecosistema estándar (transformers, MLX, etc., según soporte del base) |
| Otras cuantizaciones del mismo base (por ejemplo, 8-bit affine estándar) | 5,88 mil millones | 131072 | Según el base | Apache 2.0 o licencia del base | mlx-lm, mlx-vlm y otros runners compatibles |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los tensores MLP en trellis requieren kernels específicos; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM. Solo se ejecuta en R.E.V.I.S. v1.3.4 o posterior.
- Sin calibración: la cuantización es data-free, por lo que no se ha medido la degradación de calidad frente al BF16 en tareas concretas; no hay benchmarks publicados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica para esta build.
- Idiomas: el campo de idiomas del repositorio está vacío; no se documenta el soporte multilingüe real de esta cuantización.
- Audio no soportado por el motor: aunque el modelo base acepta audio, R.E.V.I.S. no lo procesa todavía.
- Procedencia: la conversión parte de una copia MLX del checkpoint BF16 oficial cuya revisión upstream no está registrada en el repositorio, lo que dificulta la trazabilidad exacta del origen.
- Licencia: se redistribuye como Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar los términos de la licencia de Gemma 4 para uso comercial, ya que el modelo base es de Google.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 4 de diciembre de 2026) sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/Gemma4-E4B-Q6T
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Sitio oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Actualizaciones en X: https://x.com/mavis_ai_jp
- Referencia arXiv citada en los tags: arxiv:2607.02770
