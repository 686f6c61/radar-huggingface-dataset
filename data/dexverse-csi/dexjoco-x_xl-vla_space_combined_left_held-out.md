# Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_held-out

## Resumen

DexJoCo-X_XL-VLA_space_combined_left_held-out es un espacio de pesos asociado a una política de robótica (VLA, vision-language-action) entrenada de forma combinada para tareas unimanuales y bimanuales dentro del benchmark DexJoCo-X. Lo publica el usuario Dexverse-CSI en Hugging Face y representa únicamente la mano izquierda de la política combinada; la mano derecha se distribuye en un espacio separado (`DexJoCo-X_XL-VLA_space_combined_right_held-out`). El modelo se etiqueta como «held-out» porque incluye tres celdas de evaluación que no se usaron durante el entrenamiento: `bimanual_microwave_cook:xhand`, `bimanual_photograph:allegro` y `bimanual_unlock_ipad:wuji`.

El interés técnico reside en el planteamiento de *cross-embodiment* y en el uso de un espacio latente de mano de 32 dimensiones («XL-VLA hand latent»), con el que se codifica y decodifica la pose de la mano. El autor reporta un error de codificación-decodificación medio de 0,38 grados en las 18 celdas de entrenamiento (peor caso: 0,78 grados) y errores sensiblemente mayores en las celdas no vistas: 11,12 grados en `bimanual_microwave_cook:xhand`, 4,09 grados en `bimanual_photograph:allegro` y 2,54 grados en `bimanual_unlock_ipad:wuji`. Esa brecha entre celdas vistas y no vistas es el dato más relevante para evaluar la generalización entre morfologías de mano.

La ficha se publica recién creada (24 de diciembre de 2026), sin descargas ni valoraciones, y el repositorio ocupa aproximadamente 0,0 GB, por lo que no se pueden confirmar los pesos en el momento de redactar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) con espacio latente de mano de 32 dimensiones (XL-VLA); el backbone no se detalla |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repositorio: 0,0 GB) |

## Arquitectura y entrenamiento

La información disponible describe un modelo de tipo VLA cuya salida de control se expresa en un espacio latente de mano de 32 dimensiones («XL-VLA hand latent»). La parte publicada corresponde a la política combinada de una sola mano (la izquierda) entrenada sobre tareas de un solo brazo y bimanuales del benchmark DexJoCo-X. El entrenamiento cubre 18 celdas y deja fuera tres combinaciones tarea-morfología que se reservan como *held-out*. No se detalla el número de tokens, la composición del dataset, la existencia de RLHF o DPO, ni la arquitectura del codificador visual o del torso transformer.

El dato cuantitativo principal es el error de reconstrucción del espacio latente en grados: 0,38 grados de media y 0,78 grados en el peor caso para las celdas de entrenamiento. En las celdas no entrenadas el error sube a 11,12, 4,09 y 2,54 grados respectivamente, lo que indica que el decodificador latente no transfiere igual de bien entre morfologías de mano (xhand, allegro, wuji). Las configuraciones de entrenamiento se almacenan en `settings.json` dentro del repositorio.

## Capacidades

- Control robótico de manipulación diestra con la mano izquierda, orientado a tareas unimanuales y bimanuales del benchmark DexJoCo-X.
- Representación de poses de mano en un espacio latente de 32 dimensiones compartido entre morfologías (*cross-embodiment*).
- Evaluación explícitamente prevista sobre configuraciones no vistas durante el entrenamiento (celdas *held-out*).
- Integración con una política bimanual combinada mediante el espacio complementario de la mano derecha.
- Producto de pose/acción codificada en latente, apto para cinemática inversa de mano diestra.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes, modo de razonamiento ni multilingüismo.

## Casos de uso

- Investigación en generalización *cross-embodiment*: el espacio está construido para medir si un mismo decodificador traslada una política entre manos distintas (xhand, allegro, wuji), usando las tres celdas *held-out* como protocolo de evaluación.
- Manipulación bimanual de electrodomésticos en simulación: la tarea `bimanual_microwave_cook:xhand` con error de 11,12 grados es el caso de estrés para comprobar hasta dónde resiste la política en una mano no vista.
- Tareas de agarre y fotografía robótica con la mano Allegro: `bimanual_photograph:allegro`, con 4,09 grados de error, sirve para validar el control fino de dedos en una tarea de precisión.
- Desbloqueo de dispositivos en entornos de asistencia: `bimanual_unlock_ipad:wuji`, con 2,54 grados, representa el escenario más favorable de transferencia entre los tres evaluados.
- Benchmarking reproducible de VLA en robótica diestra: el repo permite comparar nuevas políticas con la referencia XL-VLA usando las métricas en grados publicadas.
- Base para políticas de solo mano izquierda en plataformas bimanuales: puede combinarse con el espacio de la mano derecha para ejecutar tareas de dos manos sin reentrenar el decodificador compartido.
- Estudio de error de decodificación latente: los 0,38 grados de media en entrenamiento frente a los 11,12 grados en *held-out* permiten dimensionar cuánta degradación introduce cambiar de mano antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Valor |
|---|---|
| Error de codificacion-decodificacion, celdas de entrenamiento (18 celdas) | 0,38 grados de media; 0,78 grados en el peor caso |
| Error de codificacion-decodificacion, `bimanual_microwave_cook:xhand` (held-out) | 11,12 grados |
| Error de codificacion-decodificacion, `bimanual_photograph:allegro` (held-out) | 4,09 grados |
| Error de codificacion-decodificacion, `bimanual_unlock_ipad:wuji` (held-out) | 2,54 grados |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, ya que no se publican parametros ni tamano de pesos (repo de 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; no se documentan pesos en formato GGUF, safetensors ni soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información de modelos comparables en el material proporcionado; el único documento vecino identificado es el espacio complementario de la mano derecha del mismo autor.

| Modelo | Mano | Espacio latente | Celdas de entrenamiento | Error en held-out | Licencia |
|---|---|---|---|---|---|
| DexJoCo-X_XL-VLA_space_combined_left_held-out | Izquierda | XL-VLA, 32-D | 18 | 11,12 deg (xhand), 4,09 deg (allegro), 2,54 deg (wuji) | no disponible |
| DexJoCo-X_XL-VLA_space_combined_right_held-out | Derecha | no disponible | no disponible | no disponible | no disponible |
| Otros modelos VLA de manipulación diestra | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El espacio contiene únicamente la mano izquierda de la política combinada; usarlo como política completa de dos manos requiere el espacio derecho complementario.
- El error de reconstrucción en celdas *held-out* llega a 11,12 grados en xhand, casi 30 veces el error medio de entrenamiento (0,38 grados), lo que sugiere poca generalización a morfologías no vistas.
- No se indica licencia, por lo que no se puede confirmar el uso comercial ni la redistribución de pesos o resultados derivados.
- No se publican datos de sesgo, alucinación, idioma ni contexto aplicables.
- El repositorio ocupa 0,0 GB y no consta descarga alguna; la disponibilidad efectiva de pesos no puede verificarse.
- Destinado a investigación en simulación; no se documentan pruebas en hardware real ni calibraciones de seguridad para operar manos físicas.
- Las métricas publicadas miden error de codificación-decodificación en grados, no tasa de éxito en la tarea, por lo que no equivalen a rendimiento funcional de la política.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_left_held-out
- Espacio complementario de la mano derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_XL-VLA_space_combined_right_held-out
