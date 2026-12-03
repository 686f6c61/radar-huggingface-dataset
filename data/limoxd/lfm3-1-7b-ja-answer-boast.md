# limoXD/LFM3-1.7B-JA-Answer-Boast

## Resumen

LFM3-1.7B-JA-Answer-Boast es un modelo de chat en japones derivado de LiquidAI/LFM3-1.7B mediante edicion directa de pesos. Lo desarrolla el autor independiente limoXD (りも♡) y no es un modelo oficial de Liquid AI. El objetivo es muy concreto: que el modelo responda a la pregunta y despues anada una o dos frases de experiencia personal en primera persona, un comportamiento conversacional que el modelo base no exhibe de forma fiable.

La tecnica empleada es el contraste de pesos (contrastive weight steering, Fierro & Roger, 2025): se entrena una LoRA con anecdotas buenas y otra con anecdotas fallidas generadas por el propio modelo, se resta la segunda de la primera y el delta resultante (rango 16, 142 matrices, k = 1.0, norma relativa del 0,68 %) se suma a los pesos de las 24 capas. Al estar fusionado en los pesos, no requiere adaptadores en inferencia.

El modelo base es un hibrido convolucion-atencion de 1,73 mil millones de parametros con ventana de contexto gestionada por atencion completa y deslizante, lo que lo hace desplegable en hardware modesto. La relevancia actual esta en el metodo: demuestra que se puede modular un rasgo de estilo conversacional sin reentrenar, con un coste minimo y medible sobre el checkpoint de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida convolucion-atencion (LFM3): 24 capas, 13 de convolucion, 6 de atencion completa y 5 de atencion de ventana deslizante |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible como artefactos publicados; pesos en float32 |
| Idiomas soportados | japones (ja) |
| Licencia | LFM Open License v1.0 (lfm1.0); uso comercial solo para personas u organizaciones con ingresos anuales inferiores a 10 millones de USD (seccion 5) |
| Formato de pesos | safetensors, float32, con codigo personalizado (trust_remote_code) |
| Hidden / FFN | 2048 / 7680 |
| Cabezas de atencion | 16 (4 KV) |
| Vocabulario | 128.000 tokens |
| Edicion de pesos | rango 16 x 142 matrices, k = 1.0, norma relativa 0,68 % |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de Liquid AI: un transformer hibrido en el que la mayoria de capas usan convolucion en lugar de atencion, combinadas con capas de atencion completa y de atencion de ventana deslizante. Con 24 capas (13 convolucionales, 6 de atencion completa, 5 de ventana deslizante), 2048 dimensiones ocultas y FFN de 7680, el modelo busca eficiencia en inferencia manteniendo capacidad de contexto local y global.

No hay entrenamiento desde cero ni fine-tuning convencional en esta ficha: el autor parte de LiquidAI/LFM3-1.7B y aplica edicion de pesos por direccionamiento contrastivo. Se construyen dos LoRA sobre el mismo modelo (una con anecdotas consideradas buenas y otra con anecdotas fallidas autogeneradas), se calcula la diferencia y se inyecta en 142 matrices lineales de las 24 capas. El analisis del informe tecnico indica que el 72 % de la norma cuadratica del delta recae en las FFN y que son las capas de atencion completa 18 y 22, junto con la convolucion de la capa 23, las que empujan el comportamiento hacia anecdotas concretas. No se documentan datos de preentrenamiento, numero de tokens ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en japones con formato de chat (plantilla con etiquetas think y marcador de fin de turno).
- Respuesta directa a preguntas de razonamiento aritmetico y de sentido comun, seguida de una anecdota breve en primera persona.
- Respeto de instrucciones de formato restrictivas: cuando se pide solo el resultado o una unica frase, el modelo tiende a omitir la anecdota.
- Razonamiento multi-paso basico dentro de la respuesta (el ejemplo de la model card resuelve un calculo de cambio con varios pasos).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidad multilingue limitada: el modelo esta orientado al japones y no se declaran otros idiomas.

## Casos de uso

- Asistentes conversacionales en japones con tono cercano: el modelo responde a la consulta y anade una anecdota personal breve, lo que resulta adecuado para bots de acompanamiento o de marca que buscan un registro humano sin reentrenar el modelo base.
- Educacion y tutoria: para explicaciones de problemas aritmeticos o de logica, el modelo da la respuesta y despues un ejemplo cotidiano en primera persona, util en plataformas de aprendizaje para ninos o adultos.
- Atencion al cliente con respuestas acotadas: cuando el flujo exige solo el dato (numero de pedido, importe, estado), el modelo respeta la restriccion de responder unicamente lo pedido, lo que permite integrarlo en formularios y respuestas estructuradas.
- Generacion de contenido editorial en japones: blogs, newsletters o redes sociales donde se quiere un cierre en primera persona tras el dato principal, con un coste de inferencia bajo por el tamano de 1,73B.
- Prototipado de investigacion sobre edicion de pesos: sirve como caso reproducible para estudiar como un delta de bajo rango modula un rasgo de estilo y como se distribuye por capas (FFN frente a mixer), con informe tecnico y codigo publicados.
- Despliegue en hardware de gama media: al ser un modelo de 1,73B en float32 (unos 6,9 GB de repositorio), puede ejecutarse en una unica GPU consumer o en CPU para pruebas, lo que facilita entornos de demo y validacion.
- Evaluacion comparativa de estilos conversacionales: util para equipos que quieran medir el efecto de un rasgo de estilo sobre la exactitud de las respuestas antes y despues de la edicion.

## Benchmarks y rendimiento

Los datos publicados son evaluaciones internas del autor, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen). La comparacion es contra el checkpoint de partida (LFM3-1.7B con una edicion previa del autor), con juicio ciego de tres evaluadores LLM y mayoria, mas una metrica de coincidencia exacta por codigo.

| Benchmark | Antes de la edicion | LFM3-1.7B-JA-Answer-Boast |
|---|---|---|
| dev - Correct | 59/72 | 63/72 |
| dev - Answer + anecdote | 18/60 | 35/60 |
| dev - Answer-only requests | 9/12 | 11/12 |
| Gate - Correct | 20/29 | 21/29 |
| Gate - Answer + anecdote | 2/26 | 5/26 |
| Gate - Answer-only requests | 3/3 | 2/3 |
| Answer-only exact match | 97/113 | 92/113 |

La mejora en "Answer + anecdote" en dev es estadisticamente significativa (McNemar p = 0,0023), pero bajo el criterio mas estricto de Gate el resultado cae a 5/26 y la coincidencia exacta en respuestas solo-answer baja de 97 a 92 sobre 113.

## Requisitos de hardware

- VRAM estimada: en float32, los 1,73B parametros ocupan aproximadamente 6,9 GB, mas overhead de activaciones y cache KV; en cuantizaciones de 8 o 4 bits (no publicadas como artefactos) cabria en GPUs de 8 GB o menos.
- GPU recomendadas: una RTX 4090 o A100/H100 para inferencia en float32 sin problemas; una RTX 3060 de 12 GB o superior es suficiente para float32 con margen limitado.
- Cabe en GPU consumer: si, en tarjetas con 8-12 GB o mas segun cuantizacion; el autor no publica pesos GGUF, por lo que la cuantizacion requeriria conversion propia.
- Opciones de despliegue: transformers >= 5.21 y < 6 con trust_remote_code (verificado por el autor); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo y dependen de que soporten la arquitectura LFM3 y el codigo personalizado.
- Latencia y throughput: no disponibles. El autor recomienda desactivar TF32 en CUDA para reproducir la evaluacion, lo que reduce el rendimiento bruto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM3-1.7B-JA-Answer-Boast | 1,73B | no disponible | japones | LFM Open License v1.0 (comercial < 10M USD) | Edicion de pesos para estilo conversacional |
| LiquidAI/LFM3-1.7B (base) | 1,73B | no disponible | multilingue segun modelo base | LFM Open License v1.0 | Modelo base hibrido convolucion-atencion |
| Modelos japoneses de ~1-2B (p. ej. variantes de Qwen o Llama ajustadas a japones) | ~1-2B | variable | japones | variable | Fine-tuning supervisado convencional |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de resultados de benchmarks estandar para este modelo ni para el base en la informacion proporcionada. La diferencia principal frente a un fine-tuning convencional es que aqui no hay adaptadores: el cambio esta fusionado en los pesos y el coste de inferencia es identico al del modelo base.

## Limitaciones y advertencias

- Las anecdotas que genera el modelo son ficticias y no corresponden a experiencias reales; no deben presentarse como testimonios veridicos.
- Bajo criterios de evaluacion estrictos, la tasa de "respuesta + anecdota" cae a 5/26 (Gate), lo que indica fragilidad del comportamiento fuera del conjunto de desarrollo.
- La coincidencia exacta en peticiones de solo respuesta empeora respecto al checkpoint previo (92/113 frente a 97/113), es decir, la edicion introduce regresiones en el cumplimiento estricto.
- El modelo esta orientado al japones; no se declaran capacidades en castellano ni en otros idiomas.
- No se documenta soporte de tool calling, agentes, vision ni audio.
- Licencia LFM Open License v1.0: el uso comercial queda restringido a personas u organizaciones con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere licencia aparte.
- Requiere trust_remote_code y una version concreta de transformers (>= 5.21, < 6), lo que complica el despliegue en stacks estandar y en servidores de inferencia que no admitan codigo personalizado.
- No es un modelo oficial de Liquid AI; el autor es independiente y el soporte y mantenimiento no estan garantizados.
- Riesgo de alucinacion en contenidos factuales y en las propias anecdotas, agravado por el sesgo introducido hacia un estilo narrativo en primera persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limoXD/LFM3-1.7B-JA-Answer-Boast
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GitHub del metodo: https://github.com/dj-thank/lfm3-answer-boast-weight-edit
- Documentacion del repositorio: https://github.com/dj-thank/lfm3-answer-boast-weight-edit/blob/main/docs/README.md
- Informe tecnico (PDF): https://huggingface.co/limoXD/LFM3-1.7B-JA-Answer-Boast/blob/main/paper/LFM3-1.7B-JA-Answer-Boast-report.pdf
- Paper del metodo (arXiv): https://arxiv.org/abs/2511.05408
- Licencia: https://huggingface.co/limoXD/LFM3-1.7B-JA-Answer-Boast/blob/main/LICENSE
