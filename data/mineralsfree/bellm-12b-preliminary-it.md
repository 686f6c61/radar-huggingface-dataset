# mineralsfree/bellm-12b-preliminary-it

## Resumen

BeLLM 12B Preliminary IT es un modelo de lenguaje de 12.000 millones de parametros especializado en bielorruso, publicado por el usuario mineralsfree como adaptacion instruction-tuned del modelo base bellm-by/bellm-12b-preliminary. El modelo base se construyo mediante preentrenamiento continuado de Gemma 4 12B sobre aproximadamente 10.000 millones de tokens de texto en bielorruso, lo que lo convierte en uno de los pocos esfuerzos abiertos por dotar a este idioma de un modelo generativo de gran tamano.

La version IT que aqui se documenta es un ajuste fino con LoRA sobre unos 2.000 ejemplos del dataset No Robots, con el objetivo declarado de que el modelo base sea capaz de responder a preguntas. El propio autor lo describe como un SFT rapido y de bajo presupuesto, no como un modelo de chat pulido. No incluye datos de seguridad ni de rechazo en la mezcla de entrenamiento.

Su relevancia actual es doble: por un lado, cubre un idioma de bajos recursos como el bielorruso con un modelo de 12B y licencia Apache 2.0; por otro, sirve como punto de partida reproducible para quien quiera continuar el ajuste o evaluar el estado del arte en ese idioma. El contexto, la composicion exacta del dataset de preentrenamiento y los detalles de arquitectura de Gemma 4 no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles no disponibles) |
| Parametros totales | 11.959.730.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | bielorruso (be) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B, sobre la que el modelo base aplico preentrenamiento continuado con aproximadamente 10.000 millones de tokens en bielorruso. La model card no especifica la composicion del corpus, la longitud de contexto nativa ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. El tag gemma4_unified sugiere una integracion con la familia Gemma 4, pero no se aportan mas detalles tecnicos.

La fase de instruccion consiste en un ajuste fino con LoRA sobre cerca de 2.000 muestras del dataset No Robots (HuggingFaceH4/no_robots), sin datos de seguridad ni de rechazo. No se documenta el rango del adaptador, la tasa de aprendizaje, el numero de epocas ni si hubo etapas posteriores de RLHF o DPO. El entrenamiento se realizo en el supercomputador Olivia, con recursos de Sigma2, la infraestructura nacional de computacion de alto rendimiento de Noruega.

## Capacidades

- Generacion de texto y respuesta a preguntas en bielorruso, con instrucciones basicas.
- Conversacion de un solo turno o multi-turno simple, segun el ejemplo de uso con pipeline de transformers.
- Ajuste fino sobre instrucciones genericas del dataset No Robots (no especifico de codigo ni matematicas).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al bielorruso segun la model card; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Generacion de texto en bielorruso para medios y editoriales: el modelo puede redactar borradores y resumir textos en ese idioma, aprovechando el preentrenamiento continuado sobre unos 10.000 millones de tokens.
- Asistencia conversacional basica en bielorruso: integrado via pipeline de transformers, permite responder preguntas sencillas en aplicaciones de chat o FAQ, siempre con supervision humana por la falta de alineamiento de seguridad.
- Punto de partida para ajuste fino adicional: al ser un LoRA sobre un base abierto con licencia Apache 2.0, equipos con pocos recursos pueden continuar el SFT con sus propios datos y dominios.
- Investigacion en idiomas de bajos recursos: sirve como referencia para estudiar el efecto del preentrenamiento continuado y del SFT minimo en bielorruso.
- Prototipado de traduccion o parafrasis bielorruso-castellano: aunque no se declara multilingue, puede emplearse como componente en pipelines de traduccion con validacion posterior.
- Educacion y divulgacion: generacion de material didactico o ejercicios en bielorruso para plataformas de aprendizaje, con revision editorial obligatoria.
- Experimentacion con tecnicas de alineamiento: al carecer de datos de rechazo, es un caso de estudio para medir el impacto de anadir capas de seguridad posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 24 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 32 GB para comodidad.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas; en caso de generarlas, 8 bits rondaria 12 GB y 4 bits unos 6-7 GB, aunque estos valores son estimaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bfloat16 sin cuantizar; RTX 4090 (24 GB) queda al limite y puede requerir cuantizacion u offload.
- GPU de consumo: posible en RTX 3090/4090 con cuantizacion a 8 o 4 bits; en tarjetas de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers (pipeline), vLLM y TGI para serving; llama.cpp u Ollama solo si se generan pesos GGUF, que no se distribuyen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mineralsfree/bellm-12b-preliminary-it | 11,96B | no disponible | be | Apache 2.0 | SFT minimo con LoRA sobre 2k muestras |
| bellm-by/bellm-12b-preliminary | 11,96B | no disponible | be | no disponible en la informacion | Modelo base sin instruccion |
| Gemma 4 12B | 12B (aprox.) | no disponible | multilingue | licencia Gemma | Modelo original del que deriva el base |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El seguimiento de instrucciones es basico e inconsistente, segun reconoce el autor, por el SFT minimo de unas 2.000 muestras.
- Ausencia de alineamiento de seguridad: el modelo puede generar contenido danino o falso; no hay datos de rechazo en el entrenamiento.
- Sin filtrado de PII en los datos de preentrenamiento, con el riesgo asociado de memorizacion de datos personales.
- Riesgo elevado de alucinacion, especialmente fuera del dominio bielorruso y en tareas factuales.
- Cobertura idiomatica limitada al bielorruso; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad de anadir sus propias capas de seguridad y validacion.
- El modelo es preliminar: no debe considerarse una version estable ni un producto final para produccion sin evaluacion propia.
- No se documentan sesgos especificos del corpus bielorruso utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mineralsfree/bellm-12b-preliminary-it
- Modelo base: https://huggingface.co/bellm-by/bellm-12b-preliminary
- Dataset No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Sigma2 (infraestructura de computacion): https://www.sigma2.no
