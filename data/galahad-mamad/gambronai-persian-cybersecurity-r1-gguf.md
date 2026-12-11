# galahad-mamad/GambronAI-Persian-Cybersecurity-r1-GGUF

## Resumen

GambronAI-Persian-Cybersecurity-r1-GGUF es una cuantizacion en formato GGUF del modelo base galahad-mamad/GambronAI-Persian-Cybersecurity-r1, un modelo afinado para tareas de ciberseguridad en lengua persa. El autor del repositorio, galahad-mamad, ha convertido los pesos originales en safetensors a F16 y posteriormente los ha cuantizado con llama.cpp (build 12366, commit 31953bcf7) mediante el espacio BYOGGUF, con el objetivo de facilitar la inferencia local en hardware de consumo.

El modelo cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), lo que lo situa en la categoria de modelos de ~7B, un tamano habitual para despliegues en GPU de gama alta de consumo. La unica cuantizacion publicada hasta la fecha es Q4_K_M, con un peso de 4,36 GB, lo que permite ejecutarlo en tarjetas graficas con 8 GB de VRAM o incluso en CPU mediante llama.cpp.

La relevancia de esta ficha radica en que el modelo esta especializado en un dominio concreto (ciberseguridad) y en un idioma concreto (persa), un nicho poco cubierto por los modelos generalistas. Sin embargo, la informacion publicada es muy escasa: la model card del repositorio GGUF remite a la model card original para detalles sobre el modelo, y no se han publicado benchmarks, idiomas soportados ni detalles de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del modelo base; presumiblemente transformer, sin confirmar) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (el nombre sugiere persa, sin confirmar en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. El repositorio GGUF unicamente documenta el proceso de conversion y cuantizacion: los pesos originales en safetensors se convirtieron a F16 y se cuantizaron con llama.cpp 1.0.0-dev (build 12366, commit 31953bcf7) en el espacio BYOGGUF. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

El sufijo "r1" en el nombre del modelo sugiere una posible inspiracion en el paradigma de razonamiento de DeepSeek-R1, aunque no hay confirmacion en la informacion disponible. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Para cualquier detalle sobre el entrenamiento y la arquitectura, la model card remite explicitamente al repositorio del modelo base.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" en el repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Especializacion en ciberseguridad: el nombre del modelo sugiere un afinado para tareas de seguridad informatica, aunque no se detallan las capacidades concretas.
- Soporte de lengua persa: el nombre indica especializacion en persa, si bien la model card no confirma los idiomas soportados.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible (el sufijo "r1" podria implicar etiquetas think, pero no se confirma).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Analisis de alertas de seguridad en persa: el modelo puede procesar y resumir informes de incidentes redactados en persa, ayudando a analistas SOC a priorizar alertas en entornos donde el idioma local es el persa.
- Asistencia en respuesta a incidentes: dado su enfoque en ciberseguridad, puede emplearse para generar borradores de guias de contencion y erradicacion adaptadas al contexto linguistico del equipo.
- Formacion y concienciacion: generacion de material educativo sobre buenas practicas de seguridad en persa, aprovechando su especializacion de dominio.
- Triaje de correos de phishing: clasificacion y explicacion de indicadores de compromiso en mensajes sospechosos, con salida en persa para usuarios finales.
- Despliegue local en estaciones de trabajo: gracias a la cuantizacion Q4_K_M (4,36 GB), puede ejecutarse con llama.cpp en equipos sin GPU dedicada o con GPU de 8 GB, util para entornos aislados de analisis forense.
- Chatbot interno de consultas de seguridad: integrado mediante llama-server, puede servir como asistente conversacional para equipos de TI que necesiten respuestas rapidas sobre politicas y procedimientos en persa.
- Prototipado rapido en el espacio BYOGGUF: el autor indica que puede probarse directamente en dicho Space sobre hardware Blackwell, lo que facilita evaluaciones sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M (archivo de 4,36 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server con `-hf galahad-mamad/GambronAI-Persian-Cybersecurity-r1-GGUF:Q4_K_M`), Ollama (previa importacion del GGUF), y el espacio BYOGGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (ciberseguridad en persa) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion muy limitada: la model card del repositorio GGUF no documenta arquitectura, contexto, idiomas ni datos de entrenamiento; se remite al modelo base.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente critico en un dominio como la ciberseguridad donde un consejo erroneo puede tener consecuencias graves.
- Sesgos desconocidos: no se ha publicado informacion sobre sesgos del modelo base ni del proceso de afinado.
- Cobertura idiomatica incierta: aunque el nombre sugiere persa, no se confirma el nivel de competencia en otros idiomas.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de los datos de entrenamiento originales.
- Unica cuantizacion disponible: solo existe Q4_K_M, lo que limita el ajuste fino entre calidad y recursos; no hay versiones Q8_0, Q5_K_M ni F16 publicadas en este repositorio.
- Sin benchmarks: no es posible evaluar su rendimiento frente a alternativas sin pruebas propias.
- Uso dual: un modelo especializado en ciberseguridad puede emplearse tanto para defensa como para fines ofensivos; conviene establecer controles de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/galahad-mamad/GambronAI-Persian-Cybersecurity-r1-GGUF
- Modelo base: https://huggingface.co/galahad-mamad/GambronAI-Persian-Cybersecurity-r1
- Espacio BYOGGUF: https://huggingface.co/spaces/juiceb0xc0de/BYOGGUF
- Archivo Q4_K_M: https://huggingface.co/galahad-mamad/GambronAI-Persian-Cybersecurity-r1-GGUF/blob/main/GambronAI-Persian-Cybersecurity-r1-Q4_K_M.gguf
