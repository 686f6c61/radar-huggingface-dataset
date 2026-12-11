# mradermacher/Gleam-30B-Heretic-v2-pruned-i1-GGUF

## Resumen

Gleam-30B-Heretic-v2-pruned-i1-GGUF es una colección de cuantizaciones GGUF del modelo meepen/Gleam-30B-Heretic-v2-pruned, publicada por mradermacher, un cuantizador de referencia en la comunidad de Hugging Face. El modelo base es una variante "abliterated" o "decensored" del modelo Gleam-30B, es decir, una versión a la que se le han eliminado los mecanismos de rechazo (refusal) mediante técnicas de abliteration, lo que la hace adecuada para aplicaciones donde se requiere una respuesta sin filtros editoriales.

El modelo cuenta con 27.854.794.240 parámetros (aproximadamente 27,9 mil millones) según los pesos en safetensors, y se distribuye bajo licencia Apache 2.0. Esta versión concreta ofrece cuantizaciones con imatrix (importancia matrix) en formatos i1, que mejoran la calidad respecto a las cuantizaciones estáticas tradicionales, con opciones desde IQ1_S (6,6 GB) hasta Q6_K (23,0 GB).

La relevancia de esta ficha radica en que permite desplegar un modelo de ~28B en hardware de consumo mediante cuantizaciones agresivas, manteniendo un equilibrio razonable entre tamaño y calidad. La model card menciona que se trata de un modelo de visión (vision model), con archivos mmproj disponibles en el repositorio estático, y que soporta múltiples idiomas (inglés, francés, italiano, japonés, coreano y ruso).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; el modelo base se etiqueta como "muse-glimmer" y "gleam") |
| Parámetros totales | 27.854.794.240 (~27,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; también disponible imatrix para crear cuantizaciones propias |
| Idiomas soportados | en, fr, it, ja, ko, ru (según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. La model card del repositorio de cuantización no incluye detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni composición del dataset de entrenamiento. Las etiquetas indican que se trata de un transformer conversacional, con las etiquetas "heretic", "abliteration", "abliterated", "decensored" y "uncensored", lo que sugiere que el modelo base ha sido sometido a un proceso de abliteration para eliminar la alineación de rechazo.

Tampoco se especifican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La etiqueta "muse-glimmer" y "gleam" podría hacer referencia a la familia de modelos base, pero no se aportan detalles técnicos adicionales. La model card menciona que es un modelo de visión, con archivos mmproj en el repositorio estático, lo que indica que el modelo base tiene capacidades multimodales, aunque no se detalla la arquitectura del encoder visual.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogo.
- Capacidades de visión: la model card indica que es un modelo de visión y que los archivos mmproj (proyección multimodal) están en el repositorio estático.
- Modelo "abliterated" o "decensored": no aplica rechazo (refusal) ante peticiones que un modelo alineado rechazaría, lo que puede ser útil para investigación y aplicaciones creativas sin filtros.
- Soporte multilingüe para inglés, francés, italiano, japonés, coreano y ruso.
- Compatibilidad con vLLM (etiqueta "vllm") y con endpoints compatibles (etiqueta "endpoints_compatible").
- No se menciona soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- No se menciona un modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, comparando respuestas con su contraparte alineada para analizar sesgos y patrones de respuesta.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido narrativo donde se requiere explorar temáticas sensibles sin que el modelo se niegue a responder.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (17,0 GB) o i1-Q4_K_S (16,2 GB) permiten ejecutar un modelo de ~28B en GPUs con 24 GB de VRAM (RTX 3090, RTX 4090) o en configuraciones con memoria unificada, usando llama.cpp u Ollama.
- Procesamiento multimodal en local: al ser un modelo de visión, puede emplearse para tareas de descripción de imágenes o extracción de información visual, siempre que se utilicen los archivos mmproj del repositorio estático y un runtime compatible (llama.cpp con soporte multimodal).
- Atención al cliente multilingüe: el soporte de seis idiomas permite construir asistentes conversacionales para mercados francófonos, italianos, japoneses, coreanos o rusos, con la ventaja de ejecución local para preservar la privacidad.
- Experimentación con cuantizaciones imatrix: el repositorio incluye el archivo imatrix, lo que permite a investigadores generar sus propias cuantizaciones con distintos equilibrios de tamaño y calidad para evaluar el impacto en tareas específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - i1-IQ1_S: ~6,6 GB (calidad muy baja, solo para pruebas).
  - i1-IQ2_M: ~9,9 GB.
  - i1-IQ3_M: ~12,9 GB.
  - i1-Q4_K_S: ~16,2 GB (óptimo tamaño/velocidad/calidad según el autor).
  - i1-Q4_K_M: ~17,0 GB (recomendado por el autor).
  - i1-Q5_K_M: ~19,9 GB.
  - i1-Q6_K: ~23,0 GB.
- GPU recomendadas:
  - Para cuantizaciones Q4: RTX 3090, RTX 4090, RTX 4080 (16 GB) con Q4_K_S ajustado, o GPUs profesionales como A5000 (24 GB).
  - Para cuantizaciones Q5/Q6: A100 40 GB, H100, o RTX 4090 con Q6_K (23 GB, al límite).
  - Para el modelo sin cuantizar (~55 GB en fp16): A100 80 GB, H100 80 GB, o múltiples GPUs.
- ¿Cabe en GPU de consumo? Sí, las cuantizaciones Q4 caben en GPUs de 24 GB (RTX 3090/4090) y las IQ2/IQ3 en GPUs de 12-16 GB. Las cuantizaciones Q5/Q6 requieren 20-24 GB.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM (etiqueta "vllm", aunque para GGUF se requiere un runtime compatible), y servidores compatibles con endpoints (etiqueta "endpoints_compatible"). Para visión, se necesita un runtime con soporte mmproj (por ejemplo, llama.cpp con `--mmproj`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gleam-30B-Heretic-v2-pruned-i1-GGUF (este) | ~27,9B | no disponible | Apache 2.0 | GGUF (i1) | Abliterated, multimodal, cuantizaciones imatrix |
| mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF | ~27,9B | no disponible | Apache 2.0 | GGUF (estático) | Misma base, cuantizaciones estáticas, incluye mmproj |
| meepen/Gleam-30B-Heretic-v2-pruned (base) | ~27,9B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, requiere ~55 GB en fp16 |
| Modelos abliterated de ~30B (por ejemplo, variantes de Llama-3-30B o Qwen-30B) | ~30B | variable | variable | safetensors/GGUF | No se dispone de datos concretos de comparación en la información proporcionada |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" o "decensored": no aplica rechazo ante peticiones dañinas, lo que supone un riesgo de generar contenido ofensivo, ilegal o inseguro. No es adecuado para aplicaciones de producción orientadas al público sin una capa de moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar información.
- Longitud de contexto no documentada: se desconoce la ventana máxima de contexto, lo que limita la planificación de aplicaciones con documentos largos.
- Idiomas: aunque se listan seis idiomas, no se especifica el nivel de competencia en cada uno; el rendimiento en español no está documentado (no aparece en la lista de idiomas).
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del contenido generado y del cumplimiento normativo (por ejemplo, en la UE, el AI Act).
- Cuantizaciones de muy baja precisión (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- El repositorio tiene 303,4 GB, lo que requiere descargar solo los archivos necesarios; no se debe clonar completo.
- No se dispone de información sobre sesgos específicos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-i1-GGUF
- Modelo base: https://huggingface.co/meepen/Gleam-30B-Heretic-v2-pruned
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Gleam-30B-Heretic-v2-pruned-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
