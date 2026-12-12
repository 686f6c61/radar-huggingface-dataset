# mradermacher/Max-1-phantasma-v3-GGUF

## Resumen

Max-1-phantasma-v3-GGUF es la versión cuantizada en formato GGUF del modelo MaximusAILabs/Max-1-phantasma-v3, publicada por el usuario mradermacher, conocido por distribuir cuantizaciones estáticas de modelos abiertos. El modelo base está orientado a la escritura conversacional con un estilo "humano" (tags writing y human-like) y se apoya en la familia LFM3, según los metadatos de la model card. Con aproximadamente 1.730 millones de parámetros, se sitúa en la gama de modelos pequeños, aptos para inferencia local en hardware de consumo.

La relevancia de esta ficha reside en que el repositorio ofrece una batería completa de cuantizaciones (desde Q2_K hasta f16) que permiten ejecutar el modelo en CPU o GPU modesta con llama.cpp u Ollama, algo útil para prototipado de asistentes de escritura sin depender de infraestructura en la nube. La licencia declarada es LFM1.0 (etiquetada como "other" en Hugging Face), lo que condiciona el uso comercial y conviene revisar antes de desplegar.

No se dispone de información sobre longitud de contexto, composición del dataset de entrenamiento ni resultados de benchmarks en la documentación proporcionada; la model card del cuantizador se limita a listar los archivos GGUF y enlaces de referencia genéricos sobre cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 según tags; detalles no publicados) |
| Parametros totales | 1.728.801.600 (~1,73 mil millones) |
| Parametros activos | no aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | LFM1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base en la información disponible. Los tags indican pertenencia a la familia LFM3, lo que sugiere una arquitectura transformer propia de esa línea, pero no se confirma el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución de este repositorio es exclusivamente la cuantización: mradermacher genera quants estáticos (no ponderados por imatrix, según indica la propia model card) a partir del modelo original en transformers. El proceso de conversión se realizó con el pipeline habitual de llama.cpp, produciendo archivos desde 0,9 GB (Q2_K) hasta 3,6 GB (f16). No se ofrecen quants ponderados ni versiones IQ adicionales más allá de IQ4_XS.

## Capacidades

- Generación de texto conversacional orientada a escritura con estilo humano, según los tags writing y human-like del repositorio.
- Conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servirlo mediante APIs compatibles con OpenAI a través de runners de GGUF.
- Idiomas: únicamente inglés declarado; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Asistencia de escritura local: el modelo puede generar borradores de textos creativos o profesionales en inglés ejecutándose en un portátil con llama.cpp, gracias a que los quants Q4 ocupan en torno a 1,2 GB.
- Prototipado de chatbots conversacionales: su tag conversational y su tamaño reducido permiten iterar rápidamente en el diseño de diálogos sin coste de API.
- Pruebas de integración con endpoints compatibles: al estar marcado como endpoints_compatible, sirve para validar pipelines que esperan una API tipo OpenAI antes de migrar a modelos mayores.
- Generación de texto en entornos con recursos limitados: los quants Q2_K y Q3_K permiten ejecución en CPU con menos de 1,5 GB de RAM, útil para demos en dispositivos modestos.
- Filtrado y reescritura de textos en inglés: tareas de parafraseo o ajuste de tono en flujos editoriales pequeños.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce variantes que permiten medir el impacto de la cuantización en perplejidad y calidad de salida sobre un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según tamaño de archivo): Q2_K ~0,9 GB; Q4_K_M ~1,2 GB; Q6_K ~1,5 GB; Q8_0 ~1,9 GB; f16 ~3,6 GB. Añadir margen para el contexto y el runtime (habitualmente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM puede alojar los quants Q4-Q8; una RTX 3060, RTX 4060 o superior ofrece holgura. Para f16 basta con 6 GB. No se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas recientes (GTX 1060 6 GB en adelante) e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (tras importar el GGUF), LM Studio y servidores compatibles con la API de OpenAI que acepten GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo.
- Latencia y throughput: no disponibles; al tratarse de un modelo de ~1,7B, se espera una generación fluida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Max-1-phantasma-v3-GGUF | ~1,73B | no disponible | LFM1.0 | GGUF | Enfoque en escritura human-like; solo inglés |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales (MoE) | no disponible | no disponible | GGUF | Mucho mayor; requiere hardware superior |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | ~9B | no disponible | no disponible | GGUF | Gama media; más capacidad pero más VRAM |

La comparativa con alternativas directas de ~1,7B orientadas a escritura no está disponible en la información proporcionada; los modelos citados proceden de los resultados de búsqueda y difieren en tamaño y propósito.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano es incierto y no recomendable para producción multilingüe.
- No hay información pública sobre sesgos del modelo base; al ser un modelo pequeño y probablemente ajustado, puede reproducir estereotipos presentes en sus datos.
- Riesgo de alucinación inherente a modelos de esta escala, especialmente en tareas factuales o de razonamiento complejo.
- Licencia LFM1.0: es necesario revisar sus términos antes de cualquier uso comercial; la etiqueta "other" en Hugging Face indica que no es una licencia estándar permisiva.
- Los quants estáticos (sin imatrix) pueden degradar más la calidad que los ponderados en tipos bajos como Q2_K o Q3_K_S.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento real.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Max-1-phantasma-v3-GGUF
- Modelo base: https://huggingface.co/MaximusAILabs/Max-1-phantasma-v3
- Página de descargas del cuantizador: https://hf.tst.eu/model#Max-1-phantasma-v3-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por tipo de quant (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil GitHub del cuantizador: https://github.com/mradermacher
