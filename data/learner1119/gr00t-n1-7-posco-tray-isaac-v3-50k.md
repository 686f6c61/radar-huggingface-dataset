# learner1119/gr00t-n1.7-posco-tray-isaac-v3-50k

## Resumen

gr00t-n1.7-posco-tray-isaac-v3-50k es un ajuste fino del modelo fundacional de robotica GR00T N1.7 de NVIDIA (variante de 3B parametros, `nvidia/GR00T-N1.7-3B`), publicado por el usuario learner1119. El modelo esta especializado en una tarea industrial concreta de manipulacion bimanual sobre bandejas para POSCO: la mano derecha deposita un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. Se trata, por tanto, de un modelo de politica visuomotora (vision-language-action) para control de robots, no de un modelo de lenguaje de proposito general.

El ajuste se ha realizado sobre episodios sinteticos generados en Isaac Sim con fisica PhysX, a partir del dataset `learner1119/posco_square_cylinder_tray_mp_isaac` (100 episodios a 10 fps). El entrenamiento cubre 50.000 pasos con checkpoints cada 10.000, sobre una unica GPU NVIDIA B200, con el codigo de la rama `n1.7-doyoung-h100` del repositorio `KimDoYoung1997/Isaac-GR00T`. La version v2.1 (desde 2026-12-08) introduce cambios en la definicion de episodio (terminan tras la retirada con la palma hacia arriba, sin volver a la pose inicial) y un cierre mas firme de la mano izquierda sobre el cilindro.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de adaptacion de un VLA fundacional a una celda de trabajo industrial concreta mediante simulacion, y documenta el pipeline completo (config de modalidad, `modality.json`, checkpoints solo de modelo) para quien quiera replicar el flujo con GR00T N1.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (GR00T N1.7) con backbone VLM Cosmos-Reason2-2B y encoder de vision, congelados durante el ajuste |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`); no se detalla el desglose del ajuste |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints `checkpoint-<step>/` solo de modelo, sin estado del optimizador) |

Otros datos tecnicos relevantes: estado y accion cubren ambos brazos y ambas manos (54 articulaciones, valores absolutos), horizonte de accion 30, camaras `cam_head`, `cam_wrist_left` y `cam_wrist_right`, etiqueta de embodiment `NEW_EMBODIMENT`, learning rate 1e-4, warmup 0.05, weight decay 1e-5, batch global 32, semilla 42. Tamano del repositorio: 12,6 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un modelo fundacional para robotica que combina un backbone de vision-lenguaje (en esta configuracion, Cosmos-Reason2-2B) con un encoder de vision y una cabeza de accion que predice secuencias de acciones. En este ajuste, tanto el VLM como el encoder de vision permanecen congelados; solo se entrena la parte de politica de accion, lo que reduce el coste y el riesgo de sobreajuste con un dataset pequeno.

Los datos de entrenamiento son 100 episodios sinteticos a 10 fps generados en Isaac Sim con fisica PhysX, correspondientes a movimientos MP (motion planning) ejecutados en simulacion y renderizados como imagenes. Se realizaron 50.000 pasos de entrenamiento en una NVIDIA B200, con checkpoints cada 10.000 pasos. La version v2.1 redefine el final de episodio (terminan tras la retirada con la palma hacia arriba, sin retorno a la pose inicial) y refuerza el cierre de la mano izquierda sobre el cilindro para imitar el comando que lo sujeta en el robot real. No se documenta el uso de RLHF o DPO, ni el numero de tokens o composicion del dataset mas alla de lo indicado.

## Capacidades

- Generacion de acciones motoras bimanuales: predice comandos absolutos para 54 articulaciones (ambos brazos y ambas manos) con horizonte de 30 pasos.
- Percepcion visual multi-camara: consume imagenes de camara de cabeza y de ambas munecas.
- Ejecucion de una tarea especifica de pick-and-place sobre bandejas: saggar cuadrado a bandeja derecha con mano derecha, cilindro gris a bandeja izquierda con mano izquierda.
- Control visuomotor condicionado por lenguaje: al derivar de GR00T N1.7, mantiene la interfaz de instruccion en lenguaje del modelo base, aunque el ajuste solo cubre la tarea descrita.
- No se documentan capacidades de tool calling, agentes multi-paso, matematicas, codigo ni modalidades de audio.
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de pipelines de ajuste fino de VLA en simulacion: sirve como referencia reproducible (config de modalidad, `modality.json`, checkpoints por paso) para equipos que quieran adaptar GR00T N1.7 a sus propias celdas de trabajo.
- Prototipado de manipulacion bimanual en bandejas: el modelo puede ejecutar la secuencia completa de colocacion de dos objetos distintos con manos diferentes, util para evaluar el comportamiento antes de trasladarlo al robot real.
- Generacion de datos sinteticos y aumento de dataset: el flujo Isaac Sim + PhysX documentado permite generar episodios adicionales y reentrenar con la misma configuracion.
- Pruebas de sim-a-real en tareas de pick-and-place industrial: el ajuste incorpora decisiones orientadas al robot real (cierre mas firme de la mano izquierda, final de episodio sin retorno), lo que permite estudiar la brecha entre simulacion y realidad.
- Benchmark interno de politicas de accion: comparar checkpoints a 10k, 20k, 30k, 40k y 50k pasos sobre la misma tarea para estudiar la curva de aprendizaje.
- Docencia y demostraciones de robotica con modelos fundacionales: ejemplo compacto (12,6 GB) de adaptacion de un VLA de 3B a una tarea concreta con un solo dataset pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 12,6 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en precision original (mas overhead de activaciones y vision).
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos; el autor menciona ejecuciones previas en H100 con la misma configuracion.
- GPU recomendadas: no disponible; por tamano del modelo (3B) y del repositorio, cabria esperar viabilidad en GPUs de datacenter (A100, H100, B200) y posiblemente en consumer de gama alta, pero no se confirma en la informacion.
- Cabe en consumer GPU: no confirmado.
- Opciones de despliegue: el codigo de referencia es `KimDoYoung1997/Isaac-GR00T` (rama `n1.7-doyoung-h100`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible.

Nota de configuracion: `config.json` y `processor_config.json` referencian el backbone mediante una ruta de servidor; es necesario cambiarla a `nvidia/Cosmos-Reason2-2B` o a una copia local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-tray-isaac-v3-50k | 3B (base) | horizonte de accion 30 | Pick-and-place bimanual en bandejas (POSCO) | no disponible | Hugging Face, repo de 12,6 GB |
| nvidia/GR00T-N1.7-3B (modelo base) | 3B | no disponible | Politica VLA generalista | no disponible | Hugging Face (NVIDIA) |
| Otros ajustes de GR00T N1.7 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha visto una tarea (colocacion de saggar cuadrado y cilindro gris en bandejas) y un embodiment (`NEW_EMBODIMENT`); no es un modelo generalista.
- Entrenamiento exclusivamente sintetico: los datos provienen de Isaac Sim con PhysX, por lo que puede existir una brecha de sim-a-real no cuantificada.
- Dataset pequeno: 100 episodios a 10 fps, lo que limita la diversidad y aumenta el riesgo de sobreajuste a las condiciones de simulacion.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, el modelo base de NVIDIA puede tener sus propias condiciones que conviene verificar.
- Configuracion dependiente de rutas de servidor en `config.json` y `processor_config.json`; requiere edicion manual para cargar el backbone.
- Riesgo de alucinacion motora: al ser una politica de accion, puede generar trayectorias no validas fisicamente fuera de la distribucion de entrenamiento; se recomienda supervision y limites de seguridad en el robot real.
- Idiomas y sesgos: no disponible; no se documentan evaluaciones de sesgo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-tray-isaac-v3-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_isaac
- Repositorio de codigo (rama usada): https://github.com/KimDoYoung1997/Isaac-GR00T (rama `n1.7-doyoung-h100`)
- Backbone VLM: https://huggingface.co/nvidia/Cosmos-Reason2-2B
