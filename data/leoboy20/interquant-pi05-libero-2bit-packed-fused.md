# leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused

## Resumen

InterQuant-Pi05-LIBERO-2bit-Packed-Fused es una política de visión-lenguaje-acción (VLA) cuantizada a 2 bits nominales, derivada del checkpoint OpenPI π₀.₅ LIBERO de Physical Intelligence y publicada por el usuario leoboy20. El modelo resuelve tareas de manipulación robótica simulada en el benchmark LIBERO, generando secuencias de acciones a partir de observaciones visuales e instrucciones en lenguaje natural. Su relevancia radica en que comprime 455 proyecciones lineales del modelo original (encoder visual, backbone de lenguaje y experto de acción) hasta un tamaño en disco de 1,68 GiB, manteniendo un 95,35 % de éxito agregado en 2.000 episodios de evaluación.

La arquitectura subyacente es π₀.₅, un modelo de flujo de acciones construido sobre un backbone PaliGemma con un experto de acción acoplado; el bundle incluye el tokenizador, las estadísticas de normalización de LIBERO y un formato propietario `pi05-liftquant-sm89-v1` que no es compatible con `from_pretrained` de Transformers. El modelo está pensado para ejecutarse con kernels CUDA fusionados específicos para SM89 (RTX 4090 D) mediante el repositorio InterQuant, y su licencia es Gemma Terms of Use, con restricciones de uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅: PaliGemma + experto de acción con flow matching) |
| Parametros totales | 738.722.157 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits nominales en 455 proyecciones lineales (packed-fused, formato LiftQuant); embeddings, biases, transformadas aprendidas y escalas en almacenamiento separado; claves y valores de atención en coma flotante |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (layout `pi05-liftquant-sm89-v1`, con `bundle.json` y `decode.py`) |

## Arquitectura y entrenamiento

El modelo es una política VLA derivada de π₀.₅, que combina un backbone de lenguaje y visión PaliGemma con un experto de acción que genera trayectorias mediante flow matching (diez pasos de denoising por cada diez acciones, con replanificación cada cinco acciones). InterQuant cuantiza 455 proyecciones lineales: 162 en el encoder visual, 126 en el backbone de lenguaje y 167 en el experto de acción. Los coeficientes se reordenaron para SM89 y se eliminó la cabeza de vocabulario del experto, que no se usa en inferencia de acciones.

El proceso de cuantización se basa en la representación de pesos LiftQuant y en calibración con 320 observaciones muestreadas de 80 demostraciones de entrenamiento que cubren las mismas 40 tareas del benchmark. Durante la calibración visual se retuvo una llamada de cámara enmascarada a cero. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo original.

## Capacidades

- Generación de acciones robóticas en espacio continuo a partir de observaciones visuales (vista de escena y vista de muñeca) e instrucciones en inglés.
- Planificación de trayectorias mediante flow matching con diez pasos de denoising y replanificación cada cinco acciones.
- Ejecución de tareas de manipulación en los cuatro suites de LIBERO: Spatial, Object, Goal y Long (LIBERO-10).
- Procesamiento conjunto de visión y lenguaje a través del backbone PaliGemma.
- Inferencia optimizada para GPU SM89 mediante kernels CUDA fusionados del repositorio InterQuant.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de manipulación robótica en simulación: el modelo ejecuta las 40 tareas de LIBERO con un 95,35 % de éxito agregado, lo que permite comparar políticas cuantizadas frente al checkpoint original en condiciones controladas.
- Despliegue en robótica de bajo presupuesto de memoria: con 1,68 GiB en disco y cuantización de 2 bits, cabe en GPUs consumer como la RTX 4090 D, facilitando experimentos de manipulación sin acceso a A100 o H100.
- Investigación en cuantización extrema de políticas VLA: el bundle permite estudiar el impacto de 2 bits nominales en proyecciones lineales sobre el rendimiento de tareas motoras, comparando con las variantes de 2,5, 3 y 4 bits de la misma serie.
- Benchmarking de kernels fusionados: el formato packed-fused y el backend SM89 sirven para medir latencia y throughput de inferencia con CUDA graphs y pasos compilados frente al decodificador de referencia en CPU.
- Prototipado de pipelines de imitación: el modelo puede integrarse en entornos de simulación LIBERO para generar datos de acciones y validar transformadas de entrada y salida (`pi05_libero`) antes de entrenar políticas propias.
- Análisis de robustez a cuantización por componente: al separar encoder visual, backbone de lenguaje y experto de acción, se pueden inspeccionar proyecciones individuales con `decode.py` y estudiar qué capas concentran la pérdida de precisión.

## Benchmarks y rendimiento

| Suite | Éxitos | Tasa de éxito |
|---|---:|---:|
| Spatial | 491 / 500 | 98,20 % |
| Object | 487 / 500 | 97,40 % |
| Goal | 476 / 500 | 95,20 % |
| Long (LIBERO-10) | 453 / 500 | 90,60 % |
| **Total** | **1.907 / 2.000** | **95,35 %** |

El intervalo de confianza del 95 % para el éxito agregado es 93,50–97,10 %, estimado con 10.000 muestras bootstrap estratificadas por suite (semilla 20261201). Cada suite contiene 10 tareas con 50 estados iniciales por tarea. La evaluación se realizó con PyTorch 2.8.0+cu128, pasos de prefijo y denoising compilados y CUDA graph, usando vistas reales de escena y muñeca del simulador. No se publican resultados comparativos frente al checkpoint π₀.₅ original sin cuantizar ni frente a modelos de referencia externos.

## Requisitos de hardware

- Tamaño en disco: 1,68 GiB para los archivos de despliegue; el repo completo ocupa 1,8 GB.
- VRAM estimada: no disponible de forma explícita; la memoria GPU pico depende del runtime y del backend fusionado.
- GPU recomendadas: NVIDIA RTX 4090 D (SM89) para el backend packed-fused; no se documentan requisitos para A100, H100 u otras arquitecturas.
- Compatibilidad consumer: sí, en GPUs SM89; el decodificador de referencia puede ejecutarse en CPU en memoria host.
- Opciones de despliegue: repositorio InterQuant con `evaluate.py --bundle PATH --packed-fused`; OpenPI en el commit `215abfb` con PyTorch y el overlay `transformers_replace` para Transformers 4.53.2; no es compatible con `from_pretrained` estándar, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterQuant π₀.₅ LIBERO 2-bit | 738,7 M | no disponible | 95,35 % (2.000 episodios) | gemma | Hugging Face |
| InterQuant π₀.₅ LIBERO 2,5-bit | no disponible | no disponible | no disponible | gemma | Hugging Face |
| InterQuant π₀.₅ LIBERO 3-bit | no disponible | no disponible | no disponible | gemma | Hugging Face |
| InterQuant π₀.₅ LIBERO 4-bit | no disponible | no disponible | no disponible | gemma | Hugging Face |
| OpenPI π₀.₅ LIBERO (original) | no disponible | no disponible | no disponible | no disponible | checkpoint `gs://openpi-assets` |

Las variantes de la misma serie permiten comparar el compromiso entre tamaño y tasa de éxito, pero no se han publicado sus cifras en la información disponible. El checkpoint original de OpenPI es la referencia natural, aunque sus resultados no se incluyen en la model card.

## Limitaciones y advertencias

- Los resultados cubren únicamente manipulación simulada en LIBERO; no hay evidencia de transferencia a robots reales.
- El formato `pi05-liftquant-sm89-v1` requiere el repositorio InterQuant y kernels CUDA específicos para SM89; no funciona con cargadores estándar de Transformers.
- El decodificador de referencia en CPU expande los pesos en memoria host y puede producir acciones distintas a las del backend fusionado.
- La calibración visual usó una imagen enmascarada a cero en la última llamada de cámara, lo que puede afectar la generalización a configuraciones de cámara distintas.
- El modelo solo soporta inglés y no se documentan capacidades multilingües.
- La licencia Gemma Terms of Use impone restricciones de uso y redistribución (sección 3.2 y política de usos prohibidos); es obligatorio revisar los términos antes de cualquier uso comercial.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2bit-Packed-Fused
- Variante 2,5-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-2.5bit-Packed-Fused
- Variante 3-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-3bit-Packed-Fused
- Variante 4-bit: https://huggingface.co/leoboy20/InterQuant-Pi05-LIBERO-4bit-Packed-Fused
- OpenPI (commit de referencia): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Ejemplo LIBERO de OpenPI: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479/examples/libero
- LiftQuant: https://github.com/Heliulu/LiftQuant
