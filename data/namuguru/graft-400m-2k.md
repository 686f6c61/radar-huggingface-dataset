# namuguru/graft-400m-2k

## Resumen

Graft-400m-2k es un artefacto de interpretabilidad publicado por el usuario namuguru en Hugging Face, no un modelo generativo al uso. Los tags del repositorio lo identifican como un crosscoder y un sparse autoencoder (SAE) orientado al análisis de dinámicas de entrenamiento, lo que lo sitúa en la familia de herramientas para descomponer activaciones internas de redes neuronales en características interpretables. El sufijo "400m" sugiere un tamaño de 400 millones de parámetros del modelo subyacente analizado, y "2k" apunta a un diccionario de 2048 características o latentes, aunque estos extremos no están confirmados en la información disponible.

El repositorio ocupa 0,6 GB y está marcado como de acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo. No se especifica licencia concreta más allá de "other", ni idiomas soportados, ni pipeline. Dado que un crosscoder no es un modelo de lenguaje desplegable, su relevancia está en la investigación de mecanismos internos: permite estudiar cómo evolucionan las representaciones durante el entrenamiento y comparar características entre checkpoints o entre capas.

La información pública disponible es mínima: cero descargas, cero likes y ausencia de model card detallada. Cualquier uso en producción requeriría primero solicitar acceso y revisar los términos, que no se reproducen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder / sparse autoencoder (según tags del repositorio) |
| Parametros totales | no disponible (el sufijo "400m" sugiere 400 millones en el modelo analizado, no confirmado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

Según los tags, se trata de un crosscoder, una variante de sparse autoencoder diseñada para entrenar simultáneamente sobre activaciones de varios modelos o checkpoints y alinear sus características en un espacio latente común. Este tipo de arquitectura se usa habitualmente para comparar representaciones entre distintas fases de entrenamiento o entre modelos emparentados, identificando qué características son estables y cuáles emergen o desaparecen. El tag "training-dynamics" refuerza esa lectura: el artefacto estaría pensado para analizar la evolución de las representaciones a lo largo del entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset (el tag apunta a `namuguru/canopy-crosscoder`), el uso de RLHF/DPO ni innovaciones técnicas concretas. El tamaño del repositorio (0,6 GB) es coherente con un diccionario de SAE de escala media, pero no permite inferir la configuración exacta de latentes ni la dimensionalidad de las activaciones analizadas.

## Capacidades

- Análisis de interpretabilidad: descomposición de activaciones en características dispersas mediante un crosscoder.
- Comparación entre checkpoints o modelos: el diseño crosscoder permite alinear características entre distintas fases de entrenamiento.
- Estudio de dinámicas de entrenamiento: seguimiento de la emergencia y desaparición de características a lo largo del entrenamiento.
- No es un modelo generativo: no produce texto, código ni respuestas.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: cargar el crosscoder junto con las activaciones del modelo analizado para identificar características monosemánticas y estudiar su correlación con comportamientos observados.
- Análisis de dinámicas de entrenamiento: comparar las características extraídas en distintos checkpoints para detectar en qué punto del entrenamiento emerge una capacidad concreta.
- Auditoría de representaciones: inspeccionar si el modelo subyacente codifica conceptos sensibles (sesgos, toxicidad) en direcciones latentes identificables, como paso previo a técnicas de mitigación.
- Comparación entre modelos emparentados: usar el espacio latente compartido del crosscoder para medir cuánto se solapan las representaciones de dos modelos de la misma familia.
- Docencia y divulgación: ilustrar con un artefacto real y de tamaño manejable cómo funciona un sparse autoencoder aplicado a modelos de lenguaje.
- Base para experimentos de steering: identificar direcciones latentes que puedan usarse después para intervenir sobre activaciones y modular el comportamiento del modelo analizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; un repositorio de 0,6 GB cabe holgadamente en cualquier GPU consumer con 8 GB o más, siempre que se cargue en float16 o float32 junto con las activaciones del modelo analizado.
- GPU recomendadas: para el crosscoder en sí, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es suficiente; para extraer activaciones del modelo subyacente de 400M, basta una GPU con 8-16 GB.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: no es un modelo servible con vLLM, TGI u Ollama; se usaría mediante scripts de PyTorch y, si los pesos estuvieran en safetensors, con `safetensors` o `transformers` como contenedor.
- Latencia y throughput: no aplica (no es un modelo de inferencia generativa); el coste computacional está en la extracción de activaciones y en el entrenamiento o aplicación del diccionario.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| namuguru/graft-400m-2k | Crosscoder / SAE | no disponible | no disponible | other | Restringido (gated) |
| SAEs públicos de Gemma Scope (Google DeepMind) | Sparse autoencoders | Múltiples escalas | no aplica | Gemma Terms | Abierto |
| SAEs de Llama Scope (públicos) | Sparse autoencoders | Múltiples escalas | no aplica | Llama license | Abierto |
| Crosscoders de Anthropic (investigación) | Crosscoder | no disponible | no aplica | No publicada como pesos | No disponible como artefacto |

La comparación es aproximada: los SAE públicos de Gemma Scope y Llama Scope están documentados y son descargables sin gating, mientras que graft-400m-2k carece de model card detallada y exige aceptar condiciones. No se dispone de métricas de reconstrucción ni de sparsity para comparar calidad.

## Limitaciones y advertencias

- Información insuficiente: no hay model card, ni descripción de hiperparámetros, ni métricas de reconstrucción o dispersión, lo que impide evaluar su calidad técnica.
- Acceso restringido: requiere aceptar condiciones en Hugging Face; los términos concretos no se detallan en la información disponible.
- Licencia "other": sin texto de licencia visible, el uso comercial es incierto y debe consultarse antes de cualquier despliegue.
- No es un modelo de lenguaje: no puede usarse para generación, chat, código ni tareas de NLP; confundirlo con un LLM llevaría a errores de integración.
- Riesgo de conclusiones erróneas: un SAE o crosscoder mal entrenado puede producir características poco interpretables; sin métricas publicadas no hay forma de verificar la fidelidad de la descomposición.
- Cero adopción visible (0 descargas, 0 likes): no hay evidencia de uso por terceros ni de validación independiente.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-400m-2k
- Dataset asociado (según tag): https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
