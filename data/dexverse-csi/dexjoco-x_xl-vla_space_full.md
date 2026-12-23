# Dexverse-CSI/DexJoCo-X_XL-VLA_space_full

## Resumen

DexJoCo-X_XL-VLA_space_full es un conjunto de espacios latentes compartidos para manos robóticas (32 dimensiones) desarrollado por Dexverse-CSI, asociado al proyecto de manipulación diestra DexJoCo-X. No es un modelo de lenguaje generativo, sino un componente de tipo VLA (vision-language-action) que codifica y decodifica poses articulares de mano en un espacio latente común entre distintas morfologías de mano robótica (cross-embodiment).

El repositorio contiene tres carpetas con pesos entrenados (`right_single/`, `right_bimanual/` y `left_bimanual/`), cada una con un `model.pt`, un `hands.json` con el orden y los límites articulares, y un `settings.json`. Los espacios se entrenaron sobre 21 celdas de entrenamiento por carpeta, cubriendo siete manos distintas: allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand.

Su relevancia radica en que permite reutilizar políticas de manipulación entre manos con cinemática distinta mediante un cuello de botella latente de 32-D, con errores de codificación-decodificación inferiores a 1 grado en las acciones de demostración. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XL-VLA con espacio latente compartido de 32-D por lado de mano |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

La model card indica que la estructura del modelo y los pesos de la función de pérdida son los de XL-VLA, y que este repositorio aporta los espacios de mano compartidos (32-D latente) para DexJoCo-X, uno por lado de mano. Cada carpeta corresponde a una configuración de tarea: `right_single/` para tareas de un brazo con mano derecha, `right_bimanual/` para tareas bimanuales con mano derecha y `left_bimanual/` para tareas bimanuales con mano izquierda.

El entrenamiento utilizó las demos 0-49 de cada celda de entrenamiento, con cada lote compuesto al 50 % por poses de demostración y al 50 % por poses articulares aleatorias. Se ejecutaron 30000 pasos con tamaño de lote 1024, optimizador AdamW con planificador OneCycle y un 5 % de warmup, a una tasa de aprendizaje de 3e-4, tomando el último paso. Las celdas de validación (held-out) figuran como "none" en las tres carpetas, por lo que no hay evaluación fuera de las celdas de entrenamiento reportada.

## Capacidades

- Codificación y decodificación de poses articulares de mano en un espacio latente compartido de 32 dimensiones.
- Transferencia entre morfologías (cross-embodiment) para siete manos: allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand.
- Soporte de configuración bimanual combinando `right_bimanual/` y `left_bimanual/`.
- Soporte de tareas de un solo brazo mediante `right_single/`.
- Metadatos de cinemática por carpeta mediante `hands.json` (orden y límites articulares).
- No se documentan capacidades de generación de texto, razonamiento, visión, tool calling ni agentes.

## Casos de uso

- Transferencia de políticas entre manos: el espacio latente de 32-D permite mapear una trayectoria entrenada en una mano (por ejemplo, allegro) a otra morfología (por ejemplo, leap) sin reentrenar la política completa, usando `hands.json` para respetar los límites articulares de destino.
- Control bimanual coordinado: combinando `right_bimanual/` y `left_bimanual/` se pueden generar políticas para tareas que requieren dos manos, con un error medio de codificación-decodificación de 0.35 grados en la mano derecha y 0.39 en la izquierda.
- Manipulación diestra de un solo brazo: `right_single/` sirve para tareas de precisión con una sola mano derecha, con error medio de 0.47 grados y peor caso de 0.93 grados sobre las acciones de demostración.
- Compresión de acciones para aprendizaje por imitación: representar acciones de alta dimensión en un vector de 32-D reduce el espacio de salida de la política y facilita el entrenamiento con demos limitadas (50 demos por celda).
- Estandarización de datasets multi-mano: el espacio común permite agregar demostraciones de distintas manos en un único formato latente para entrenar políticas posteriores.
- Integración en pipelines de robótica simulada (DexJoCo-X): los espacios actúan como interfaz entre el simulador y el controlador articular, con `settings.json` y `hands.json` definiendo la configuración de despliegue.

## Benchmarks y rendimiento

La model card reporta errores de codificación-decodificación sobre las acciones de demostración (error articular medio, en grados):

| Carpeta | Celdas de entrenamiento, media | Celdas de entrenamiento, peor caso | Celdas held-out |
|---|---|---|---|
| `right_single/` | 0.47 | 0.93 | - |
| `right_bimanual/` | 0.35 | 0.77 | - |
| `left_bimanual/` | 0.39 | 0.77 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0.0 GB y no se detalla el tamaño de los pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; los pesos se distribuyen en formato PyTorch (`model.pt`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los espacios latentes compartidos para manos robóticas de este tipo no tienen alternativas identificadas en la información disponible.

## Limitaciones y advertencias

- No hay celdas held-out en ninguna de las tres carpetas, por lo que no existe evidencia de generalización fuera de las celdas de entrenamiento.
- La licencia no está especificada, lo que impide determinar si el uso comercial está permitido.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- El error de codificación-decodificación se mide únicamente sobre acciones de demostración; no se reporta rendimiento en ejecución real ni en tareas cerradas.
- Los espacios están restringidos a las siete manos listadas; su uso con otras morfologías no está documentado.
- No se dispone de información sobre sesgos, comportamiento en condiciones fuera de distribución ni robustez ante ruido en las observaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_full
