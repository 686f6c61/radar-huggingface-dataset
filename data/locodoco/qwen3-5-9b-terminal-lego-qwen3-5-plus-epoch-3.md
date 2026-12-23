# locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-3

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-3` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B orientado a tareas de terminal en modo texto. Lo publica el usuario locodoco en Hugging Face y se apoya en el subconjunto `qwen` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de Lego-X/Terminal-Lego-Traj-8k. El objetivo es que el modelo genere comandos y secuencias de acciones de terminal siguiendo trayectorias producidas por el profesor Qwen3.5-Plus.

El entrenamiento cubre 3 epocas sobre 5.296 tareas por epoca (1.986 pasos de optimizador), con 77,26 millones de tokens de entrada y 28,21 millones de tokens supervisados, y una longitud maxima de secuencia de 16.384 tokens. Se actualizaron todos los parametros de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token quedaron congelados.

Su relevancia es acotada pero concreta: es un checkpoint especializado para automatizacion de terminal y agentes de linea de comandos, con licencia Apache 2.0 heredada del modelo base, aunque la model card advierte de que las salidas deben revisarse antes de ejecutarlas en un entorno aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, multimodal image-text-to-text en el modelo base) |
| Parametros totales | no disponible (el ID sugiere 9B, dato no verificado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la longitud maxima de entrenamiento fue de 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo de la familia Qwen3.5 con soporte image-text-to-text y pipeline de generacion de texto. El ajuste fino es supervisado y de alcance limitado: se actualizaron todos los parametros del modelo de texto y la cabeza de salida, pero los pesos de vision y los de prediccion multi-token permanecieron sin cambios. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno.

Los hiperparametros documentados son: optimizador AdamW con beta = (0.9, 0.95) y sin weight decay; 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5, seguidos de decaimiento coseno en cada epoca; batch global de 8 trayectorias; 3 epocas completadas sobre 5.296 tareas por epoca; 1.986 pasos de optimizador; 77.264.748 tokens de entrada y 28.212.534 tokens supervisados acumulados. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento por par estudiante-profesor, con el estado del optimizador arrastrado entre ellos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y de comandos de terminal en modo texto, especializada mediante SFT en trayectorias de terminal.
- Ejecucion de tareas de terminal de varios pasos, al estar entrenado sobre trayectorias completas de Terminal-Lego-Traj-8k.
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Modo de razonamiento: la model card indica usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` para coincidir con el entrenamiento, lo que implica que el modelo base dispone de etiquetas think.
- Capacidad multimodal heredada del modelo base (image-text-to-text en los metadatos), aunque los pesos de vision no se actualizaron durante el ajuste.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo genera secuencias de comandos de shell a partir de instrucciones en lenguaje natural, aprovechando que fue entrenado sobre trayectorias reales de terminal.
- Agentes de linea de comandos en entornos aislados: puede integrarse en un bucle de agente que proponga comandos, los ejecute en un contenedor y use la salida para el siguiente paso, con revision humana previa segun recomienda la model card.
- Asistencia a desarrolladores en depuracion de build y despliegues: dado un error de compilacion o de CI, el modelo propone comandos de diagnostico y correccion dentro de una ventana de hasta 16.384 tokens.
- Generacion de scripts de automatizacion reproducibles: a partir de una descripcion de tarea, produce un script con comandos encadenados que luego se valida en un entorno de pruebas.
- Formacion y evaluacion de pipelines de agentes: sirve como estudiante de referencia en experimentos de destilacion desde Qwen3.5-Plus, al existir checkpoints comparables en las epocas 1, 3 y 7.
- Prototipado de asistentes de operaciones: para consultas sobre ficheros, procesos o configuracion del sistema, el modelo responde con comandos concretos en lugar de prosa generica.
- Integracion en herramientas de terminal interactivas: mediante la libreria transformers y la plantilla de chat de Qwen3.5, puede servirse como endpoint de generacion de texto para autocompletar o sugerir comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 19,3 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM depende de la precision y la cuantizacion, datos no proporcionados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer concretas.
- Opciones de despliegue: la model card declara `library_name: transformers` y el tag `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-3 | no disponible (ID sugiere 9B) | no disponible (entrenamiento a 16.384) | SFT para tareas de terminal | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-9B | no disponible (ID sugiere 9B) | no disponible | Modelo base generalista multimodal | no disponible en la informacion | Hugging Face |
| Checkpoints epoch 1 y epoch 7 del mismo autor | no disponible | no disponible | Mismo SFT, distinto numero de epocas | apache-2.0 | Mencionados en la model card |

No se dispone de datos de rendimiento comparado entre estas variantes ni con alternativas de otros autores.

## Limitaciones y advertencias

- La model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado: el modelo puede producir comandos destructivos o incorrectos.
- Riesgo de alucinacion en comandos, rutas y opciones de herramientas no presentes en los datos de entrenamiento.
- El ajuste solo actualizo pesos de texto y cabeza de salida; las capacidades de vision no fueron adaptadas y su comportamiento tras el SFT no esta documentado.
- La perdida se calculo solo sobre contenido del asistente y tokens de fin de turno, por lo que el modelo no esta optimizado para seguir instrucciones de sistema complejas.
- Debe usarse la plantilla de chat de Qwen3.5 con `enable_thinking=False` para reproducir las condiciones de entrenamiento; otros ajustes pueden degradar el comportamiento.
- Idiomas soportados no documentados; el dataset de entrenamiento parece centrado en trayectorias de terminal en ingles.
- Licencia Apache 2.0 heredada del checkpoint original de Qwen3.5; el paquete contiene pesos de inferencia y tokenizer, sin estado del optimizador ni registros de entrenamiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion en produccion.
- El recuento de parametros no esta verificado; no deben inferirse requisitos de VRAM a partir del ID del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Dataset origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
- Resultado de busqueda web no relacionado con el modelo (BPOINT): https://www.bpoint.com.au/
