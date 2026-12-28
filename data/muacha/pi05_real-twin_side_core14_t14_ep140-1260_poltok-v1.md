# muacha/pi05_real-twin_side_core14_t14_ep140-1260_poltok-v1

## Resumen

`pi05_real-twin_side_core14_t14_ep140-1260_poltok-v1` es una política de visión-lenguaje-acción (VLA) basada en pi0.5, desarrollada por el usuario `muacha` y publicada en Hugging Face el 24 de diciembre de 2026. El modelo controla un brazo robótico Franka FR3 en 14 tareas de manipulación de sobremesa (tabletop) a partir de una única cámara lateral RGB más una cámara de polarización LUCID deformada a la vista lateral, sin cámara en la muñeca. Su aportación principal es la rama de polarización: un codificador adicional inicializado como copia exacta del codificador RGB SigLIP, entrenado con LoRA de rango 64.

Está entrenado con datos mixtos: un 10 % de episodios reales teleoperados y un 90 % de episodios sintéticos generados en un gemelo digital de la celda robótica. Concretamente, 140 episodios reales (10 por tarea, 14 tareas) y 1.260 sintéticos, todos a 10 Hz. La relevancia radica en que explora el uso de información de polarización para tareas de manipulación robótica y en que cuantifica el coste de entrenar mayoritariamente en simulación: el error de posición offline (3,7 cm) es ligeramente peor que el del modelo equivalente solo-RGB (3,6 cm), pero claramente mejor que la referencia de "quieto" (5,6 cm).

El autor advierte explícitamente de que el modelo **no ha sido todavía probado en un robot real** y recomienda los primeros rollouts a baja velocidad, con límites de fuerza activados y la mano sobre el botón de parada. El código de inferencia con la rama de polarización no es público.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA, transformer con codificador de visión SigLIP y rama de polarización) |
| Parámetros totales | no disponible (repo de 14,0 GB, pesos en EMA 0.999 sin estado del optimizador) |
| Parámetros activos | no disponible (no se especifica si es MoE) |
| Longitud de contexto | no disponible (entrada: imagen lateral 224×224, imagen de polarización 224×224, estado 7-D en el prompt) |
| Tipos de cuantización | no disponible (pesos JAX/Orbax en precisión de entrenamiento) |
| Idiomas soportados | no disponible (instrucciones en texto, 14 instrucciones de tarea) |
| Licencia | Gemma Terms of Use (derivado de `pi05_base` de openpi) |
| Formato de pesos | JAX / Orbax (`params/` y `assets/`) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` (openpi) y añade una rama de polarización cuyo codificador se inicializa como copia exacta del codificador RGB SigLIP. Sobre ese codificador se aplica LoRA de rango 64. Las entradas son la imagen lateral RGB a 224×224, la imagen de polarización LUCID a 224×224 (deformada a la vista de la cámara lateral) y el estado de 7 dimensiones (posición, vector de rotación y pinza) escrito dentro del prompt. La salida son 10 objetivos absolutos de efector final con comando de pinza, a 10 Hz.

La receta de entrenamiento `poltok-v1` comprende 30.000 actualizaciones con batch de 128, 1.000 actualizaciones de warm-up y tasa de aprendizaje constante de 5e-5 (2e-5 para la entrada de polarización y su LoRA), optimizador AdamW, clipping de gradiente a 1,0 y semilla 42. Durante el entrenamiento se aplica *modality dropout*: 25 % solo RGB, 25 % solo polarización y 50 % ambas modalidades; en test se proporcionan ambas. El muestreo equilibra las 14 tareas y selecciona un episodio de la tarea, de modo que aproximadamente el 10 % de las muestras son reales. Los pesos guardados corresponden a una media móvil exponencial (EMA) de 0,999 tras la actualización 30.000, sin estado del optimizador. Se reservan 20 episodios reales como conjunto de validación.

## Capacidades

- Generación de acciones robóticas: predicción de 10 objetivos absolutos de efector final con comando de pinza a 10 Hz.
- Control de manipulación de sobremesa en un Franka FR3 para 14 tareas concretas, seleccionables mediante instrucción en texto.
- Fusión multimodal de dos modalidades visuales: RGB lateral y polarización.
- Tolerancia a modalidad ausente en entrenamiento (modality dropout), aunque en inferencia se usan ambas.
- Condicionamiento por estado propioceptivo de 7 dimensiones (posición, rotación, pinza) embebido en el prompt.
- No se documentan capacidades de razonamiento, código, matemáticas, tool calling, agentes, visión general ni multilingüismo; su ámbito es exclusivamente el control robótico de la celda descrita.

## Casos de uso

- Investigación en percepción con polarización: comparar la contribución de la polarización frente a RGB puro en tareas de manipulación, usando este modelo junto a `muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` y `muacha/pi05_real_side_core14_t14_ep657_poltok-v1` como referencias en la tesis PolarBench.
- Manipulación de sobremesa con una sola cámara lateral: escenarios donde no es posible montar cámara en la muñeca y el espacio es limitado; el modelo usa únicamente la vista lateral y el estado propioceptivo.
- Sim-to-real con datos sintéticos: evaluar cuánto se puede reducir la recolección de datos reales (aquí, al 10 %) manteniendo capacidad de control, gracias al gemelo digital de la celda.
- Benchmark offline reproducible: validar políticas VLA sobre los 20 episodios reales reservados comparando error de posición a 1 s y acierto de pinza (métricas documentadas en la model card).
- Exploración de robustez ante cambios de iluminación y reflexiones especulares: la polarización aporta información de geometría y superficie, útil en objetos metálicos o brillantes; el modelo no lo documenta empiricamente, pero es la hipótesis de la tesis.
- Línea base para entrenamiento con LoRA en nuevos dominios: replicar la receta `poltok-v1` (LoRA rango 64 en el codificador de polarización, LR 2e-5) sobre otras tareas o cámaras.

## Benchmarks y rendimiento

| Métrica (450 frames de 20 episodios reales reservados, inferencia offline con 1 muestra por frame) | Este modelo | Mismo dato, solo RGB | Modelo todo-real RGB+Pol | Referencia "quieto" |
|---|---|---|---|---|
| Error de posición, media sobre el chunk de 1 s | 3,7 cm | 3,6 cm | 3,3 cm | 5,6 cm |
| Error de posición tras 1 s | 4,9 cm | 4,7 cm | 4,3 cm | 7,8 cm |
| Comando de pinza correcto | 94,7 % | 95,2 % | 94,9 % | no disponible |

No se han publicado resultados de benchmarks de tareas en robot real (tasa de éxito) en la información disponible. Las cifras anteriores son offline y, según el autor, no indican la tasa de éxito en tarea.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repo pesa 14,0 GB en pesos JAX/Orbax (EMA, sin estado de optimizador); la inferencia requiere cargar además los parámetros de `pi05_base` y el kodificador SigLIP, por lo que un presupuesto práctico superior a 14 GB de memoria es necesario, aunque no se detalla.
- GPU recomendadas: no disponible explícitamente. Por el formato JAX/Orbax y el tamaño, se requiere hardware compatible con JAX; no se especifica modelo (A100, H100, RTX 4090 u otros).
- ¿Cabe en GPU de consumo? No hay datos para confirmarlo. Dado el tamaño del repo, es poco probable que el checkpoint completo de inferencia (más el base) entre en una RTX 4090 de 24 GB si se compara con el tamaño de pi0.5 habitual, pero no está documentado.
- Opciones de despliegue: exclusivamente JAX/Orbax mediante el código de inferencia `polar-pi05`, que no es público. El autor indica que podría usarse el paquete privado `muacha/pi05_core14_poltok-v1_inference` (acceso bajo petición) con la carpeta de este repo como `--model`, aunque ese self-test no aplica a este modelo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Datos | Entradas | Error posición 1 s (offline) | Pinza correcta | Licencia |
|---|---|---|---|---|---|
| `pi05_real-twin_side_core14_t14_ep140-1260_poltok-v1` (este) | 10 % real + 90 % sintético | RGB lateral + polarización | 4,9 cm | 94,7 % | Gemma Terms of Use |
| `muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3` | 10 % real + 90 % sintético | RGB lateral | 4,7 cm | 95,2 % | Gemma Terms of Use (derivado) |
| `muacha/pi05_real_side_core14_t14_ep657_poltok-v1` | 100 % real (657 episodios) | RGB lateral + polarización | no disponible en la información (referido como "all-real RGB+Pol": 4,3 cm, 94,9 %) | 94,9 % | Gemma Terms of Use (derivado) |

## Limitaciones y advertencias

- No ha sido probado en robot real; el autor recomienda primeros rollouts lentos, con límites de fuerza activados y mano en el botón de parada.
- La rama de polarización no es pública (`polar-pi05`); el paquete de inferencia `muacha/pi05_core14_poltok-v1_inference` es privado y su self-test compara con acciones del modelo todo-real, por lo que no es válido como verificación de este modelo.
- Las métricas publicadas son offline y no indican tasa de éxito en tareas; el error de posición empeora ligeramente frente al modelo solo-RGB con los mismos datos (3,7 vs 3,6 cm).
- Está entrenado casi exclusivamente (90 %) con datos sintéticos de un gemelo digital, lo que puede introducir brecha sim-to-real no cuantificada en tarea real.
- Licencia Gemma Terms of Use (no Apache/MIT); es necesario revisar sus restricciones de uso comercial y redistribución antes de desplegar.
- Ámbito muy restringido: 14 tareas fijas, un robot (Franka FR3), una configuración de cámara concreta y 10 Hz; no es un modelo generalista.
- Idiomas y sesgos no documentados; las instrucciones de tarea están fijadas a las 14 tareas entrenadas.
- Riesgo de alucinación en el sentido habitual no aplica, pero sí el riesgo de generalización incorrecta ante objetos o configuraciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep140-1260_poltok-v1
- Referencia RGB solo: https://huggingface.co/muacha/pi05_real-twin_side_core14_t14_ep140-1260_rgb-v3
- Referencia todo-real con polarización: https://huggingface.co/muacha/pi05_real_side_core14_t14_ep657_poltok-v1
- Dataset sintético: https://huggingface.co/datasets/muacha/stc_franka_twin_synth_core14
- Dataset real (acceso bajo petición): https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp
- Dataset real (acceso bajo petición): https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Repositorio openpi (base `pi05_base`): no disponible en la información proporcionada.
