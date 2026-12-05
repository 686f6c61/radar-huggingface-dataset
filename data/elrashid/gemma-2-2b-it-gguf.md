# elrashid/gemma-2-2b-it-GGUF

## Resumen

`elrashid/gemma-2-2b-it-GGUF` es una republicación cuantizada en formato GGUF del modelo `google/gemma-2-2b-it`, desarrollado originalmente por Google DeepMind. El autor de esta versión, elrashid, se limita a convertir y cuantizar los pesos originales con llama.cpp para facilitar su ejecución en entornos con recursos limitados, manteniendo la licencia Gemma del modelo fuente. No se trata de un modelo nuevo ni de un ajuste fino: es una distribución de pesos con distintas precisiones.

La relevancia de esta ficha es doble. Por un lado, documenta una de las múltiples variantes GGUF que circulan de Gemma 2 2B Instruct, un modelo denso de 2.614 millones de parámetros pensado para despliegue en dispositivos de consumo y entornos de borde. Por otro, advierte de que esta publicación concreta presenta cero descargas y cero likes en el momento de la consulta, y de que no incluye información sobre idiomas, pipeline ni resultados de evaluación, por lo que debe tratarse como un artefacto de conversión más que como una release mantenida.

Arquitectónicamente hereda todo del modelo base: un transformer decoder-only denso con atención por ventanas alternas y contexto de 8.192 tokens, entrenado con datos mayoritariamente en inglés y con un proceso de alineación por instrucciones. Las cuantizaciones disponibles van desde F16 hasta Q2_K, lo que permite desde ejecución en GPU de gama alta hasta inferencia en CPU con memoria muy ajustada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de google/gemma-2-2b-it) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (modelo base; no confirmado en la model card de esta variante) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible en esta model card (el modelo base esta orientado principalmente al ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (un fichero por cuantizacion) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `google/gemma-2-2b-it`: un transformer decoder-only denso de 26 capas con 2.614 millones de parametros, atencion multi-cabeza con ventanas de atencion alternas (alternando atencion local y global) y embeddings de gran tamano respecto al numero de capas, una eleccion de diseno que Google justifica por eficiencia en modelos pequenos. No hay mezcla de expertos ni componentes de estado recurrente: es un transformer clasico con las optimizaciones propias de la familia Gemma 2.

Sobre el entrenamiento, esta model card no aporta ningun detalle: no indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Toda esa informacion corresponde a la documentacion oficial de `google/gemma-2-2b-it`. Lo unico documentado por el autor de esta variante es el proceso de cuantizacion: `F16.gguf` se convierte directamente desde el modelo fuente y el resto de ficheros se generan a partir de ese F16 con los ajustes por defecto del cuantizador de llama.cpp, usando llama-cpp-python 0.3.38 compilado sobre el commit `f5e6915c28f10330885fcb9243a93ae98d3115ab`. No se aplica ninguna tecnica adicional de optimizacion, calibracion o decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste por instrucciones del modelo base.
- Razonamiento basico y respuesta a preguntas sobre contexto de hasta 8.192 tokens (segun el modelo base).
- Generacion de codigo y explicaciones tecnicas de complejidad baja o media, limitadas por el tamano de 2B parametros.
- Aritmetica y matematicas escolares simples; no es fiable en problemas de varios pasos.
- Capacidades multilingues limitadas y no documentadas en esta variante; el modelo base esta centrado en ingles.
- No se documenta soporte explicito de tool calling ni de function calling en esta model card.
- No se documenta un modo de razonamiento extendido ni etiquetas think en esta variante.
- No hay vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Prototipado local en portatil: cargar `Q4_K_M.gguf` con llama.cpp u Ollama permite tener un asistente conversacional funcional en menos de 2 GB de RAM, ideal para pruebas de concepto sin GPU.
- Clasificacion y etiquetado de texto en lote: con `Q8_0.gguf` en CPU se pueden procesar colas de documentos para tareas de categorizacion simple, resumen corto o extraccion de entidades, donde el coste por token importa mas que la precision maxima.
- Asistente embebido en aplicaciones de escritorio: al ser un unico fichero GGUF de pocos GB, se integra en apps Electron o herramientas CLI que necesitan inferencia offline sin depender de APIs externas.
- Generacion de borradores y autocompletado en editores: la ventana de 8.192 tokens del modelo base permite mantener contexto de un fichero mediano, util para sugerencias de codigo o texto en entornos sin conexion.
- Filtrado y moderacion preliminar: usar `Q2_K.gguf` o `Q3_K_M.gguf` como primera pasada de clasificacion de contenido en pipelines de bajo coste, reservando modelos mayores para los casos ambiguos.
- Educacion y demos: ejecutar el modelo en Raspberry Pi o mini-PC para talleres sobre LLM locales, gracias a que las cuantizaciones bajas caben en memoria muy limitada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cinco niveles de precision del mismo modelo, lo que lo convierte en un banco de pruebas util para medir la degradacion de calidad entre F16 y Q2_K en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante no incluye evaluaciones propias ni comparaciones entre cuantizaciones, y el autor no aporta mediciones de perplejidad ni de latencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, segun tamano de fichero y overhead de llama.cpp):
  - F16: en torno a 5,2 GB.
  - Q8_0: en torno a 2,8 GB.
  - Q4_K_M: en torno a 1,7 GB.
  - Q3_K_M: en torno a 1,3 GB.
  - Q2_K: en torno a 1,0 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); para F16 se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4070, A10).
- Cabe en GPU de consumo: si, en practicamente todas las tarjetas modernas con 4 GB o mas usando cuantizaciones Q4 o inferiores. En CPU funciona incluso en equipos con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, llama-cpp-python (version usada por el autor: 0.3.38), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para estos ficheros, aunque vLLM tiene soporte parcial de GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| elrashid/gemma-2-2b-it-GGUF | 2,61B | 8.192 (modelo base) | GGUF | Gemma | Variante cuantizada, sin benchmarks publicados, 0 descargas |
| google/gemma-2-2b-it | 2,61B | 8.192 | safetensors | Gemma | Modelo original, referencia canonica y mantenida por Google |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa con licencia permisiva y contexto mayor |
| Llama-3.2-1B-Instruct | 1,24B | 131.072 | safetensors, GGUF | Llama 3.2 Community | Menor y con contexto mucho mayor, aunque con licencia restrictiva |

La comparacion relevante es con el modelo original de Google: esta variante no aporta mejoras tecnicas, solo conveniencia de formato. Frente a Qwen2.5-1.5B-Instruct, la licencia Apache 2.0 de este ultimo es claramente mas favorable para uso comercial, y su contexto nativo es cuatro veces mayor.

## Limitaciones y advertencias

- Variante no oficial: no esta mantenida por Google y no cuenta con validacion de la comunidad (0 descargas, 0 likes en el momento de la consulta).
- Sin informacion de evaluacion: no hay benchmarks, ni comparaciones de perplejidad entre cuantizaciones, ni pruebas de regresion frente al modelo original.
- Degradacion por cuantizacion: las variantes Q3_K_M y Q2_K pueden perder calidad de forma notable en tareas de razonamiento y codigo; no se recomienda su uso en produccion sin evaluacion propia.
- Riesgo de alucinacion: inherente a un modelo de 2B parametros; especialmente alto en preguntas factuales, matematicas de varios pasos y citas de fuentes.
- Sesgos: heredados del dataset de entrenamiento de Gemma 2, mayoritariamente en ingles; no documentados en esta model card.
- Limitacion idiomatica: el modelo base esta orientado al ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Restricciones de licencia: se aplican los Gemma Terms of Use, que imponen obligaciones de atribucion y restricciones de uso (incluida una politica de uso prohibido). El uso comercial esta permitido con condiciones, pero debe revisarse antes de desplegar.
- Fecha de publicacion atipica: el repositorio figura creado en diciembre de 2026, lo que sugiere metadatos inconsistentes o un artefacto de la plataforma; conviene verificar la integridad de los ficheros antes de usarlos.
- Sin soporte de tool calling documentado: no debe asumirse compatibilidad con pipelines de agentes sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/gemma-2-2b-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Documentacion de Gemma 2 (Google): https://ai.google.dev/gemma/docs/gemma-2
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp: https://github.com/ggerganov/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
