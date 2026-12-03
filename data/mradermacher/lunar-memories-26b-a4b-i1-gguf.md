# mradermacher/Lunar-Memories-26B-A4B-i1-GGUF

## Resumen

Lunar-Memories-26B-A4B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Sorihon/Lunar-Memories-26B-A4B, publicada por mradermacher. Se trata de un modelo de fusión (merge) creado con mergekit, con aproximadamente 25.971 millones de parámetros totales según los pesos en safetensors del modelo base. La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos (MoE) con alrededor de 4.000 millones de parámetros activos por token, aunque este dato no se confirma explícitamente en la información disponible.

El modelo está orientado a uso conversacional y, según la model card del cuantizador, es un modelo de visión ("This is a vision model"), lo que implica capacidades multimodales de imagen. Los archivos mmproj necesarios para la parte visual se alojan en el repositorio estático hermano, no en este repositorio de cuantizaciones ponderadas/imatrix.

La relevancia de esta ficha radica en que ofrece una vía práctica de despliegue local: los cuantizados GGUF van desde 8,6 GB (IQ1_S) hasta 23,3 GB (Q6_K), lo que permite ejecutar un modelo de ~26B en hardware de consumo. El repositorio acumula 4.656 descargas, lo que indica interés real de la comunidad, pese a tener solo 2 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con fusión (mergekit); posible MoE (denominación "A4B"), no confirmado |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1, ponderados con imatrix) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 ponderadas con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es una fusión creada con mergekit, técnica que combina los pesos de varios modelos para obtener capacidades agregadas sin un entrenamiento adicional desde cero. No se dispone de información sobre la receta de fusión concreta (método de merge, modelos de origen, hiperparámetros) ni sobre datos de entrenamiento, número de tokens o procesos de alineación como RLHF o DPO. La etiqueta "conversational" indica que está ajustado o fusionado para diálogo.

Las cuantizaciones de este repositorio son de tipo "i1", es decir, generadas con un archivo imatrix (matriz de importancia) que pondera la cuantización según la relevancia de cada peso, lo que habitualmente mejora la calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el propio archivo imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. La model card menciona además que existen cuantizaciones estáticas en un repositorio hermano. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Generación de texto y diálogo conversacional multi-turno (etiqueta "conversational").
- Capacidades de visión: la model card declara explícitamente que es un modelo de visión, con archivos mmproj en el repositorio estático.
- Razonamiento y respuesta a instrucciones: no confirmado explícitamente en la información disponible.
- Generación de código y matemáticas: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card (idioma declarado: en).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional: con cuantizaciones de 16-17 GB (Q4_K_S, Q4_K_M) el modelo puede ejecutarse en una GPU de consumo con 24 GB de VRAM, ofreciendo diálogo multi-turno en inglés sin depender de la nube.
- Análisis de imágenes en local: al ser un modelo de visión, puede emplearse para descripción de imágenes, extracción de información de capturas o documentos escaneados, usando los archivos mmproj del repositorio estático junto con el GGUF principal.
- Prototipado e investigación de fusiones: útil para estudiar el comportamiento de modelos fusionados con mergekit y comparar la calidad de distintas cuantizaciones i1 frente a las estáticas del repositorio hermano.
- Evaluación de cuantizaciones: el archivo imatrix incluido permite generar cuantizaciones propias y comparar la degradación de perplejidad entre tipos (por ejemplo, IQ3_S frente a Q3_K_M).
- Integración en aplicaciones de escritorio con llama.cpp u Ollama: los GGUF son directamente compatibles con estos motores, lo que facilita empaquetar el modelo en herramientas de escritorio o plugins de editores.
- Generación de texto por lotes en inglés: para tareas de redacción, resumen o reformulación en inglés donde el contexto no sea extremo, las variantes Q4/Q5 ofrecen un equilibrio razonable entre tamaño y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del GGUF, más overhead de contexto y caché KV):
  - IQ1_S: ~8,6 GB; IQ2_M: ~10,8 GB; IQ3_M: ~12,8 GB; IQ4_XS: ~14,4 GB.
  - Q4_K_S: ~16,0 GB; Q4_K_M: ~17,3 GB; Q5_K_M: ~19,7 GB; Q6_K: ~23,3 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPU con 24 GB de VRAM (RTX 3090, RTX 4090) o profesionales (A100 40/80 GB, H100) para contexto largo y mayor throughput. Para cuantizaciones IQ2/IQ3 puede intentarse en GPU de 12-16 GB, con riesgo de desbordamiento a RAM.
- ¿Cabe en GPU de consumo? Sí: las variantes IQ1 a IQ3 caben en GPUs de 12-16 GB; Q4_K_M y Q5 caben en 24 GB. Las variantes Q6_K requieren 24 GB con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, y otros motores compatibles con GGUF. Para la parte de visión se requieren los mmproj del repositorio estático. El modelo base (safetensors) es compatible con transformers, y por tanto con vLLM/TGI si se dispone de los pesos completos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lunar-Memories-26B-A4B-i1-GGUF (este) | ~26B (posible MoE ~4B activos) | no disponible | no disponible | GGUF i1 + safetensors (base) | Fusión mergekit con visión, solo inglés |
| Lunar-Memories-26B-A4B-GGUF (estático) | ~26B | no disponible | no disponible | GGUF estático | Mismo modelo base, cuantización sin imatrix; incluye mmproj |
| Sorihon/Lunar-Memories-26B-A4B (base) | ~26B | no disponible | no disponible | safetensors | Pesos originales de la fusión |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores; la comparación se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de desplegarlo en producción.
- Idioma: declarado únicamente en inglés; el rendimiento en castellano no está garantizado.
- Modelo de fusión sin documentación de entrenamiento: no hay información sobre datos, alineación ni evaluación, lo que dificulta estimar sesgos y fiabilidad.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks publicados no puede cuantificarse.
- Las cuantizaciones de muy baja precisión (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- La parte de visión requiere archivos mmproj alojados en otro repositorio; un GGUF descargado de este repositorio por sí solo no habilita la funcionalidad multimodal.
- Longitud de contexto desconocida: planificar el despliegue con un contexto conservador y validar el comportamiento en conversaciones largas.
- El repositorio ocupa 309 GB en total; descargar solo la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-26B-A4B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Lunar-Memories-26B-A4B-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Lunar-Memories-26B-A4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
