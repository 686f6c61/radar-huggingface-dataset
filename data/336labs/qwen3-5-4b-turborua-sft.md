# 336labs/Qwen3.5-4B-TurboRUA-SFT

## Resumen

Qwen3.5-4B-TurboRUA-SFT es un modelo vision-lenguaje de 4B parámetros desarrollado por 336labs como checkpoint de arranque (cold-start) del proyecto TurboRUA, un agente robótico "tool-free" que controla un brazo robótico directamente a partir de imágenes de cámara, sin pila de percepción externa ni primitivas de movimiento. El modelo se ha afinado por supervisión (SFT) sobre Qwen/Qwen3.5-4B y es el punto de partida del RL online de TurboRUA; el agente final es Qwen3.5-4B-TurboRUA-RL.

Cada turno de una episodio es un paso de conversación: el modelo recibe el estado del robot en JSON (posición del brazo en cm, orientación en rad, apertura de pinza en cm) y dos imágenes de cámara (`[agentview]` y `[wrist]`), razona y emite exactamente un bloque JSON con el cambio de cada magnitud. Resuelve el problema de operar un manipulador con un VLM de tamaño reducido, sin herramientas externas, manteniendo latencias de un solo dígito por acción.

Es relevante porque demuestra que un modelo de 4B puede competir con agentes robóticos mucho mayores (PEAR de 27B) en benchmarks LIBERO, con una latencia media de 11,79 s por acción en una RTX 5090 y licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.5) con encoder de imagen; MTP deshabilitado en configuracion |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB con config, chat template, tokenizer y processor) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer vision-lenguaje que procesa entradas image-text-to-text. El checkpoint TurboRUA-SFT se ha afinado por supervisión sobre las configuraciones `teacher_sampling`, `student_sampling`, `expert_libero_official` y `expert_extra` del dataset 336labs/TurboRUA-Data, y corresponde al final de la época 4. Los pesos MTP (multi-token prediction) y el estado del optimizador se han excluido del repositorio, y MTP está desactivado en la configuración de inferencia.

La innovación central es el diseño de agente "tool-free": el modelo no invoca herramientas ni APIs de percepción o planificación de movimiento; en su lugar, cada turno consume el estado proprioceptivo del robot y dos vistas de cámara y produce directamente un delta de acción en JSON. El chat template incluido (`chat_template.jinja`) conserva el razonamiento de todos los turnos previos del asistente en contexto, replicando el formato de entrenamiento. La evaluación se realiza con temperatura 1.0 y top-p 0.95.

## Capacidades

- Generación de texto y razonamiento multimodal: interpreta imágenes de cámara junto con estado numérico del robot.
- Control de brazo robótico: emite acciones como deltas de posición (x, y, z), orientación (roll, pitch, yaw) y apertura de pinza en un bloque `json`.
- Razonamiento multi-turno: cada episodio es una conversación donde el modelo mantiene el historial de razonamiento previo.
- Comprensión de instrucciones de tarea en lenguaje natural incluidas en el system prompt.
- Capacidad de seguir un formato estricto de respuesta (bloque JSON cercado) con una sola acción por turno.
- Soporte de tool calling / function calling: no disponible; el diseño es explícitamente "tool-free".
- Capacidades multilingües: solo inglés (`en`).
- Capacidades especiales: agente de uso robótico (robot-use agent) orientado a manipulación en simulador LIBERO; no se documentan modos thinking explícitos ni visión más allá de las cámaras del robot.

## Casos de uso

- Manipulación robótica en simulador LIBERO: el modelo actúa como política de control directa en las suites Spatial, Object, Goal y Long, leyendo estado y cámaras y emitiendo deltas de acción; es adecuado por su tasa de éxito de 72,3 % en LIBERO con un solo modelo de 4B.
- Investigación en agentes robóticos tool-free: sirve como checkpoint de partida para RL online, tal como lo usa el propio proyecto TurboRUA para producir su versión RL.
- Prototipado de control de brazos de bajo coste: al requerir solo una RTX 5090 y ~11,79 s por acción, permite iterar en laboratorios con hardware consumer antes de escalar.
- Evaluación de robustez ante perturbaciones: su rendimiento en LIBERO-Plus (66,4 %) y LIBERO-Para (58,3 %) lo hace útil para estudiar generalización a escenas y paráfrasis no vistas.
- Generación de datos de imitación: al producir trayectorias de acción en formato JSON estructurado, puede emplearse para generar demostraciones sintéticas en pipelines de aprendizaje por imitación.
- Benchmarking de VLMs en robótica: como línea base de 4B frente a modelos de 27B como PEAR, permite comparar coste computacional frente a tasa de éxito en entornos reproducibles.

## Benchmarks y rendimiento

Tasa de éxito (%) sin herramientas externas. Latencia media por acción en una RTX 5090.

| Modelo | Spatial | Object | Goal | Long | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| PEAR (27B) | 85,8 | 97,0 | 61,4 | 53,2 | 74,4 | 63,9 | 60,2 | 31,02 |
| TurboRUA-SFT (este modelo) | 87,6 | 95,2 | 63,2 | 43,0 | 72,3 | 66,4 | 58,3 | 11,79 |
| TurboRUA-RL | 86,0 | 95,4 | 66,0 | 51,2 | 74,7 | 68,9 | 63,3 | 8,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo de pesos ocupa 10,4 GB en safetensors, por lo que en precisión completa se requiere al menos ese orden de magnitud más overhead de activaciones.
- GPU recomendadas: RTX 5090 es la GPU de referencia documentada para las latencias publicadas; no se especifican A100 ni H100.
- Cabe en GPU consumer: sí, según la latencia medida en una RTX 5090; no se detallan otros modelos consumer.
- Opciones de despliegue: Transformers (validado con la versión 5.10.4) mediante `AutoModelForImageTextToText` y `AutoProcessor`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,79 s de media por acción en RTX 5090 con el agente completo; no se publica throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LIBERO | LIBERO-Plus | LIBERO-Para | Latencia (s) | Licencia |
|---|---|---|---|---|---|---|---|
| TurboRUA-SFT (este modelo) | 4B (5,17B en metadatos) | no disponible | 72,3 | 66,4 | 58,3 | 11,79 | apache-2.0 |
| TurboRUA-RL | 4B (misma base) | no disponible | 74,7 | 68,9 | 63,3 | 8,62 | apache-2.0 (segun coleccion) |
| PEAR | 27B | no disponible | 74,4 | 63,9 | 60,2 | 31,02 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo en inglés y en entornos LIBERO, puede no generalizar a otros idiomas ni a dominios robóticos distintos.
- Riesgo de alucinación: el modelo emite acciones en JSON; una acción mal formada o incoherente puede traducirse directamente en movimientos erróneos del brazo, sin capa de validación documentada.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible; el rendimiento cae en la suite Long (43,0 % frente a 51,2 % de TurboRUA-RL y 53,2 % de PEAR).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones de Qwen/Qwen3.5-4B; conviene revisar la licencia del modelo base.
- Caveats para producción: es un checkpoint intermedio de SFT, no el agente final; el autor recomienda usar TurboRUA-RL para el agente definitivo. La latencia de 11,79 s por acción limita aplicaciones de control en tiempo real. El modelo se ha validado en simulador LIBERO; no hay evidencia de despliegue en robot físico. Los pesos MTP están excluidos y desactivados.

## Enlaces

- Hugging Face: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-SFT
- Modelo RL final: https://huggingface.co/336labs/Qwen3.5-4B-TurboRUA-RL
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/336labs/TurboRUA-Data
- Colección TurboRUA: https://huggingface.co/collections/336labs/turborua
- Repositorio GitHub: https://github.com/Littleor/TurboRUA
- Página del proyecto: https://littleor.github.io/TurboRUA/
- Paper (PDF): https://github.com/Littleor/TurboRUA/blob/main/assets/turborua-paper.pdf
