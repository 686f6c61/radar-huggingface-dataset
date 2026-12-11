# christiandaly260/coilfast-fixed

## Resumen

coilfast-fixed es un modelo ONNX desarrollado por el usuario christiandaly260 para el benchmark CoilStellaration, una tarea de diseño de bobinas (coilsets) para reactores de fusión de tipo stellarator. El modelo recibe como entrada una frontera de plasma y cuatro requisitos de ingeniería, y produce un conjunto de bobinas en una sola pasada forward de una red residual MLP, sin bucle de optimización dentro del grafo. Según la model card, el coste es de aproximadamente 0,3 ms por diseño en 2 hilos de CPU.

La arquitectura es un ResMLP de anchura 512 y profundidad 4, con unos 2,3 millones de parámetros. El entrenamiento combina una fase de imitación de los coilsets de referencia del dataset (3.000 pasos) con una fase de entrenamiento físico diferenciable (60.000 pasos) sobre una reimplementación del propio benchmark: error de campo Biot-Savart sobre la superficie de equilibrio DESC, distancias bobina-bobina y bobina-plasma, y curvatura. La función de pérdida son las violaciones normalizadas del benchmark con un pequeño margen de seguridad.

El modelo es relevante porque sustituye un proceso de optimización iterativo, típicamente costoso, por una inferencia directa de milisegundos, lo que permite explorar grandes espacios de diseño de stellarators de forma masiva. Su alcance es limitado: solo soporta la pista `fixed_shape`, el repositorio ocupa 0,0 GB y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResMLP (perceptrón multicapa residual), anchura 512, profundidad 4 |
| Parámetros totales | ~2,3 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresión física, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tarea | Generación de coilsets para stellarator (pista `fixed_shape`) |
| Dataset de entrenamiento | `proxima-fusion/coilstellaration` (solo split `train`) |
| Coste de inferencia | ~0,3 ms por diseño en 2 hilos de CPU |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un ResMLP de anchura 512 y profundidad 4, con aproximadamente 2,3 millones de parámetros, exportado a ONNX. Mapea una frontera de plasma junto con cuatro requisitos de ingeniería a un coilset en una única pasada forward, sin ningún bucle de optimización embebido en el grafo. Esta elección de diseño es la que permite la latencia de ~0,3 ms por diseño en CPU.

El entrenamiento se realizó en dos fases. Primero, 3.000 pasos de imitación de los coilsets de referencia del dataset. Después, 60.000 pasos sobre una reimplementación diferenciable de la física del benchmark CoilStellaration: error de campo Biot-Savart sobre la superficie de equilibrio DESC, distancias bobina-bobina y bobina-plasma, y curvatura. La pérdida son las violaciones normalizadas del propio benchmark con un margen de seguridad pequeño. El checker del autor reproduce DESC con un error de ~1e-14 en las métricas geométricas y coincide con las métricas de referencia del dataset con una mediana de ~1e-6. Solo se usó el split `train`, y los checkpoints se seleccionaron sobre fronteras reservadas de `train`.

## Capacidades

- Generación directa de coilsets para stellarators a partir de una frontera de plasma y cuatro requisitos de ingeniería.
- Inferencia en una sola pasada forward, sin optimización iterativa, con latencia de ~0,3 ms por diseño en 2 hilos de CPU.
- Soporte exclusivo de la pista `fixed_shape` del benchmark CoilStellaration.
- Evaluación de factibilidad estricta y puntuación S según las métricas del benchmark (calculadas con el checker del autor).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración masiva de diseños de stellarator: al resolver cada diseño en ~0,3 ms, permite barrer decenas de miles de configuraciones de frontera de plasma y requisitos de ingeniería en minutos sobre CPU, algo inviable con un optimizador iterativo por diseño.
- Filtrado previo en pipelines de optimización: usar coilfast-fixed como generador de candidatos iniciales y reservar el optimizador físico completo para los diseños que superen un umbral de factibilidad estricta.
- Prototipado rápido de configuraciones de bobinas: útil para investigadores que necesitan una primera aproximación de coilset antes de lanzar una simulación DESC completa.
- Generación de datasets sintéticos: producir grandes volúmenes de pares (frontera, coilset) para entrenar o validar otros modelos o checkers físicos.
- Estudio de sensibilidad de requisitos de ingeniería: variar sistemáticamente los cuatro requisitos de entrada y medir el impacto en la factibilidad y la puntuación S.
- Despliegue en entornos con recursos limitados: al ser un modelo ONNX de ~2,3 M de parámetros y 0,0 GB de repositorio, puede ejecutarse en CPU sin GPU dedicada.
- Docencia y divulgación sobre diseño de stellarators: la inferencia instantánea permite demostraciones interactivas de mapeo frontera-plasma a bobinas.

## Benchmarks y rendimiento

Resultados locales publicados en la model card (split de evaluación, checker propio del autor, no son las cifras oficiales del benchmark):

| Estrato | Factibilidad estricta | S media |
|---|---|---|
| tight | 1,5 % | 0,19 |
| medium | 12,8 % | 0,41 |
| loose | 65,0 % | 0,83 |
| all | 28,5 % | 0,50 |

No se han publicado resultados de benchmarks oficiales del CoilStellaration en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU (ONNX Runtime).
- GPU recomendadas: no se especifican; con ~2,3 M de parámetros, cualquier GPU moderna es sobredimensionada.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU con 2 hilos.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia estimada: ~0,3 ms por diseño en 2 hilos de CPU, según la model card.
- Throughput estimado: no disponible de forma explícita; a partir de la latencia, del orden de miles de diseños por segundo en CPU, sin confirmación del autor.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables para la tarea de generación de coilsets en el benchmark CoilStellaration, ni cifras oficiales del benchmark para contrastar.

## Limitaciones y advertencias

- Solo soporta la pista `fixed_shape`; no cubre otras pistas del benchmark CoilStellaration.
- La factibilidad estricta es baja en los estratos tight (1,5 %) y medium (12,8 %); el modelo falla con frecuencia en los casos más exigentes.
- Las puntuaciones publicadas proceden del checker propio del autor, no de la evaluación oficial del benchmark, por lo que no son directamente comparables con cifras oficiales.
- El modelo se entrenó únicamente con el split `train` y los checkpoints se seleccionaron sobre fronteras reservadas de `train`, no del split de evaluación.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni agentes; cualquier uso fuera de la generación de coilsets queda fuera de su alcance.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar las condiciones del dataset `proxima-fusion/coilstellaration` y del benchmark CoilStellaration por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación independiente por parte de la comunidad.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas por no tratarse de un modelo generativo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/christiandaly260/coilfast-fixed
- Benchmark CoilStellaration: https://github.com/proximafusion/coilstellaration
- Dataset: https://huggingface.co/datasets/proxima-fusion/coilstellaration
