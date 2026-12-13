# Elda-AI/memory-resoner

## Resumen

memory-resoner es un modelo encoder de la familia transformers desarrollado por Elda-AI, especializado en resolución de correferencia y memoria conversacional (ko_coref). Su tarea principal es la extracción de características orientada a detectar menciones, resolver anáforas y enlazar entidades dentro de conversaciones multi-turno, con el objetivo de mantener un estado de memoria coherente en asistentes conversacionales en tiempo real. Con 307.532.547 parámetros, se posiciona como un encoder de tamano medio, adecuado para inferencia de baja latencia en pipelines de producción.

El modelo se distribuye en formato safetensors bajo una licencia propia (elda-community-license-1.0) y con acceso restringido: es necesario aceptar las condiciones en Hugging Face para descargarlo. Los idiomas declarados en las etiquetas son coreano, inglés y japonés, aunque el campo de idiomas de la model card solo lista coreano. Su pipeline declarado es feature-extraction, lo que indica que no está pensado como modelo generativo, sino como componente de representación dentro de arquitecturas mayores.

Su relevancia actual radica en el auge de los agentes conversacionales con memoria persistente: resolver a qué entidad se refiere un pronombre o una elipsis a lo largo de varios turnos es un cuello de botella clásico en atención al cliente automatizada y asistentes personales. memory-resoner aborda específicamente ese problema con un encoder dedicado y optimizado para tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (custom_code, familia transformers) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano, inglés, japonés (según tags); coreano en el campo de idiomas de la model card |
| Licencia | elda-community-license-1.0 (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un encoder transformer con código personalizado (tag custom_code), lo que implica que requiere cargar módulos propios más allá de la implementación estándar de transformers. Está diseñado para la tarea ko_coref (resolución de correferencia en coreano) y para feature-extraction, es decir, produce representaciones vectoriales de menciones y contextos conversacionales en lugar de texto generado. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

Tampoco se dispone de información sobre innovaciones técnicas específicas como atención lineal, decodificación especulativa o mecanismos híbridos. Los tags indican capacidades de detección de menciones (mention-detection), resolución de anáforas (anaphora-resolution) y enlace de entidades (entity-linking), lo que sugiere que el modelo fue entrenado con objetivos multi-tarea sobre datos conversacionales. La orientación a "real-time" en los tags apunta a una optimización por latencia, coherente con un encoder de 307M de parámetros.

## Capacidades

- Extracción de características (feature-extraction) para representar menciones y contextos conversacionales.
- Resolución de correferencia (ko_coref): identificación de a qué entidad se refiere un pronombre o una mención elidida.
- Detección de menciones (mention-detection) dentro de turnos de conversación.
- Resolución de anáforas (anaphora-resolution) a lo largo de múltiples turnos.
- Enlace de entidades (entity-linking) entre menciones y entidades del estado de memoria.
- Soporte multilingüe declarado en tags: coreano, inglés y japonés.
- Orientación a memoria conversacional (conversational-memory) para asistentes multi-turno.
- Optimizado para tiempo real según los tags del repositorio.

## Casos de uso

- Atención al cliente automatizada: el modelo resuelve a qué pedido o producto se refiere el usuario cuando dice "ese pedido" o "lo mismo que antes", manteniendo la coherencia del diálogo a lo largo de varios turnos.
- Asistentes personales con memoria persistente: permite enlazar menciones del usuario ("mi jefe", "el proyecto de ayer") con entidades almacenadas en el estado de memoria del asistente, evitando repreguntas innecesarias.
- Sistemas de diálogo en coreano para mercado local: al estar especializado en ko_coref, cubre la resolución de correferencia en coreano, un idioma con elisión frecuente de sujeto que complica los pipelines genéricos.
- Enriquecimiento de transcripciones de reuniones: detecta menciones y las enlaza con participantes o proyectos, generando un grafo de entidades a partir de la conversación.
- Preprocesado para agentes multi-step: actúa como componente previo que normaliza referencias antes de que un LLM generativo reciba el contexto, reduciendo ambigüedades y alucinaciones por referencias no resueltas.
- Moderación y análisis de conversaciones: la detección de menciones y el enlace de entidades permiten rastrear de qué habla un usuario a lo largo de un hilo, útil en análisis de soporte y control de calidad.
- Integración en pipelines de tiempo real: su tamano de 307M parámetros y su orientación "real-time" lo hacen apto para servir como paso intermedio de baja latencia en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 307M parámetros en fp32 se requieren aproximadamente 1,2 GB solo para pesos, y en fp16 alrededor de 0,6 GB, más memoria para activaciones y contexto.
- GPU recomendadas: no disponible; por tamano, una GPU consumer de gama media (RTX 3060 o superior) debería ser suficiente en fp16, aunque no hay datos oficiales de latencia.
- Cabe en GPU consumer: previsiblemente sí, dado el tamano del modelo, aunque no se confirma en la información disponible.
- Opciones de despliegue: al usar custom_code y safetensors, la vía natural es transformers con carga de código remoto habilitada; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los encoders de resolución de correferencia suelen construirse sobre base BERT/RoBERTa multilingüe o sobre encoders específicos de dominio; no obstante, no se han facilitado nombres, parámetros ni resultados de benchmarks de alternativas concretas, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia elda-community-license-1.0: es una licencia propia; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que no equivale a Apache 2.0 ni MIT.
- Idiomas: aunque los tags mencionan coreano, inglés y japonés, el campo de idiomas de la model card solo lista coreano; el soporte real de inglés y japonés no está confirmado.
- No es un modelo generativo: su pipeline es feature-extraction, por lo que no produce texto y debe integrarse en una arquitectura mayor.
- Requiere custom_code: la carga exige habilitar código remoto en transformers, lo que implica revisar la procedencia y seguridad del código.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la validación en producción.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de enlaces de entidades incorrectos en conversaciones ambiguas o con menciones muy elípticas.
- Contexto máximo desconocido: no se ha publicado la longitud de contexto, dato crítico para planificar conversaciones largas.
- Sesgos: no se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elda-AI/memory-resoner
