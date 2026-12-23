# locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-7

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-7` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-27B, publicado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El modelo parte de los pesos del checkpoint original de Qwen3.5 (27B) y se entrena sobre el subconjunto `deepseek` del conjunto `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor DeepSeek-V3.2.

Se trata de un checkpoint de la epoca 7 de un ciclo de 7 epocas (5.296 tareas por epoca, 4.634 pasos de optimizador, 228,9 M de tokens de entrada y 89,5 M de tokens supervisados), con longitud maxima de secuencia de 16.384 tokens. El ajuste actualiza los parametros de texto y la cabeza de salida, pero mantiene congelados los pesos de vision y de prediccion multi-token. Es relevante para desarrolladores que quieran un modelo de 27B especializado en generacion de comandos y flujos de trabajo de terminal, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino supervisado sobre Qwen/Qwen3.5-27B |
| Parametros totales | No disponible (el autor no publica el recuento verificado; el repo ocupa 55,6 GB en safetensors) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la ficha; la longitud maxima de entrenamiento fue de 16.384 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors sin cuantizar en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del checkpoint Qwen3.5 original) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de Qwen/Qwen3.5-27B, un transformer de la familia Qwen3.5 con soporte multimodal (el pipeline declarado es image-text-to-text en los tags, aunque el entrenamiento se centra en tareas de terminal basadas en texto). Durante el SFT se actualizaron todos los parametros de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token permanecieron sin cambios. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno.

El entrenamiento uso el subconjunto `deepseek` de `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por DeepSeek-V3.2 como profesor. Se completaron 7 epocas con 5.296 tareas por epoca, 4.634 pasos de optimizador, 228.900.966 tokens de entrada y 89.562.564 tokens supervisados en total. El optimizador fue AdamW con beta = (0.9, 0.95) y sin weight decay, con 34 pasos de calentamiento hasta 1e-5 y decaimiento coseno por epoca. El batch global fue de 8 trayectorias y la secuencia maxima de entrenamiento de 16.384 tokens. Los checkpoints de las epocas 1, 3 y 7 comparten la misma ejecucion de entrenamiento, arrastrando el estado del optimizador. Para inferencia se recomienda usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` para coincidir con el entrenamiento.

## Capacidades

- Generacion de texto orientada a tareas de terminal: comandos de shell, secuencias de comandos y flujos de trabajo de linea de comandos.
- Razonamiento multi-paso sobre trayectorias de terminal (el entrenamiento se basa en trayectorias de agente).
- Soporte de plantilla de chat de Qwen3.5 con modo de pensamiento desactivable (`enable_thinking=False`).
- Capacidad multimodal heredada del modelo base (tags image-text-to-text), aunque el ajuste se centra en texto.
- Generacion conversacional (tag conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de linea de comandos en un IDE o terminal integrado: el modelo puede generar comandos de shell a partir de instrucciones en lenguaje natural, aprovechando su entrenamiento especifico en trayectorias de terminal y su contexto de hasta 16.384 tokens de entrenamiento.
- Automatizacion de tareas de administracion de sistemas: generacion de scripts de bash, comprobaciones de estado y secuencias de diagnostico, con la recomendacion del autor de revisar los comandos antes de ejecutarlos en un entorno aislado.
- Agente de resolucion de incidencias en contenedores o entornos de CI/CD: el modelo puede encadenar pasos de terminal para reproducir y diagnosticar fallos, dado su entrenamiento sobre trayectorias multi-paso.
- Generacion de documentacion tecnica a partir de transcripciones de terminal: convertir sesiones de comandos en guias paso a paso.
- Formacion y evaluacion de agentes de terminal: usar el checkpoint como referencia o base para comparar estrategias de SFT con trayectorias de profesores como DeepSeek-V3.2.
- Prototipado de asistentes conversacionales especializados en operaciones: integrable mediante la plantilla de chat de Qwen3.5 con el modo de pensamiento desactivado para coincidir con el entrenamiento.
- Investigacion sobre destilacion de trayectorias: el modelo sirve como estudiante en experimentos de SFT con datos generados por profesores, dado que el autor publica detalles del ciclo de entrenamiento y checkpoints intermedios (epocas 1, 3 y 7).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 55,6 GB en safetensors, lo que sugiere pesos en precision de 16 bits para un modelo de ~27B. La VRAM real dependera de la cuantizacion elegida.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 27B en 16 bits requiere del orden de 54 GB solo para pesos, por lo que encajaria en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo cabria con cuantizacion agresiva (no verificada por el autor).
- Cabe en consumer GPU: no disponible; no se han publicado pesos cuantizados ni estimaciones.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-7 | ~27B (no verificado) | No disponible (entrenamiento a 16.384) | SFT para tareas de terminal | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-27B (base) | ~27B | No disponible | Modelo generalista multimodal | Apache 2.0 | Hugging Face |
| Modelos de la familia Qwen3.5 de menor tamano | No disponible | No disponible | Generalistas | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos especializados en terminal con los que contrastar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un SFT sobre trayectorias de un profesor concreto (DeepSeek-V3.2), puede heredar sesgos y estilos de ese profesor.
- Riesgo de alucinacion: el autor recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado, lo que implica riesgo de comandos incorrectos o peligrosos.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; la longitud de contexto de inferencia no esta documentada y el entrenamiento se limita a 16.384 tokens.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint Qwen3.5 original; los pesos han sido modificados mediante SFT. El paquete excluye el estado del optimizador y los registros de entrenamiento.
- Caveat para produccion: el checkpoint corresponde a la epoca 7 de un ciclo de entrenamiento; no se han publicado evaluaciones de calidad ni benchmarks. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- El recuento de parametros no esta verificado por el autor; no debe inferirse el tamano ni la VRAM a partir del tamano del repo.
- Para coincidir con el entrenamiento debe usarse la plantilla de chat de Qwen3.5 con `enable_thinking=False`; usar otro modo puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296
- Conjunto de datos original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k
