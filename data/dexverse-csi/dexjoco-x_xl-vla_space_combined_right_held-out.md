# Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_held-out

## Resumen

DexJoCo-X_XL-VLA_space_combined_right_held-out es un espacio de latentes (space) de un modelo de tipo VLA (Vision-Language-Action) orientado a manipulación diestra robótica, publicado por Dexverse-CSI dentro del benchmark DexJoCo-X. El artefacto corresponde específicamente a la mano derecha de una política combinada entrenada de forma conjunta sobre 36 celdas de tareas de un solo brazo y bimanuales, con datos de demostración de mano derecha.

El modelo emplea un espacio latente de mano de tipo XL-VLA con 32 dimensiones, que codifica las poses y configuraciones de la mano para transferir entre distintas morfologías (cross-embodiment). La relevancia reside en que el mismo espacio se evalúa en configuraciones no vistas durante el entrenamiento (held-out), permitiendo medir el error de codificación-decodificación de la mano entre distintos modelos de mano como xhand, allegro y wuji.

La publicación tiene fecha del 24 de diciembre de 2026, no registra descargas ni interacciones y el repositorio no contiene pesos visibles (tamaño 0,0 GB), por lo que debe considerarse un artefacto de espacio/representación más que un checkpoint de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) con espacio latente de mano de 32 dimensiones (XL-VLA hand latent) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB) |

## Arquitectura y entrenamiento

Se trata de la componente derecha de una política VLA combinada que mapea observaciones a acciones de manipulación en un espacio latente de mano de 32 dimensiones. El objetivo del espacio es representar configuraciones de mano heterogéneas (xhand, allegro, wuji) dentro de una representación común de baja dimensión, de modo que una misma política pueda operar sobre manos distintas (cross-embodiment).

El entrenamiento cubre 36 celdas con demostraciones de tareas de un brazo y bimanuales para la mano derecha. Las celdas held-out, excluidas del entrenamiento, son: hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji, bimanual_microwave_cook:xhand, bimanual_photograph:allegro y bimanual_unlock_ipad:wuji. El error de codificación-decodificación del espacio latente es de media 0,46 grados y peor caso 1,01 grados en las celdas de entrenamiento; en las celdas held-out los errores son 2,25 grados (hammer_nail:xhand), 1,02 grados (pick_bucket:allegro), 4,20 grados (single_hand_hanoi:wuji), 3,02 grados (bimanual_microwave_cook:xhand), 1,08 grados (bimanual_photograph:allegro) y 0,66 grados (bimanual_unlock_ipad:wuji). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Representación latente de pose/mano derecha en 32 dimensiones para transferencia entre morfologías (xhand, allegro, wuji).
- Soporte de políticas entrenadas de forma conjunta sobre tareas de un solo brazo y bimanuales.
- Evaluación de generalización a configuraciones held-out mediante error de codificación-decodificación en grados.
- Base para inferencia de acciones en manipulación diestra robótica dentro del benchmark DexJoCo-X.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes multi-paso ni multilingüismo.
- No se documentan modos de razonamiento, visión ni audio.

## Casos de uso

- Manipulación con una sola mano en manos xhand: usar el espacio latente para codificar y decodificar poses de mano derecha durante tareas como hammer_nail, aprovechando que el error de codificación es de 0,46 grados de media en celdas de entrenamiento.
- Políticas bimanuales de cocina: emplear el espacio como representación de la mano derecha en tareas bimanual_microwave_cook, donde el error held-out es de 3,02 grados.
- Manipulación fotográfica bimanual: validar el espacio en bimanual_photograph con mano allegro, con error held-out de 1,08 grados.
- Desbloqueo de dispositivos bimanual: emplear la mano derecha del espacio en bimanual_unlock_ipad con mano wuji, donde el error held-out es 0,66 grados.
- Investigación en cross-embodiment: medir la degradación del espacio latente al transferir entre morfologías, comparando los errores de xhand, allegro y wuji.
- Reconstrucción de poses de mano para grabación de demostraciones: usar el decoder del espacio para convertir representaciones latentes en ángulos articulares de la mano derecha durante la recogida de datos.
- Evaluación de benchmarks de manipulación diestra: comparar el error de codificación-decodificación de la política combinada frente a políticas específicas por tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Como métricas de error del espacio latente sí se reportan los errores de codificación-decodificación en grados:

| Celda | Error (grados) |
|---|---|
| Entrenamiento (media) | 0,46 |
| Entrenamiento (peor caso) | 1,01 |
| hammer_nail:xhand (held-out) | 2,25 |
| pick_bucket:allegro (held-out) | 1,02 |
| single_hand_hanoi:wuji (held-out) | 4,20 |
| bimanual_microwave_cook:xhand (held-out) | 3,02 |
| bimanual_photograph:allegro (held-out) | 1,08 |
| bimanual_unlock_ipad:wuji (held-out) | 0,66 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 0,0 GB y no contiene pesos, por lo que las estimaciones de memoria no pueden calcularse con los datos proporcionados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_combined_right_held-out | no disponible | no disponible | Error de codificación-decodificación de 0,46 grados de media en entrenamiento; 0,66-4,20 grados en held-out | no disponible | Repositorio Hugging Face (0,0 GB) |
| DexJoCo-X_XL-VLA_space_combined_left_held-out | no disponible | no disponible | no disponible | no disponible | Repositorio Hugging Face |
| Otros modelos VLA de manipulación diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto corresponde únicamente a la mano derecha; la mano izquierda debe obtenerse del espacio combined_left_held-out.
- El repositorio no contiene pesos visibles (tamaño 0,0 GB), por lo que no es directamente utilizable para inferencia sin los archivos adicionales del proyecto.
- El error de codificación-decodificación aumenta en las configuraciones held-out; en particular, single_hand_hanoi:wuji alcanza 4,20 grados, lo que puede degradar tareas de precisión.
- La licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- No se documentan idiomas ni datos de sesgo.
- No se documenta el número de parámetros, la arquitectura completa del VLA ni el contexto, lo que limita estimaciones de coste y latencia.
- El modelo está orientado a manipulación robótica; no se documentan capacidades de lenguaje general ni de visión.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_held-out
- Espacio de la mano izquierda: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_held-out
- Fichero de configuración de entrenamiento: settings.json (referenciado en la model card, sin URL directa disponible)
