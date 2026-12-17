# leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-4bit-Packed-Fused es una política de visión-lenguaje-acción (VLA) cuantizada a 4 bits, derivada del checkpoint OpenPI π₀.₅ LIBERO de Physical Intelligence. La desarrolla el usuario leoboy20 y emplea la técnica InterQuant junto con la representación de pesos LiftQuant para comprimir 455 proyecciones lineales del modelo (162 en el codificador visual, 126 en el backbone de lenguaje y 167 en el experto de acción). El resultado es un bundle de 2,35 GiB que cabe en una GPU de consumo y que, según el autor, completa 1.940 de 2.000 episodios LIBERO (97,00 %) en una RTX 4090 D con el backend SM89 packed-fused.

El modelo resuelve el problema de desplegar políticas robóticas VLA de forma eficiente en hardware asequible sin degradar sustancialmente el rendimiento en manipulación simulada. Es relevante porque demuestra que la cuantización agresiva de un VLA de ~944 millones de parámetros puede mantener tasas de éxito superiores al 93 % incluso en la suite más difícil (LIBERO-10), algo poco habitual en este tipo de políticas. La arquitectura subyacente es la de π₀.₅ (PaliGemma + experto de acción con flujo de difusión), con contexto y parámetros heredados del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en PaliGemma + experto de acción con difusión (π₀.₅) |
| Parametros totales | 943.810.285 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits nominal en pesos comprimidos (InterQuant + LiftQuant); embeddings, biases, transformadas aprendidas y escalas en almacenamiento separado; claves y valores de atención en coma flotante |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (layout `pi05-liftquant-sm89-v1`, con `bundle.json` descriptivo) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint OpenPI π₀.₅ LIBERO (`gs://openpi-assets/checkpoints/pi05_libero/`), una política VLA que combina un backbone de lenguaje PaliGemma con un experto de acción que genera trayectorias mediante denoising iterativo. Sobre ese checkpoint, el autor aplica calibración InterQuant y la representación LiftQuant, cuantizando 455 proyecciones lineales a 4 bits nominales, reordenando los coeficientes para el backend SM89 y eliminando la cabeza de vocabulario del experto, que la inferencia de acciones no utiliza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el checkpoint original. La calibración se realizó con 320 observaciones muestreadas de 80 demostraciones de entrenamiento que cubren las mismas 40 tareas, reteniendo la última llamada de cámara (una imagen enmascarada a cero) durante la calibración de visión. La evaluación reportada se ejecutó con PyTorch 2.8.0+cu128, prefijo y pasos de denoising compilados y CUDA graph, generando diez acciones con diez pasos de denoising y replanificando cada cinco acciones.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales (vista de escena y vista de muñeca) e instrucciones en lenguaje natural.
- Control de manipulación en entornos simulados LIBERO (Spatial, Object, Goal y Long/LIBERO-10).
- Razonamiento multimodal visión-lenguaje heredado del backbone PaliGemma.
- Planificación multi-paso mediante replanificación cada cinco acciones.
- Ejecución en GPU SM89 mediante kernels CUDA empaquetados y fusionados del repositorio InterQuant.
- Inspección y decodificación en CPU de los pesos empaquetados mediante `decode.py` y `bundle.json`.
- No se ha documentado soporte de tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de manipulación robótica en simulación: ejecutar las cuatro suites LIBERO con `evaluate.py --bundle PATH --packed-fused` en una GPU SM89 para reproducir la tasa de éxito del 97,00 % reportada.
- Despliegue en estaciones de trabajo con GPU de consumo: el bundle de 2,35 GiB permite ejecutar la política en una RTX 4090 D, facilitando prototipado en laboratorios sin acceso a A100 o H100.
- Investigación en cuantización de políticas VLA: servir como referencia reproducible para comparar 2, 2,5, 3 y 4 bits de la misma serie y medir la degradación de éxito por suite.
- Integración en pipelines de simulación a gran escala: la replanificación cada cinco acciones y el uso de CUDA graph reducen la latencia por paso, adecuado para barridos de 2.000 episodios como el reportado.
- Transferencia a robótica real como punto de partida: usar el checkpoint cuantizado como base para fine-tuning o destilación hacia plataformas embebidas, siempre que se respeten los términos de Gemma.
- Análisis de calibración de visión: el procedimiento documentado (320 observaciones, imagen enmascarada) sirve de plantilla para recalibrar con vistas reales de otras cámaras o dominios.
- Docencia y divulgación: el ejemplo de decodificación en CPU con `decode_weight` permite explicar representaciones de pesos empaquetadas sin necesidad de GPU.

## Benchmarks y rendimiento

| Suite | Éxitos | Tasa de éxito |
|---|---:|---:|
| Spatial | 491 / 500 | 98,20 % |
| Object | 491 / 500 | 98,20 % |
| Goal | 492 / 500 | 98,40 % |
| Long (LIBERO-10) | 466 / 500 | 93,20 % |
| **Total** | **1.940 / 2.000** | **97,00 %** |

Cada suite contiene 10 tareas con 50 estados iniciales por tarea. El intervalo de confianza del 95 % para el éxito global es 95,30–98,30 %, estimado con 10.000 muestras bootstrap estratificadas por suite (semilla 20261201). Estos resultados corresponden a los pesos publicados y a la ruta de ejecución fusionada; el autor indica que deben reportarse por separado de los resultados de recalibración con dos vistas y de inferencia densa.

## Requisitos de hardware

- Tamaño en disco del bundle: 2,35 GiB (2,5 GB en el repositorio del Hub).
- VRAM en inferencia: no se publica el pico de memoria; depende del runtime. El autor indica que el tamaño en disco cubre los ficheros de despliegue y que el pico en GPU depende del entorno de ejecución.
- GPU de referencia en la evaluación: NVIDIA RTX 4090 D (arquitectura SM89).
- Cabe en GPU de consumo: sí, al menos en RTX 4090 D según la evaluación reportada.
- Backend de ejecución: kernels CUDA empaquetados y fusionados del repositorio InterQuant, con PyTorch 2.8.0+cu128, compilación de prefijo y denoising, y CUDA graph.
- Inspección en CPU: posible con PyTorch, NumPy y safetensors mediante `decode.py`.
- Modelo denso en PyTorch: requiere OpenPI en el commit `215abfb` con dependencias PyTorch y el overlay `transformers_replace` para Transformers 4.53.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant-Pi05-LIBERO-4bit-Packed-Fused | 943.810.285 | no disponible | 97,00 % (1.940/2.000) | gemma | Hugging Face |
| InterQuant-Pi05-LIBERO-3bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face (serie del mismo autor) |
| InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face (serie del mismo autor) |
| InterQuant-Pi05-LIBERO-2bit-Packed-Fused | no disponible | no disponible | no disponible | gemma | Hugging Face (serie del mismo autor) |
| OpenPI π₀.₅ LIBERO (checkpoint original) | no disponible | no disponible | no disponible en esta ficha | no disponible | `gs://openpi-assets/checkpoints/pi05_libero/` |

No se dispone de datos de benchmarks de los modelos de la serie de menor precisión ni del checkpoint original en la información proporcionada, por lo que la comparativa cuantitativa se limita al modelo 4 bits.

## Limitaciones y advertencias

- Los resultados cubren exclusivamente manipulación simulada en LIBERO; no hay validación en robots reales.
- La calibración de visión retuvo una imagen enmascarada a cero como última llamada de cámara, lo que puede introducir sesgos respecto a vistas reales; el autor recomienda reportar por separado los resultados de recalibración con dos vistas.
- El decodificador de referencia en CPU expande los pesos en memoria del host y sus operaciones en coma flotante pueden producir acciones distintas de las del backend fusionado.
- La arquitectura empaquetada no es compatible con `from_pretrained` estándar de Transformers; requiere el layout `pi05-liftquant-sm89-v1` y los kernels de InterQuant.
- El uso y la redistribución están sujetos a los Gemma Terms of Use, incluida la sección 3.2 y la Gemma Prohibited Use Policy; el decodificador de referencia se distribuye bajo Apache-2.0.
- El modelo solo declara inglés (`en`) como idioma soportado.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible.
- Riesgo de alucinación en instrucciones de lenguaje natural: no evaluado en la información disponible; el dominio de evaluación es manipulación con instrucciones controladas.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused
- Serie 2 bits: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused
- Serie 2,5 bits: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused
- Serie 3 bits: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused
- OpenPI (commit de referencia): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Ejemplo LIBERO de OpenPI: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero
- LiftQuant: https://github.com/Heliulu/LiftQuant
- Checkpoint original π₀.₅ LIBERO: `gs://openpi-assets/checkpoints/pi05_libero/`
