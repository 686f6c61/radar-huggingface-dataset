# EncryptidSystems/hodge-5o

## Resumen

Hodge-5o es un modelo de lenguaje causal ternarizado publicado por EncryptidSystems, derivado de `openai/gpt-oss-120b` y de un modelo propio previo, Hodge-5. El autor describe el proceso como una cuantizacion offline de las capas lineales a formato "Hodge linear" (pesos ternarios empaquetados con escalas en bfloat16), seguida de una segunda pasada que reescribe la atencion sobre una base Hodge-5.1 manteniendo intacto el cuerpo denso feed-forward hasta la capa 29. El checkpoint ocupa unos 4,06 GB, lo que sugiere una compresion muy agresiva respecto al modelo original de 120.000 millones de parametros.

La arquitectura declarada es un transformer con 36 capas, tamano oculto 2560, 20 cabezas de atencion y 5 cabezas key-value (GQA), con un vocabulario de 563.206 tokens y una longitud de contexto de 4096. El modelo menciona 128 expertos locales en el fichero con 4 expertos por token, lo que apunta a una estructura de mezcla de expertos, aunque el autor no detalla cuantos parametros estan activos en cada paso. La activacion es relu2 y los embeddings estan atados.

El interes del modelo reside en su propuesta de compresion extrema mediante pesos ternarios y en la experimentacion con "planos de digitos" adicionales y graficos de expertos cuaternarios, un enfoque poco habitual frente a las cuantizaciones convencionales de 4 u 8 bits. La documentacion es escasa y muy tecnica, con afirmaciones sobre residuales de atencion y escalas de compuerta que no vienen acompanadas de evaluaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion GQA y expertos locales (MoE segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card indica 4 expertos por token sobre 128 en el fichero) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Ternaria empaquetada con escalas bfloat16; mencion de planos de digitos adicionales en Hodge-5.1 y de un grafico de expertos cuaternario |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`hodge-5o.bnz.ternary.safetensors`, ~4,06 GB) |
| Tamano del repositorio | 4,1 GB |
| Tamano oculto | 2560 |
| Capas | 36 |
| Tamano intermedio | 6912 |
| Cabezas de atencion | 20 |
| Cabezas key-value | 5 |
| Tamano de cabeza | 128 |
| Vocabulario | 563206 |
| RoPE theta | 500000 |
| Activacion | relu2 |
| Embeddings | atados |
| Tokens especiales | bos 128000; eos 128001 y 128009 |

## Arquitectura y entrenamiento

La model card describe un transformer causal de 36 capas con atencion de cabezas compartidas (20 cabezas de consulta y 5 de clave-valor) y una seccion densa feed-forward hasta la capa 29. Las capas 0 a 29 corresponden al cuerpo del modelo Hodge-5, mientras que las capas 30 a 35 forman la "cola", con una escala de compuerta de aproximadamente 0,0003. La segunda pasada de conversion modifico las proyecciones de consulta, clave y salida en las capas 1, 3, 23 y 24, asi como la atencion que aun opera en las capas 30 a 35; el autor senala que los residuales de clave son lo bastante grandes como para alterar a que tokens atiende cada capa.

El entrenamiento original no se detalla: no hay informacion sobre volumen de tokens, composicion del dataset, ni sobre si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se documenta es el proceso de cuantizacion: las capas lineales se cuantizan offline a ternario empaquetado con escalas bfloat16, y el checkpoint almacena ademas un grafico de expertos cuaternario junto a la compuerta densa `mlp.gate_proj`. El autor advierte que un runtime que anada ese grafico sobre la compuerta mezcla una segunda red feed-forward en el residual, lo que implica que la implementacion de inferencia debe respetar exactamente la semantica prevista para obtener el comportamiento esperado.

La innovacion principal es, por tanto, el esquema de compresion: pesos ternarios con escalas en bfloat16 y la posibilidad de incorporar planos de digitos adicionales (Hodge-5.1 anade unos 2100 planos y eleva el fichero a 5,68 GB). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en ingles, con un formato de chat basado en lineas de rol cerradas por el token `<|eot_id|>` y generacion que comienza en `Assistant: `.
- Razonamiento y respuesta multi-turno, limitado por una ventana de contexto de 4096 tokens.
- Soporte de conversacion con plantilla simple (rol de usuario y rol de asistente), sin plantillas complejas documentadas.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma del repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo de pensamiento (thinking mode).
- No se documentan capacidades especiales de codigo o matematicas mas alla de las heredadas del modelo base, sin evaluaciones que lo confirmen.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo acepta un formato de chat simple con lineas de rol y puede gestionar conversaciones de varios turnos dentro de su ventana de 4096 tokens, lo que lo hace util para demos y pruebas de concepto donde el coste de almacenamiento importa.
- Despliegue en entornos con memoria muy limitada: con un checkpoint de unos 4 GB en ternario, es viable ejecutarlo en hardware modesto comparado con el modelo base de 120.000 millones de parametros, siempre que el runtime soporte el formato ternario empaquetado.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para estudiar el impacto de pesos ternarios y de planos de digitos adicionales en la calidad de generacion, comparando contra Hodge-5 y Hodge-5.1.
- Generacion de texto offline y por lotes: al no requerir infraestructura de GPU de gran escala, puede emplearse en pipelines de generacion de contenido en ingles donde la latencia no sea critica.
- Experimentacion con arquitecturas MoE comprimidas: el grafico de expertos cuaternario y los expertos locales permiten estudiar el comportamiento de mezclas de expertos bajo cuantizacion agresiva.
- Educacion y divulgacion tecnica: el modelo y su documentacion sirven para ilustrar como se disena un checkpoint ternario, como se empaquetan las escalas y que implicaciones tiene para el runtime.
- Evaluacion de robustez de runtimes: al requerir un runtime especifico (`gptrun`) y una semantica concreta de compuerta y residuales, es util para validar implementaciones de inferencia personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ternario ocupa unos 4,06 GB, por lo que se puede cargar en GPUs con 6-8 GB de VRAM, asumiendo que el runtime mantiene los pesos empaquetados y las escalas en bfloat16.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 cubren el modelo con holgura. Para Hodge-5.1 (5,68 GB) se recomienda al menos 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, siempre que el runtime soporte el formato ternario empaquetado.
- Opciones de despliegue: el autor indica `gptrun` como runtime de referencia (`gptrun run --config hodge-5o.bnz.yaml`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al tratarse de un formato ternario propietario, es probable que estos frameworks no lo carguen sin una implementacion especifica.
- Latencia y throughput: no disponibles. La model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hodge-5o | no disponible | 4096 | Ternaria empaquetada | no disponible | Hugging Face (81 descargas) |
| Hodge-5 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Hodge-5.1 | no disponible | no disponible | Ternaria con planos de digitos | no disponible | Hugging Face |
| openai/gpt-oss-120b | 120.000 millones (aproximado) | no disponible en esta ficha | Original en precision completa | no disponible en esta ficha | Hugging Face |

La comparativa con modelos de la misma categoria (cuantizaciones ternarias de transformers abiertos) no esta disponible: no se han encontrado alternativas publicas documentadas con las que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial; es imprescindible contactar con el autor antes de utilizarlo en produccion.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- La ventana de contexto es de 4096 tokens, muy inferior a la de modelos actuales, lo que limita conversaciones largas y tareas de recuperacion de contexto.
- No hay benchmarks publicados: se desconoce la calidad real de generacion, el grado de degradacion frente al modelo base y el riesgo de alucinacion.
- La documentacion menciona que los residuales de clave en ciertas capas alteran a que tokens atiende el modelo; sin evaluacion, no se puede descartar un comportamiento anomalo en esas capas.
- El runtime de referencia es `gptrun`, un formato ternario propietario; la integracion con frameworks estandar no esta garantizada y puede requerir trabajo de ingenieria.
- La advertencia sobre el grafico de expertos cuaternario implica que una implementacion incorrecta de la compuerta produce salidas distintas a las previstas, lo que complica la reproducibilidad.
- Los sesgos conocidos no estan documentados; al derivar de un modelo base de gran escala, es probable que herede sesgos de su dataset original, pero no hay informacion al respecto.
- El modelo tiene muy poca traccion (81 descargas, 0 likes) y una unica version publicada, sin senales de mantenimiento o soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EncryptidSystems/hodge-5o
- Modelo base declarado: https://huggingface.co/openai/gpt-oss-120b
- Modelo previo del autor: https://huggingface.co/EncryptidSystems/Hodge-5
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
