# myx160/pi05-pap-merged-rtc

## Resumen

Pi0.5 PAP merged-data RTC policy es un modelo de política robótica (vision-language-action) derivado de la familia Pi0.5 de Physical Intelligence, publicado por el usuario myx160 en Hugging Face. Se trata de un ajuste fino de parámetros completos sobre el modelo base `myx160/pi05-pap-rtc`, entrenado con el dataset propio `myx160/pap_1112_1116_merged` (403 episodios, 105.742 frames). El modelo resuelve el problema de generar comandos de acción absolutos para un robot a partir de tres cámaras RGB, el estado medido del robot y una instrucción textual.

El checkpoint publicado corresponde al paso global 30.000, resultado de 15.000 actualizaciones nuevas tras restaurar el modelo original PAP step15000 y su estado Adam. El autor indica que el objetivo de entrenamiento continúa hasta el paso 35.000, por lo que esta es una release intermedia. La inferencia se ejecuta con JAX sobre el stack OpenPI, con un runtime empaquetado que incluye tokenizador local, ejemplos de servidor/cliente y un ejemplo offline emparejado.

La relevancia de esta ficha radica en que documenta un caso concreto de fine-tuning de un VLA sobre hardware de gama alta (dos A100 80 GB) con un contrato de interfaz muy específico: horizonte de 24 acciones a 30 Hz, prefijo de 12 comandos comprometidos y postfijo de 12 comandos predichos. No es un modelo de propósito general, sino una política de control entrenada para un robot y un dataset concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (Pi0.5) sobre JAX, transformer con adaptaciones locales de RTC y PAP |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo recibe instrucciones en texto; no se declaran idiomas) |
| Licencia | no disponible (el repo incluye `runtime/OPENPI_LICENSE`) |
| Formato de pesos | Orbax (`params/`), snapshot por revisiones/tags (p. ej. `step-030000`) |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia Pi0.5 implementado en JAX sobre el código de OpenPI (commit `215abfb217dbac7d5f1273282331b9b1866c0479`), con adaptaciones locales en tiempo de entrenamiento para RTC (real-time chunking) y PAP. La entrada son tres imágenes RGB (`cam_left_high`, `cam_left_wrist`, `cam_right_wrist`), el estado medido del robot en 16 dimensiones, el texto de la tarea y un prefijo de 12 comandos absolutos futuros ya comprometidos. La salida son comandos absolutos en crudo: un horizonte de 24 acciones (prefijo de 12 limpio más postfijo de 12 predicho). Internamente la dimensión de acción es 32 y la dimensión de robot es 16; los primeros 14 joints se codifican como delta y los grippers permanecen absolutos.

El entrenamiento consistió en ajuste fino de parámetros completos con JAX, dos GPUs A100 de 80 GB, paralelismo de datos puro, batch de 96 (48 por GPU), recomputación de activaciones y EMA desactivada. Se usaron los 403 episodios y 105.742 frames del dataset. Se restauró el modelo original step15000 y su estado Adam, con un warmup de 1.000 pasos hasta 2,5e-5 y decaimiento coseno hasta 2,5e-6 en el paso global 35.000, guardando cada 2.500 actualizaciones nuevas. El estado Adam se excluye de la release pública.

## Capacidades

- Generación de comandos de acción absolutos para control robótico a 30 Hz, con horizonte de 24 pasos.
- Fusión de tres vistas RGB (alta izquierda, muñeca izquierda, muñeca derecha) con estado medido del robot.
- Condicionamiento por instrucción textual de tarea.
- Soporte de prefijo de comandos comprometidos (RTC): respeta el prefijo de 12 acciones y predice el postfijo de 12.
- Inferencia offline verificable con entradas sintéticas y salida de referencia sembrada en CPU (10 pasos de muestreo).
- Servidor y cliente HTTP incluidos en el runtime (`serve.py`, `client_example.py`).
- No se declaran capacidades de tool calling, agentes multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Control de robot manipulador en bucle cerrado: el modelo recibe las tres cámaras y el estado en 16 dimensiones y emite comandos absolutos; el bucle de control debe añadir solo el postfijo de 12 comandos a la cola correspondiente, ya que el paquete no implementa planificación de cola ni control de arranque en frío.
- Replay y validación de dataset: el runtime acepta campos auxiliares en unidades crudas del robot para reproducir episodios del dataset, útil para auditar la normalización `pap_merged_gripper_v3`.
- Verificación de preprocesado en CI: `verify_preprocessing.py` y el ejemplo offline con `preprocessed_reference.npz` y `reference_output.npz` permiten comprobar formas, finitud y preservación del prefijo sin GPU.
- Despliegue de política como servicio: `serve.py` expone la inferencia por HTTP en localhost, lo que facilita integrarla en un orquestador de robot que consuma el cliente de ejemplo.
- Investigación en chunking en tiempo real: el modelo incorpora RTC en entrenamiento, por lo que sirve para estudiar cómo afecta el prefijo comprometido a la estabilidad de las predicciones.
- Fine-tuning posterior: al estar publicado con procedencia y locks de dependencias, puede usarse como punto de partida para nuevos ajustes sobre el mismo dataset o sobre datos adicionales.
- Comparación offline entre checkpoints: la estructura de tags por snapshot (`step-030000`) permite descargar checkpoints fijos y comparar salidas con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el éxito en tareas de robot y la generalización a datos retenidos no han sido evaluados, y que los 403 episodios se usaron íntegramente para entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 74,7 GB y el entrenamiento usó dos A100 de 80 GB con batch 96 y recomputación de activaciones.
- GPU recomendadas: A100 80 GB (usadas en entrenamiento); el runtime fija wheels CUDA 12 y requiere driver NVIDIA compatible.
- Cabe en GPU de consumo: no confirmado; no se documenta una ruta de cuantización ni un tamaño de checkpoint por GPU.
- Despliegue: JAX sobre OpenPI, con `runtime/serve.py` (servidor HTTP) y `runtime/client_example.py`; también se puede ejecutar en CPU (`JAX_PLATFORMS=cpu`) para verificación de preprocesado, aunque la inferencia real se documenta con `CUDA_VISIBLE_DEVICES`.
- Entorno: Linux x86_64, Python 3.11, `uv` con `--locked`, dependencias fijadas en `runtime/uv.lock` y `runtime/requirements.lock`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myx160/pi05-pap-merged-rtc | 3.353.433.872 | no disponible | VLA robótico (Pi0.5) | no disponible | Hugging Face, 83 descargas |
| myx160/pi05-pap-rtc (modelo base) | no disponible | no disponible | VLA robótico (Pi0.5) | no disponible | Hugging Face |
| OpenPI (Physical Intelligence) | no disponible | no disponible | Stack VLA de referencia | ver `runtime/OPENPI_LICENSE` | GitHub |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas alternativas.

## Limitaciones y advertencias

- No es un modelo de propósito general: está entrenado para un robot, un dataset y un contrato de interfaz concretos; fuera de ese entorno su utilidad no está validada.
- No se han evaluado el éxito en tareas de robot ni la generalización a datos retenidos; todos los episodios se usaron para entrenamiento.
- El checkpoint es intermedio (paso global 30.000 de un objetivo de 35.000); puede cambiar en releases posteriores.
- La normalización es específica: debe usarse `pap_merged_gripper_v3` y no las estadísticas del modelo antiguo; mezclar unidades (el dataset guarda grippers en 0–1 y el runtime acepta unidades originales) produce resultados incorrectos.
- El paquete no implementa planificación de cola del robot ni control de arranque en frío; el integrador debe añadir solo el postfijo a la cola correspondiente.
- La salida de referencia en CPU no es un criterio de aceptación bit a bit para GPU: los valores del postfijo pueden variar según versión de GPU y compilador.
- Licencia no declarada en los metadatos de Hugging Face; el uso comercial requiere revisar `runtime/OPENPI_LICENSE` y la licencia del modelo base.
- El estado Adam se excluye de la release, por lo que no es directamente reanudable para entrenamiento sin reconstruirlo.
- No se declaran idiomas soportados ni sesgos conocidos; el riesgo de alucinación en el sentido textual no aplica, pero sí el riesgo de comandos de acción incorrectos.
- Requiere Linux x86_64, Python 3.11 y driver NVIDIA compatible con CUDA 12; la validación en entorno limpio no está garantizada más allá de lo registrado en `validation.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myx160/pi05-pap-merged-rtc
- Modelo base: https://huggingface.co/myx160/pi05-pap-rtc
- Dataset: https://huggingface.co/datasets/myx160/pap_1112_1116_merged
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Commit de OpenPI referenciado: `215abfb217dbac7d5f1273282331b9b1866c0479`
- Documentación de interfaz: `INTERFACE.md` dentro del repositorio del modelo
- Ejemplo offline: `runtime/examples/synthetic_request.npz`, `preprocessed_reference.npz`, `reference_output.npz`
- Metadatos de validación: `runtime/validation.json`, `runtime/provenance.json`, `checkpoint_info.json`
