# ai-hhmi/posetail-static

## Resumen

Tracktail static es un checkpoint de inferencia para el modelo Tracktail, un sistema de estimación de pose animal y seguimiento de puntos (point tracking) en entornos multivista con cámaras calibradas. Lo desarrolla el grupo ai-hhmi y se distribuye bajo licencia BSD-3-Clause. No es un modelo de lenguaje: es un encoder de visión (`TrackerEncoder`) orientado a reconstruir y seguir puntos anatómicos sobre secuencias de vídeo multi-cámara, con aplicaciones en biomecánica animal, etología computacional y análisis de movimiento.

La release publicada el 30 de noviembre de 2026 sustituye los pesos de la versión usada en el paper (12 de octubre de 2026) por un finetuning más largo: 7.019.432 iteraciones frente a 2.314.240, es decir, 3,03 veces más pasos dentro del mismo presupuesto de unas 192 horas sobre 8 GPU H100 en precisión mixta bfloat16. El paquete contiene únicamente los pesos promediados de inferencia (schedule-free averaging) y la configuración `[model]` necesaria para construir el encoder; se omiten el estado del optimizador y la configuración de entrenamiento.

El modelo se entrenó exclusivamente con datos sintéticos de cámaras estáticas calibradas (Multi-View Kubric, Multi-View Point Odyssey Human y Animal) y requiere el paquete Python `tracktail` (antes denominado `posetail`) para su ejecución. El repositorio ocupa 4,2 GB y se publica como `model.pth`, sin pesos en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `TrackerEncoder` (encoder de visión para tracking multi-vista; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal de 24 fotogramas por clip |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 durante entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | `model.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un `TrackerEncoder` que opera sobre secuencias multi-vista de 24 fotogramas con cámaras calibradas y estáticas. El checkpoint empaqueta los pesos promediados de inferencia mediante schedule-free averaging junto con la configuración completa `[model]`; el estado del optimizador y la configuración exclusiva de entrenamiento no se incluyen. No se detalla en la información disponible la composición interna de capas, mecanismos de atención ni el número de parámetros.

El entrenamiento se realizó en dos fases. Primero, un pretrain nuevo (run W&B `4i9xijco`, 799.996 iteraciones, 4 GPU H100, aproximadamente 25 horas, con encoder congelado); después, un finetuning del modelo completo (run W&B `run-20261119_155826-5njiu6s1`, iteración 7.019.432, 8 GPU H100, bfloat16 con encoder compilado, presupuesto de unas 192 horas). Los datos son exclusivamente sintéticos: Multi-View Kubric (4.989 escenas, 10 cámaras, 24 fotogramas), Multi-View Point Odyssey Human (113 secuencias) y Animal (210 secuencias). Los clips de 24 fotogramas se muestrean con stride 1, 2 o 4, los datasets se equilibran por número de clips y Kubric recibe un peso 3x. El entrenamiento usó una única semilla.

## Capacidades

- Estimación de pose y seguimiento de puntos en vídeo multi-vista con cámaras calibradas y estáticas.
- Seguimiento temporal sobre clips de 24 fotogramas con strides de 1, 2 o 4.
- Reconstrucción de puntos 3D a partir de 4 o 9 cámaras de entrada (se reportan métricas para ambos regímenes).
- Modelado de sujetos humanos y animales (Multi-View Point Odyssey Human y Animal).
- Evaluación de error de trayectoria (MTE) y precisión de oclusión (OA) además de accuracy conjunta (AJ).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual.
- No dispone de capacidades multilingües ni de modos de pensamiento.

## Casos de uso

- Análisis de marcha y biomecánica animal: el modelo sigue puntos anatómicos sobre secuencias de 24 fotogramas capturadas con varias cámaras calibradas, lo que permite reconstruir trayectorias 3D de extremidades y articulaciones en estudios de locomoción.
- Etología computacional en laboratorio: con 4 cámaras y un MTE de 0,9 en el benchmark Animal, se pueden monitorizar patrones de movimiento de animales durante experimentos largos sin anotación manual.
- Captura de movimiento de manos y objetos en manipulación: los resultados en DexYCB (AJ 84,9, MTE 0,6) lo hacen adecuado para analizar agarres y coordinación mano-objeto en entornos controlados.
- Reconstrucción multi-sujeto en escenarios de estudio: Panoptic Studio con AJ 85,2 y OA 92,4 permite procesar grabaciones de domo con múltiples personas y oclusiones frecuentes.
- Validación de pipelines de visión sintética: al entrenarse solo con datos sintéticos, sirve como referencia para medir la brecha sim-to-real en tareas de tracking antes de desplegar en capturas reales.
- Investigación reproducible: la posibilidad de fijar `revision="2026-11-30"` o `revision="2026-10-12"` permite reproducir exactamente los resultados del paper o de la release anterior en experimentos comparativos.
- Prototipado en robótica de percepción: integrable en pipelines que necesiten seguimiento de puntos con calibración conocida, siempre que se disponga de la librería `tracktail` y GPU compatible.

## Benchmarks y rendimiento

Evaluación con 4 cámaras de entrada y una sola semilla. AJ: accuracy conjunta; delta_avg: error de distancia medio; OA: precisión de oclusión; MTE: error de trayectoria medio.

| Benchmark | AJ | delta_avg | OA | MTE | AJ de `2026-10-12` |
|---|---|---|---|---|---|
| Panoptic Studio | 85,2 | 94,7 | 92,4 | 3,0 | 86,5 |
| DexYCB | 84,9 | 93,9 | 91,4 | 0,6 | 84,9 |
| Multi-View Kubric | 78,0 | 86,9 | 93,1 | 1,0 | 77,4 |
| Multi-View Point Odyssey Human (4 cams) | 59,6 | 65,8 | 93,9 | 1,1 | 54,2 |
| Multi-View Point Odyssey Human (9 cams) | 66,9 | 71,7 | 97,4 | 0,9 | 60,9 |
| Multi-View Point Odyssey Animal (4 cams) | 62,3 | 70,4 | 93,9 | 0,9 | 60,9 |
| Multi-View Point Odyssey Animal (9 cams) | 70,0 | 75,9 | 98,3 | 0,7 | 69,7 |

Las tablas del paper (arXiv:2611.26779) se reconstruyeron a partir de esta reejecución; la versión anterior del paper reportaba los pesos de `2026-10-12` (última columna). La mejora es notable en Point Odyssey Human con 4 cámaras (+5,4 AJ) y con 9 cámaras (+6,0 AJ), mientras que en Panoptic Studio el nuevo checkpoint queda ligeramente por debajo (85,2 frente a 86,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 4,2 GB y el entrenamiento usó bfloat16, pero no se publica el número de parámetros ni el pico de memoria en inferencia.
- GPU de entrenamiento documentadas: 8 GPU H100 para finetuning (bfloat16, encoder compilado) y 4 GPU H100 para el pretrain.
- GPU de inferencia recomendadas: no disponibles de forma explícita; por el uso de bfloat16 y compilación, se recomienda al menos una GPU con soporte bfloat16 (serie H100 o A100). No se confirma que quepa en GPU de consumo.
- Despliegue: requiere el paquete Python `tracktail` (`pip install tracktail`) y sus dependencias de runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El propio checkpoint se compara consigo mismo en su revisión anterior (`2026-10-12`), con las diferencias de AJ reflejadas en la tabla de benchmarks. No se dispone de datos de parámetros, contexto ni licencia de alternativas de la misma categoría para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos y cámaras estáticas calibradas; el rendimiento en vídeo real con cámaras no calibradas o en movimiento no está documentado y puede degradarse.
- Requiere calibración multi-cámara; no funciona como modelo de una sola vista según la información disponible.
- Ventana temporal fija de 24 fotogramas por clip; secuencias más largas deben trocearse.
- Entrenamiento con una única semilla: la varianza entre ejecuciones no se ha caracterizado.
- El rendimiento en Point Odyssey Human con 4 cámaras es el más bajo de la tabla (AJ 59,6), lo que sugiere dificultad en escenarios humanos con pocas vistas.
- No es un modelo generativo de texto: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de uso.
- Licencia BSD-3-Clause: permite uso comercial y modificación con atribución y sin garantías; conviene revisar los términos exactos del texto de la licencia antes de redistribuir.
- El identificador antiguo `ai-hhmi/posetail-static` redirige al actual; los scripts que apunten al nombre viejo seguirán funcionando, pero es preferible actualizarlos.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede heredar sesgos de los generadores (Kubric, Point Odyssey) en morfología, iluminación y tipos de sujeto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-hhmi/posetail-static
- Repositorio de código Tracktail: https://github.com/AI-HHMI/tracktail
- Paper: arXiv:2611.26779
- Paquete Python: `pip install tracktail` (anteriormente `posetail`)
