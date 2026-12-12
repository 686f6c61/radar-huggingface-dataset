# mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF` es una cuantizacion estatica en formato GGUF de un modelo de la familia Qwen4, concretamente la variante `Qwen4-35B-A3B-Q4_0-QAT`, publicada originalmente por el usuario Tiiny en Hugging Face. El repositorio lo mantiene mradermacher, un perfil conocido por producir conversiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles. La model card es extremadamente escueta: se limita a indicar que se trata de "static quants" del modelo base referenciado, sin aportar informacion sobre arquitectura, datos de entrenamiento ni licencia.

El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token (el sufijo "A3B"), aunque esta interpretacion no se confirma en la informacion disponible. El dato real de parametros reportado por Hugging Face a partir de los safetensors es de 55.518.065.792 parametros, una cifra que no coincide con los 35B del nombre, lo que introduce incertidumbre sobre el modelo base exacto. El sufijo "QAT" indica cuantizacion consciente del entrenamiento (quantization-aware training) y "Q4_0" hace referencia al tipo de cuantizacion de 4 bits.

La relevancia de esta ficha es limitada por la escasez de datos verificables: no se dispone de informacion sobre contexto, idiomas, licencia ni benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026. Se trata, por tanto, de una publicacion muy reciente y sin validacion comunitaria. El tamano del repositorio es de 36,2 GB, coherente con un modelo de decenas de miles de millones de parametros cuantizado a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 55.518.065.792 (dato de safetensors); el nombre indica 35B |
| Parametros activos | no disponible (el nombre sugiere ~3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (QAT); la model card lista ademas Q4_K_S, Q2_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 36,2 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. El nombre `Qwen4-35B-A3B` sugiere una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, patron habitual en la familia Qwen3-MoE (como Qwen3-30B-A3B). Sin embargo, el recuento real de parametros reportado por Hugging Face (55.518.065.792) no encaja con esa cifra, por lo que no es posible confirmar la arquitectura ni el numero de expertos.

El sufijo `QAT` indica que el modelo base fue sometido a entrenamiento consciente de cuantizacion, de modo que los pesos estan optimizados para funcionar en 4 bits con perdida minima de calidad. La cuantizacion aplicada es `Q4_0`, un esquema de cuantizacion por bloques de llama.cpp. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Razonamiento y codigo: no confirmado en la informacion disponible, aunque es esperable en modelos de la familia Qwen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF y cuantizado a 4 bits, el modelo puede cargarse con llama.cpp u Ollama en equipos con suficiente memoria, sin necesidad de GPU de datacenter.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y el formato GGUF permiten montar rapidamente un chatbot local para pruebas de concepto.
- Evaluacion comparativa de cuantizaciones: al existir multiples variantes (Q2_K, Q3_K_M, Q4_K_M, IQ4_XS), el repositorio sirve para medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Inferencia en entornos con restricciones de red: al ser un artefacto descargable y ejecutable localmente, encaja en escenarios con requisitos de privacidad o sin acceso a APIs externas.
- Servicio mediante endpoints compatibles: la etiqueta `endpoints_compatible` permite desplegarlo en infraestructura de inferencia gestionada que acepte pesos GGUF.
- Investigacion sobre QAT: el modelo permite estudiar como se comporta un modelo entrenado con quantization-aware training frente a cuantizaciones post-entrenamiento convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 36,2 GB en Q4_0, por lo que la inferencia completa requiere del orden de 36-40 GB de memoria (GPU o RAM unificada), dependiendo del contexto y del backend.
- GPU recomendadas: A100 40GB, A100 80GB, H100, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en VRAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB o menos; seria necesario offloading parcial a RAM del sistema, con la consiguiente penalizacion de velocidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriria conversion a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4_0-QAT-GGUF (este) | 55,5B (segun safetensors) | no disponible | no disponible | GGUF | Hugging Face, 0 descargas |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | ~30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | ~9B | no disponible | no disponible | GGUF | Hugging Face |

La comparativa se limita a otras publicaciones del mismo autor y familia, ya que no se dispone de datos verificables de rendimiento ni de especificaciones completas del modelo base.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan arquitectura, datos de entrenamiento, licencia ni idiomas, lo que impide evaluar su idoneidad para produccion.
- Discrepancia en el numero de parametros: el nombre indica 35B pero safetensors reporta 55,5B, lo que genera incertidumbre sobre el modelo base real.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; en modelos derivados de Qwen suele aplicarse la licencia del modelo original, pero debe verificarse en el repositorio de Tiiny.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; no se puede asumir soporte multilingue sin confirmacion.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de retroalimentacion sobre calidad o estabilidad.
- Cuantizacion Q4_0: esquema de cuantizacion relativamente agresivo; aunque el modelo base fue entrenado con QAT, puede degradar tareas sensibles a precision como matematicas o codigo.
- Repositorio muy reciente (diciembre de 2026): posible inestabilidad en los archivos o cambios posteriores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Q4_0-QAT-GGUF
- Modelo base referenciado: https://huggingface.co/Tiiny/Qwen4-35B-A3B-Q4_0-QAT
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
- Otro modelo del autor (referencia): https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
