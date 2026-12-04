# CSI-Dex/smolvla-dexjoco-x-xlvla-single-mt-noemb

## Resumen

SmolVLA DexJoCo-X single es un modelo de política viso-lenguaje-acción (VLA) desarrollado por CSI-Dex, obtenido mediante ajuste fino completo del modelo base `lerobot/smolvla_base` sobre el conjunto de datos DexJoCo-X. Resuelve el problema de la manipulación diestra multi-mano: una misma política debe controlar siete manos robóticas distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand) en tres tareas de manipulación, sin que el nombre de la mano aparezca en el prompt. Esto elimina la dependencia de una etiqueta de embodiment en la instrucción y obliga al modelo a inferir la morfología a partir de la observación visual.

El modelo tiene 450.060.582 parámetros y se distribuye en formato safetensors, con un repositorio de 0,9 GB. Se entrenó durante 30.000 pasos con semilla 42, batch global de 128 en una GPU B200 y ajuste fino completo tanto del VLM como del experto de acción. Su espacio de acción sigue el esquema XL-VLA: 6 dimensiones de brazo más un latente de 32 dimensiones, es decir, 38 dimensiones (`single_right38`).

Es relevante porque aborda de forma explícita la generalización entre morfologías de mano dentro de una única política multitarea, un paso hacia modelos de manipulación que no requieren reentrenamiento por cada nuevo efector final. La variante concreta aquí descrita es la "single" multitarea, entrenada sobre las 21 celdas del conjunto (3 tareas por 7 manos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (VLM + experto de acción), derivada de SmolVLA |
| Parametros totales | 450.060.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Espacio de acción | XL-VLA, 38-D (brazo 6 + latente 32), `single_right38` |
| Pasos de entrenamiento | 30.000 (semilla 42, batch global 128, 1 GPU B200) |
| Tipo de ajuste | fine-tune completo (VLM + experto de acción, `FULLFT=1`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de SmolVLA: un modelo de lenguaje visual (VLM) que procesa observaciones e instrucciones en lenguaje natural, acoplado a un experto de acción que genera comandos motores. El ajuste fino es completo, es decir, se actualizan tanto los pesos del VLM como los del experto de acción, no solo la cabeza de acción. El espacio de salida es el definido por XL-VLA, con 6 grados de libertad de brazo y un vector latente de 32 dimensiones que codifica la configuración de la mano.

El entrenamiento emplea el conjunto DexJoCo-X (training_v1), con 50 demostraciones por celda. La variante "single" cubre tres tareas (hammer_nail, pick_bucket y single_hand_hanoi) sobre siete manos, lo que da 21 celdas en total y configura un régimen multitarea. La innovación clave es la eliminación del prefijo `Embodiment: <hand>.` de las instrucciones públicas de DexJoCo-X mediante la función `clean()` de `training/dexjoco_prompt.py`, aplicada tanto en entrenamiento como en evaluación. El checkpoint incluye `latent_stats.json` y `prompt.json` con la opción `strip_embodiment`, necesarios para reproducir el preprocesado. No se documentan en la información disponible detalles sobre volumen de tokens, composición del dataset más allá de las demostraciones ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones motoras para manipulación diestra a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de siete morfologías de mano distintas con una única política: allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand.
- Ejecución de tres tareas de manipulación: hammer_nail, pick_bucket y single_hand_hanoi.
- Generalización sin etiqueta de embodiment: infiere la mano a partir de la observación, no del prompt.
- Salida en espacio de acción XL-VLA de 38 dimensiones (brazo más latente de mano).
- No se documenta soporte de tool calling, agentes, capacidades multilingües ni modos de razonamiento explícito.

## Casos de uso

- Manipulación multi-mano en un mismo entorno de laboratorio: una sola política sirve para siete manos distintas, lo que simplifica el despliegue cuando se cambia de efector final sin reentrenar.
- Investigación en generalización de embodiment: permite estudiar hasta qué punto el modelo infiere la morfología desde la imagen y no desde la instrucción, gracias a la eliminación del prefijo de mano.
- Automatización de tareas de ensamblaje y percusión: la tarea hammer_nail se puede usar como banco de pruebas para control de fuerza e impacto con distintas manos.
- Recogida y transporte de objetos: la tarea pick_bucket sirve para evaluar agarre y traslado con morfologías diversas.
- Manipulación fina tipo torre de Hanoi: single_hand_hanoi permite medir precisión y coordinación dedo-objeto en siete manos distintas.
- Base para ajuste fino específico: al partir de un checkpoint multitarea ya entrenado sobre 21 celdas, se puede especializar en una mano o tarea concreta con pocas demostraciones adicionales.
- Evaluación comparativa de hardware de mano: al compartir política, las diferencias de rendimiento entre manos reflejan características del hardware y no del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros, los pesos en fp32 ocupan aproximadamente 1,8 GB y en fp16 alrededor de 0,9 GB, a lo que hay que sumar el coste de las observaciones visuales y del experto de acción.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en fp16, aunque no está confirmado por el autor.
- Opciones de despliegue: no se documentan; el código de entrenamiento está en el repositorio `HyeonseokE/cross_dex` y los scripts copiados en `training/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA DexJoCo-X single (este) | 450 M | no disponible | 3 tareas x 7 manos, sin nombre de mano en prompt | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | base generalista de VLA | no disponible | Hugging Face |
| Otras variantes DexJoCo-X de CSI-Dex | no disponible | no disponible | variantes por tarea o con etiqueta de embodiment | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El prompt debe limpiarse con `clean()` de `training/dexjoco_prompt.py` antes de la inferencia; si se deja el prefijo `Embodiment: <hand>.`, el modelo recibe una entrada distinta a la de entrenamiento y el comportamiento puede degradarse.
- El espacio de acción está fijado a `single_right38` (brazo 6 + latente 32); no es directamente compatible con otros esquemas de acción sin adaptación.
- Entrenado solo sobre tres tareas y siete manos del conjunto DexJoCo-X; la generalización a otras manos, objetos o entornos no está validada.
- Riesgo de sobreajuste a las condiciones visuales del dataset de entrenamiento (iluminación, cámara, fondo) no cuantificado en la información disponible.
- La licencia no está declarada, por lo que el uso comercial queda sin garantías jurídicas hasta que el autor la especifique.
- No se documentan sesgos, comportamiento multilingüe ni evaluación de robustez fuera de distribución.
- El repositorio registra cero descargas y cero likes, sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-Dex/smolvla-dexjoco-x-xlvla-single-mt-noemb
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código de entrenamiento: https://github.com/HyeonseokE/cross_dex
