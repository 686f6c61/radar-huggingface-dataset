# muacha/pi05_franka_relative_10hz_unified

## Resumen

pi05_franka_relative_10hz_unified es una política de robótica (vision-language-action, VLA) derivada de pi0.5, el modelo base de Physical Intelligence, y afinada por el usuario muacha sobre `lerobot/pi05_base`. Está especializada en el brazo robótico Franka FR3 con acciones de pose relativa del efector final, y resuelve el problema de servir una única política entrenada con dos cámaras laterales distintas (RealSense D435if y D455) mediante una vista lateral unificada.

El modelo parte de la arquitectura pi0.5, un transformer con aproximadamente 3.600 millones de parámetros (3.616.757.520 según los pesos en safetensors), y se distribuye en formato safetensors dentro de la librería openpi. El repositorio ocupa 82,2 GB e incluye checkpoints intermedios etiquetados cada 10.000 pasos, además del checkpoint final en la raíz.

Su relevancia es práctica: permite desplegar el mismo policy con cualquiera de las dos cámaras laterales sin reentrenar, gracias a una homografía calculada a partir de las calibraciones grabadas. Está entrenado sobre 770 episodios y 197.531 fotogramas repartidos en 20 tareas, con validación sobre episodios reservados de la cámara D455.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action, transformer; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.616.757.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (modelo de robótica, no orientado a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos EMA con decaimiento 0.99) |

## Arquitectura y entrenamiento

El modelo se inicializa desde `lerobot/pi05_base` y se afina como política VLA para control del Franka FR3 con acciones de pose relativa del efector final a 10 Hz. La innovación principal es la vista lateral unificada: se toma el punto de vista de la D435if recortado a sus primeras 426 filas de 480 (848×426), y las imágenes de la D455 se reproyectan a esa vista mediante un warp de perspectiva calculado a partir de las calibraciones grabadas, con una homografía inducida por el plano z = 5 cm más la distorsión de la lente D455. El error del warp es inferior a 2 px (a 224 px) para puntos hasta 15 cm sobre la mesa. En inferencia, la cámara lateral por defecto es la D455; un cliente con D435if debe enviar `"observation/side_camera": "d435if"` junto con la observación, y la imagen debe ser el fotograma completo de la cámara (se permite redimensionar, no recortar ni rellenar).

El entrenamiento usa la concatenación de dos datasets: uno de D435if (515 episodios, 139.823 fotogramas, 14 tareas) y otro de D455 (255 episodios, 57.708 fotogramas, 6 tareas). Se reservan 25 episodios de D455 (10% por tarea, semilla 0; 5.516 fotogramas) para validación. El schedule es de 75.000 pasos con batch global 64 (4× A100-40GB, 4 por GPU × 4 pasos de acumulación), LR coseno con 1.000 pasos de warmup, pico 2,5e-5 decayendo a 2,5e-6, EMA 0.99 y precisión bf16. Cada 1.000 pasos se registran en wandb `val/loss` (con ruido fijo), `val/grasp_point_err_cm`, `val/pos_err_1s_cm` y `val/gripper_close_within_0.3s` usando los pesos sin EMA. Las estadísticas de normalización se calculan sobre los datos de ambos datasets y se guardan en `assets/franka_d435if_d455_unified`. La configuración de openpi es `pi05_franka_relative_10hz_unified`.

## Capacidades

- Control robótico de manipulación: genera acciones de pose relativa del efector final a 10 Hz para el Franka FR3.
- Percepción visual multi-cámara: consume imágenes de cámara lateral (D435if o D455) y, presumiblemente, de muñeca, según el esquema de observación de pi0.5.
- Ejecución de tareas de manipulación: 20 tareas repartidas entre los dos datasets de entrenamiento (14 en D435if, 6 en D455).
- Cierre de pinza condicionado: el modelo se evalúa con la métrica `gripper_close_within_0.3s`, lo que indica que aprende a accionar la pinza en la ventana temporal adecuada.
- Interoperabilidad de cámaras: un mismo checkpoint sirve para dos modelos de cámara lateral distintos gracias a la vista unificada.
- Integración con openpi: se carga mediante la librería openpi con la configuración indicada.
- No se ha documentado soporte de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación con Franka FR3 en laboratorio: desplegar la política para ejecutar las 20 tareas entrenadas (pick-and-place, agarres y movimientos relativos) sobre el brazo real, usando la cámara lateral disponible sin reentrenar.
- Migración entre cámaras laterales: un equipo que cambie de D435if a D455 (o al revés) puede mantener el mismo checkpoint y simplemente indicar la cámara en la observación, reduciendo el coste de recalibración y reentrenamiento.
- Evaluación de políticas VLA en simulación o gemelo digital: usar el modelo como referencia afinada para comparar el efecto de la vista unificada frente a políticas entrenadas con una sola cámara.
- Investigación en percepción multi-cámara: la homografía y el warp documentados permiten estudiar cómo afecta la reproyección geométrica al rendimiento de una política VLA.
- Base para fine-tuning adicional: al estar inicializado desde pi05_base y con checkpoints intermedios cada 10.000 pasos, sirve como punto de partida para nuevas tareas o entornos con la misma configuración de cámaras.
- Automatización de tareas repetitivas de pick-and-place en entornos controlados: el modelo opera a 10 Hz con acciones relativas, adecuado para cadencias de control típicas en investigación robótica.
- Validación de pipelines de despliegue openpi: probar la integración de servidores de inferencia, el paso de observaciones con la clave `observation/side_camera` y el manejo de imágenes sin recorte ni padding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation: None yet" y solo describe métricas de validación registradas durante el entrenamiento (`val/loss`, `val/grasp_point_err_cm`, `val/pos_err_1s_cm`, `val/gripper_close_within_0.3s`), cuyos valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- Entrenamiento documentado: 4× A100-40GB con batch global 64 (4 por GPU × 4 pasos de acumulación) y precisión bf16.
- VRAM estimada para inferencia: no disponible de forma oficial; con 3.616.757.520 parámetros, en bf16 los pesos ocupan aproximadamente 7,2 GB, por lo que se necesita margen adicional para activaciones y buffers de imagen.
- GPU recomendadas: A100-40GB o superiores para reproducir el entrenamiento; para inferencia, GPUs con al menos 16-24 GB de VRAM son un punto de partida razonable, aunque no está confirmado por el autor.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 24 GB o más (RTX 3090, RTX 4090), siempre que el runtime de openpi lo permita; no confirmado.
- Opciones de despliegue: librería openpi con la configuración `pi05_franka_relative_10hz_unified`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este modelo.
- Latencia y throughput: no disponibles; el control opera a 10 Hz, pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_franka_relative_10hz_unified | 3.616.757.520 | no disponible | 20 tareas, 770 episodios, 197.531 fotogramas | no disponible | Hugging Face (openpi) |
| lerobot/pi05_base | no disponible en la informacion proporcionada | no disponible | base general de pi0.5 | no disponible | Hugging Face |
| pi05_franka_relative_10hz | no disponible en la informacion proporcionada | no disponible | variante con una sola configuración de cámara (referenciada en la model card) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con dos datasets concretos, el modelo puede sobreajustarse a las condiciones de iluminación, disposición de mesa y objetos de esos datos.
- Riesgo de alucinación: en políticas VLA se traduce en acciones incorrectas o inseguras; no hay evaluación publicada ("Evaluation: None yet") que cuantifique la fiabilidad.
- Limitación de cámara: la imagen lateral debe ser el fotograma completo; recortar o rellenar puede degradar el rendimiento. El warp de la D455 tiene error inferior a 2 px solo hasta 15 cm sobre la mesa.
- Cámara por defecto: en inferencia se asume D455; usar D435if sin enviar `"observation/side_camera": "d435if"` producirá observaciones mal interpretadas.
- Cobertura limitada: solo 20 tareas y un robot concreto (Franka FR3) con acciones relativas a 10 Hz; no es un modelo generalista.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor antes de un despliegue en producción.
- Idiomas: no aplica ni está documentado; el modelo no está pensado para texto.
- Repositorio grande (82,2 GB) por los checkpoints intermedios; conviene descargar solo el checkpoint necesario.
- Sin datos de benchmarks ni evaluación independiente: no se puede comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/pi05_franka_relative_10hz_unified
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset D435if: https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d435if_mu_comp
- Dataset D455: https://huggingface.co/datasets/yuan1119/many_tasks_rgbdp_10fps_d455old_mu_comp
- Librería openpi (referenciada en la model card): no disponible como enlace en la informacion proporcionada
- Documentación de `openpi.policies.franka_cameras` (referenciada en la model card): no disponible como enlace en la informacion proporcionada
