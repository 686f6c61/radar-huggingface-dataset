# arkojit1/pi05_mjstackroy_aug_lr5e-5_bs128_40k_40k

## Resumen

`arkojit1/pi05_mjstackroy_aug_lr5e-5_bs128_40k_40k` es un ajuste fino del modelo de robotica pi0.5 (`lerobot/pi05_base`) para una tarea concreta de manipulacion: apilar un bloque rojo sobre uno amarillo en un entorno simulado de MuJoCo con un brazo Franka Panda. Lo publica el usuario arkojit1 en Hugging Face y se entrenó con LeRobot 0.7.0 sobre el dataset `arkojit1/mj_stack_red_on_yellow` (200 episodios a 50 Hz, 4 formulaciones linguisticas de la instruccion).

El modelo es una politica de vision-lenguaje-accion (VLA) que hereda la arquitectura de pi0.5 (codificador visual SigLIP y backbone Gemma-2B congelados; solo se entrena el "action expert"). Con 4.143.404.816 parametros totales y un repositorio de 9,4 GB en formato safetensors, genera chunks de 50 acciones (1 segundo a 50 Hz) a partir de tres camaras y del estado del efector final. Es relevante como ejemplo reproducible de fine-tuning de un VLA en hardware AMD MI300X y como referencia para despliegue de politicas roboticas con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (codificador visual SigLIP + backbone Gemma-2B congelados, action expert entrenable) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de robotica; ventana de observacion no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset: 4 formulaciones de "red on yellow") |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` (revision `a538eb27`) y se ajusta con `train_expert_only=true`: el codificador SigLIP y el backbone Gemma-2B permanecen congelados y solo se entrena el action expert. Las entradas son tres imagenes (`observation.image.front`, `observation.image.wrist`, `observation.image.side`), mapeadas por pi0.5 a los slots `base_0_rgb`, `left_wrist_0_rgb` y `right_wrist_0_rgb` con `empty_cameras=0`, mas `observation.state` de 4 dimensiones (x, y, z del efector final y gripper). La salida es `action` de 4 dimensiones `[dx, dy, dz, gripper]` en esquema `cartesian_pos`, sin comandos de rotacion, emitida en chunks de 50 pasos (1,0 s) con `n_action_steps=50`.

El entrenamiento se realizo con LeRobot 0.7.0 (transformers 5.22) sobre 8 GPU AMD MI300X con 16 muestras por GPU (batch global 128), 40.000 pasos planificados (59,8 epocas, 668,7 pasos/epoca). Optimizador AdamW con LR pico 5e-5, betas (0,9, 0,95), weight decay 0,01, grad clip 1,0, schedule coseno con warmup de 1.333 pasos y suelo 2,5e-6, en bf16. Normalizacion por cuantiles q01–q99 para estado y accion. Aumentacion de imagen con los valores por defecto de LeRobot 0.7 (hasta 3 transformaciones por fotograma: brillo 0,8–1,2, contraste 0,8–1,2, saturacion 0,5–1,5, tono ±0,05, nitidez 0,5–1,5, afin ±5 grados y traslacion ±5 %), aplicada solo en entrenamiento.

La evaluacion se hizo sobre 20 episodios apartados (los 5 ultimos de cada una de las 4 tareas, de 200 totales). La perdida de evaluacion (objetivo flow-matching) es 0,0087 en este checkpoint; el minimo de la ejecucion fue 0,0085 en el paso 36.000 y la perdida de entrenamiento es 0,006. El autor advierte que esta perdida no equivale a tasa de exito de tarea y que la dispersion punto a punto ronda ±0,0005 al final del entrenamiento.

## Capacidades

- Generacion de acciones de manipulacion en espacio cartesiano `[dx, dy, dz, gripper]` a 50 Hz, en chunks de 50 pasos.
- Fusion de tres camaras (frontal, muneca y lateral) con el estado del efector final.
- Condicionamiento por lenguaje: responde a 4 formulaciones en ingles de la instruccion "red on yellow".
- Politica de vision-lenguaje-accion (VLA) de un solo brazo Franka Panda en simulacion MuJoCo.
- No soporta tool calling, function calling, agentes multi-paso, vision general fuera del dominio, audio ni modo de razonamiento.
- No comanda rotacion: las columnas de orientacion y delta articular del dataset no se usaron.

## Casos de uso

- Apilado de bloques en simulacion: el modelo ejecuta la tarea "red on yellow" sobre un Franka Panda en MuJoCo, generando 50 acciones por inferencia; es adecuado porque se ajusto especificamente sobre 180 episodios de esa tarea con normalizacion por cuantiles.
- Evaluacion de recetas de fine-tuning VLA: sirve como referencia reproducible (LR, batch, schedule, aumentacion) para comparar hiperparametros al reentrenar pi0.5 en otros datasets de robotica.
- Banchmark de hardware AMD para robotica: el entrenamiento con 8 MI300X documenta viabilidad de fine-tuning de pi0.5 en esa plataforma, util para planificar infraestructura.
- Base para transferencia a nueva tarea: al mantener congelados SigLIP y Gemma-2B, se puede reentrenar solo el action expert sobre un dataset propio con el mismo esquema de observaciones y acciones.
- Prototipado de politicas con LeRobot: la carga directa con `PI05Policy.from_pretrained` permite integrarlo en pipelines de evaluacion y despliegue de LeRobot 0.7.
- Estudio de robustez a aumentacion de imagen: la receta con brillo, contraste, saturacion, tono, nitidez y afin permite analizar sensibilidad visual de politicas VLA en tareas de apilado.
- Docencia e investigacion en VLA: ejemplo completo de model card con detalles de entrenamiento, evaluacion y esquema de acciones para cursos o articulos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico de rendimiento es la perdida de evaluacion (flow-matching) de 0,0087 en el paso 40.000 sobre 20 episodios apartados, con minimo de 0,0085 en el paso 36.000; el autor indica que no es una tasa de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.143.404.816 parametros en bf16 el peso ronda los 8,3 GB, por lo que se requiere al menos ~10 GB de VRAM para cargar pesos y buffers de inferencia.
- GPU recomendadas: no disponibles en la informacion; el entrenamiento se hizo con 8 AMD MI300X (16 muestras por GPU, batch global 128).
- Cabe en GPU de consumo: no confirmado; por tamano de pesos seria viable en tarjetas con 12–16 GB o mas, pero no hay validacion publicada.
- Opciones de despliegue: LeRobot 0.7.0 (`PI05Policy.from_pretrained`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arkojit1/pi05_mjstackroy_aug_lr5e-5_bs128_40k_40k` | 4.143.404.816 | no disponible | eval loss 0,0087 (no tasa de exito) | no disponible | Hugging Face, LeRobot 0.7 |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face, LeRobot |
| Otros fine-tunes de pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Dominio muy restringido: solo la tarea de apilar el bloque rojo sobre el amarillo en MuJoCo con Franka Panda; no hay evidencia de generalizacion fuera de ese entorno.
- Sin comandos de rotacion: el esquema de accion omite orientacion y delta articular, por lo que la politica no puede girar la muneca ni controlar la pose completa.
- Dependencia de LeRobot 0.7.0: el prompt de pi0.5 incluye solo las 4 dimensiones reales de estado (no rellenadas a 32 como en LeRobot 0.4.4); cargarlo con otra version puede romper la inferencia.
- Perdida de evaluacion no equivale a tasa de exito: el autor lo advierte explicitamente; no hay metrica de exito de tarea publicada.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion.
- Idiomas no disponibles: las instrucciones del dataset estan en ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion si las observaciones se apartan de las condiciones de entrenamiento (camaras, escala, iluminacion); la aumentacion solo cubre variaciones acotadas.
- Repositorio con 0 descargas y 0 likes: sin validacion externa ni reportes de la comunidad.
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/pi05_mjstackroy_aug_lr5e-5_bs128_40k_40k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/arkojit1/mj_stack_red_on_yellow
- Libreria LeRobot: no se proporciona enlace en la informacion disponible.
