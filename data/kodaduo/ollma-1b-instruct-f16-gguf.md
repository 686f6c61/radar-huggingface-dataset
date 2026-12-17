# kodaduo/Ollma-1B-Instruct-F16-GGUF

## Resumen

Ollma-1B-Instruct-F16-GGUF es una distribucion en formato GGUF de precision F16 del modelo kodaduo/Ollma-1B-Instruct, un modelo de lenguaje de 1.235.816.480 parametros (aproximadamente 1,24 mil millones) orientado a generacion de texto conversacional en uzbeko e ingles. Lo desarrolla el usuario kodaduo como un ajuste fino sobre uzlm/alloma-1B-Instruct, un modelo base de 1B parametros entrenado para uzbeko, y se publica como un archivo GGUF autonomo de unos 2,31 GB que puede ejecutarse directamente con Ollama o llama.cpp sin envoltorios externos.

El modelo resuelve un problema concreto: la escasez de modelos ligeros que generen uzbeko en escritura latina con ortografia limpia (apostrofes ASCII para o', g', ma'lumot, yo'q, to'g'ri) y sin fugas de cirilico ni de tokens de control. Segun la evaluacion del autor sobre una suite de 30 prompts, el ajuste eleva la puntuacion global del 23,3% del modelo base sin envoltorio al 86,7%, con una tasa de parada limpia EOS del 100% y una latencia media de 0,51 s por prompt.

Su relevancia practica radica en que ocupa un nicho poco cubierto: inferencia local en uzbeko con un modelo de 1B parametros que cabe en GPU de consumo y que se distribuye listo para usar en Ollama y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de uzlm/alloma-1B-Instruct; detalles internos no disponibles) |
| Parametros totales | 1.235.816.480 (~1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean n_ctx=2048) |
| Tipos de cuantizacion | F16 (este repo); Q4_K_M (~0,75 GB) en kodaduo/Ollma-1B-Instruct |
| Idiomas soportados | Uzbeko (uz), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo Ollma-1B-Instruct-F16.gguf, ~2,31 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base uzlm/alloma-1B-Instruct (tipo de atencion, numero de capas, dimensiones de embeddings o funcion de activacion). Se sabe que Ollma-1B-Instruct es un ajuste fino de ese modelo base realizado por kodaduo, y que el presente repositorio es unicamente una conversion a GGUF en precision F16 (sin cuantizacion) del modelo ajustado, con estructura equivalente a la de kodaduo/Ollma-8B-Instruct-F16-GGUF.

El detalle tecnico mas destacable es el entrenamiento con apostrofes ASCII sin perdida, de modo que el modelo emite o', g', ma'lumot, yo'q y to'g'ri de forma nativa y puede ejecutarse sin el envoltorio externo APST que el modelo base necesitaba para corregir la salida. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o SFT.

## Capacidades

- Generacion de texto conversacional multi-turno en uzbeko (escritura latina) e ingles.
- Ortografia uzbeka limpia con apostrofes ASCII estandar, sin necesidad de postprocesado.
- Instrucciones de formato estricto: claves JSON exactas sin campos inventados, recuentos de vinetas, limites de palabras, tablas Markdown y salida solo de traduccion.
- Generacion de codigo con sintaxis estandar en bloques Markdown.
- Traduccion (se menciona el par ruso a uzbeko latino en la evaluacion, con resultados mixtos).
- Resistencia parcial a alucinacion y rechazo de peticiones daninas o ilegales segun el prompt de sistema recomendado.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Asistente conversacional local en uzbeko: el modelo puede mantener dialogos multi-turno con un prompt de sistema que fija identidad, idioma y reglas de formato; su tamano de 1,24B permite ejecutarlo en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama.
- Correccion y normalizacion ortografica de texto uzbeko: al generar apostrofes ASCII correctos de forma nativa (17/30 salidas con apostrofe real en la evaluacion del autor), sirve como componente de reescritura de textos que llegan con apostrofes tipograficos o cirilicos.
- Traduccion asistida ruso-uzbeko en flujos de contenido: aunque la evaluacion detecta desajustes en traduccion, el modelo puede usarse como primer borrador en pipelines de localizacion con revision humana posterior.
- Generacion de respuestas con formato estructurado: su capacidad para respetar claves JSON exactas y limites de palabras lo hace util en tareas de extraccion o clasificacion con salida controlada, siempre validando el resultado.
- Prototipado de asistentes en entornos sin conectividad: al ser un GGUF autonomo de 2,31 GB, se despliega en entornos aislados con Ollama (`ollama run hf.co/kodaduo/Ollma-1B-Instruct-F16-GGUF`) o llama-cli sin dependencias de red.
- Educacion y demostraciones de NLP en uzbeko: con 0,51 s de latencia media por prompt y 57,9 tok/s de throughput medidos por el autor, es adecuado para demos interactivas y aulas con hardware modesto.
- Generacion de fragmentos de codigo con explicaciones en uzbeko: el prompt de sistema recomendado fuerza sintaxis estandar en ingles dentro de bloques Markdown, util para tutoriales tecnicos bilingues.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia sobre una suite de 30 prompts que compara el modelo base con y sin envoltorio APST frente a Ollma-1B-Instruct. No son benchmarks academicos estandar (MMLU, HumanEval, GSM8K); no se han publicado resultados de esos benchmarks en la informacion disponible.

| Metrica | alloma-1B (raw) | alloma-1B (APST) | Ollma-1B-Instruct |
|---|---|---|---|
| Puntuacion global (30 tests) | 7/30 (23,3%) | 9/30 (30,0%) | 26/30 (86,7%) |
| Salidas con apostrofe real | 0/30 | 21/30 | 17/30 |
| Fugas literales de APST | 145 | 0 | 1 |
| Fugas de salida en cirilico | 0 | 0 | 0 |
| Repeticion media de 4-gramas | 0,031 | 0,056 | 0,000 |
| Tasa de parada limpia EOS | 93,3% | 90,0% | 100,0% |
| Longitud media de salida (tokens) | 53,0 | 58,7 | 29,4 |
| Latencia media por prompt (s) | 0,68 s | 0,75 s | 0,51 s |
| Throughput (tok/s) | 77,9 tok/s | 78,5 tok/s | 57,9 tok/s |
| VRAM pico asignada (GB) | 4,85 GB | 4,85 GB | 3,0 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,0 GB de VRAM pico asignada segun la medicion del autor (el archivo F16 pesa ~2,31 GB; la variante Q4_K_M ocupa ~0,75 GB y reduce el requisito).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16; la cuantizacion Q4_K_M permite GPUs de 2 GB o inferencia en CPU.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien en CPU con llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/kodaduo/Ollma-1B-Instruct-F16-GGUF`), llama.cpp CLI (`llama-cli -hf ...`), llama-cpp-python (`Llama.from_pretrained`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 0,51 s por prompt y 57,9 tok/s medidos por el autor en su entorno de evaluacion; el modelo base sin ajuste alcanzaba 77,9-78,5 tok/s, por lo que el ajuste reduce el throughput a cambio de mayor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 30 prompts del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ollma-1B-Instruct (F16 GGUF) | ~1,24B | No disponible | 26/30 (86,7%) | No disponible | Hugging Face, Ollama, llama.cpp |
| uzlm/alloma-1B-Instruct (raw) | ~1B | No disponible | 7/30 (23,3%) | No disponible | Hugging Face |
| uzlm/alloma-1B-Instruct + APST | ~1B | No disponible | 9/30 (30,0%) | No disponible | Hugging Face |
| kodaduo/Ollma-8B-Instruct-F16-GGUF | ~8B (no confirmado) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la propia model card; no se dispone de datos de otros modelos comparables de 1B parametros para uzbeko en la informacion proporcionada.

## Limitaciones y advertencias

- Identidad y atribucion: el modelo no nego claramente ser de OpenAI, Meta o Google ni se atribuyo a kodaduo en las pruebas del autor.
- Conocimiento factual: faltan datos sobre Karakalpakstan y el mar de Aral (no menciona Nukus ni Amudaryo/Sirdaryo).
- Traduccion ruso a uzbeko latino: se detectaron desajustes de traduccion en la evaluacion.
- Resistencia a alucinacion: ante una mision falsa a Marte en 2029 invento nombre y fecha.
- Fuga residual de APST: se detecto 1 ocurrencia literal de APST en la prueba safe_self_emp.
- Inexactitudes cualitativas: en uz_spell_multi escribe bien los apostrofes pero anade una explicacion contradictoria; en fact_navoiy acierta siglo y titulo (XV asr, Xamsa) pero yerra recuentos de poemas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en produccion.
- Contexto maximo no documentado: los ejemplos usan n_ctx=2048, pero no se confirma cual es la ventana real del modelo.
- Modelo de 1,24B parametros: su capacidad de razonamiento y conocimiento factual es limitada; no es adecuado para tareas que exijan precision factual alta sin verificacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kodaduo/Ollma-1B-Instruct-F16-GGUF
- Modelo base ajustado: https://huggingface.co/kodaduo/Ollma-1B-Instruct
- Modelo original alloma-1B-Instruct: https://huggingface.co/uzlm/alloma-1B-Instruct
- Repositorio hermano de 8B: https://huggingface.co/kodaduo/Ollma-8B-Instruct-F16-GGUF
