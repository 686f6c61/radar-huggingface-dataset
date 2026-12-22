# mradermacher/gemma-4-E4B-it-uncensored-continued-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-uncensored-continued-i1-GGUF` es una colección de cuantizaciones GGUF (método imatrix/importance matrix, prefijo `i1-`) del modelo `AlSamCur123/gemma-4-E4B-it-uncensored-continued`, un ajuste fino de la familia Gemma 4 en su variante E4B orientada a instrucciones y "uncensored" (sin el filtrado de seguridad habitual del modelo original). El trabajo de cuantización lo publica mradermacher, que mantiene un catálogo extenso de conversiones a GGUF para ejecución local con llama.cpp y derivados.

El modelo base declara 7.518.069.290 parámetros en los metadatos del Hub y está etiquetado como modelo de visión (`gemma4`, `mmproj`), con licencia Apache 2.0 y soporte declarado únicamente de inglés. Es relevante porque permite desplegar un modelo multimodal de ~7,5B parámetros en hardware de consumo mediante cuantizaciones de 4,5 a 6,3 GB, sin depender de APIs externas y con pesos redistribuibles bajo Apache 2.0.

La ficha describe la colección GGUF publicada; los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están documentados en la información disponible y se marcan como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como `gemma4`; modelo multimodal con soporte de visión) |
| Parámetros totales | 7.518.069.290 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ3_S, i1-IQ3_M, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); modelo base en formato Hugging Face/transformers |
| Tamaño del repositorio | 77,4 GB (incluye todas las variantes) |
| Tamaño por cuantización | 4,5 GB (i1-Q2_K) a 6,3 GB (i1-Q6_K) |
| Versión de cuantización | quantize_version 2, output_tensor_quantised 1, convert_type hf |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base más allá de las etiquetas `gemma4`, `unsloth` y `transformers`, que apuntan a un transformer de la familia Gemma 4 con capacidades multimodales (visión). El repositorio es una conversión a GGUF mediante cuantización con importance matrix (imatrix), técnica que pondera los tensores según su relevancia para reducir la pérdida de perplejidad en cuantizaciones de baja precisión (Q2 a Q6). El fichero `imatrix.gguf` (0,1 GB) se incluye para que terceros puedan generar sus propias cuantizaciones.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el ajuste fino empleó RLHF, DPO u otras técnicas de alineación. El sufijo "uncensored" indica que el ajuste elimina o reduce los mecanismos de rechazo del modelo original, pero no se especifica la metodología. El modelo base fue procesado con la librería `unsloth` según las etiquetas del repositorio. Para el modelo multimodal, los ficheros `mmproj` (proyección de visión) se distribuyen en el repositorio estático `mradermacher/gemma-4-E4B-it-uncensored-continued-GGUF`, no en este repositorio de cuantizaciones imatrix.

## Capacidades

- Generación de texto conversacional en inglés, con formato de instrucciones (`-it`).
- Procesamiento de imágenes: el repositorio se declara explícitamente como modelo de visión, con ficheros `mmproj` disponibles en el repositorio estático.
- Comportamiento "uncensored": el ajuste elimina las restricciones de contenido del modelo original, lo que permite respuestas sin rechazos temáticos.
- Ejecución local mediante llama.cpp y herramientas compatibles con GGUF.
- Compatible con endpoints de text-generation-inference según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, modo thinking ni soporte de audio en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede ejecutarse en un portátil con GPU de 8 GB usando i1-Q4_K_M (5,4 GB) mediante llama.cpp u Ollama, sin conexión a internet ni coste por token.
- Análisis de imágenes en local: al ser un modelo de visión, puede describir o responder preguntas sobre imágenes cargadas por el usuario usando los ficheros `mmproj` del repositorio estático, útil para prototipos de OCR ligero o clasificación visual en entornos sin API.
- Generación de contenido sin filtros editoriales: el ajuste "uncensored" lo hace adecuado para investigación sobre sesgos, estudios de seguridad de modelos o escritura creativa con temáticas que los modelos alineados rechazan.
- Despliegue en entornos aislados (air-gapped): con licencia Apache 2.0 y pesos GGUF, puede distribuirse en infraestructura corporativa sin acceso a servicios externos, por ejemplo en documentación técnica interna en inglés.
- Evaluación comparativa de cuantizaciones: la colección incluye 15 variantes de 4,5 a 6,3 GB, lo que permite medir el compromiso calidad/velocidad en un mismo modelo para elegir la cuantización óptima según el hardware disponible.
- Base para ajustes finos posteriores: al ser Apache 2.0 y estar disponible en formato Hugging Face (modelo base), puede servir como punto de partida para fine-tuning con LoRA en tareas específicas en inglés.
- Chatbot de bajo consumo en Raspberry Pi o CPU: las variantes Q2_K y IQ3 permiten inferencia en CPU con 4,5-4,8 GB de RAM, adecuadas para demostraciones o entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y tampoco se proporcionan comparativas de perplejidad entre cuantizaciones más allá de la gráfica genérica de ikawrakow enlazada en la documentación de mradermacher.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5 y 7 GB según cuantización (i1-Q4_K_M ocupa 5,4 GB en disco y requiere margen adicional para el contexto KV); i1-Q6_K necesita unos 7-8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090). En GPUs de 24 GB (RTX 3090/4090, A10, L4) cabe con contexto amplio y sin offloading.
- Cabe en GPU de consumo: sí, desde 8 GB de VRAM con cuantizaciones Q4; las variantes Q2/Q3 pueden ejecutarse incluso en CPU con 6-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. El repositorio también declara compatibilidad con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia orientativa, un modelo de ~7,5B en Q4_K_M suele generar decenas de tokens por segundo en RTX 4090 y un dígito bajo en CPU, pero estos valores no están verificados para este modelo concreto.
- Para visión: es necesario descargar los ficheros `mmproj` desde el repositorio estático `mradermacher/gemma-4-E4B-it-uncensored-continued-GGUF`, que añaden unos cientos de MB adicionales.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a características objetivas verificables.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-uncensored-continued-i1-GGUF (este) | 7,52B | No disponible | Apache 2.0 | GGUF (imatrix) | Modelo de visión, ajuste uncensored, solo inglés |
| gemma-4-E4B-it-uncensored-continued (base) | 7,52B | No disponible | Apache 2.0 | Hugging Face/transformers | Modelo original sin cuantizar |
| mradermacher/gemma-4-E4B-it-uncensored-continued-GGUF | 7,52B | No disponible | Apache 2.0 | GGUF (estático) | Mismas cuantizaciones sin imatrix; incluye ficheros mmproj |
| Modelos Gemma 4 oficiales | No disponible | No disponible | Términos de Gemma | Varios | Versión alineada con filtros de seguridad; licencia distinta a Apache 2.0 |

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los filtros de seguridad del modelo original; en producción puede generar contenido inapropiado, ofensivo o peligroso sin rechazo, lo que exige moderación externa.
- Riesgo de alucinación: como todo modelo de 7,5B parámetros, la precisión factual es limitada y no se han publicado evaluaciones que la cuantifiquen.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Contexto: la longitud de contexto no está documentada, por lo que no debe asumirse una ventana amplia sin verificar la configuración del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Gemma 4; conviene revisar si los términos de la familia Gemma imponen obligaciones adicionales sobre modelos derivados, ya que la model card solo declara Apache 2.0 sin aclarar la cadena de licencias.
- Cuantizaciones de baja precisión (Q2_K, IQ2, IQ3) degradan notablemente la calidad; la propia model card recomienda IQ3_XXS o superiores frente a Q2_K, y Q4_K_S como equilibrio óptimo.
- El repositorio ocupa 77,4 GB por incluir todas las variantes; descargar solo el fichero GGUF deseado y el imatrix si se va a recuantizar.
- Los ficheros `mmproj` para visión no están en este repositorio sino en el estático; sin ellos, el modelo funciona solo como texto.
- No hay información sobre sesgos específicos, datos de entrenamiento ni evaluación de seguridad del ajuste uncensored.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-uncensored-continued-i1-GGUF
- Modelo base: https://huggingface.co/AlSamCur123/gemma-4-E4B-it-uncensored-continued
- Repositorio de cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-E4B-it-uncensored-continued-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#gemma-4-E4B-it-uncensored-continued-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
