# mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF

## Resumen

EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated es un modelo de lenguaje de 4.326 millones de parámetros derivado de la familia Qwen3.5 y publicado por el usuario EEU en Hugging Face. Se trata de un merge experimental que combina el modelo base Qwen3.5-4B con técnicas de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones), biproyección y preservación de normas. El resultado es un modelo multimodal (texto e imagen) con capacidades de razonamiento, orientado a conversación y disponible bajo licencia Apache 2.0.

La versión aquí descrita es la cuantización GGUF estática realizada por mradermacher, un conocido proveedor de cuantizaciones para la comunidad de inferencia local. El repositorio incluye 13 variantes de cuantización que van desde Q2_K (2,1 GB) hasta f16 (8,8 GB), además de dos ficheros mmproj para el componente multimodal (Q8_0 y f16). Con 6.615 descargas en el momento de la consulta, es un modelo con tracción moderada dentro del nicho de modelos pequeños "desbloqueados".

El interés principal reside en que ofrece un modelo de 4B con visión y razonamiento en un tamaño manejable para hardware de consumo, sin las restricciones de alineación típicas de los modelos oficiales. No obstante, se trata de un artefacto de comunidad sin benchmarks publicados ni documentación técnica detallada, por lo que su evaluación rigurosa queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), multimodal con componente vision; detalles no disponibles |
| Parametros totales | 4.326.350.848 (4,33 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card: se indica que es un merge de tipo "biprojected", "abliterated" y "norm-preserving", lo que sugiere una combinación de pesos de varios modelos Qwen3.5-4B con intervenciones en las direcciones de activación para eliminar el comportamiento de rechazo. La etiqueta "multimodal" y "vision" confirma la presencia de un codificador visual, empaquetado en los ficheros mmproj separados. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

El proceso de abliteration consiste en identificar la dirección en el espacio de activaciones que media en los rechazos y proyectar los pesos ortogonalmente a esa dirección, reduciendo la tendencia del modelo a negarse a responder. La biproyección y la preservación de normas son variantes que buscan minimizar el daño colateral en capacidades generales. No obstante, al tratarse de un merge de comunidad sin paper asociado, no hay garantías documentadas sobre la metodología exacta ni sobre la magnitud de la degradación introducida.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento explícito: la model card incluye la etiqueta "reasoning", lo que sugiere soporte de cadenas de pensamiento (etiquetas think), aunque no se documenta el formato exacto.
- Procesamiento de imágenes: el componente mmproj permite entrada visual junto con texto.
- Capacidades de código y matemáticas: no documentadas explícitamente; presumibles por herencia de Qwen3.5, pero sin confirmación.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüismo: limitado a inglés y chino según la model card.
- Modo "abliterated": menor tendencia a rechazar peticiones, comportamiento menos restrictivo que el modelo base.

## Casos de uso

- Asistente conversacional local en inglés o chino: con cuantización Q4_K_M (2,9 GB) cabe en GPUs de consumo de 6-8 GB de VRAM y permite desplegar un chatbot privado sin conexión, adecuado para prototipos y uso personal.
- Análisis de imágenes con descripción textual: el fichero mmproj permite pasar imágenes junto con preguntas; útil para tareas de captioning, extracción de información visual o accesibilidad, siempre con validación humana por la falta de benchmarks.
- Experimentación en investigación sobre alineación y abliteration: sirve como caso de estudio para medir el impacto de la eliminación de direcciones de rechazo en un modelo de 4B, comparando respuestas con el Qwen3.5-4B original.
- Generación de texto creativo sin filtros restrictivos: para escritura de ficción, guiones o contenido que los modelos alineados suelen rechazar; requiere revisión editorial por riesgo de contenido inapropiado.
- Despliegue en dispositivos con recursos limitados: la variante Q2_K (2,1 GB) permite ejecución en CPU o GPUs integradas mediante llama.cpp u Ollama, útil para demos y entornos embebidos.
- Fine-tuning ligero sobre el modelo base en safetensors: al estar disponible el modelo sin cuantizar (4,33B parámetros) y con licencia Apache 2.0, se puede adaptar con LoRA para dominios específicos en inglés o chino.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 13 variantes, lo que permite estudiar la degradación de calidad entre Q2_K y f16 en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): Q2_K ~2,5 GB; Q4_K_M ~3,5 GB; Q8_0 ~5,5 GB; f16 ~9-10 GB (incluyendo overhead de contexto).
- Componente vision: añadir 0,5 GB (mmproj-Q8_0) o 0,8 GB (mmproj-f16) a la VRAM total.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las variantes de mayor calidad con visión; A100/H100 solo justificables para serving a gran escala, no por tamaño del modelo.
- Cabe en GPU de consumo: sí, desde una GTX 1660 6 GB (Q4_K_S) hasta cualquier GPU con 8 GB o más para Q6_K/Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requerirían el modelo en safetensors).
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated (este) | 4,33B | No disponible | Sí (vision) | Apache 2.0 | GGUF + safetensors |
| Qwen3.5-4B (oficial) | ~4B | No disponible | No confirmado | Apache 2.0 (presumible) | Hugging Face oficial |
| Qwen2.5-VL-3B | 3,75B | 32K (típico en la familia) | Sí | Apache 2.0 | GGUF, safetensors |
| Llama 3.2 3B | 3,21B | 128K | Sí (variante 11B) | Llama 3.2 Community | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo para este modelo concreto; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de comunidad sin paper, sin benchmarks y sin evaluación independiente: no hay evidencia publicada de su calidad real frente al Qwen3.5-4B original.
- La abliteration puede degradar capacidades generales y aumentar la probabilidad de generar contenido dañino, sesgado o inexacto; no se recomienda su uso en producción sin filtros adicionales.
- Riesgo elevado de alucinación inherente a un modelo de 4B, agravado por la falta de evaluación.
- Idiomas limitados a inglés y chino: no hay soporte declarado de español ni de otras lenguas.
- Longitud de contexto no documentada: no se puede asumir una ventana larga sin verificación empírica.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; la responsabilidad legal del contenido generado recae en el desplegador.
- El repositorio GGUF ocupa 41,3 GB por incluir todas las cuantizaciones; descargar solo los ficheros necesarios.
- Fecha de creación futura (2026-12-06) en los metadatos: posible inconsistencia en el registro de Hugging Face que conviene verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Modelo base: https://huggingface.co/EEU/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#EEU-Qwen3.5-4B-Opus-Hybrid-Abliterated-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
