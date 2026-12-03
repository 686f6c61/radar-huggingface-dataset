# mradermacher/Qwen3.5-4B-ARA-heretic-i1-GGUF

## Resumen

Qwen3.5-4B-ARA-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen3.5-4B-ARA-heretic, un derivado "abliterated" (con los mecanismos de rechazo eliminados) del modelo base Qwen3.5-4B de Alibaba. La cuantizacion la firma mradermacher, autor habitual de releases GGUF con tecnicas de cuantizacion ponderada por imatrix, orientadas a preservar la calidad en tamanos reducidos.

El modelo hereda la arquitectura del Qwen3.5-4B original: un transformer denso de aproximadamente 4.205 millones de parametros (4,2 mil millones), disenado para tareas conversacionales y de razonamiento general. La intervencion "heretic" elimina la alineacion de rechazo del modelo original, lo que lo hace util exclusivamente para investigacion en seguridad de IA, red-teaming y evaluacion de sesgos, pero inadecuado para despliegues de produccion convencionales.

La relevancia de esta ficha radica en que documenta un modelo de la familia Qwen3.5 en su variante mas pequena y en un formato optimizado para hardware de consumo. El repo incluye mas de 20 variantes de cuantizacion, desde IQ1_S (1,5 GB) hasta Q6_K, lo que permite ejecutar el modelo en GPUs de gama media e incluso en CPU con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (cuantizacion ponderada por imatrix, version i1) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 4,2 mil millones de parametros, derivado del Qwen3.5-4B de Alibaba. La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados, por lo que esa informacion debe consultarse en la documentacion oficial de Qwen3.5-4B. La variante "heretic" aplica una tecnica de eliminacion de rechazo (refusal removal) sobre el modelo ya entrenado, sin reentrenamiento completo, siguiendo el enfoque del proyecto Heretic.

La cuantizacion realizada por mradermacher utiliza el metodo i1, que combina cuantizacion de precision mixta con una matriz de importancia (imatrix) generada a partir de un corpus de calibracion. Esto permite que las capas mas sensibles conserven mayor precision mientras se reduce el tamano total. El repo incluye el fichero imatrix por separado para quien quiera generar sus propias cuantizaciones. No se dispone de informacion sobre innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a preguntas, heredado del modelo base Qwen3.5-4B.
- Generacion de codigo y tareas de matematicas basicas (capacidad esperable del modelo base, no verificada en la informacion proporcionada).
- Capacidad de vision: la model card indica explicitamente "This is a vision model", con ficheros mmproj disponibles en el repositorio estatico hermano.
- Modo "uncensored"/"abliterated": no aplica rechazos de seguridad aprendidos, lo que permite generar contenido que el modelo original rechazaria.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como se comporta un LLM sin alineacion de rechazo, comparando respuestas frente al Qwen3.5-4B original para identificar que comportamientos dependen de la capa de alineacion.
- Red-teaming y evaluacion de robustez: util para generar ataques adversariales y prompts maliciosos controlados en entornos de laboratorio, ya que el modelo no bloquea solicitudes que otros modelos filtrarian.
- Evaluacion de sesgos y toxicidad: al eliminar los filtros de rechazo, se puede medir de forma mas directa la distribucion de sesgos latentes en el modelo base, sin que la capa de seguridad enmascare las respuestas.
- Docencia universitaria en etica de IA: permite mostrar en clase la diferencia entre un modelo alineado y uno abliterated, con ejemplos reproducibles en hardware de consumo (una GPU de 8 GB basta para las cuantizaciones Q4).
- Experimentacion personal en local: con cuantizaciones IQ2 o Q3 el modelo cabe en GPUs de 4-6 GB o en CPU con llama.cpp, lo que facilita prototipado rapido de aplicaciones conversacionales sin dependencia de la nube.
- Generacion de datos sinteticos para entrenamiento: util para producir corpus de texto sin restricciones de contenido en pipelines de investigacion, siempre con revision humana posterior.
- Analisis de vision en local: si se descargan los ficheros mmproj del repo estatico, se pueden procesar imagenes con el modelo en entornos sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base richardyoung/Qwen3.5-4B-ARA-heretic no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas, y la ficha de mradermacher se limita a listar las cuantizaciones y sus tamanos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): IQ1_S ~1,5 GB; IQ2_M ~1,8 GB; IQ3_S ~2,2 GB; IQ4_XS ~2,6 GB; Q4_K_S ~2,7 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB (los tamanos exactos de Q5 y Q6 no aparecen completos en la informacion proporcionada).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, A100 o H100 para despliegues con mayor concurrencia. Cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones IQ2 e IQ3.
- Cabe en GPU de consumo: si. Las cuantizaciones Q4 caben en GPUs de 6-8 GB; las IQ2/IQ3 en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa (vLLM requiere el modelo en safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa, un modelo de 4B en Q4 rinde tipicamente decenas de tokens por segundo en una RTX 4090, pero no se ha verificado para esta cuantizacion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-ARA-heretic-i1-GGUF (este) | 4,2 B | No disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles, con vision |
| richardyoung/Qwen3.5-4B-ARA-heretic | 4,2 B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, requiere GPU de mayor VRAM |
| mradermacher/Qwen3.5-4B-ARA-heretic-GGUF | 4,2 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas (sin imatrix) del mismo modelo |
| Qwen/Qwen3.5-4B | 4,2 B | No disponible | Apache 2.0 | safetensors | Modelo original alineado, con rechazos de seguridad activos |

La comparativa con modelos de otros fabricantes (Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B) no se incluye porque la informacion proporcionada no permite verificar sus especificaciones ni resultados frente a este modelo.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o eticamente problematico. Su uso esta restringido a investigacion en seguridad y red-teaming.
- Acceso restringido en el modelo base: richardyoung/Qwen3.5-4B-ARA-heretic requiere solicitud manual con campos de afiliacion y uso previsto; la cuantizacion de mradermacher hereda ese contexto etico aunque el repo GGUF sea de descarga abierta.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Riesgo de alucinacion: inherente a los modelos de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual especializado.
- Sesgos: no documentados en la informacion proporcionada; al eliminar la capa de alineacion, los sesgos latentes del modelo base pueden aflorar con mayor frecuencia.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el uso de un modelo sin filtros de seguridad en produccion puede violar normativas (por ejemplo, la Ley de IA de la UE) y las politicas de las plataformas de despliegue.
- Contexto: no se ha podido confirmar la longitud de contexto soportada; conviene verificar en la documentacion de Qwen3.5-4B antes de usarlo en tareas de contexto largo.
- Vision: aunque la model card indica que es un modelo de vision, los ficheros mmproj no estan en este repo sino en el estatico; sin ellos, el modelo funciona solo como texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-4B-ARA-heretic-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/richardyoung/Qwen3.5-4B-ARA-heretic
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/Qwen3.5-4B-ARA-heretic-GGUF
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Pagina de conveniencia de mradermacher: https://hf.tst.eu/model#Qwen3.5-4B-ARA-heretic-i1-GGUF
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil de Hugging Face del autor del modelo base: https://huggingface.co/richardyoung
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
