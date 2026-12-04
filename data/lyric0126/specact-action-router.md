# lyric0126/SpecAct-Action-Router

## Resumen

SpecAct-Action-Router es un adaptador LoRA publicado por el usuario lyric0126 sobre el modelo base Qwen/Qwen3-VL-2B-Instruct, un modelo de lenguaje y vision de 2 mil millones de parametros desarrollado por Alibaba Qwen. El adaptador no es un modelo autonomo: se carga junto al modelo base mediante la libreria PEFT y actua como un enrutador de decisiones que clasifica cada consulta en una de dos rutas de ejecucion, responder directamente con el modelo objetivo o activar un agente visual completo con herramientas.

El problema que resuelve es el coste computacional de invocar siempre el pipeline de agente visual. El enrutador permite que las consultas que no requieren herramientas visuales se resuelvan con una pasada directa del modelo base, reservando el agente completo para los casos que lo necesitan. El adaptador emite dos etiquetas de control, BIG_DIRECT y ZOOM_AGENT, que determinan el camino de inferencia.

El repositorio tiene un tamano de 1,3 GB y el archivo de pesos del adaptador ocupa 1.255.367.080 bytes, un tamano considerable para un LoRA, lo que sugiere que se aplica sobre un numero amplio de modulos del modelo base. La licencia es Apache 2.0. No se dispone de informacion sobre volumen de entrenamiento, composicion del dataset ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje Qwen3-VL-2B-Instruct |
| Parametros totales | no disponible (adaptador de 1.255.367.080 bytes; el modelo base tiene 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-2B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar cargado mediante PEFT sobre Qwen3-VL-2B-Instruct, un modelo multimodal que combina un codificador visual con un decoder de lenguaje de 2B parametros. El adaptador no modifica la arquitectura del modelo base; anade matrices de bajo rango sobre las capas existentes. El tamano del archivo de pesos, de aproximadamente 1,25 GB, es inusualmente grande para un LoRA convencional y apunta a que se aplica sobre practicamente todos los modulos lineales del modelo, con un rango y un conjunto de target modules amplios.

La funcion del adaptador es de clasificacion binaria de ruta: dado un input, el modelo debe emitir una de las dos etiquetas de control definidas, BIG_DIRECT o ZOOM_AGENT. No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de las muestras ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta si el entrenamiento fue supervisado con etiquetas de ruta derivadas de un oraculo o de trazas de ejecucion del agente visual.

## Capacidades

- Clasificacion de ruta de inferencia: decide entre respuesta directa (BIG_DIRECT) y ejecucion del agente visual completo (ZOOM_AGENT).
- Herencia de capacidades del modelo base Qwen3-VL-2B-Instruct: generacion de texto, razonamiento y comprension de imagenes.
- Integracion con el pipeline SpecAct: requiere los launchers de inferencia del repositorio GitHub del autor para funcionar segun lo previsto.
- Soporte de tool calling: no documentado de forma explicita; la ruta ZOOM_AGENT implica invocacion de herramientas visuales en el pipeline externo, no en el adaptador.
- Capacidades multilingues: no disponibles; dependen del modelo base y no se documentan.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Enrutamiento de consultas en asistentes visuales: el adaptador decide, para cada peticion entrante, si basta con una respuesta directa del modelo base o si hay que lanzar el agente visual con herramientas, reduciendo el coste medio por consulta en produccion.
- Optimizacion de latencia en pipelines multimodales: las consultas simples se resuelven con una sola pasada del modelo de 2B, mientras que las complejas se derivan al agente completo; util en sistemas con restricciones de tiempo de respuesta.
- Control de coste en APIs de vision: al evitar invocaciones innecesarias del agente, se reduce el consumo de GPU y el numero de llamadas a herramientas externas por sesion.
- Investigacion en sistemas agente con enrutamiento aprendido: sirve como componente de referencia para estudiar politicas de seleccion entre rutas directas y basadas en herramientas.
- Despliegue en entornos con recursos limitados: al apoyarse en un modelo base de 2B, el conjunto cabe en GPUs de consumo y permite experimentar con enrutamiento sin infraestructura de gran escala.
- Prototipado de asistentes de analisis de imagenes: combinado con el repositorio SpecAct, permite construir demos de agentes visuales que solo activan herramientas cuando el enrutador lo indica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en safetensors ocupa unos 1,25 GB, a los que se suma el modelo base Qwen3-VL-2B-Instruct (aproximadamente 4-5 GB en fp16). El conjunto requiere del orden de 6-8 GB de VRAM en fp16, estimacion no confirmada por el autor.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para despliegues con concurrencia; cualquier GPU con al menos 8 GB para pruebas individuales.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas, aunque el requisito exacto no esta documentado.
- Opciones de despliegue: carga mediante PEFT sobre transformers; los launchers de inferencia del repositorio SpecAct son el mecanismo previsto. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecAct-Action-Router (este) | Adaptador LoRA sobre 2B | no disponible | Enrutamiento directo/agente visual | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-VL-2B-Instruct (base) | 2B | no disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de enrutamiento genericos | Variable | no aplica | Clasificacion de ruta | Variable | no disponible |

No se dispone de datos de rendimiento ni de alternativas directamente comparables con resultados publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin validacion publica: cero descargas y cero likes en el momento de la consulta; no hay evidencia de evaluacion independiente.
- Dependencia estricta del pipeline SpecAct: el adaptador esta disenado para usarse con los launchers del repositorio GitHub del autor; fuera de ese entorno su comportamiento no esta garantizado.
- Documentacion minima: no se detallan datos de entrenamiento, idiomas, contexto efectivo ni metricas de acierto en el enrutamiento.
- Riesgo de clasificacion erronea: un fallo al elegir entre BIG_DIRECT y ZOOM_AGENT puede degradar la calidad de la respuesta o provocar invocaciones innecesarias del agente.
- Herencia de sesgos y alucinaciones del modelo base Qwen3-VL-2B-Instruct, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha de creacion del repositorio posterior a la fecha de consulta indicada en los metadatos; conviene verificar la vigencia de los archivos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/lyric0126/SpecAct-Action-Router
- Repositorio de inferencia SpecAct: https://github.com/lyric0126/SpecAct
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
