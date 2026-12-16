# nazotelif/turkllm-1.1

## Resumen

TürkLLM 1.1 es un modelo de generacion de texto en turco de 17,3 millones de parametros, publicado por el usuario nazotelif bajo licencia MIT. Se trata de la continuacion de los pesos de TürkLLM 1.0, entrenada con pasos adicionales, y esta orientada exclusivamente al idioma turco (codigo `tr`). Su reducido tamano lo situa en la categoria de modelos pequenos, aptos para ejecucion en CPU o en GPU de gama baja.

El modelo se distribuye en un formato propio de tres ficheros (`model.bin`, `model.json` y `tokenizer.json`), sin pesos en safetensors ni GGUF, y el repositorio de Hugging Face ocupa 0,0 GB en el momento de la consulta. La model card no detalla arquitectura interna, datos de entrenamiento ni resultados de evaluacion, por lo que la informacion tecnica disponible es muy limitada.

Su relevancia actual es acotada: se trata de un proyecto pequeno y poco difundido (0 descargas y 0 likes en el momento del registro), interesante como ejemplo de modelo linguistico turco de bajo coste computacional, pero sin evidencia publicada de rendimiento que permita recomendarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica el tag `gpt`) |
| Parametros totales | 17,3 M |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | `model.bin`, `model.json` y `tokenizer.json` (formato propio, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card unicamente indica que TürkLLM 1.1 "continua desde los pesos de 1.0, entrenado en pasos adicionales" y que cuenta con 17,3 M de parametros. El tag `gpt` sugiere una arquitectura de tipo transformer decoder-only, pero no se especifica el numero de capas, dimensiones de atencion, mecanismo de atencion ni funcion de activacion.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica si el entrenamiento se realizo desde cero o mediante fine-tuning de un modelo base.

## Capacidades

- Generacion de texto en turco, segun el pipeline declarado (`text-generation`).
- No se documentan capacidades de razonamiento, codigo, matematicas o vision.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al turco (unico idioma declarado).
- No se mencionan capacidades especiales como modo de pensamiento, vision o audio.

## Casos de uso

- Prototipado de generacion de texto en turco: por su tamano de 17,3 M de parametros, puede ejecutarse en CPU para experimentos rapidos de generacion de frases o completado de texto en turco.
- Educacion y aprendizaje: util como ejemplo didactico de modelo linguistico pequeno entrenado para un idioma concreto, con pesos y tokenizador disponibles para inspeccion.
- Pruebas de pipelines de inferencia: sirve para validar integraciones con librerias de generacion de texto en un entorno de desarrollo antes de pasar a modelos mayores.
- Experimentos academicos de bajo coste: adecuado para estudiar el comportamiento de modelos pequenos en turco sin requerir GPU de gama alta.
- Generacion de texto en entornos con recursos muy limitados: al ser un modelo de 17,3 M de parametros, puede desplegarse en dispositivos con poca memoria.
- Base para fine-tuning en turco: los pesos MIT permiten adaptar el modelo a tareas especificas del idioma con coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano de 17,3 M de parametros, en precision completa (FP32) ocuparia aproximadamente 69 MB de pesos, y en FP16 unos 35 MB, calculo estimado a partir del numero de parametros y no publicado por el autor.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse en CPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no se publican requisitos oficiales.
- Opciones de despliegue: no se documentan; el formato de pesos propio (`model.bin`, `model.json`, `tokenizer.json`) no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de TürkLLM 1.1 que permitan una comparativa rigurosa con alternativas. Como referencia del mismo proyecto, la model card enlaza TürkLLM 1.0 y TürkLLM 1.0 Lite, pero no se proporcionan sus parametros ni resultados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TürkLLM 1.1 | 17,3 M | No disponible | MIT | Hugging Face (nazotelif/turkllm-1.1) |
| TürkLLM 1.0 | No disponible | No disponible | No disponible | Hugging Face (nazotelif/turkllm) |
| TürkLLM 1.0 Lite | No disponible | No disponible | No disponible | Hugging Face (nazotelif/turkllm-1.0-lite) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 17,3 M de parametros, es previsible una calidad limitada en generacion de texto, aunque no hay datos publicados que lo confirmen.
- Limitaciones de contexto o idioma: solo se declara turco; la longitud de contexto no esta especificada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: el formato de pesos propio no es compatible con los runners habituales (llama.cpp, vLLM, TGI, Ollama) sin conversion; no hay benchmarks publicados; el proyecto tiene 0 descargas y 0 likes en el momento del registro, lo que indica ausencia de validacion por la comunidad; la model card advierte de que la aplicacion web y el codigo fuente no estan incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/nazotelif/turkllm-1.1
- Version 1.0: https://huggingface.co/nazotelif/turkllm
- Version 1.0 Lite: https://huggingface.co/nazotelif/turkllm-1.0-lite
- Sitio en vivo: https://turkllm.vercel.app
