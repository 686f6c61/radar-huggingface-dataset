# A24738/qwen3-8b-webqsp-1k-lora-r96

## Resumen

qwen3-8b-webqsp-1k-lora-r96 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario A24738. No se trata de un modelo completo, sino de un conjunto de pesos de adaptacion de bajo rango que debe cargarse sobre el modelo base Qwen3-8B para funcionar. El adaptador se ha entrenado mediante QLoRA con supervision fina (SFT) sobre un subconjunto de 1.000 ejemplos del conjunto de datos WebQSP, orientado a tareas de respuesta de preguntas sobre grafos de conocimiento (KGQA, Knowledge Graph Question Answering).

El modelo resuelve el problema especifico de mapear preguntas en lenguaje natural a respuestas fundamentadas en un grafo de conocimiento, una tarea clasica de KGQA. Su relevancia es acotada: se trata de un adaptador experimental con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache-2.0 y con un tamano de repositorio de 1,0 GB. No se dispone de informacion sobre el pipeline, los idiomas soportados ni resultados de evaluacion publicados.

La arquitectura subyacente es la del modelo Qwen3-8B, un transformer denso de 8.000 millones de parametros con soporte de modo de razonamiento. El adaptador anade matrices de bajo rango (r=96, alpha=384) sobre las proyecciones q/k/v/o y las capas gate/up/down del bloque MLP, lo que supone un ajuste sustancial de la capacidad del modelo base para la tarea de KGQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8.000 millones (modelo base Qwen3-8B); adaptador LoRA con r=96, alpha=384 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante el entrenamiento); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre Qwen/Qwen3-8B |
| Libreria | peft |
| Tamano del repositorio | 1,0 GB |
| Target modules | q, k, v, o, gate, up, down |
| Epocas / pasos | 1 epoca, 287 pasos |
| Loss final | ~0,0066 |
| Dataset | WebQSP, subconjunto de 1.000 ejemplos (KGQA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-8B, un transformer denso de 8.000 millones de parametros. El ajuste se realiza mediante LoRA con rango r=96 y alpha=384, aplicado sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque feed-forward (gate, up, down). Esta cobertura amplia de modulos es coherente con un ajuste orientado a una tarea de dominio especifico (KGQA) mas que a un ajuste ligero de estilo.

El entrenamiento emplea QLoRA con supervision fina (SFT) sobre un subconjunto de 1.000 ejemplos de WebQSP, un benchmark de respuesta de preguntas sobre grafos de conocimiento. Se realizo una sola epoca con 287 pasos y se alcanzo una loss final de aproximadamente 0,0066. No se especifican en la model card la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio esquema QLoRA.

## Capacidades

- Respuesta de preguntas sobre grafos de conocimiento (KGQA): el adaptador esta especializado en mapear preguntas en lenguaje natural a respuestas derivadas de un grafo de conocimiento, siguiendo el formato de WebQSP.
- Generacion de texto y razonamiento: hereda las capacidades generales del modelo base Qwen3-8B, incluyendo el modo de razonamiento con etiquetas think.
- Codigo y matematicas: capacidades heredadas del base Qwen3-8B, no reforzadas por este adaptador.
- Tool calling / function calling: no documentado especificamente para este adaptador; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Respuesta de preguntas sobre grafos de conocimiento en entornos de investigacion: el adaptador se puede cargar sobre Qwen3-8B para experimentar con pipelines de KGQA sobre WebQSP, comparando el efecto del ajuste LoRA frente al modelo base sin adaptar.
- Prototipado de asistentes de consulta estructurada: en un sistema que traduzca preguntas de usuario a consultas sobre una base de conocimiento, el adaptador puede servir como componente de generacion de respuestas fundamentadas en el grafo.
- Evaluacion de tecnicas de ajuste eficiente (QLoRA): util como referencia para estudiar el impacto de r=96 y alpha=384 sobre un subconjunto pequeno (1.000 ejemplos) en una tarea de dominio concreto.
- Investigacion en SFT sobre dominios especializados: permite reproducir el esquema de entrenamiento (1 epoca, 287 pasos) y analizar la loss final obtenida en tareas de KGQA.
- Base para experimentos de curriculum o ampliacion de datos: el adaptador puede servir como punto de partida para ajustes posteriores con subconjuntos mayores de WebQSP u otros grafos de conocimiento.
- Docencia y formacion en PEFT: ejemplo practico de como cargar un adaptador LoRA con la libreria peft y transformers sobre un modelo base de 8B, util en cursos de ajuste eficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la loss final de entrenamiento (~0,0066) tras 287 pasos y 1 epoca, sin metricas de evaluacion sobre WebQSP ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-8B en precision completa (fp16/bf16) requiere aproximadamente 16 GB de VRAM; el adaptador LoRA anade una sobrecarga pequena (r=96 sobre siete modulos). Con cuantizacion de 4 bits (QLoRA/AWQ/GPTQ) el modelo base puede ocupar en torno a 5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100 para despliegues de produccion; RTX 4090 (24 GB) para inferencia en fp16; RTX 3090/4080 (16-24 GB) para cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB para fp16 o 8 GB para cuantizacion de 4 bits, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque podrian requerir fusion del adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada adaptadores LoRA comparables sobre Qwen3-8B para KGQA ni modelos de referencia con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el modelo base Qwen/Qwen3-8B, lo que implica un consumo de recursos adicional.
- Entrenado sobre un subconjunto muy reducido (1.000 ejemplos de WebQSP) y una sola epoca: el riesgo de sobreajuste al formato del dataset es alto, y la generalizacion a otros grafos o dominios no esta evaluada.
- La loss final de ~0,0066 no es un indicador fiable de calidad en produccion; no hay metricas de exactitud ni de F1 sobre WebQSP.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen3-8B puede presentar los sesgos de este.
- Riesgo de alucinacion: en tareas de KGQA, el modelo podria generar entidades o relaciones no presentes en el grafo; no se documenta ningun mecanismo de fundamentacion o verificacion.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del adaptador.
- Licencia Apache-2.0: permite uso comercial, pero el adaptador sigue la licencia del modelo base; conviene verificar las condiciones de Qwen3-8B antes de un despliegue comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en comunidad ni validacion externa.
- No se documentan limitaciones de contexto especificas del adaptador; se heredan las del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/A24738/qwen3-8b-webqsp-1k-lora-r96
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Dataset WebQSP (referencia): https://huggingface.co/datasets
