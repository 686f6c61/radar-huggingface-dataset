# elrashid/Llama-3.2-3B-Instruct-GGUF

## Resumen

Llama-3.2-3B-Instruct-GGUF es una redistribución cuantizada del modelo alpindale/Llama-3.2-3B-Instruct, publicada por el usuario elrashid en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF del checkpoint original de Meta, orientada a su ejecución en llama.cpp y runtimes compatibles. El modelo base es la variante Instruct de 3.210 millones de parámetros de la familia Llama 3.2, que Meta publicó en septiembre de 2024 con licencia comunitaria Llama 3.2.

La relevancia de esta ficha reside en que ofrece pesos listos para inferencia local en CPU y GPU de gama baja, con cinco niveles de cuantización (F16, Q8_0, Q4_K_M, Q3_K_M y Q2_K), lo que permite desde ejecuciones de máxima fidelidad numérica hasta despliegues que caben en menos de 2 GB de memoria. El pipeline declarado en el repo aparece como no disponible, pero los tags indican uso conversacional y compatibilidad con endpoints.

Conviene subrayar que el autor no documenta ningún proceso de entrenamiento propio ni publica resultados de evaluación: la calidad del modelo es la del checkpoint de Meta, y la única aportación del autor es la conversión y cuantización con llama-cpp-python 0.3.38 sobre el commit f5e6915c de llama.cpp. El repo ocupa 14,9 GB, lo que refleja la suma de las cinco variantes de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según modelo base) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | llama3.2 (licencia comunitaria Llama 3.2) |
| Formato de pesos | GGUF (cinco ficheros: F16.gguf, Q8_0.gguf, Q4_K_M.gguf, Q3_K_M.gguf, Q2_K.gguf) |

## Arquitectura y entrenamiento

El modelo base alpindale/Llama-3.2-3B-Instruct es un transformer decoder-only denso de la familia Llama 3.2, con 3.210 millones de parámetros, atención por grupos (GQA) y ventana de contexto nativa de 128k tokens según la documentación de Meta. El autor de este repo no aporta detalles adicionales sobre la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card original de Meta, no a esta ficha.

La contribución técnica de elrashid se limita al pipeline de conversión: F16.gguf se genera a partir del checkpoint safetensors del modelo base, y el resto de variantes se obtienen cuantizando desde F16.gguf con los ajustes por defecto del cuantizador de llama.cpp (commit f5e6915c28f10330885fcb9243a93ae98d3115ab), ejecutado mediante llama-cpp-python 0.3.38. No se documentan innovaciones arquitectónicas propias, decodificación especulativa ni modificaciones del grafo de atención.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste Instruct del modelo base.
- Razonamiento básico y respuesta a instrucciones en formato chat.
- Generación de código y resolución de problemas matemáticos de complejidad moderada, acorde a un modelo de 3B parámetros.
- Soporte de tool calling y function calling según el formato de plantilla de chat de Llama 3.2 (no verificado explícitamente por el autor en esta conversión).
- Capacidad de razonamiento multi-paso y uso como agente en pipelines sencillos, limitada por el tamaño del modelo.
- Capacidades multilingües: no declaradas en la información disponible; el modelo base de Meta soporta oficialmente ocho idiomas, pero el autor no lo confirma.
- No dispone de visión, audio ni modo thinking explícito en esta variante.

## Casos de uso

- Asistente conversacional local en portátil: el fichero Q4_K_M ocupa aproximadamente 2 GB y permite ejecutar un chatbot con contexto multi-turno en CPU mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado rápido de aplicaciones de chat: al estar en GGUF y ser compatible con endpoints, se puede levantar un servidor con llama-cpp-python o llama-server y validar flujos conversacionales antes de migrar a un modelo mayor.
- Generación de código en entornos con recursos limitados: la variante Q8_0 ofrece una fidelidad numérica cercana al original y sirve para autocompletado o generación de fragmentos en editores, siempre que no se exija razonamiento complejo.
- Clasificación y extracción de información: tareas de etiquetado, resumen o extracción de entidades sobre documentos cortos, donde un modelo de 3B es suficiente y el coste por token es mínimo.
- Educación y experimentación: útil en cursos y talleres para ilustrar el impacto de la cuantización comparando las cinco variantes sobre las mismas preguntas.
- Despliegue en dispositivos periféricos o embebidos: la variante Q2_K, en torno a 1,3 GB, permite ejecución en Raspberry Pi 5 o mini-PC con 8 GB de RAM para asistentes de voz o domótica.
- Filtrado y preprocesado en pipelines de datos: generación de etiquetas o reformateo de texto a gran escala en local, donde la latencia importa menos que el coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con otras cuantizaciones. Cualquier cifra de rendimiento del modelo base Llama 3.2 3B Instruct debe consultarse en la model card oficial de Meta, no en este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: F16 en torno a 6,4 GB; Q8_0 en torno a 3,4 GB; Q4_K_M en torno a 2,0 GB; Q3_K_M en torno a 1,6 GB; Q2_K en torno a 1,3 GB (estimaciones a partir del tamaño de parámetros y bits por peso, no publicadas por el autor).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para las variantes F16 y Q8_0 con contexto largo; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para Q4_K_M y Q3_K_M.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs con 8 GB o más; Q2_K y Q3_K_M caben incluso en 4 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), llama-cpp-python, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la vía natural para GGUF, aunque vLLM tiene soporte experimental.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y del número de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Llama-3.2-3B-Instruct-GGUF | 3,21B | No declarado (base: 128k) | GGUF (5 variantes) | llama3.2 | Hugging Face |
| alpindale/Llama-3.2-3B-Instruct | 3,21B | 128k | safetensors | llama3.2 | Hugging Face |
| Meta-Llama-3.2-3B-Instruct (oficial) | 3,21B | 128k | safetensors | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32k | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-3B-Instruct es pertinente por tamaño y tarea, pero conviene verificar sus cifras de benchmarks en su propia model card, ya que este repositorio no aporta datos de rendimiento. La ventaja de este repo frente al checkpoint safetensors es la disponibilidad inmediata en GGUF con cinco niveles de cuantización; su desventaja es la ausencia de documentación sobre evaluación y de parámetros de generación recomendados.

## Limitaciones y advertencias

- Sesgos conocidos: heredados del modelo base Llama 3.2, que puede reproducir estereotipos de género, raza o idioma presentes en los datos de entrenamiento de Meta; el autor no documenta mitigaciones.
- Riesgo de alucinación: alto en un modelo de 3B parámetros, especialmente en tareas factuales, matemáticas complejas y citas de fuentes.
- Limitaciones de contexto e idioma: el autor no declara la longitud de contexto efectiva ni los idiomas soportados; el contexto nativo de Llama 3.2 es de 128k, pero las cuantizaciones agresivas (Q2_K, Q3_K_M) pueden degradar la calidad en ventanas largas.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, obligaciones de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales; es necesario revisar el texto completo antes de un despliegue en producción.
- Caveat de producción: no hay evaluación publicada de las cuantizaciones; Q2_K y Q3_K_M pueden degradar notablemente la coherencia y el seguimiento de instrucciones respecto a Q8_0 o F16. Se recomienda validar con un conjunto propio antes de desplegar.
- El repo no incluye plantilla de chat ni parámetros de generación recomendados, por lo que hay que tomar la plantilla de Llama 3.2 del modelo base.
- El pipeline aparece como no disponible y el repo no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Llama-3.2-3B-Instruct-GGUF
- Modelo base en Hugging Face: https://huggingface.co/alpindale/Llama-3.2-3B-Instruct
- Modelo oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- Anuncio de Llama 3.2 en el blog de Meta: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
