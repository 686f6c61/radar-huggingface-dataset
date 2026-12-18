# CypressLI/pi05-safe-pruner-60

## Resumen

CypressLI/pi05-safe-pruner-60 es una adaptación del modelo de robótica π0.5 (pi05) que aplica la técnica SAFE-Pruner con una ratio de poda configurada del 60 %. El modelo parte del checkpoint base maple0617/pi05-robot32-30k y no constituye un entrenamiento nuevo: la poda se aplica en tiempo de inferencia sobre los pesos originales, de modo que el repositorio almacena los tensores sin reducir. El paquete se distribuye como un ZIP de 12,4 GB (24,9 GB de tamaño total del repo) con checkpoint, estadísticas de normalización, tokenizador, código de inferencia, configuración, ejemplos y registros de verificación.

La relevancia de esta ficha es limitada: se trata de una adaptación de despliegue no oficial, con cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y sin validación en bucle cerrado sobre robot físico. El autor indica explícitamente que los registros de validación cubren únicamente replay offline de demostraciones reales y comprobaciones de consistencia del paquete. Aun así, el modelo es técnicamente interesante para quienes investigan poda de tokens visuales en políticas de visión-lenguaje-acción (VLA) para manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA π0.5 (pi05) con poda de tokens visuales en inferencia (SAFE-Pruner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: RGB de cámara head, left-wrist y right-wrist) |
| Tipos de cuantizacion | no disponible (pesos originales sin reducir; la poda se aplica en inferencia) |
| Idiomas soportados | no disponible (instrucciones de tarea en inglés) |
| Licencia | no disponible (se preservan las licencias y avisos del checkpoint upstream dentro del ZIP) |
| Formato de pesos | checkpoint original del base model; paquete distribuido como ZIP con checkpoint, tokenizador y estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo es una adaptación de π0.5, una política de visión-lenguaje-acción orientada a control robótico. Sobre el checkpoint maple0617/pi05-robot32-30k (revisión `5b4dab1e938b1f1b8b8e51564860c1b9929c3c3d`) se aplica SAFE-Pruner con una ratio configurada del 60 % para podar tokens visuales durante la inferencia. El autor advierte que la ratio configurada no equivale a la ratio real de poda entre capas. No se ha realizado un entrenamiento adicional: los tensores de pesos almacenados no se reducen y la poda es una transformación en tiempo de ejecución.

La inferencia usa batch size 1, un chunk de acciones de 50 pasos y 10 pasos de denoising, manteniendo las convenciones de entrada y de coordenadas de acción del checkpoint puro de robot. La entrada son imágenes RGB de tres cámaras (head, muñeca izquierda y muñeca derecha). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de acciones robóticas a partir de observaciones RGB multi-cámara (head, left-wrist, right-wrist) y una instrucción de tarea en lenguaje natural.
- Ejecución de seis tareas nombradas con instrucciones en inglés que coinciden con el despliegue TurboVLA ROKAE; el policy resuelve el parámetro `task=` directamente y mantiene compatibilidad con la API de prompt explícita.
- Poda de tokens visuales en inferencia con ratio configurada del 60 % (SAFE-Pruner), pensada para reducir coste computacional sin reentrenar.
- Inferencia offline sobre ficheros NPZ (`scripts/infer_npz.py`) con warmup y salida en NPZ/JSON que registra `instruction` y `task_name`.
- Gestión de episodios mediante `policy.reset()` al inicio de cada episodio; la instrucción debe mantenerse constante dentro de un episodio.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Replay offline de demostraciones reales de robot: el paquete incluye `scripts/infer_npz.py` y un ejemplo `examples/input.npz` que permite reproducir predicciones de acciones sobre grabaciones sin enviar comandos a un robot físico, útil para validar la poda antes de desplegar.
- Evaluación de técnicas de poda de tokens visuales: investigadores que comparan SAFE-Pruner al 60 % frente al checkpoint base maple0617/pi05-robot32-30k pueden usar el mismo checkpoint y aislar el efecto de la poda en la calidad de las acciones generadas.
- Integración en pipelines de despliegue VLA: las seis tareas nombradas (`dual_arm_block_cup_placement` y el resto del conjunto TurboVLA ROKAE) permiten seleccionar la instrucción por identificador mediante `task=`, lo que simplifica la orquestación en un controlador de robot de doble brazo.
- Prototipado de manipulación con doble brazo: el chunk de 50 pasos de acción y las 10 iteraciones de denoising ofrecen una planificación de trayectoria de horizonte medio adecuada para tareas de colocación de objetos (por ejemplo, block cup placement).
- Verificación de integridad de paquetes de modelos: el ZIP incluye `SHA256SUMS`, `scripts/verify_package.py` y registros de verificación, lo que permite auditar la reproducibilidad de un despliegue antes de conectarlo a hardware.
- Investigación en eficiencia de políticas robóticas: la poda en inferencia sin reentrenamiento es un caso de estudio para medir el compromiso entre coste de cómputo y precisión en tareas de manipulación, siempre que se complemente con validación en bucle cerrado que el autor no ha realizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta 28 comprobaciones de parseo de prompt e interfaz por paquete con backend numérico simulado (mock), además de comprobaciones de integridad del archivo y de hashes de los ficheros originales. No se realizó ninguna prueba nueva de forward en GPU ni de robot físico para la actualización de enrutado de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ZIP ocupa 12.454.275.084 bytes (aproximadamente 11,6 GiB) y el repo 24,9 GB, lo que da una cota inferior del orden de decenas de GB en GPU para cargar el checkpoint completo sin cuantizar.
- GPU recomendadas: no disponible; el ejemplo de ejecución usa `CUDA_VISIBLE_DEVICES=0` con batch size 1, sin especificar modelo de GPU.
- Cabe en GPU consumer: no disponible; no se documenta huella de memoria ni cuantización.
- Opciones de despliegue: el paquete proporciona su propio entorno con `requirements.lock.txt`, `scripts/verify_package.py`, `scripts/infer_npz.py` y `scripts/select_prompt.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA de este tipo).
- Latencia y throughput: no disponibles; solo se indica batch size 1, chunk de 50 pasos y 10 pasos de denoising, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Poda | Licencia | Disponibilidad |
|---|---|---|---|---|
| CypressLI/pi05-safe-pruner-60 | Adaptación π0.5 con SAFE-Pruner al 60 % en inferencia | Sí (60 % configurado, ratio real no equivalente) | no disponible | 0 descargas, 0 likes |
| maple0617/pi05-robot32-30k | Checkpoint base π0.5 de robot | No | no disponible | Modelo base referenciado |
| TurboVLA ROKAE deployment | Despliegue VLA con las mismas seis tareas e instrucciones | No especificado | no disponible | Referenciado por el autor |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La validación cubre únicamente replay offline de demostraciones reales y comprobaciones de consistencia del paquete; no se ha establecido éxito de tarea en bucle cerrado sobre robot físico.
- La ratio de poda configurada (60 %) no es la ratio real de poda entre capas; el efecto real sobre la precisión no está cuantificado.
- La poda se aplica en inferencia y no reduce los tensores almacenados, por lo que el ahorro de memoria en disco no existe y el ahorro de cómputo depende del runtime.
- Es una adaptación de despliegue no oficial del método de poda upstream; no debe citarse como release oficial de SAFE-Pruner.
- Licencia no disponible en la ficha de Hugging Face: los términos aplicables están dentro del ZIP (licencias y avisos del checkpoint upstream). Antes de uso comercial hay que revisar esos ficheros.
- Las instrucciones de tarea están en inglés y asociadas a seis identificadores concretos del despliegue TurboVLA ROKAE; no se documenta generalización a otras tareas ni a otros idiomas.
- Las imágenes deben corresponder a la tarea seleccionada y la instrucción debe permanecer constante dentro de un episodio, con `policy.reset()` obligatorio antes de uno nuevo.
- El ejemplo incluido realiza inferencia offline y no envía comandos a un robot físico; conectar un controlador requiere leer primero `README_先读我.txt` del paquete.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CypressLI/pi05-safe-pruner-60
- Modelo base: https://huggingface.co/maple0617/pi05-robot32-30k
- Paquete de descarga: `pi05_safe_pruner_60-tasks-20261207.zip` (dentro del repositorio)
- Integridad: `SHA256SUMS` (SHA-256 del archivo: `8fd761773ca4fb768c840ffdeb2f62756bbaa8da098aa08ef8814cbfb0f2fcbb`)
