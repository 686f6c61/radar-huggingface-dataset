# mradermacher/Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-abliterated, publicada por el usuario mradermacher. Se trata de una version "abliterated" del modelo Qwen4-35B-A3B, es decir, una variante en la que se ha eliminado (o atenuado) el mecanismo de rechazo de contenido, de modo que el modelo responde a practicamente cualquier peticion sin las restricciones de seguridad habituales. El autor de la cuantizacion parte del repositorio de mrfakename, que a su vez deriva del modelo base Qwen4-35B-A3B.

La nomenclatura del modelo (35B-A3B) sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token, aunque el dato real de parametros en safetensors reportado en el repositorio es de 56.376.690.560 (56,4 mil millones), lo que no coincide con la etiqueta de 35B. Esta discrepancia debe tenerse en cuenta y tratarse con cautela.

El repositorio incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K, pasando por Q4_K_M, Q5_K_M, entre otras) generadas con el metodo de imatrix, lo que permite desplegar el modelo en configuraciones de hardware muy diversas. La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face, por lo que muchos datos tecnicos figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta del nombre sugiere MoE, sin confirmar) |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors) |
| Parametros activos | no disponible (la etiqueta "A3B" sugiere ~3 mil millones, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ3_M, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 26,0 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura en la model card del repositorio. El nombre del modelo incluye el sufijo "35B-A3B", que en la convencion de nomenclatura de modelos MoE indica un modelo con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones de parametros activos por token. Sin embargo, el dato real de parametros en safetensors (56,4 mil millones) no concuerda con esa etiqueta, por lo que no es posible confirmar la arquitectura ni el numero de expertos a partir de la informacion disponible.

Respecto al entrenamiento, la model card no aporta datos sobre el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La unica informacion tecnica relevante es que las cuantizaciones se han generado con el metodo de imatrix (importance matrix), que mejora la calidad de las cuantizaciones de baja precision al ponderar los pesos segun su importancia para la salida del modelo. El sufijo "abliterated" indica que el modelo base ha sido modificado para eliminar el comportamiento de rechazo de contenido, presumiblemente mediante tecnicas de abliteracion (abliteration) que modifican las direcciones de activacion asociadas al rechazo.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Capacidad de respuesta sin restricciones: al ser una variante "abliterated", el modelo no aplica los mecanismos de rechazo del modelo base y responde a practicamente cualquier peticion.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible, aunque es esperable en un modelo de esta familia y tamano.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, lo que resulta util para analizar sesgos, riesgos y eficacia de las tecnicas de abliteracion en entornos controlados de investigacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido creativo donde el modelo base podria rechazar ciertos temas; el modelo abliterated ofrece mayor libertad narrativa.
- Despliegue en hardware de consumo: gracias al amplio conjunto de cuantizaciones GGUF (desde IQ1_S hasta Q6_K), es posible ejecutar el modelo en equipos con VRAM limitada usando llama.cpp u Ollama, ajustando la cuantizacion al hardware disponible.
- Experimentacion con cuantizaciones: el repositorio sirve como banco de pruebas para comparar la calidad de distintas cuantizaciones (imatrix frente a estandar) sobre un mismo modelo base.
- Prototipado de asistentes conversacionales: el tag "conversational" y el formato GGUF permiten integrar el modelo en prototipos de chatbot mediante endpoints compatibles.
- Analisis de robustez de filtros: util para evaluar como se comportan los sistemas de moderacion frente a un modelo sin rechazo, y para disenar capas de seguridad externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con 56,4 mil millones de parametros totales, una cuantizacion Q4_K_M requeriria aproximadamente 32-34 GB de VRAM; Q2_K rondaria los 18-20 GB; Q6_K superaria los 45 GB. Estas cifras son estimaciones basadas en el tamano del modelo y no estan confirmadas en la informacion disponible.
- GPU recomendadas: para cuantizaciones altas (Q5_K_M, Q6_K) se necesitarian GPU profesionales como A100 (40/80 GB) o H100; para cuantizaciones medias (Q4_K_M) una RTX 4090 (24 GB) podria ser insuficiente si el modelo completo no cabe, requiriendo offloading a CPU.
- Cabe en GPU de consumo: parcialmente. Las cuantizaciones mas bajas (IQ1_S, IQ2_XXS, Q2_K) podrian caber en GPUs de 24 GB o menos, con posible offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones suficientes para comparar con modelos alternativos de forma rigurosa.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminacion del mecanismo de rechazo implica que el modelo puede generar contenido danino, ofensivo o ilegal sin filtros. No es apto para uso en produccion orientado al publico sin capas de moderacion externas.
- Discrepancia en el numero de parametros: la etiqueta "35B" no coincide con los 56,4 mil millones reportados en safetensors, lo que genera incertidumbre sobre la arquitectura real y los requisitos de hardware.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Se recomienda consultar el repositorio del modelo base antes de cualquier uso comercial.
- Idiomas no confirmados: no hay informacion sobre el soporte multilingue.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la ausencia de rechazo no elimina este riesgo y puede agravarlo en dominios sensibles.
- Sesgos: no documentados en la informacion disponible; la abliteracion puede alterar el comportamiento del modelo de formas no previstas.
- Contexto: longitud de contexto no disponible, lo que impide garantizar el rendimiento en conversaciones largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
