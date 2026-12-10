# chemlex/lit2lab-reactivity-model

## Resumen

lit2lab-reactivity-model es un modelo de lenguaje publicado por chemlex en Hugging Face, aparentemente orientado a la prediccion de reactividad quimica dentro de un flujo de trabajo denominado "lit2lab" (de literatura a laboratorio). El repositorio contiene pesos en formato safetensors con un total de 8.030.261.248 parametros (aproximadamente 8 mil millones), lo que lo situa en la categoria de modelos de escala media, y la etiqueta `llama` sugiere una arquitectura basada en transformer tipo Llama.

La model card publicada es practicamente vacia: solo declara la licencia BSD-3-Clause y no aporta informacion sobre arquitectura detallada, datos de entrenamiento, contexto, idiomas ni capacidades. El repositorio ocupa 16,1 GB, coherente con pesos en precision de 16 bits para un modelo de 8B. El modelo acumula 10 descargas y ninguna interaccion social, lo que indica una publicacion muy reciente (creado el 3 de noviembre de 2026 y actualizado el 4 de noviembre de 2026) y sin validacion comunitaria.

Por tanto, esta ficha debe leerse con cautela: los datos tecnicos disponibles son minimos y la mayor parte de las especificaciones habituales (contexto, cuantizaciones, benchmarks, idiomas) no estan documentadas por el autor. Se recomienda tratar cualquier uso en produccion como experimental hasta que exista documentacion adicional o evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (inferida de la etiqueta `llama`; no confirmada en la model card) |
| Parametros totales | 8.030.261.248 (aprox. 8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La unica informacion estructural disponible es la etiqueta `llama` del repositorio y el recuento de parametros en safetensors (8.030.261.248). Esto es consistente con un transformer decoder-only de aproximadamente 8 mil millones de parametros, probablemente derivado o inspirado en la familia Llama, pero el autor no documenta la configuracion de capas, dimensiones ocultas, numero de cabezas de atencion ni el mecanismo de atencion empleado.

No se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion, proporcion de datos quimicos frente a texto general), ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. El nombre del modelo sugiere un ajuste orientado a tareas de reactividad quimica y a la conversion de literatura cientifica en experimentos de laboratorio, pero esta hipotesis no esta respaldada por ninguna seccion de la model card.

## Capacidades

- Generacion de texto autoregresiva, asumiendo el comportamiento estandar de un transformer decoder-only tipo Llama.
- Posible especializacion en prediccion de reactividad quimica y extraccion de informacion desde literatura cientifica, a juzgar por el nombre del modelo; no documentado por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Extraccion estructurada de datos de reacciones quimicas: dado el nombre del modelo, se podria emplear para convertir descripciones en texto de articulos en esquemas de reactivos, condiciones y productos, aunque sin documentacion del autor ni evaluacion publica esta aplicacion es especulativa.
- Asistente de laboratorio en prototipos internos: integrado en un pipeline de investigacion para sugerir condiciones de reaccion a partir de literatura previa, siempre con validacion humana dado el riesgo de alucinacion en dominios cientificos.
- Clasificacion de reactividad en lotes: procesar grandes volumenes de resumenes o patentes para etiquetar tipos de reaccion, aprovechando el tamano de 8B que permite desplegarlo en una sola GPU de 24 GB en cuantizacion de 8 bits.
- Generacion aumentada por recuperacion (RAG) sobre corpus quimicos: conectar el modelo a una base vectorial de articulos para responder preguntas con citas, aunque la longitud de contexto no documentada obliga a verificar empiricamente el limite real.
- Fine-tuning adicional sobre datos propios de laboratorio: al ser un modelo de 8B con licencia permisiva BSD-3-Clause, es un candidato razonable para ajuste con LoRA en un unico nodo con GPUs consumer de gama alta.
- Evaluacion comparativa interna: usar el modelo como linea base en experimentos de extraccion de informacion cientifica frente a modelos generalistas, dado su bajo coste de inferencia y su licencia sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB para pesos; en 4 bits, aproximadamente 4-5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB o H100 para despliegue en precision completa con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 o RTX 4080 para cuantizacion de 8 bits.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en FP16 y en tarjetas de 12-16 GB con cuantizacion, siempre que se generen los pesos cuantizados a partir de los safetensors originales.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables tras convertir los pesos a los formatos correspondientes; el repositorio solo incluye safetensors.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, la longitud de contexto y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| chemlex/lit2lab-reactivity-model | 8,03B | no disponible | BSD-3-Clause | Hugging Face, safetensors |
| Meta Llama 3.1 8B | 8,03B | 128K (documentado por Meta) | Llama 3.1 Community License | Hugging Face, amplio ecosistema |
| Mistral 7B | 7,24B | 32K (documentado por Mistral) | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen2.5 7B | 7,62B | 128K (documentado por Alibaba) | Apache 2.0 (mayoria de variantes) | Hugging Face, amplio ecosistema |

La comparativa se limita a parametros y licencia: no hay datos de rendimiento del modelo de chemlex que permitan contrastar calidad. Frente a las alternativas, su principal ventaja es la licencia BSD-3-Clause, mas permisiva que la de Llama 3.1, y su principal desventaja es la ausencia total de documentacion y de evaluacion publica.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, contexto, idiomas ni evaluaciones, lo que impide verificar afirmaciones sobre su especializacion quimica.
- Riesgo elevado de alucinacion en dominios cientificos: sin benchmarks ni validacion, cualquier sugerencia de reactividad debe verificarse experimentalmente.
- Sesgos desconocidos: al no documentarse el corpus, no es posible evaluar sesgos linguisticos, geograficos o de dominio.
- Limitaciones de contexto e idioma no disponibles: no se puede garantizar el comportamiento en castellano ni en textos cientificos largos.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion, pero no incluye garantias ni clausulas de patentes explicitas; conviene revisar implicaciones legales en un contexto industrial.
- Sin versiones cuantizadas oficiales ni integracion en frameworks: el despliegue requiere conversion manual de los safetensors.
- Modelo sin traccion comunitaria (10 descargas, 0 likes): no hay evidencia de uso en produccion ni de reportes de calidad.
- Fecha de creacion futura en los metadatos (noviembre de 2026): conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/chemlex/lit2lab-reactivity-model
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
