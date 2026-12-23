# locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-1

## Resumen
`locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-1` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-27B, desarrollado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El entrenamiento se realizo sobre el subconjunto `qwen` de un conjunto de datos emparejado (`locodoco/terminal-lego-qwen35-matched-5296`) derivado de las trayectorias de Lego-X/Terminal-Lego-Traj-8k, con Qwen3.5-Plus actuando como profesor para generar las trayectorias.

El modelo conserva la arquitectura y el tamano del checkpoint base (27B parametros, segun la nomenclatura del ID) y actualiza todos los parametros de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecen congelados. Se trata de la primera epoca de una ejecucion de entrenamiento que tambien produce checkpoints en las epocas 3 y 7, con estado del optimizador propagado entre ellos.

Su relevancia es acotada pero especifica: no es un modelo generalista nuevo, sino un experimento de especializacion en tareas de terminal (ejecucion de comandos, resolucion de problemas de shell) que sirve para evaluar el efecto de SFT con trayectorias de un profesor mas fuerte sobre un modelo de 27B. El repositorio ocupa 55,6 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tags `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27B (segun el ID del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia maxima de entrenamiento: 16.384 tokens) |
| Tipos de cuantizacion | no disponible (repo en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-27B y aplica un ajuste fino supervisado sobre trayectorias de terminal generadas por el profesor Qwen3.5-Plus. La arquitectura subyacente es la de la familia Qwen3.5 (transformer), aunque la model card no detalla configuracion de capas, atencion ni mecanismos internos. El entrenamiento actualizo todos los parametros del modelo de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token no se modificaron. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno.

Los hiperparametros documentados son: 5.296 tareas por epoca, 1 epoca completada, 662 pasos de optimizador, 25.754.916 tokens de entrada y 9.404.178 tokens supervisados en total, secuencia maxima de 16.384 tokens, batch global de 8 trayectorias, optimizador AdamW con beta = (0.9, 0.95) y sin weight decay, y tasa de aprendizaje con 34 pasos de calentamiento hasta 1e-5 seguida de decaimiento coseno por epoca.

## Capacidades
- Generacion de texto conversacional en el dominio de tareas de terminal.
- Ejecucion simulada de comandos de shell y resolucion de problemas de terminal a partir de instrucciones en lenguaje natural.
- Capacidad multimodal heredada del modelo base (tag `image-text-to-text`), aunque los pesos de vision no se entrenaron en este ajuste.
- Soporte de plantilla de chat de Qwen3.5; el autor recomienda usar `enable_thinking=False` para coincidir con el entrenamiento.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso mas alla de lo que herede del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Automatizacion de tareas administrativas en servidores: el modelo puede generar secuencias de comandos de shell a partir de descripciones en lenguaje natural, aprovechando las trayectorias de terminal con las que fue entrenado para producir comandos plausibles en entornos Linux.
- Asistencia en depuracion de scripts: dado un error de terminal y el contexto del comando, el modelo puede proponer correcciones o comandos alternativos, util como copiloto en entornos de desarrollo.
- Generacion de documentacion de operaciones: a partir de una tarea de terminal resuelta, el modelo puede redactar procedimientos paso a paso para runbooks internos.
- Evaluacion de tecnicas de SFT: el checkpoint sirve como referencia experimental para comparar el efecto de trayectorias de un profesor (Qwen3.5-Plus) frente a otros profesores o epocas (1, 3, 7) en tareas de terminal.
- Prototipado de agentes de terminal en entornos aislados: el modelo puede integrarse en un bucle de ejecucion controlado (sandbox) para probar politicas de generacion de comandos antes de desplegar un agente en produccion.
- Formacion y benchmarking interno: util para medir la transferencia de capacidades de un modelo de 27B tras SFT en un dominio estrecho, comparando con el checkpoint base sin ajustar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 55,6 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precision de entrenamiento; la VRAM real dependera de la cuantizacion elegida.
- GPU recomendadas: no disponible. Por el tamano del checkpoint (27B), se requeririan GPU de clase datacenter (A100, H100) para inferencia en precision completa o semi-precision; no se confirma en la informacion.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la libreria transformers y la plantilla de chat de Qwen3.5; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-1 | 27B (segun ID) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-27B (base) | 27B (segun ID) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros ajustes de terminal sobre Qwen3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Modelo especializado en tareas de terminal; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base sin ajustar.
- Riesgo de alucinacion en comandos generados: el autor recomienda revisar los comandos antes de ejecutarlos y hacerlo en un entorno aislado.
- El ajuste se realizo con `enable_thinking=False`; usar la plantilla con modo de razonamiento activado puede degradar la calidad respecto al entrenamiento.
- Los pesos de vision y de prediccion multi-token no se actualizaron, por lo que las capacidades multimodales no se benefician del ajuste.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0 heredada del checkpoint base; el autor indica que los pesos han sido modificados mediante SFT, por lo que conviene revisar los terminos del modelo base antes de uso comercial.
- El paquete contiene solo pesos de inferencia y tokenizer; no incluye estado del optimizador ni registros de entrenamiento.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-qwen3.5-plus-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
