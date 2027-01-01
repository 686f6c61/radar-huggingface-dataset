# atrezonator/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una variante de baja censura (abliterated) del modelo Qwen4-35B-A3B de la familia Qwen, publicada por el usuario atrezonator en Hugging Face y derivada a su vez del modelo base jesdga/Qwen4-35B-A3B-Basalt. El autor aplica una modificacion precisa de un subconjunto de pesos para reducir los rechazos (refusals) del modelo manteniendo el mayor rendimiento posible del modelo original. Segun el nombre y las etiquetas, se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos.

El modelo se distribuye como un pack en formato NVFP4 y esta orientado a configuraciones Basalt/Blackwell, disenado especificamente para hardware Blackwell y con dependencia de la libreria Basalt. Incluye datos de PLE, vision, MTP y DFlash 2 dentro de cada archivo .basalt completo, segun indica la model card. El repositorio ocupa 108,2 GB.

Su relevancia radica en que combina un modelo MoE multilingue (ingles y chino) con soporte de entrada de imagen y texto, una variante de refuerzo para tareas de red-teaming y un formato empaquetado optimizado para inferencia en Blackwell. No obstante, la informacion disponible es muy limitada: no se publican parametros activos verificados, contexto, resultados de benchmarks ni detalles de entrenamiento mas alla de las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetas MoE / mixture-of-experts; familia Qwen4) |
| Parametros totales | 35B (segun nombre del modelo; no confirmado en ficha) |
| Parametros activos | 3B (segun nombre del modelo; no confirmado en ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (empaquetado en archivos .basalt); MXFP8 pendiente segun la model card |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario .basalt (libreria basalt), con packs NVFP4; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

Segun las etiquetas de la model card, el modelo emplea una arquitectura de mezcla de expertos (MoE) perteneciente a la familia Qwen4, con 35B de parametros totales y 3B activos. Es un finetune del modelo jesdga/Qwen4-35B-A3B-Basalt, sobre el que atrezonator aplica una "abliteracion" mediante la modificacion dirigida de un subconjunto de pesos. La model card menciona ademas las etiquetas tensor-transplant y delta-patch, que apuntan a tecnicas de transferencia de tensores y parcheo diferencial durante la modificacion, y MTP, DFlash 2 y PLE como componentes incluidos en el pack. No se han publicado detalles sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas mas alla de las inherentes al formato Basalt y al proceso de abliteracion.

No hay informacion sobre la longitud de contexto efectiva, la ventana utilizada durante el afinamiento ni las tecnicas de atencion. La model card indica que el modelo va dirigido a configuraciones Basalt/Blackwell y que cada archivo .basalt completo ya integra los datos de PLE, vision, MTP y DFlash 2, lo que sugiere que el formato de distribucion empaqueta varios componentes del modelo original en un unico archivo.

## Capacidades

- Generacion de texto en ingles y chino.
- Procesamiento de entradas mixtas de imagen y texto (pipeline image-text-to-text).
- Razonamiento, segun la etiqueta reasoning de la model card; no se detalla si existe un modo de razonamiento explicito ni etiquetas think.
- Capacidad de MTP (prediccion de token multiple) y DFlash 2 integrados en el pack, segun la model card; DFlash 2 y MTP suelen asociarse a aceleracion de decodificacion, pero no se especifica su funcion exacta en la ficha.
- Modo "abliterated" o "uncensored": reduccion de rechazos en respuestas, pensado para red-teaming y generacion de contenido que el modelo original rechazaria.
- No se documenta soporte de tool calling, agentes, uso de funciones ni capacidades de audio.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el Qwen4 original rechazaria, lo que resulta util para construir conjuntos de datos adversarios, probar filtros de moderacion y medir sesgos antes de desplegar sistemas en produccion.
- Pruebas de robustez en pipelines de moderacion: durante la evaluacion de un clasificador de contenido malicioso, actuar como generador controlado de ejemplos maliciosos frente a los que entrenar y validar el clasificador.
- Investigacion en interpretabilidad de refusal: al haber reducido artificialmente la probabilidad de rechazo, permite analizar que representaciones internas codifican las politicas de seguridad del modelo original.
- Generacion multimodal con entrada de imagen y texto: el pipeline image-text-to-text permite describir imagenes, extraer texto en chino e ingles y responder preguntas sobre capturas o fotografias, siempre que las entradas cumplan la politica de uso.
- Investigacion academica de alineacion y fine-tuning: partir de un modelo abliterated permite estudiar como variaciones de los pesos afectan a la capacidad general frente a la tasa de refusals.
- Evaluacion de cuantizacion NVFP4: como ejemplo de empaquetado NVFP4 para Blackwell, es un candidato para medir perdida de calidad respecto a pesos de mayor precision en tareas de razonamiento y vision.
- Comparacion de formatos Basalt frente a GGUF/safetensors: permite a equipos con hardware NVIDIA Blackwell medir throughput y calidad con packs nativos frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 108,2 GB en formato .basalt NVFP4, lo que da una estimacion aproximada de ~70-80 GB de memoria para cargar todo el pack con sus componentes (PLE, vision, MTP, DFlash 2); no se especifica si se puede cargar solo la parte de texto.
- Hardware objetivo: NVIDIA Blackwell (segun la model card). Otros GPU no son compatibles oficialmente con el formato Basalt/NVFP4.
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) por el tamano y formato del pack, aunque la arquitectura MoE con 3B activos permitiria, teoricamente, despliegues cuantizados menores, que no se documentan.
- Opciones de despliegue documentadas: solo libreria basalt. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- La model card indica que se empiece por NVFP4 y solo se use MXFP8 si es necesario; MXFP8 esta marcado como "pendiente".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (este) | 35B totales / 3B activos (segun nombre) | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, formatos .basalt NVFP4 |
| jesdga/Qwen4-35B-A3B-Basalt (modelo base) | 35B / 3B (segun nombre) | No disponible | Sin benchmarks publicados | No especificada en la informacion disponible | HF, formatos Basalt |
| SC117/Qwen4-35B-A3B-abliterated-Basalt | 35B / 3B (segun nombre) | No disponible | Sin benchmarks publicados | Apache 2.0 | HF, NVFP4, GGUF UD/GSQ, Strata |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B (segun nombre) | No disponible | Sin benchmarks publicados | No especificada en la informacion disponible | HF, GGUF |

Comparativa basada en enlaces y etiquetas de la model card; no hay datos de rendimiento publicados para ninguno de los modelos citados.

## Limitaciones y advertencias

- El modelo esta explicitamente modificado para reducir rechazos (abliterated/uncensored), por lo que puede generar contenido que la version base bloquearia, con riesgos de seguridad y de cumplimiento.
- Sin benchmarks publicados: no se puede cuantificar la perdida de capacidad respecto al Qwen4-35B-A3B original.
- Formato propietario .basalt y dependencia de la libreria basalt y de GPU Blackwell: no hay interoperabilidad documentada con otros runtimes ni con GPUs no Blackwell.
- Idioma: solo ingles y chino. No se garantiza rendimiento en castellano.
- Longitud de contexto no especificada; los casos de contexto largo no son verificables.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en la comunidad.
- La licencia es Apache 2.0, pero se desconoce si el modelo base jesdga/Qwen4-35B-A3B-Basalt impone condiciones adicionales.
- La model card original esta parcialmente truncada en la informacion disponible.
- No se documenta soporte de tool calling ni de agentes; no se recomienda asumirlo en produccion sin pruebas.
- Aviso de compatibilidad: no se ha confirmado si los archivos son interoperables entre distintas versiones de la libreria basalt.
- No hay informacion sobre sesgos conocidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/atrezonator/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Repositorio relacionado (SC117, abliterated Basalt): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/README.zh-CN.md
- Technical notes (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/TECHNICAL.md
- Hashes SHA256 (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt/blob/main/SHA256SUMS.txt
- GGUF UD (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- GGUF GSQ-RCO (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Strata (SC117): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Swift GSQ-RCO GGUF (SC117): https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
