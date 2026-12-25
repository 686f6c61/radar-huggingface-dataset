# EvaryxTechnologies/Evaryx-Cyber-X-GGUF

## Resumen
Evaryx-Cyber-X-GGUF es la version cuantizada en formato GGUF del modelo Evaryx-Cyber-X, un modelo afinado por EvaryxTechnologies y orientado al ambito de la ciberseguridad. Se deriva de la arquitectura Qwen2, segun las etiquetas del repositorio, y cuenta con 7.615.616.512 parametros en sus pesos completos, lo que lo situa en la categoria de modelos de aproximadamente 7.600 millones de parametros.

El modelo se distribuye como un unico archivo GGUF con cuantizacion Q4_K_M, pensado para ejecutarse con llama.cpp y llama-cpp, lo que facilita su despliegue en entornos locales y con recursos limitados. El proceso de ajuste fino y conversion a GGUF se realizo con Unsloth, una herramienta que acelera el entrenamiento y la cuantizacion de modelos.

Su relevancia actual radica en que ofrece una alternativa especializada en ciberseguridad ejecutable en hardware de consumo, aunque la informacion publicada sobre el modelo es muy escasa: no se detallan datos de entrenamiento, licencia, idiomas ni resultados de benchmarks. El repositorio acumula 146 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer, segun etiquetas del repositorio) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Qwen2, una familia de transformers densos de tipo decoder-only. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni la longitud de contexto nativa, por lo que no es posible confirmar estos parametros.

Segun la model card, el modelo fue afinado y convertido a GGUF con Unsloth, lo que indica un proceso de fine-tuning sobre el modelo base EvaryxTechnologies/Evaryx-Cyber-X. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La etiqueta "cybersecurity" sugiere que el ajuste fino se oriento a tareas de seguridad informatica, pero no hay documentacion que lo detalle.

## Capacidades
- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Especializacion declarada en ciberseguridad, segun la etiqueta "cybersecurity".
- Compatible con llama.cpp y llama-cpp, con soporte de plantilla via el flag `--jinja`.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues no disponibles.

## Casos de uso
- Asistente de analisis de seguridad: el modelo puede emplearse para responder consultas tecnicas sobre vulnerabilidades, configuracion de sistemas o interpretacion de alertas, aprovechando su ajuste fino orientado a ciberseguridad.
- Generacion de documentacion de seguridad: redaccion de informes, politicas y procedimientos en un entorno local con llama.cpp, sin depender de servicios en la nube.
- Formacion y concienciacion: simulacion de conversaciones sobre buenas practicas de seguridad para equipos internos, ejecutando el modelo en hardware de consumo.
- Apoyo en tareas de triaje: clasificacion y resumen de descripciones de incidentes o tickets de seguridad, siempre con supervision humana dada la ausencia de benchmarks publicados.
- Prototipado de herramientas locales: integracion en scripts o pipelines mediante llama-cpp para experimentar con asistentes especializados sin coste de API.
- Evaluacion comparativa interna: uso como base para probar tecnicas de cuantizacion o fine-tuning adicional en el ambito de seguridad, dado su formato GGUF y su tamano manejable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 4,7 GB (tamano del repositorio), por lo que se necesita del orden de 5 a 6 GB de VRAM para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores.
- Cabe en GPU consumer: si, en modelos con al menos 8 GB de VRAM para la cuantizacion Q4_K_M, y en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp y llama-cpp (segun la model card), con `llama-cli -hf EvaryxTechnologies/Evaryx-Cyber-X-GGUF --jinja`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Evaryx-Cyber-X-GGUF | 7.615.616.512 | no disponible | no disponible | GGUF (Q4_K_M) | Especializado en ciberseguridad, ajustado con Unsloth |
| Qwen2-7B | ~7.600 millones | no disponible en esta ficha | no disponible | safetensors, GGUF | Modelo base de la misma familia arquitectonica |
| Evaryx-Cyber-X | no disponible | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva esta version |

No se dispone de datos de rendimiento comparativos publicados para realizar una comparativa cuantitativa.

## Limitaciones y advertencias
- La licencia no esta disponible, por lo que no se puede confirmar si se permite el uso comercial; es imprescindible verificar los terminos antes de desplegarlo en produccion.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de ciberseguridad no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en un dominio sensible como la seguridad, cualquier recomendacion debe validarse con fuentes y profesionales.
- No se documentan sesgos conocidos ni la composicion del dataset de entrenamiento.
- No se especifica la longitud de contexto ni los idiomas soportados.
- El modelo tiene un numero reducido de descargas y likes, lo que indica poca validacion por parte de la comunidad.
- Solo se ofrece una cuantizacion (Q4_K_M), lo que limita el equilibrio entre calidad y recursos segun el hardware disponible.

## Enlaces
- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X-GGUF
- Modelo base: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X
- Unsloth (herramienta de ajuste fino y conversion): https://github.com/unslothai/unsloth
