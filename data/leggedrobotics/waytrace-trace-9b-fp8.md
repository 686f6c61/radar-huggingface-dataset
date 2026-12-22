# leggedrobotics/waytrace-trace-9b-fp8

## Resumen

WayTrace-Trace-9B-FP8 es un modelo vision-language de 9.000 millones de parametros especializado en navegacion robotica, desarrollado por leggedrobotics (laboratorio de robotica del ETH Zurich). Se trata de un fine-tuning del modelo base Alibaba-DAMO-Academy/RynnBrain1.1-9B orientado a la tarea de "visual trace" o seguimiento de trazas visuales, es decir, interpretar imagenes y texto para guiar el desplazamiento de un robot a lo largo de un recorrido.

El modelo se distribuye en formato FP8 (cuantizacion de 8 bits en coma flotante), lo que reduce el peso del repositorio a 11,9 GB y facilita su despliegue en GPUs con memoria limitada. Su pipeline es `image-text-to-text`, con lo que acepta imagenes y texto como entrada y genera texto como salida, lo que permite formular instrucciones de navegacion en lenguaje natural sobre observaciones visuales.

Es relevante porque aplica modelos fundacionales multimodales a un dominio concreto y exigente como es la navegacion de robots con patas, donde la interpretacion de trazas visuales y la generacion de comandos de movimiento requieren tanto comprension espacial como seguimiento de instrucciones. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tuning de RynnBrain1.1-9B); detalles internos no disponibles |
| Parametros totales | 9B (segun el identificador del modelo y el modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variante publicada); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning supervisado del modelo base Alibaba-DAMO-Academy/RynnBrain1.1-9B, un vision-language model de 9.000 millones de parametros. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de backbone visual, capas del transformer de lenguaje, mecanismo de fusion multimodal) ni el proceso de entrenamiento del fine-tuning: no se indican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o instruction tuning adicional.

La innovacion principal es la especializacion en la tarea de visual trace para navegacion robotica, documentada en el paper arXiv:2611.05129. El modelo se publica en FP8, una cuantizacion de 8 bits en coma flotante que reduce el footprint de memoria a aproximadamente 11,9 GB de pesos y permite inferencia en GPUs con menos VRAM que la version en BF16/FP16. No se dispone de informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia.

## Capacidades

- Comprension multimodal imagen-texto: procesa imagenes junto con instrucciones en lenguaje natural (pipeline `image-text-to-text`).
- Navegacion basada en trazas visuales (visual trace): interpreta recorridos o trazas en imagenes para guiar el desplazamiento de un robot.
- Generacion de texto condicionada por observaciones visuales, orientada a la toma de decisiones de navegacion.
- Fine-tuning especifico para robotica con patas (legged robotics), segun el autor del repositorio.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido (etiquetas think), vision adicional, audio u otras capacidades especiales.
- Cobertura multilingue: no disponible.

## Casos de uso

- Navegacion autonoma de robots con patas: el modelo recibe imagenes del entorno y una instruccion de traza o destino, y genera comandos o decisiones de movimiento para seguir el recorrido; es adecuado porque ha sido entrenado especificamente sobre la tarea de visual trace.
- Seguimiento de rutas en entornos de interior: interpretar una traza dibujada o marcada en el suelo y traducirla en instrucciones de desplazamiento paso a paso para el robot.
- Asistencia a operadores de robotica: dado un frame de camara y una instruccion textual, el modelo describe la direccion o accion recomendada, sirviendo como capa de interpretacion en un bucle de control.
- Evaluacion de politicas de navegacion: usar el modelo como modulo de referencia para puntuar o comparar trayectorias generadas por otros controladores en simulacion.
- Investigacion en vision-language para robotica: punto de partida para fine-tuning adicional en tareas de navegacion o seguimiento visual con datos propios.
- Prototipado de interfaces imagen-texto para robots: integrar el modelo en un pipeline transformers para experimentar con instrucciones en lenguaje natural sobre observaciones visuales.
- Despliegue en hardware con VRAM limitada: gracias a la cuantizacion FP8 (11,9 GB de pesos), puede ejecutarse en GPUs de gama alta para consumidores o en servidores con menos memoria que la version completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-16 GB en FP8 (11,9 GB de pesos mas overhead de activaciones y KV cache); la cifra exacta depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, GPUs de 16-24 GB como RTX 4090, L4 o A10G serian suficientes para FP8, y A100/H100 para mayor throughput o contextos mas largos.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y GPUs con 16 GB o mas, siempre que el contexto no sea muy largo.
- Opciones de despliegue: transformers (libreria declarada); compatible con endpoints (`endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WayTrace-Trace-9B-FP8 | 9B | no disponible | Navegacion robotica / visual trace (VLM) | Apache 2.0 | Gated en Hugging Face |
| Alibaba-DAMO-Academy/RynnBrain1.1-9B (base) | 9B | no disponible | Vision-language general | no disponible en la informacion | Hugging Face |
| Otros VLM de ~9B para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Especializacion estrecha: el fine-tuning esta orientado a navegacion y visual trace; su rendimiento en tareas generales de vision-lenguaje puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo VLM, puede generar descripciones o instrucciones incorrectas sobre la escena; en robotica esto tiene implicaciones de seguridad y requiere validacion en bucle cerrado.
- Longitud de contexto e idiomas no documentados: no se puede garantizar el comportamiento en conversaciones largas ni en idiomas distintos del usado en el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del acceso gated.
- Cuantizacion FP8: puede introducir una ligera perdida de precision frente a BF16/FP16; no se han publicado evaluaciones comparativas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible, por lo que se recomienda evaluar con datos propios antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/leggedrobotics/waytrace-trace-9b-fp8
- Modelo base: https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-9B
- Paper: https://arxiv.org/abs/2611.05129
