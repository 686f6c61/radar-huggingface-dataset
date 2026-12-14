# Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario Morse-AI sobre los pesos base de Qwen. Se trata de una variante "uncensored" o "abliterated", es decir, una version en la que se ha intervenido sobre las capas de rechazo del modelo original para reducir las negativas a peticiones sensibles, manteniendo el resto de capacidades del modelo base. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B parametros totales y aproximadamente 3B activos por token, disenado para conversacion, razonamiento, tool calling y tareas agenticas.

La relevancia de esta publicacion radica en que ofrece los pesos en formato GGUF, lo que permite ejecutar un MoE de gran tamano en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio), algo que con pesos completos en safetensors requeriria mucha mas VRAM. El repositorio ocupa 59,4 GB y el recuento de parametros reportado por el Hub es de 55.518.065.792, cifra que no coincide con los 35B del nombre y que conviene tratar con cautela (posible agregacion de multiples archivos de cuantizacion o metadatos inconsistentes). El acceso esta restringido: requiere aceptar condiciones en Hugging Face.

La licencia declarada es Apache 2.0, lo que en principio permite uso comercial, aunque la naturaleza derivada y modificada del modelo (abliteration sobre un base) introduce incertidumbres que se detallan en la seccion de limitaciones. No se dispone de informacion publica sobre idiomas soportados, datos de entrenamiento ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del modelo base |
| Parametros totales | 35B (segun nombre); metadatos del Hub reportan 55.518.065.792 |
| Parametros activos | ~3B (segun nombre, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples variantes en el repo; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, segun los tags del repositorio, un Mixture of Experts con 35B parametros totales y aproximadamente 3B activos por token. Esta configuracion permite un coste computacional por token cercano al de un modelo denso de 3B, manteniendo la capacidad representacional de un modelo mucho mayor. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada (imagen y texto), aunque no se detalla la arquitectura del encoder visual ni la resolucion de imagen soportada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. La variante publicada por Morse-AI es una version "uncensored"/"abliterated": este tipo de intervencion suele consistir en la ablacion de direcciones de activacion asociadas al rechazo, aplicada tipicamente sobre capas medias del transformer, sin reentrenamiento completo. No se especifica la metodologia exacta ni el grado de modificacion aplicado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag "reasoning"; no se detalla si emplea etiquetas think).
- Tool calling y function calling, segun tags del repositorio.
- Capacidades agenticas y razonamiento multi-paso (tag "agentic").
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Modo "uncensored"/abliterated: menor tasa de rechazos ante peticiones sensibles.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el caracter abliterated lo hace util para probar defensas de sistemas, clasificadores de contenido y filtros en pipelines de moderacion, ya que genera respuestas que el modelo base rechazaria.
- Investigacion sobre alineacion: comparar el comportamiento del modelo abliterated frente al base permite estudiar que capacidades y sesgos se ven afectados por la ablacion de direcciones de rechazo.
- Despliegue local en estaciones de trabajo: al estar en GGUF y ser MoE con ~3B activos, puede ejecutarse en GPUs de consumo con cuantizaciones agresivas, sirviendo para prototipado offline sin dependencia de APIs.
- Asistentes conversacionales especializados: conversaciones multi-turno en dominios donde los rechazos del modelo base resultan obstructivos (ficcion, guiones, contenido adulto controlado), siempre con las salvaguardas externas adecuadas.
- Automatizacion agentica con tool calling: integracion en flujos que requieren llamadas a funciones y razonamiento multi-paso, ejecutados en infraestructura propia.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer y comentar informacion de capturas, diagramas o documentos escaneados en local.
- Generacion de datos sinteticos para entrenamiento: util para producir datasets diversos en dominios donde el filtrado excesivo del modelo base reduciria la variedad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~3B parametros activos, la inferencia en GGUF requiere cargar los pesos de las capas activadas por token; el repo completo ocupa 59,4 GB, de modo que las cuantizaciones de mayor calidad (Q8, Q6) no caben en GPUs de consumo. Con cuantizaciones de 4 bits el peso total ronda los 20-25 GB estimados (no confirmado), lo que situa el modelo en el rango de 24 GB de VRAM o descarga parcial a RAM.
- GPU recomendadas: A100 40/80 GB, H100 para las variantes de mayor precision; RTX 4090 (24 GB) para cuantizaciones 4-bit con posible offload; RTX 3090 como alternativa.
- GPU de consumo: viable en RTX 4090/3090 con cuantizaciones Q4 y contexto moderado; en GPUs de 12-16 GB requerira offload a RAM del sistema y penalizara la latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este tipo de modelo sin conversion.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 35B, pero depende de la cuantizacion, del ancho de banda de memoria y del offload.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF | 35B (MoE) | ~3B | no disponible | GGUF | Apache 2.0 | Abliterated, acceso restringido |
| Qwen/Qwen4-35B-A3B (base) | 35B (MoE) | ~3B | no disponible | safetensors | no disponible | Modelo original alineado |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | GGUF/safetensors | variable | Ecosistema comunitario |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina parcialmente los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o sexual sin filtros, lo que exige moderacion externa en cualquier despliegue publico.
- Riesgo elevado de alucinacion, comun en modelos de razonamiento y agravado por la falta de datos de evaluacion publicados.
- La discrepancia entre los 35B del nombre y los 55.518.065.792 parametros reportados por el Hub sugiere metadatos inconsistentes o agregacion de archivos; verificar antes de dimensionar hardware.
- Longitud de contexto e idiomas no documentados: no asumir soporte multilingue ni ventanas largas sin pruebas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas.
- Licencia Apache 2.0 declarada, pero la modificacion sobre el base y la falta de documentacion del proceso de abliteration generan incertidumbre sobre la trazabilidad y el cumplimiento en uso comercial.
- Solo 2 likes y ~4.200 descargas: comunidad pequena, sin garantias de mantenimiento ni soporte.
- El pipeline image-text-to-text en formato GGUF puede no estar soportado por todos los runners; verificar compatibilidad multimodal de llama.cpp para este modelo concreto.

## Enlaces

- Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
