# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF

## Resumen

`Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF` es una colección de cuantizaciones GGUF (formato para llama.cpp y derivados) de un modelo de lenguaje conversacional de aproximadamente 27.850 millones de parámetros de peso, derivado del modelo base `OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic`. El autor de las cuantizaciones es mradermacher, y el modelo original pertenece a la familia "Muse-Glimmer 1.5", una variante de 30B descensurada/abliterada respecto a su versión instruct original.

La relevancia de esta publicación es práctica: permite ejecutar un modelo de casi 28.000 millones de parámetros en hardware con recursos limitados mediante cuantizaciones imatrix de 2 a 6 bits, con tamaños que van de unos 10,8 GB (i1-Q2_K) hasta el rango de 20-23 GB de las variantes de mayor precisión. Las cuantizaciones están generadas con el método de importancia (imatrix) de mradermacher, orientadas a minimizar la pérdida de perplejidad de las variantes de baja precisión.

El modelo soporta inglés y japonés, se publica bajo licencia Apache 2.0 y está etiquetado como un modelo de visión, por lo que las cuantizaciones necesitan el archivo `mmproj` correspondiente, alojado en el repositorio estático. Los metadatos no reportan descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Muse-Glimmer 1.5; detalles internos no disponibles) |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M (según etiquetas del autor) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) para llama.cpp; los pesos originales están en transformers/safetensors |
| Modelo base | OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic |
| Tamaño del repositorio | 23,5 GB |
| Archivo imatrix | Muse-Glimmer-1.5-30B-Uncensored-Heretic.imatrix.gguf (0,1 GB) |
| Tamaño menor publicado | i1-Q2_K: 10,8 GB |

## Arquitectura y entrenamiento

La información disponible solo identifica la arquitectura como un transformer de la familia Muse-Glimmer 1.5 (etiqueta `muse-glimmer`), con los tags `heretic`, `uncensored`, `decensored` y `abliterated`. Estos últimos indican que la versión base ha sido sometida a una técnica de "abliteración" o desvinculación de la capa de rechazo para reducir las políticas de moderación del modelo original. No se publican datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de atención o decodificación.

Sobre las cuantizaciones, la model card indica que son cuantizaciones ponderadas con imatrix (método i1 de mradermacher), generadas a partir del modelo original, con versión de cuantización 2 y salida en tensores cuantizados en formato HF convertido a GGUF. Se incluye el archivo de matriz de importancia para que el usuario pueda generar sus propias cuantizaciones. También se advierte que, al tratarse de un modelo de visión, las cuantizaciones que usan proyección multimodelo requieren el archivo `mmproj`, alojado en el repositorio estático (`mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF`). No se proporcionan datos de entrenamiento ni de proceso de alineación del modelo original.

## Capacidades

- Generación de texto conversacional en formato chat/multiturno (tag `conversational`).
- Capacidad multimodal de visión, según la model card ("This is a vision model"), con archivos `mmproj` asociados.
- Modelo descensurado (abliterated): se espera que conserve el conocimiento base del modelo original pero con menor tasa de rechazos en consultas habitualmente inhibidas.
- Soporte multilingüe limitado a inglés y japonés.
- Compatible con endpoints y con la librería `transformers` en su versión original; en GGUF, compatible con el ecosistema llama.cpp.
- No se documentan en la información disponible: tool calling, function calling, modo de razonamiento extendido ni agentes multi-paso.

## Casos de uso

- Despliegue local en estación de trabajo: ejecutar la cuantización i1-Q4_K_M o i1-Q5_K_M en llama.cpp con una GPU de 24 GB o híbridas CPU/GPU, para tener un asistente conversacional de ~28B parámetros sin depender de servicios externos.
- Chat de larga duración con contexto amplio sobre documentos en inglés o japonés: siempre que el usuario verifique la longitud real de contexto (no publicada) en el archivo GGUF antes de confiar en ventanas grandes.
- Investigación sobre alineación y seguridad: usar la variante abliterada para estudiar cómo cambia la tasa de rechazos, la coherencia y los sesgos al retirar la capa de moderación del modelo original.
- Prototipado de aplicaciones de visión-lenguaje: el modelo, al ser multimodal, puede procesar imágenes en tareas de descripción o preguntas sobre imagen, siempre que se incluya el archivo `mmproj` correspondiente en el servidor de inferencia.
- Experimentación con cuantizaciones de baja precisión: las variantes IQ2/IQ3 permiten medir cuánto degrada la perplejidad en tareas generativas y comparar con Q4/Q5 sobre el mismo modelo base.
- Redacción de contenido creativo sin fricción de rechazo: escenarios de escritura narrativa o generación de diálogo en inglés y japonés donde el usuario acepta la responsabilidad sobre el contenido generado.
- Benchmarking de rendimiento GGUF: usar la matriz de importancia publicada y las diferentes variantes para comparar latencia, memoria y calidad en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño de cuantización):
  - i1-Q2_K: ~10,8 GB de pesos; en GPU se recomienda al menos ~14 GB de VRAM o bien offload parcial a CPU.
  - Variantes IQ3/IQ4: aproximadamente 13-17 GB de pesos (rangos no publicados de forma explícita; ver tabla del repositorio).
  - Variantes Q5_K/Q6_K: hasta el tamaño total del repositorio (23,5 GB) en el caso de mayor precisión.
- GPUs recomendadas:
  - Consumer: RTX 4090 (24 GB) permite Q4_K_M y Q5_K_S completas en GPU; RTX 4080/4070 Ti Super (16 GB) permiten IQ3/IQ4; RTX 3060/4060 de 12 GB solo con Q2_K o IQ3_XXS, o con offload.
  - Profesionales: A6000/H100/L40S con 40-96 GB soportan Q6_K y dejan margen para el contexto y el vector KV cache.
  - Apple Silicon: con 32-64 GB de memoria unificada (M2/M3/M4 Pro o Max) se pueden cargar Q4_K_M y Q5_K_M en metal.
- Opciones de despliegue: llama.cpp (principal), lmStudio, KoboldCpp, Ollama (importando el GGUF), llama-cpp-python y wrappers compatibles con endpoints GGUF. La versión original puede servirse con transformers, vLLM o TGI, pero las cuantizaciones de este repositorio están pensadas para el stack GGUF.
- Latencia y throughput: no disponibles en la información suministrada. Como referencia, en una RTX 4090 con Q4_K_M se espera el rango típico de un 30B quantizado por llama.cpp (unas decenas de tokens por segundo), pero este dato no está publicado por el autor.

## Comparativa con modelos similares

No se dispone en la información suministrada de datos concretos de benchmarks ni de tamaños, contexto o licencia de modelos alternativos que permitan una comparación fiable. Como referencia general de la misma categoría (LLM densos de ~30B cuantizados a GGUF), este modelo se diferencia por:

| Aspecto | Este modelo | Alternativas de referencia |
|---|---|---|
| Tamaño | ~27,85B parámetros | no disponible comparativa fiable |
| Licencia | Apache 2.0 | no disponible |
| Idiomas | en, ja | no disponible |
| Cuantizaciones | familia i1 (imatrix) | no disponible |
| Rendimiento (benchmarks) | no publicado | no disponible |

## Limitaciones y advertencias

- Es un modelo descensurado/abliterado: se reduce la tasa de rechazos en el modelo original, lo que puede aumentar la producción de contenido sensible, inseguro o inapropiado en producción. No es recomendable su uso directo en aplicaciones orientadas al público sin filtros adicionales.
- La abliteración puede degradar la calidad general y la fiabilidad, incluso en tareas benignas; conviene validar con pruebas propias antes de sustituir el modelo original.
- Riesgo de alucinación presente, habitual en modelos de esta escala y sin datos de benchmarks publicados que permitan acotarlo.
- Contexto no publicado: no se conoce la longitud máxima efectiva; las cuantizaciones GGUF pueden recortar el contexto si no se ajusta el parámetro `--ctx-size` al valor de entrenamiento.
- Idiomas: solo inglés y japonés. No hay evidencia de buen rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propio tratamiento ético y legal (los tags apuntan a contenido descensurado).
- Al tratarse de un modelo de visión, las cuantizaciones que dependen del proyector multimodal requieren el archivo `mmproj`; las variantes de cuantización también deben ser compatibles con el proyecto `mmproj` que acompaña al modelo.
- El repositorio no presentaba descargas ni likes públicos en el momento de la consulta; conviene revisar licencias, estado y disponibilidad del modelo base antes de producción.
- No se han publicado datos de cuantizaciones de mayor precisión (Q5/Q6) en la model card que hemos recibido; el tamaño total del repo es 23,5 GB, coherente con las variantes altas, pero los tamaños individuales de cada archivo no aparecen listados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1 GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/OS-Software/Muse-Glimmer-1.5-30B-Uncensored-Heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Heretic-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Heretic-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad para cuantizaciones de baja calidad (ikawarakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
