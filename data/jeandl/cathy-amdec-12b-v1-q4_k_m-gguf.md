# Jeandl/Cathy-AMDEC-12B-v1-Q4_K_M-GGUF

## Resumen

Cathy-AMDEC-12B-v1 es un modelo de lenguaje de 12.247.782.400 parámetros (aproximadamente 12B) especializado en francés para asistencia a la **maintenance industrielle** y, en particular, para la elaboración de análisis **AMDEC** (Analyse des Modes de Défaillance, de leurs Effets et de leur Criticité), el equivalente francés del AMFE/análisis de modos de fallo y efectos. Lo desarrolla el autor `Jeandl` en el marco del proyecto upsie.dev, y esta ficha concreta corresponde a la distribución cuantizada en formato GGUF con cuantización `Q4_K_M`.

La relevancia del modelo es doble. Por un lado, es un modelo de dominio (mantenimiento industrial, fiabilidad) afinado para una tarea muy concreta: generar y estructurar tablas AMDEC a partir de la descripción de un componente o equipo. Por otro, se distribuye en GGUF para ejecución 100 % local en estación de trabajo (Windows, macOS, Linux) mediante LM Studio, Ollama o llama.cpp, lo que responde a un requisito habitual en entornos industriales: no enviar documentación técnica sensible a servicios en la nube.

La información pública disponible es limitada: la model card no detalla la arquitectura base, el dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks. Esta ficha se limita a los datos verificables del repositorio y de la model card, e indica explícitamente "no disponible" en todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 12B según recuento de parámetros; familia base no especificada) |
| Parametros totales | 12.247.782.400 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (~7,5 GB); no se listan otras cuantizaciones en el repo |
| Idiomas soportados | francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con LM Studio, Ollama y llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá del recuento de parámetros (12.247.782.400). No se indica si parte de un modelo base preentrenado, qué transformer utiliza, ni si incorpora innovaciones como atención lineal, decodificación especulativa o mezcla de expertos. Tampoco se documenta el proceso de entrenamiento: número de tokens, composición del corpus, uso de SFT, RLHF o DPO, ni el proceso de especialización en AMDEC.

Lo único verificable es el resultado de la especialización: un modelo orientado a generar análisis AMDEC estructurados en francés, con recomendación explícita del autor de usar temperaturas bajas (0,1-0,2) para obtener tablas coherentes y limitar extrapolaciones. La distribución se ofrece únicamente en GGUF `Q4_K_M`, cuantización de 4 bits con mezcla de tipos que el autor describe como el mejor compromiso precisión/velocidad.

## Capacidades

- Generación de texto en francés orientada a documentación técnica de mantenimiento industrial.
- Elaboración de análisis AMDEC: identificación de modos de fallo, efectos, causas, criticidad y planes de acción a partir de la descripción de un componente o equipo.
- Estructuración de respuestas en formato tabular (tablas AMDEC), según los ejemplos de uso de la model card.
- Ejecución 100 % local, sin dependencia de API externa, lo que permite trabajar con documentación técnica confidencial.
- Compatibilidad con LM Studio, Ollama y llama.cpp mediante el fichero GGUF.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: solo francés declarado; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Redacción de AMDEC de equipos industriales:** dado un componente (por ejemplo, una bomba centrífuga), el modelo genera un borrador de tabla AMDEC con modos de fallo, efectos y criticidad, que un ingeniero de mantenimiento revisa y valida antes de su aprobación.
- **Análisis de criticidad previo a planes de mantenimiento:** el modelo ayuda a priorizar modos de fallo por gravedad, ocurrencia y detectabilidad, sirviendo de punto de partida para definir planes de mantenimiento preventivo.
- **Documentación técnica en taller sin conexión:** al ejecutarse en local con LM Studio u Ollama, permite consultar y generar documentación AMDEC en entornos de planta con red restringida o requisitos de confidencialidad.
- **Formación de técnicos de mantenimiento:** se puede usar como asistente para explicar la metodología AMDEC y generar ejemplos didácticos sobre equipos concretos, siempre con validación docente.
- **Estandarización de informes de fiabilidad:** integrado en un flujo de trabajo interno, ayuda a homogeneizar la estructura de los análisis AMDEC entre distintos equipos o plantas.
- **Apoyo a auditorías y análisis de causas:** partiendo del historial de fallos de un equipo, el modelo puede proponer modos de fallo candidatos y efectos asociados para contrastar con el equipo de fiabilidad.
- **Prototipado de asistentes internos de mantenimiento:** al ser Apache 2.0 y GGUF, permite desplegar un asistente local de prueba en una estación de trabajo con 16 GB de RAM o GPU de 8 GB+ de VRAM sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el autor recomienda 16 GB de RAM o GPU con 8 GB+ de VRAM para el fichero `Q4_K_M` (~7,5 GB).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 8 GB o más de VRAM es suficiente según el autor (por ejemplo, gama RTX xx60/xx70 con 8 GB+).
- Cabe en GPU de consumo: sí, según los requisitos indicados por el autor (8 GB+ de VRAM).
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/Jeandl/Cathy-AMDEC-12B-v1-Q4_K_M-GGUF:Q4_K_M`) y llama.cpp (`llama-cli` con `--hf-repo` y `--hf-file`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de dominio (mantenimiento industrial / AMDEC en francés) en la documentación proporcionada. Como referencia de categoría (modelos ~12B en GGUF Q4_K_M ejecutables en local), se indica la comparación genérica, sin datos de rendimiento verificados:

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Cathy-AMDEC-12B-v1 | ~12B | no disponible | Apache 2.0 | GGUF Q4_K_M | AMDEC / mantenimiento industrial (fr) |
| Alternativas generalistas ~12B | ~12B | no disponible | variable | GGUF | propósito general |
| Modelos de dominio industrial | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas de rendimiento entre Cathy-AMDEC-12B-v1 y otros modelos en la información disponible.

## Limitaciones y advertencias

- **Validación humana obligatoria:** el propio autor advierte de que los modos de fallo, criticidades y planes de acción generados deben ser verificados por un técnico o ingeniero de mantenimiento cualificado antes de su aplicación en campo.
- **Riesgo de alucinación:** en una tarea técnica como el AMDEC, el modelo puede extrapolar modos de fallo o criticidades no justificadas; el autor recomienda temperaturas de 0,1-0,2 para limitarlo, pero no lo elimina.
- **Idioma:** solo se declara francés; no hay evidencia de calidad en castellano u otros idiomas.
- **Contexto:** se desconoce la longitud de contexto, lo que impide garantizar el procesamiento de documentación técnica extensa en una sola pasada.
- **Información de entrenamiento ausente:** sin datos sobre el corpus, no es posible evaluar sesgos de dominio ni la cobertura de sectores industriales concretos.
- **Licencia:** Apache 2.0 permite uso comercial, pero la ausencia de garantías y la necesidad de validación técnica recaen sobre el integrador.
- **Cuantización única:** solo se distribuye `Q4_K_M`; no hay versiones de mayor precisión (por ejemplo, Q8 o FP16) en el repositorio para casos que requieran máxima fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jeandl/Cathy-AMDEC-12B-v1-Q4_K_M-GGUF
- Proyecto upsie.dev: https://upsie.dev
