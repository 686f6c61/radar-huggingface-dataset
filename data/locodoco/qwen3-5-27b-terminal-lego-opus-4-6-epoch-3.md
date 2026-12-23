# locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-3

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-3` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-27B publicado por el usuario locodoco, orientado a tareas de terminal en modo texto. El modelo se ha entrenado sobre el subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de `Lego-X/Terminal-Lego-Traj-8k`, con trayectorias generadas por Claude Opus 4.6 como profesor. Es relevante porque muestra el patrón habitual de destilación de trayectorias de agente en dominios acotados (shell y comandos) sobre un modelo base de 27B con licencia Apache 2.0.

El checkpoint corresponde a la época 3 de un entrenamiento que abarca 5.296 tareas por época, con 61,4 millones de tokens de entrada y 19,7 millones de tokens supervisados acumulados en las tres épocas. El modelo conserva la arquitectura multimodal del base (pipeline `image-text-to-text`), aunque la actualización de parámetros se limitó al modelo de texto y a la cabeza de salida.

Al tratarse de un fine-tune de nicho con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un experimento reproducible más que un modelo listo para producción. La model card recomienda usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` y revisar los comandos generados antes de ejecutarlos en un entorno aislado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5 (modelo base multimodal `image-text-to-text`, con pesos de visión y de predicción multi-token congelados durante el SFT) |
| Parametros totales | 27B (según el nombre del modelo base; no verificado en el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; la secuencia máxima de entrenamiento fue de 16.384 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en safetensors sin cuantizar; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (no se declara lista de idiomas en los metadatos) |
| Licencia | Apache 2.0 (heredada del checkpoint original de Qwen3.5) |
| Formato de pesos | safetensors (librería `transformers`); tamaño del repositorio 55,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B y aplica un ajuste fino supervisado sobre trayectorias de terminal. Durante el entrenamiento se actualizaron todos los parámetros del modelo de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token permanecieron congelados. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida, lo que es coherente con un objetivo de imitación de trayectorias de agente.

Los hiperparámetros documentados son: 5.296 tareas por época, 3 épocas completadas, 1.986 pasos de optimizador, 61.367.670 tokens de entrada y 19.745.940 tokens supervisados en total, secuencia máxima de 16.384 tokens y batch global de 8 trayectorias. Se usó AdamW con β = (0,9; 0,95), sin weight decay, 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por época. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento por par estudiante-profesor, arrastrando el estado del optimizador.

El profesor utilizado para generar las trayectorias es Claude Opus 4.6. No se documenta el uso de RLHF, DPO ni otras fases de alineación posteriores al SFT.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecución de tareas de terminal en modo texto: interpretación de instrucciones y emisión de comandos de shell.
- Razonamiento multi-paso orientado a trayectorias de agente, aprendido por imitación de trayectorias de Claude Opus 4.6.
- Modo de razonamiento desactivable: la model card indica usar `enable_thinking=False` para replicar las condiciones de entrenamiento.
- Capacidad multimodal heredada del base (pipeline `image-text-to-text`), aunque los pesos de visión no se actualizaron durante el SFT.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir una instrucción en lenguaje natural y devolver una secuencia de comandos de shell, aprovechando el entrenamiento sobre trayectorias de terminal reales.
- Asistente interactivo de línea de comandos: integrado en una CLI o en un chat de operaciones, gestiona conversaciones multi-turno donde el operador corrige o amplía instrucciones, con un contexto de entrenamiento de hasta 16.384 tokens.
- Generación de scripts de diagnóstico y monitorización: a partir de una descripción del síntoma, produce comandos para inspeccionar logs, procesos, red o disco, útil en runbooks internos.
- Agente de resolución de incidencias en entornos aislados: encadenando varios pasos (identificar el fallo, aplicar un parche, verificar el resultado) en un sandbox o contenedor desechable, siempre con revisión humana de los comandos.
- Evaluación de destilación de trayectorias: como referencia reproducible para investigar cómo se transfieren comportamientos de agente desde un profesor propietario (Claude Opus 4.6) a un modelo abierto de 27B.
- Generación de datos sintéticos de terminal: el modelo puede producir trayectorias candidatas que luego se filtran y revisan para ampliar datasets de entrenamiento de agentes.
- Base para ajustes adicionales específicos de dominio: al estar bajo Apache 2.0 y en formato safetensors estándar, sirve como punto de partida para SFT sobre flujos de terminal propios (por ejemplo, Kubernetes, bases de datos o infraestructura cloud).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 27B en safetensors de precisión completa (el repositorio ocupa 55,6 GB), la carga requiere del orden de 54-56 GB de VRAM; en cuantización de 8 bits bajaría a unos 27-30 GB y en 4 bits a unos 14-16 GB, aunque estas cifras son estimaciones y no están documentadas por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 27B en precisión completa encaja en A100 80 GB, H100 80 GB o H200; en cuantización de 4 bits podría caber en GPUs de consumo con 24 GB (RTX 3090, RTX 4090), sin datos de latencia publicados.
- Cabe en GPU de consumo: no confirmado; dependería de una cuantización no incluida en el repositorio.
- Opciones de despliegue: la librería declarada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-3` | 27B (base) | no disponible (entrenamiento a 16.384) | SFT de terminal sobre trayectorias de Claude Opus 4.6 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-27B | 27B | no disponible en la información | Modelo base generalista y multimodal | Apache 2.0 | Hugging Face (modelo base) |
| Qwen3.5-27B con otros checkpoints de la misma ejecución (épocas 1 y 7) | 27B | no disponible | Mismo SFT, distinto número de épocas | Apache 2.0 | Hugging Face (mencionados en la model card) |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos del fine-tune ni del modelo base.
- Riesgo de alucinación: el modelo genera comandos de shell y la propia model card advierte de revisar los comandos generados antes de ejecutarlos en un entorno aislado; no debe ejecutarse en producción sin supervisión.
- Limitaciones de contexto e idioma: no se declara ventana de contexto oficial ni lista de idiomas soportados; el entrenamiento se realizó con secuencia máxima de 16.384 tokens y no se garantiza el comportamiento más allá de esa longitud.
- Restricciones de licencia: Apache 2.0, heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante SFT sobre el dataset enlazado, por lo que conviene conservar la atribución y la nota de procedencia.
- Caveat de producción: es un experimento de nicho con 0 descargas y 0 likes, sin benchmarks publicados ni validación externa; la ficha no incluye estado del optimizador ni logs de entrenamiento.
- Modo de razonamiento: debe usarse `enable_thinking=False` con la plantilla de chat de Qwen3.5 para replicar las condiciones de entrenamiento; no se documenta el comportamiento con el modo de razonamiento activado.
- Capacidades multimodales: los pesos de visión no se actualizaron, por lo que el comportamiento en tareas de imagen no está validado tras el SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-3
- Modelo base Qwen/Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento (subconjunto `opus`): https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
