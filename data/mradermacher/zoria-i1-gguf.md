# mradermacher/Zoria-i1-GGUF

## Resumen

Zoria-i1-GGUF es la colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base zoria-lm/Zoria, un modelo de lenguaje de aproximadamente 30.700 millones de parámetros (30,7B) orientado a razonamiento y con capacidades de visión, según se desprende de la model card. El repositorio no contiene el modelo original, sino una familia de ficheros GGUF con cuantizaciones de tipo i1 (imatrix) y estáticas, pensadas para su uso con llama.cpp y derivados (Ollama, LM Studio, etc.). Está etiquetado como modelo multilingüe con soporte declarado de ucraniano (uk) e inglés (en) y licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de ~30B con capacidades de razonamiento y visión en hardware de consumo mediante cuantizaciones que van desde los 7,3 GB (i1-IQ1_S) hasta los 25,3 GB (i1-Q6_K). El autor etiqueta el modelo con "gemma4", lo que sugiere que la arquitectura subyacente deriva de la familia Gemma, aunque no se dispone de confirmación oficial en la información proporcionada.

El repositorio acumula 9.518 descargas y un único "like", con fecha de creación y actualización del 30 de noviembre de 2026. El tamaño total del repo es de 334,8 GB, lo que refleja la suma de todas las variantes de cuantización publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "gemma4" en los tags; probablemente transformer derivado de Gemma) |
| Parámetros totales | 30.697.345.596 (~30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de un fichero imatrix para generar cuantizaciones propias) |
| Idiomas soportados | ucraniano (uk), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base zoria-lm/Zoria en la documentación proporcionada. Los tags del repositorio incluyen "gemma4", "reasoning", "fp8" y "compressed-tensors", lo que sugiere que el modelo original se distribuye en formato FP8 con compresión de tensores y que su arquitectura podría estar basada en la familia Gemma. El número de parámetros (30,7B) es consistente con un transformer denso de gran tamaño, pero no se confirma si emplea mezcla de expertos (MoE) ni detalles sobre atención lineal o decodificación especulativa.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La model card del repositorio de cuantización se limita a describir el proceso de cuantización (imatrix y estáticas) y a remitir al modelo base para más detalles. El autor indica que las cuantizaciones i1 emplean un fichero imatrix (incluido en el repo, de 0,1 GB) para mejorar la calidad respecto a las cuantizaciones estáticas, que están disponibles en un repositorio separado (mradermacher/Zoria-GGUF).

## Capacidades

- Generación de texto y razonamiento: el tag "reasoning" indica que el modelo está orientado a tareas de razonamiento multi-paso.
- Capacidades de visión: la model card afirma explícitamente "This is a vision model", aunque los ficheros mmproj (proyección multimodal) se alojan en el repositorio estático, no en este.
- Multilingüismo: soporte declarado de ucraniano e inglés.
- Conversación: el tag "conversational" sugiere uso en diálogos multi-turno.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el tag "reasoning" apunta en esa dirección.
- Modo "thinking": no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Razonamiento asistido en ucraniano e inglés: el modelo puede emplearse para tareas de análisis y resolución de problemas en ambos idiomas, aprovechando su etiqueta "reasoning" y su tamaño de ~30B para mantener coherencia en cadenas de razonamiento largas.
- Procesamiento de documentos con componente visual: al ser un modelo de visión (con los ficheros mmproj del repo estático), puede usarse para extraer información de imágenes o documentos escaneados en entornos donde se requiera privacidad y ejecución local.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (18,8 GB) e i1-Q4_K_S (17,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM (RTX 3090/4090) o en configuraciones con offloading a CPU, lo que facilita prototipado local sin depender de la nube.
- Atención al cliente automatizada en ucraniano: el soporte nativo de ucraniano y su naturaleza conversacional lo hacen adecuado para asistentes multi-turno dirigidos a usuarios ucranianos, con la ventaja de poder ejecutarse on-premise.
- Investigación en eficiencia de cuantización: la disponibilidad de 23 variantes de cuantización (desde IQ1_S hasta Q6_K) permite estudiar el compromiso entre tamaño, velocidad y calidad en un modelo de ~30B, usando el fichero imatrix incluido para generar cuantizaciones propias.
- Generación de código y tareas técnicas: aunque no se documenta explícitamente un rendimiento en código, un modelo de 30B con capacidades de razonamiento puede emplearse para autocompletado y revisión de código en inglés, integrándose en flujos locales con llama.cpp.
- Traducción y adaptación de contenido entre ucraniano e inglés: el soporte bilingüe declarado permite usarlo para traducción asistida y localización de documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - i1-IQ1_S: ~7,3 GB (calidad muy baja, "for the desperate" según el autor).
  - i1-IQ2_M: ~11,0 GB.
  - i1-Q3_K_M: ~15,4 GB.
  - i1-Q4_K_S: ~17,9 GB (el autor lo describe como "optimal size/speed/quality").
  - i1-Q4_K_M: ~18,8 GB ("fast, recommended").
  - i1-Q5_K_M: ~21,9 GB.
  - i1-Q6_K: ~25,3 GB ("practically like static Q6_K").
- GPU recomendadas:
  - Consumer: RTX 3090 / RTX 4090 (24 GB) para cuantizaciones Q4_K_M y Q5_K_S con contexto moderado; RTX 4080/4070 Ti Super (16 GB) para IQ3_M o Q3_K_M.
  - Profesional: A100 (40/80 GB), H100 (80 GB) para Q6_K o FP8 del modelo base con contexto largo.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q4_K_S y Q4_K_M caben en 24 GB de VRAM; las IQ2/IQ3 caben en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere también despliegue vía TGI o endpoints de Hugging Face con soporte GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zoria-i1-GGUF (este) | ~30,7B | no disponible | Apache 2.0 | GGUF | Cuantizaciones i1 de zoria-lm/Zoria; visión y razonamiento; uk/en |
| zoria-lm/Zoria (base) | ~30,7B | no disponible | Apache 2.0 | safetensors (FP8, compressed-tensors) | Modelo original sin cuantizar |
| mradermacher/Zoria-GGUF | ~30,7B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas (sin imatrix) del mismo base |

No se dispone de información sobre otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado principalmente en ucraniano e inglés, puede presentar sesgos culturales y lingüísticos hacia esos contextos.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo de ~30B, es susceptible de producir información falsa, especialmente en cuantizaciones de baja precisión (IQ1, IQ2, Q2_K).
- Limitaciones de contexto e idioma: solo se declaran ucraniano e inglés; el rendimiento en castellano no está garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base zoria-lm/Zoria y de los posibles componentes de visión (mmproj) alojados en el repo estático.
- Caveats para producción: las cuantizaciones IQ1 e IQ2 están marcadas por el propio autor como de baja calidad ("for the desperate", "mostly desperate"); para producción se recomienda Q4_K_M o superior. Los ficheros mmproj para visión no están en este repositorio, sino en mradermacher/Zoria-GGUF, por lo que el despliegue multimodal requiere descargar de ambos.
- El repositorio tiene un solo "like" y fechas de creación/actualización futuras (2026), lo que puede indicar un modelo reciente o de baja validación comunitaria; no se han publicado benchmarks que respalden su rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Zoria-i1-GGUF
- Modelo base: https://huggingface.co/zoria-lm/Zoria
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Zoria-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Zoria-i1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
