# m123yt/Attestor-4.4-GGUF

## Resumen

Attestor 4.4 es un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3B) especializado en ciberseguridad, obtenido mediante fine-tuning del modelo Qwen2.5-Coder-3B-Instruct de Alibaba. Lo desarrolla el usuario m123yt y se distribuye exclusivamente en formato GGUF cuantizado, pensado para su ejecución local en hardware modesto. Su propuesta de valor es ofrecer un asistente orientado a análisis de seguridad, revisión de código y detección de vulnerabilidades con un consumo de recursos muy bajo.

El modelo parte de la arquitectura transformer densa de Qwen2.5-Coder-3B-Instruct, con una longitud de contexto heredada del modelo base (no confirmada en la información disponible para esta variante). El entrenamiento se realizó con QLoRA por etapas sobre 163.000 filas de datos de seguridad y conocimiento general, más 9.389 filas de escenarios de red team, y se aplicó un post-procesado de "abliteration" con ortogonalización IDK para reducir los rechazos rígidos.

Es relevante ahora por dos motivos: por un lado, la creciente demanda de modelos pequeños y desplegables en local para tareas de seguridad ofensiva y defensiva; por otro, las advertencias del propio autor sobre el funcionamiento limitado de la abliteración y la recomendación de usar variantes de 4B. La licencia Apache 2.0 facilita su uso comercial, aunque la model card contiene lenguaje informal y comentarios que conviene tratar con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,3 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-Coder-3B-Instruct: un transformer denso decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos SSM. El fine-tuning se realizó con QLoRA en 11 etapas de 15.000 filas cada una, sobre un total de 163.000 filas que combinan análisis de seguridad, revisión de código, detección de vulnerabilidades y conocimiento general. A ello se suman 9.389 filas de entrenamiento específico de red team con escenarios de seguridad.

Como innovación destacable, la model card menciona un post-procesado de "abliteration" con ortogonalización IDK, cuyo objetivo es eliminar los rechazos duros del modelo preservando la incertidumbre genuina. El propio autor reconoce en una edición posterior de la model card que este proceso no funcionó como esperaba en esta variante de 3B. No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales. La plantilla de chat es ChatML, con las etiquetas `im_start` e `im_end`, igual que el modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen2.5-Coder.
- Generación y revisión de código, con énfasis en código relacionado con seguridad.
- Análisis de seguridad: revisión de código en busca de vulnerabilidades, evaluación de riesgos y educación en seguridad.
- Escenarios de red team: el entrenamiento incluye 9.389 filas específicas de este dominio.
- Conversación multi-turno mediante plantilla ChatML.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Revisión de código en busca de vulnerabilidades: el modelo puede analizar fragmentos de código y señalar patrones inseguros, aprovechando su entrenamiento en detección de vulnerabilidades y su base Coder.
- Educación en seguridad: sirve como asistente para explicar conceptos de ciberseguridad y escenarios de ataque y defensa en entornos controlados, dado su entrenamiento específico en la materia.
- Análisis de configuraciones y scripts: puede revisar ficheros de configuración, scripts de despliegue o manifiestos en busca de malas prácticas de seguridad.
- Asistente local de bajo consumo: con la cuantización Q4_K_M (1,8 GB) puede ejecutarse en GPUs de 4 GB de VRAM o en CPU, lo que lo hace adecuado para estaciones de trabajo sin acelerador dedicado.
- Prototipado de herramientas de seguridad: su compatibilidad con Ollama y el formato GGUF permiten integrarlo rápidamente en scripts y pipelines internos de análisis.
- Formación de equipos de red team: el entrenamiento específico en escenarios de seguridad permite usarlo como apoyo en ejercicios de simulación, siempre en entornos autorizados.
- Generación de documentación técnica de seguridad: puede redactar informes y resúmenes de hallazgos a partir de análisis previos, en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q8_0 unos 3,1 GB; Q5_K_M unos 2,1 GB; Q4_K_M unos 1,8 GB; Q3_K_M unos 1,5 GB; Q2_K unos 1,2 GB (tamaños de fichero indicados por el autor; la VRAM real requiere margen adicional para el contexto).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque para un modelo de 3B el hardware profesional es sobredimensionado.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también puede ejecutarse en CPU con Q8_0.
- Opciones de despliegue: Ollama (comando `ollama run m123yt/attestor-44`), llama.cpp y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Attestor 4.4 | 3,09B | no disponible | Ciberseguridad y código | Apache 2.0 | GGUF |
| Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 tokens (modelo base) | Código general | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens (modelo base) | Propósito general | Apache 2.0 | safetensors, GGUF |

La comparación con el modelo base es la más directa: Attestor 4.4 hereda su arquitectura y añade especialización en seguridad a costa de posibles regresiones en capacidades generales. No se dispone de datos de benchmarks que permitan cuantificar esa diferencia. Frente a alternativas especializadas en seguridad de mayor tamaño, la ventaja principal es el reducido coste de despliegue.

## Limitaciones y advertencias

- El propio autor reconoce que la abliteración no funcionó como esperaba y recomienda usar variantes de 4B en su lugar; la calidad de esta versión de 3B es, por tanto, cuestionable según su creador.
- La model card contiene lenguaje soez y comentarios informales que no deben tomarse como instrucciones ni como garantía de calidad.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en tareas de análisis de seguridad donde la precisión es crítica.
- Idiomas soportados limitados al inglés; no se garantiza un rendimiento aceptable en castellano.
- Longitud de contexto no documentada para esta variante; conviene verificar el comportamiento con contextos largos antes de usarla en producción.
- La eliminación de rechazos mediante abliteración puede aumentar el riesgo de generar contenido peligroso; su uso debe limitarse a entornos autorizados y con supervisión.
- Aunque la licencia es Apache 2.0, el uso en producción requiere validación propia: no hay benchmarks publicados que respalden el rendimiento.
- El modelo está cuantizado únicamente en GGUF; no se ofrecen pesos en safetensors para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/m123yt/Attestor-4.4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
