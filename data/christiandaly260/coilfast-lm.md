# christiandaly260/coilfast-lm

## Resumen

coilfast-lm es un modelo ONNX desarrollado por el usuario christiandaly260 para el benchmark CoilStellaration, una tarea de diseño de bobinas (coilsets) para reactores de fusión de tipo stellarator. No se trata de un modelo de lenguaje pese al sufijo "lm": es una red residual MLP (ResMLP) que propone una geometría de bobinas y, dentro del mismo grafo ONNX, la refina mediante hasta 8 pasos de Levenberg-Marquardt guiados por restricciones físicas diferenciables. Resuelve el problema de generar configuraciones de bobinas que cumplan simultáneamente requisitos de distancia bobina-bobina, distancia bobina-plasma, curvatura y error de campo magnético.

La red tiene aproximadamente 2,3 millones de parámetros, anchura 512 y profundidad 4, y se entrenó en dos fases: 3.000 pasos imitando coilsets de referencia y 60.000 pasos sobre una reimplementación diferenciable de la física del benchmark en superficies de equilibrio DESC. El refinamiento interno eleva la viabilidad estricta del 19,5% (solo red) al 71,3% (red más LM) sobre diseños retenidos, con un coste medio de unos 131 ms por diseño en 2 hilos de CPU.

Es relevante porque demuestra un patrón poco habitual: embeber un solver numérico iterativo dentro del propio grafo ONNX exportado desde JAX, de modo que la inferencia incluye optimización física y no solo una pasada hacia delante. El modelo está liberado bajo licencia MIT y solo cubre el track `fixed_shape`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP (red residual MLP) con bucle de refinamiento Levenberg-Marquardt embebido en el grafo ONNX |
| Parametros totales | ~2,3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | MIT |
| Formato de pesos | ONNX (exportado desde JAX con jax2onnx) |
| Anchura / profundidad | 512 / 4 |
| Entradas | 225 coeficientes de Fourier y 5 corrientes (salidas estandarizadas de la red) |
| Salida | Coilset refinado (coeficientes de Fourier y corrientes) |
| Track soportado | `fixed_shape` |
| Dataset | proxima-fusion/coilstellaration (split `train`) |
| Tamano del repo | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La componente neuronal es una ResMLP de anchura 512 y profundidad 4 con unos 2,3 M de parámetros que actúa como propuesta inicial: dado un contorno de plasma (boundary) de entrada, emite 225 coeficientes de Fourier y 5 corrientes que definen un coilset. Sobre esa propuesta se ejecuta, dentro del mismo grafo ONNX, un bucle de hasta 8 pasos de Levenberg-Marquardt que minimiza una suma de residuales tipo hinge, uno por cada requisito del benchmark, con márgenes de seguridad del 10% en ambas distancias, 5% en curvatura y 40% en error de campo. Los Jacobianos están escritos a mano en lugar de obtenerse por autodiff: el Biot-Savart se contrae con la derivada del ratio respecto al campo antes de aplicar la base de Fourier, y el error de campo se linealiza en los 128 peores puntos. Las ecuaciones normales amortiguadas se resuelven por gradiente conjugado y solo se acepta un paso si baja el coste residual completo.

El entrenamiento tuvo dos fases: 3.000 pasos de imitación de coilsets de referencia y 60.000 pasos sobre una reimplementación diferenciable de la física del benchmark en superficies de equilibrio DESC. El modelo se trazó desde JAX mediante jax2onnx, con un front-end manual que rellena o recorta el contorno de entrada. El bucle se detiene antes si el diseño supera todas las comprobaciones internas con márgenes más estrictos (2% en geometría, 10% en error de campo) que los objetivos; los diseños que ya pasan se saltan los pasos y cuestan unos 20 ms (el coste de las comprobaciones internas). Una limitación declarada es que el refinamiento solo ve el contorno de entrada, mientras que el scorer oficial usa la superficie de equilibrio DESC.

## Capacidades

- Generación de coilsets para stellarators a partir de un contorno de plasma, en el track `fixed_shape`.
- Refinamiento físico iterativo dentro del grafo: hasta 8 pasos de Levenberg-Marquardt con parada temprana.
- Verificación interna de restricciones: error de campo |B·n|/|B|, distancia bobina-bobina, distancia bobina-plasma y curvatura.
- Inferencia rápida: ~0,3 ms para la propuesta de red y ~130 ms de media por diseño con refinamiento en 2 hilos de CPU.
- Modo "fast path": los diseños que ya cumplen las comprobaciones se resuelven en ~20 ms.
- Despliegue portable vía ONNX (sin dependencia de GPU ni de framework de deep learning en tiempo de inferencia).
- No soporta tool calling, agentes, razonamiento multi-paso genérico, visión, audio ni capacidades multilingües.

## Casos de uso

- Exploración de espacio de diseño en fusión: generar y refinar coilsets candidatos para un contorno de plasma dado en milisegundos, permitiendo barrer cientos de configuraciones en una CPU antes de lanzar simulaciones DESC completas.
- Preacondicionamiento de optimizadores externos: usar la salida refinada como punto de partida para solvers de mayor fidelidad, reduciendo el número de iteraciones costosas.
- Filtrado rápido de candidatos: descartar diseños que no cumplen restricciones geométricas o de campo con las comprobaciones internas (~20 ms) antes de evaluarlos con el scorer oficial.
- Integración en pipelines de CI de investigación: al ser ONNX puro, se puede ejecutar en contenedores sin GPU para tests de regresión de diseños de referencia.
- Docencia y prototipado en optimización diferenciable: el modelo ilustra cómo embeber un solver numérico (LM con Jacobianos manuales y gradiente conjugado) en un grafo exportado.
- Benchmarking de métodos híbridos aprendizaje-física: comparar la propuesta neuronal sola (19,5% viabilidad estricta) frente a la versión refinada (71,3%) como línea base en experimentos de CoilStellaration.
- Generación de datasets sintéticos de coilsets factibles para entrenar otros modelos o para análisis estadístico de geometrías.

## Benchmarks y rendimiento

Resultados locales declarados por el autor (no oficiales; su checker coincide con el scorer oficial dentro de 1e-4 en score medio y en pass/fail en una muestra de 72 casos). Evaluados sobre 1.591 diseños (246 contornos de plasma) retenidos de `train`:

| Configuracion | Viabilidad estricta | Score medio S | Tiempo medio (2 hilos) |
|---|---|---|---|
| Solo red | 19,5% | 0,45 | 0,2 ms |
| Red + LM (este modelo) | 71,3% | 0,93 | 131 ms |

En el subconjunto de 146 diseños que no comparten contorno con el conjunto de ajuste ni se usaron para seleccionar el checkpoint, la viabilidad estricta es del 71,9%. El modelo no ha sido puntuado en el split `eval`. No se han publicado resultados de benchmarks oficiales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es ONNX de ~2,3 M de parámetros y se ejecuta en CPU.
- CPU: funciona con 2 hilos; el autor reporta ~130 ms por diseño con refinamiento y ~20 ms en el fast path.
- GPU: no necesaria; no se documenta aceleración por GPU.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y contenedores sin GPU.
- Despliegue: runtime ONNX (ONNX Runtime u otro compatible); no requiere JAX ni framework de deep learning en inferencia.
- Throughput estimado: del orden de 7-8 diseños por segundo con refinamiento completo en 2 hilos, y ~50 diseños por segundo en el fast path (estimación derivada de los tiempos declarados).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coilfast-lm | ResMLP + LM en ONNX | ~2,3 M | Propuesta + refinamiento físico in-graph | MIT | Hugging Face |
| coilfast-fixed | ResMLP (solo red) | ~2,3 M | Propuesta neuronal sin refinamiento | no disponible | Hugging Face |
| Entradas del leaderboard de CoilStellaration | diversos | no disponible | Solvers y modelos varios | no disponible | Leaderboard publico |

No se dispone de datos detallados de otros modelos comparables en la informacion proporcionada; la comparativa con entradas del leaderboard oficial queda como "no disponible".

## Limitaciones y advertencias

- Solo cubre el track `fixed_shape`; no es un modelo general.
- El refinamiento interno ve únicamente el contorno de entrada, mientras que el scorer oficial usa la superficie de equilibrio DESC; puede haber discrepancias en la evaluación real.
- Los márgenes de seguridad son deliberadamente grandes (hasta 40% en error de campo) porque las rejillas gruesas subestiman el peor caso; esto puede sobre-restringir diseños.
- Los scores reportados son locales y no oficiales; el modelo no ha sido puntuado en el split `eval`.
- El autor declara que se consultaron scores del split eval y del leaderboard durante el desarrollo de la red y del refinamiento, aunque la comparación final se rehizo solo con contornos retenidos de `train`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las etiquetas de pipeline e idiomas no están disponibles.
- Sin datos de sesgo, alucinación o robustez fuera de la distribución del benchmark; no se recomienda su uso fuera de CoilStellaration sin validación.
- Licencia MIT permite uso comercial, pero la validez física de los diseños debe verificarse con el scorer oficial antes de cualquier aplicación real en ingeniería de fusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christiandaly260/coilfast-lm
- Modelo base coilfast-fixed: https://huggingface.co/christiandaly260/coilfast-fixed
- Repositorio del benchmark CoilStellaration: https://github.com/proximafusion/coilstellaration
