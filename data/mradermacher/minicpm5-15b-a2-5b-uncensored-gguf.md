# mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-GGUF es una cuantizacion estatica en formato GGUF del modelo MiniCPM5-15B-A2.5B-Uncensored, publicado por el usuario mradermacher en Hugging Face. Se trata de un modelo de lenguaje de gran tamano con arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura "15B-A2.5B", que indica 15 mil millones de parametros totales y 2.5 mil millones de parametros activos por token. El modelo base original pertenece al usuario mondk y lleva la etiqueta "Uncensored", lo que sugiere que ha sido ajustado para reducir los mecanismos de rechazo o filtrado de contenido.

La relevancia de esta publicacion reside en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta F16, pasando por Q4_K_M, Q5_K_M, Q6_K, Q8_0 e IQ4_XS), lo que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. Sin embargo, la informacion disponible es muy limitada: no se especifican la licencia, los idiomas soportados, la longitud de contexto ni los datos de entrenamiento.

Esta ficha se redacta a partir exclusivamente de los metadatos y la model card disponibles en Hugging Face, por lo que numerosos campos tecnicos se indican como "no disponible". El modelo fue creado y actualizado el 6 de diciembre de 2026, cuenta con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura 15B-A2.5B; detalles no disponibles |
| Parametros totales | 15 mil millones (inferido de la nomenclatura) |
| Parametros activos | 2.5 mil millones (inferido de la nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, convert_type hf) |

## Arquitectura y entrenamiento

La arquitectura exacta no esta documentada en la informacion proporcionada. La nomenclatura "15B-A2.5B" es coherente con un transformer de mezcla de expertos (MoE) con 15 mil millones de parametros totales y 2.5 mil millones de parametros activos por token, un patron habitual en modelos disenados para reducir el coste computacional de inferencia manteniendo una capacidad de parametros elevada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes de alineacion.

El sufijo "Uncensored" indica que el modelo base ha sido modificado para eliminar o reducir los comportamientos de rechazo, aunque no se especifica la metodologia empleada (fine-tuning con datos sin filtrar, abliteration u otras tecnicas). La model card del repositorio GGUF no incluye informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La cuantizacion se realizo con quantize_version 2 y output_tensor_quantised 1, segun los metadatos de la model card.

## Capacidades

- Generacion de texto: el modelo es un modelo de lenguaje generativo, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible; no se menciona soporte multimodal.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento (thinking): no disponible.
- Comportamiento "uncensored": el ajuste sugiere una reduccion de rechazos, pero no se documenta el alcance exacto.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar un modelo MoE de 15B parametros totales en GPU de consumo con 8-16 GB de VRAM, gracias a que solo 2.5B parametros estan activos por token.
- Experimentacion con modelos sin filtrado: util para investigadores que estudian el comportamiento de modelos "uncensored" en entornos controlados y con fines de analisis de sesgos y seguridad.
- Prototipado rapido con llama.cpp: la disponibilidad de multiples niveles de cuantizacion facilita probar el modelo en estaciones de trabajo sin infraestructura dedicada.
- Generacion de texto creativo sin restricciones: el ajuste "uncensored" puede resultar adecuado para escritura creativa que requiera tematicas sensibles, siempre con las cautelas legales correspondientes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes que permiten medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Investigacion sobre eficiencia de MoE: el ratio de 2.5B activos sobre 15B totales lo hace interesante para estudiar el equilibrio entre calidad y coste de inferencia en arquitecturas dispersas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en Q4_K_M, 11-12 GB en Q5_K_M, 13-14 GB en Q6_K, 16-17 GB en Q8_0 y unos 30 GB en F16 (estimaciones basadas en el tamano de 15B parametros; no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q6_K y Q8_0; RTX 4080/4070 Ti Super (16 GB) para Q4_K_M y Q5_K_M; A100 o H100 para F16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q2_K a Q4_K_S; 12-16 GB para Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles; al ser un MoE con 2.5B activos, se espera un throughput superior al de un modelo denso de 15B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-GGUF | 15B / 2.5B (inferido) | no disponible | no disponible | GGUF |
| Modelo base mondk/MiniCPM5-15B-A2.5B-Uncensored | 15B / 2.5B (inferido) | no disponible | no disponible | safetensors (probable) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible contactar con el autor o consultar el repositorio del modelo base antes de cualquier uso en produccion.
- Ausencia de benchmarks: no hay datos objetivos de calidad, lo que impide evaluar su rendimiento frente a alternativas.
- Riesgo de alucinacion: al no documentarse el entrenamiento ni la alineacion, el riesgo de generar contenido falso o incoherente no esta cuantificado.
- Ajuste "uncensored": la reduccion de rechazos puede implicar la generacion de contenido sensible, ofensivo o legalmente restringido; se recomienda moderacion externa en cualquier despliegue publico.
- Idiomas no documentados: se desconoce el soporte real de castellano y otros idiomas.
- Contexto no documentado: no se puede planificar el uso en tareas de contexto largo sin conocer la ventana real del modelo.
- Sesgos desconocidos: no hay informacion sobre la composicion del dataset ni sobre evaluaciones de sesgo.
- Modelo con cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion independiente.
- Fecha de creacion futura (2026): los metadatos deben tratarse con cautela hasta su verificacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- Modelo base: https://huggingface.co/mondk/MiniCPM5-15B-A2.5B-Uncensored
