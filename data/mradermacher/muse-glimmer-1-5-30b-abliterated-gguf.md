# mradermacher/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B-abliterated, producida por mradermacher a partir del modelo base de mrfakename. El modelo subyacente tiene aproximadamente 27.850 millones de parametros y esta etiquetado como "abliterated" y "uncensored", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los mecanismos de negativa del modelo original. La licencia declarada es Apache 2.0.

El paquete ofrece cuantizaciones estaticas en una amplia gama de precisiones (desde Q2_K hasta Q8_0, ademas de IQ4_XS), lo que permite desplegar un modelo de ~28.000 millones de parametros en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. Incluye tambien ficheros mmproj (proyeccion multimodal) en Q8_0 y f16, lo que sugiere que el modelo base incorpora capacidad de vision. El repositorio ocupa 197,5 GB en total y acumula 6.542 descargas.

La relevancia de esta ficha radica en que permite evaluar rapidamente una alternativa sin censura y cuantizada de un modelo de ~30B, con soporte multimodal, orientada a despliegues locales. No obstante, la informacion disponible sobre arquitectura, contexto y entrenamiento es muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; probablemente transformer denso, sin confirmar) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base: solo indica que procede de mrfakename/Muse-Glimmer-1.5-30B-abliterated y que se ha convertido a GGUF mediante la libreria transformers. El numero de parametros (27,85B) y la presencia de ficheros mmproj apuntan a un transformer denso con modulo de vision, pero no se confirma el tipo de atencion, la ventana de contexto ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, no hay informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. El sufijo "abliterated" indica que se ha aplicado una ablacion de direcciones de rechazo sobre el modelo original, una tecnica que modifica pesos para reducir la tendencia a rechazar peticiones; no se detalla el procedimiento ni el impacto en calidad. Tampoco se especifica la version ni el origen del modelo "Muse-Glimmer-1.5" mas alla de la referencia al repositorio de mrfakename.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Capacidad multimodal probable: el repositorio incluye ficheros mmproj-Q8_0 y mmproj-f16, lo que indica soporte de entrada de imagen en el modelo base.
- Comportamiento "uncensored": la ablacion reduce los rechazos, orientado a casos donde se requiere menor filtrado.
- Compatible con endpoints (etiqueta endpoints_compatible), pensado para despliegue en infraestructura de inferencia.
- No se documentan capacidades especificas de tool calling, function calling, agentes o razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking) ni soporte de audio.
- Soporte multilingue no confirmado: solo se declara ingles.

## Casos de uso

- Despliegue local en estacion de trabajo: las cuantizaciones Q4_K_M (17,0 GB) y Q5_K_M (19,9 GB) permiten ejecutar un modelo de ~28B en GPUs de consumo con 24 GB de VRAM, usando llama.cpp u Ollama, sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y el formato GGUF facilitan integrar el modelo en aplicaciones de chat mediante llama.cpp con plantillas de conversacion.
- Experimentacion con modelos sin censura: investigadores que estudian el efecto de la ablacion de rechazo sobre calidad y seguridad pueden comparar esta version con el modelo original.
- Procesamiento de imagenes en local: los ficheros mmproj permiten usar el modelo como modelo de vision-lenguaje en motores compatibles, por ejemplo para descripcion de imagenes o preguntas sobre capturas.
- Evaluacion de cuantizaciones: el rango de Q2_K a Q8_0 permite medir el compromiso entre tamano, velocidad y perplejidad en un mismo modelo, util para elegir la cuantizacion optima en produccion.
- Generacion de texto en entornos aislados: al ser pesos locales con licencia Apache 2.0, encaja en entornos sin acceso a internet o con requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache):
  - Q2_K: ~10,8 GB
  - Q3_K_M: ~13,8 GB
  - Q4_K_S / Q4_K_M: ~16,2-17,0 GB
  - Q5_K_M: ~19,9 GB
  - Q6_K: ~23,0 GB
  - Q8_0: ~29,7 GB
- Para vision, sumar ~2,2 GB (mmproj-Q8_0) o ~3,9 GB (mmproj-f16).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB solo con Q3_K_S o Q2_K.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 y Q5; en GPUs de 16 GB con cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; el modelo base puede servirse con transformers. No se menciona vLLM ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-GGUF (este) | ~27,85B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj) |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | ~27,85B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar |
| Otras cuantizaciones GGUF de ~30B (p. ej. familias Qwen/Llama) | ~30B | no disponible | variable | GGUF | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de comparativas directas en la informacion proporcionada para establecer diferencias de rendimiento con alternativas concretas.

## Limitaciones y advertencias

- La ablacion de rechazo ("abliterated") reduce las negativas del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o danino; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- No se dispone de longitud de contexto, por lo que no se puede planificar el uso en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la tecnica de ablacion pueden tener implicaciones de responsabilidad que no se detallan.
- La model card es minima y no documenta datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad.
- El repositorio ocupa 197,5 GB; la descarga completa de todas las cuantizaciones es costosa y conviene seleccionar solo la variante necesaria.
- La fecha de creacion y actualizacion (diciembre de 2026) y el origen del modelo "Muse-Glimmer" no estan verificados en la informacion proporcionada.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-abliterated-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
