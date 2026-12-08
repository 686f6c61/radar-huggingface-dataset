# langpeu/omx_qr_pick_smolvla_bs32_50k

## Resumen

`langpeu/omx_qr_pick_smolvla_bs32_50k` es una política robótica de tipo vision-language-action (VLA) obtenida por ajuste fino del modelo base `lerobot/smolvla_base`. La desarrolla el usuario `langpeu` y está pensada para una tarea concreta de picking: un brazo robótico ROBOTIS OMX-AI debe coger un cubo con código QR de una ranura numerada y depositarlo en una caja. El modelo no es un LLM de propósito general, sino un controlador que traduce observaciones (imágenes de tres cámaras y estado articular) en comandos de articulaciones.

Con 450 millones de parámetros, se apoya en la arquitectura SmolVLA, que combina un codificador visual, un modelo de lenguaje pequeño y un decodificador de acciones. El entrenamiento se hizo sobre el dataset `langpeu/omx_qr_pick_v1` (90 episodios, 30 por ranura) durante 50.000 pasos con batch 32, acción en chunks de 50 y una tasa de aprendizaje de 1e-4, usando LeRobot 0.6.1 sobre una RTX 4080.

Su relevancia es acotada: sirve como ejemplo reproducible de ajuste fino de SmolVLA para manipulación de precisión guiada por instrucciones en lenguaje natural ("recoge el cubo de la ranura N"), y como punto de partida para quien quiera replicar el pipeline en hardware OMX. La licencia Apache 2.0 facilita su reutilización, aunque el autor no ha publicado todavía métricas de éxito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), ajuste fino de `lerobot/smolvla_base` |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible (instrucciones de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA del checkpoint base: un codificador visual que procesa las tres cámaras (640×480), un modelo de lenguaje que interpreta la instrucción de tarea y un cabezal de acciones que emite comandos articulares. La entrada combina `observation.state` (6 valores de articulaciones) con las imágenes de `camera1` (vista superior), `camera2` (muñeca) y `camera3` (lateral). La salida son 6 objetivos articulares: `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll` y `gripper`. Usa chunks de acción de 50 pasos (`n_action_steps` 50).

El ajuste fino se realizó sobre 90 episodios del dataset `langpeu/omx_qr_pick_v1`, 30 por cada ranura (1, 2 y 4), con 50.000 pasos, batch 32, learning rate 1e-4 y LeRobot 0.6.1. La model card no detalla si hubo RLHF, DPO ni aumentos de datos; tampoco describe la composición exacta del dataset ni el número de tokens o frames totales. La instrucción de tarea se pasa como texto en inglés y el autor indica que debe coincidir con el número de ranura correcto.

## Capacidades

- Control robótico de manipulación: genera comandos articulares de 6 grados de libertad a partir de observaciones visuales y propioceptivas.
- Seguimiento de instrucciones en lenguaje natural para seleccionar la ranura objetivo (1, 2 o 4) mediante la frase de tarea.
- Percepción multi-cámara: integra tres vistas simultáneas (superior, muñeca y lateral) para localizar el cubo QR y la caja.
- Ejecución de secuencias pick-and-place con chunks de 50 acciones, lo que aporta cierta suavidad y continuidad en el movimiento.
- Reconocimiento implícito de códigos QR y de la geometría de la bandeja (aprendido de los episodios, no como módulo explícito).
- No soporta tool calling, agentes multi-paso genéricos, matemáticas, código ni visión general fuera del dominio entrenado.

## Casos de uso

- Automatización de picking en líneas de clasificación: el modelo coge el cubo de la ranura indicada y lo deposita en la caja, adecuado para entornos donde la instrucción de destino cambia por número de ranura.
- Prototipado de flujos de orden picking con brazos OMX: sirve para validar la integración de SmolVLA con LeRobot 0.6.1 y el hardware ROBOTIS antes de escalar a más referencias.
- Investigación en VLA de bajo coste: con 450 M de parámetros y entrenamiento en una RTX 4080, es un punto de partida asequible para estudiar ajuste fino de políticas visión-lenguaje-acción.
- Docencia y demostraciones de robótica: el pipeline reproducible (dataset, hiperparámetros y comando `--policy.path`) permite montar prácticas de manipulación guiada por lenguaje.
- Base para ampliar a nuevas ranuras o productos: el autor sugiere que el modelo se reentrenó ampliando batch y pasos respecto a versiones previas, lo que facilita iterar sobre el mismo esquema.
- Integración en celdas con QR como identificador: al entrenarse con cubos QR, encaja en escenarios donde el código identifica la pieza a manipular, aunque la lectura del QR es implícita y no un módulo verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados aún no se han medido ("아직 측정하지 않음").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (fp32/bf16) el peso ronda 0,9–1,8 GB, por lo que debería caber en GPUs de consumo con holgura, pero no hay cifra publicada.
- GPU de entrenamiento documentada: RTX 4080 (16 GB), usada por el autor con batch 32 y 50.000 pasos.
- GPU recomendadas para inferencia: cualquier GPU con al menos ~4 GB libres es plausible; A100/H100 no son necesarias para este tamaño, aunque no hay mediciones.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060/4080 y superiores; sin confirmación oficial de latencia.
- Opciones de despliegue: LeRobot (librería nativa, `--policy.path=langpeu/omx_qr_pick_smolvla_bs32_50k`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `langpeu/omx_qr_pick_smolvla_bs32_50k` | 450 M | no disponible | Pick-and-place OMX con QR | Apache 2.0 | Hugging Face (46 descargas) |
| `lerobot/smolvla_base` | ~450 M (base) | no disponible | VLA generalista de manipulación | no disponible en la información | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | variable | no disponible | Manipulación específica por tarea | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni métricas de éxito del modelo, y el checkpoint base no aporta cifras en la información proporcionada.

## Limitaciones y advertencias

- Sin métricas de éxito publicadas: el autor declara que los resultados aún no se han medido, por lo que no hay evidencia de rendimiento real en el robot.
- Dominio muy restringido: entrenado solo para tres ranuras (1, 2 y 4) y un tipo de cubo QR; fuera de ese setup es probable que falle.
- Dependencia estricta del hardware y la configuración: los nombres de robot y cámaras (`camera1`, `camera2`, `camera3`) y la resolución 640×480 deben coincidir con los del entrenamiento.
- Instrucciones de tarea en inglés y ligadas al número de ranura; no se documenta soporte multilingüe.
- Riesgo de sobreajuste a las condiciones de iluminación, posiciones y fondo del dataset de 90 episodios.
- Posible alucinación de acciones o trayectorias fuera de distribución; sin sistema de seguridad documentado, requiere supervisión y paradas de emergencia en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` debe verificarse por separado antes de desplegar.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni razonamiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/langpeu/omx_qr_pick_smolvla_bs32_50k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/langpeu/omx_qr_pick_v1
- Librería LeRobot: https://github.com/huggingface/lerobot
