# Aneurologic/aneuro-juri-1b-preview

## Resumen

Aneuro Juri 1B (preview) es un modelo de decisión desarrollado por Aneurologic, construido sobre el encoder ModernBERT de 1.030 millones de parámetros `cross-encoder/ettin-reranker-1b-v1`. No genera texto: recibe un contexto y una o varias preguntas (de tipo sí/no o de elección entre opciones) y devuelve probabilidades calibradas en un único forward pass. Resuelve el problema de convertir un LLM generativo en un clasificador de decisiones fiable para enrutamiento, selección de herramientas y evaluación de políticas, sin coste de decodificación autoregresiva.

Es relevante porque ofrece probabilidades calibradas por defecto para tareas nuevas mediante un escalado de temperatura por tipo de pregunta, ajustado sobre familias de tareas no vistas en entrenamiento (el error de calibración baja de 0,14 a 0,02 en familias retenidas). La versión v1.1 (20 de noviembre de 2026) sustituye los pesos y eleva el Decision Index público de 31,89 a 34,23, además de incorporar una ruta rápida con CUDA graphs.

El modelo se distribuye con licencia Apache-2.0, lo que permite uso comercial y no comercial, y está pensado para servidores y GPU: aproximadamente 21 ms por pregunta en una NVIDIA GH200 y unos 440 ms en la GPU de un portátil M1 de 2020. Es un preview, el primero público del autor, y no lidera ningún ranking: los números medidos, incluidas las áreas donde flaquea, están documentados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), basado en `cross-encoder/ettin-reranker-1b-v1` |
| Parámetros totales | 1.031.274.497 (1,03 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en entrenamiento; entradas más largas no probadas |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte del reranker `cross-encoder/ettin-reranker-1b-v1`, de arquitectura ModernBERT y 1,03 B de parámetros, a su vez derivado de `jhu-clsp/ettin-encoder-1b` (MIT). Sobre esa base se realizó un fine-tuning de dos épocas (33.450 pasos) con aproximadamente 609.000 registros de decisión, secuencias de hasta 2.048 tokens y una función objetivo que combina entropía cruzada con el término Brier, lo que favorece probabilidades bien calibradas además de la precisión.

Los datos de entrenamiento provienen de cuatro familias: tareas de decisión tipadas de conjuntos públicos (recopiladas por tasksource), datos de decisión generados por el propio autor, datasets de uso de herramientas convertidos a formato de decisión y decisiones al estilo When2Call (llamar, preguntar o rechazar). Cada registro se filtró por solapamiento de contenido contra la suite de evaluación y los registros marcados se eliminaron. La innovación técnica principal es la calibración por defecto para tareas nuevas: una temperatura por tipo de pregunta ajustada sobre familias no vistas y validada con partición cruzada, que no altera el ranking de opciones. La v1.1 añade además una ruta rápida con CUDA graphs para tamaños de entrada de hasta 8 preguntas, 512 tokens y 32 opciones por llamada.

## Capacidades

- Clasificación de decisiones sí/no con probabilidad calibrada de la respuesta afirmativa.
- Elección entre múltiples opciones (dos o más) devolviendo la opción ganadora y la distribución de probabilidades.
- Procesamiento por lotes: todas las preguntas de una llamada se ejecutan en un único forward pass, aunque cada pregunta se puntúa como secuencia independiente (contexto más pregunta).
- Soporte de contexto como cadena o diccionario plano, renderizado como líneas `clave: valor`.
- Decisiones de uso de herramientas: determinar si hace falta llamar a una herramienta y cuál debe invocarse primero.
- Decisiones de política al estilo When2Call: llamar, preguntar al usuario o rechazar.
- Calibración automática para tareas no vistas, con opción de desactivarla (`calibration="none"`) para obtener probabilidades crudas.
- Ruta rápida con CUDA graphs en GPU CUDA para reducir el overhead de lanzamiento en GPUs pequeñas como la Jetson Orin.
- No genera texto, no soporta tool calling generativo, ni agentes multi-paso, ni visión, ni audio.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: dado el mensaje del usuario y el catálogo de herramientas o departamentos disponibles, el modelo devuelve en un forward pass qué opción procede con su probabilidad, lo que permite umbrales de derivación a humano calibrados.
- Selección de herramienta en pipelines de agentes: antes de invocar un LLM generativo, se usa Juri para decidir si la petición requiere herramienta y cuál es la primera, reduciendo llamadas costosas y latencia en el bucle del agente.
- Moderación y clasificación de políticas: preguntas de tipo sí/no sobre si un contenido incumple una política concreta, aprovechando la calibración para fijar umbrales de revisión con error controlado.
- Evaluación automática de respuestas: comprobar si una respuesta generada satisface un criterio (por ejemplo, si cita la fuente o si responde a la pregunta) como juez binario barato y de baja latencia.
- Filtrado previo en recuperación de información: decidir si un documento recuperado es relevante para la consulta antes de pasarlo a un modelo mayor, con unos 21 ms por pregunta en GH200.
- Clasificación de tickets y correos: asignar categoría o prioridad mediante preguntas de elección sobre el asunto y el cuerpo, con contexto de hasta 2.048 tokens.
- Despliegue en entornos con GPU modesta: la ruta `graph=True` en CUDA permite ejecutarlo en dispositivos como Jetson Orin manteniendo la misma salida que la ruta por defecto para la misma entrada acolchada.

## Benchmarks y rendimiento

Decision Index 0.3, suite pública de 37 benchmarks en cinco áreas (corregido por azar, 0 = aleatorio), ejecutada en el pipeline propio del autor:

| Modelo | Índice público | Licencia |
|---|---:|---|
| d1-2B | 51,22 | LFM Open License |
| Crivo-1B | 47,77 | CC BY-NC 4.0 |
| Amber-68M | 37,87 | CC BY-NC 4.0 |
| Crivo-150M | 34,39 | CC BY-NC 4.0 |
| Aneuro Juri 1B (preview, v1.1) | 34,23 | Apache-2.0 |

Desglose por área (skill): conocimiento 0,16; lenguaje 0,40; recuperación 0,48; herramientas 0,45; artes 0,20. La dispersión entre semillas de entrenamiento es de aproximadamente 1 a 1,4 puntos de índice.

Familias de tareas retenidas (36 fuentes nunca usadas en entrenamiento, 6.176 preguntas): precisión 0,69, Brier 0,43, error de calibración esperado 0,14 en crudo y 0,02 con la calibración por defecto (partición cruzada). En tareas similares a las de entrenamiento el modelo queda ligeramente infraconfiado (error 0,07 frente a 0,03).

Velocidad por pregunta:

| Hardware | Configuración | Tiempo por pregunta |
|---|---|---|
| NVIDIA GH200 | arnés de evaluación, mediana | unos 21 ms |
| Portátil Apple M1 (2020), GPU Apple | PyTorch fp32, 256 tokens | unos 440 ms |
| Portátil Apple M1 (2020), CPU | PyTorch fp32, 256 tokens | unos 800 ms |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 4,1 GB solo para pesos (1,03 B × 4 bytes), más activaciones y overhead; el repositorio ocupa 8,3 GB, probablemente por pesos duplicados o en mayor precisión.
- GPU recomendadas: NVIDIA GH200 para evaluación y servidores; cualquier GPU CUDA con al menos 6-8 GB de VRAM para fp32; Jetson Orin soportada mediante la ruta `graph=True`.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060, 4060, 4070, 4090) en fp32; no se han publicado pesos cuantizados, por lo que no hay ruta GGUF documentada.
- Opciones de despliegue: transformers con PyTorch (CUDA, MPS o CPU) mediante la clase `Juri` incluida en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 21 ms por pregunta en GH200; unos 440 ms en la GPU de un M1 de 2020 y unos 800 ms en su CPU a 256 tokens. El tiempo crece con el número de preguntas, ya que cada una se puntúa como secuencia propia, aunque todas viajan en un mismo forward pass.

## Comparativa con modelos similares

| Modelo | Parámetros | Índice público | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aneuro Juri 1B (preview, v1.1) | 1,03 B | 34,23 | Apache-2.0 | Hugging Face |
| Crivo-1B | no disponible | 47,77 | CC BY-NC 4.0 | no disponible |
| Crivo-150M | no disponible | 34,39 | CC BY-NC 4.0 | no disponible |
| Amber-68M | no disponible | 37,87 | CC BY-NC 4.0 | no disponible |
| d1-2B | 2 B (por el nombre) | 51,22 | LFM Open License | no disponible |

Los comparadores son re-ejecuciones del propio autor sobre el mismo pipeline y hardware, no cifras publicadas por terceros. La ventaja diferencial de Juri frente a Crivo y Amber es la licencia Apache-2.0, que permite uso comercial, frente a las licencias CC BY-NC 4.0 de aquellos.

## Limitaciones y advertencias

- Solo inglés; cualquier uso en castellano u otros idiomas carece de validación.
- Entrenado con entradas de hasta 2.048 tokens; entradas más largas no están probadas y pueden degradar el resultado.
- Débil en algunos benchmarks de uso de herramientas: en el simulador de electrodomésticos obtiene un skill de 0,01, prácticamente azar.
- El orden de las opciones influye: al barajar las opciones de todas las preguntas de la suite, la respuesta principal cambió en aproximadamente el 11 % de las preguntas (4 % con dos opciones, más con muchas), aunque el índice global solo se movió 0,3 (medido en el modelo de 150M).
- En el ejemplo de la model card el modelo se muestra inseguro y se inclina en la dirección equivocada sobre si hace falta una herramienta (0,40 para "sí" cuando la petición sí la requiere), lo que ilustra el riesgo de usar umbrales fijos sin validación propia.
- Es un preview: los pesos y el comportamiento pueden cambiar entre versiones, y la calibración por defecto vuelve al modelo ligeramente infraconfiado en tareas parecidas a las de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí existe riesgo de clasificación errónea con alta confianza en dominios alejados de los datos de entrenamiento.
- No se han documentado análisis de sesgos; al entrenar sobre datasets públicos y datos generados, puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0: sin restricciones para uso comercial, pero sin garantías ni soporte del autor.
- La ruta `graph=True` solo cubre hasta 8 preguntas, 512 tokens y 32 opciones por llamada; las llamadas más largas caen a la ruta por defecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aneurologic/aneuro-juri-1b-preview
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-1b-v1
- Encoder de origen: https://huggingface.co/jhu-clsp/ettin-encoder-1b
- Modelo hermano de 150M: https://huggingface.co/Aneurologic/aneuro-juri-150m-preview
- Repositorio tasksource (fuente de datasets): no disponible como enlace en la información proporcionada
- Paper, blog o demo: no disponible
