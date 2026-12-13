# christiandaly260/coilfast-fixed-v2

## Resumen

coilfast-fixed-v2 es un modelo ONNX desarrollado por christiandaly260 que genera configuraciones de bobinas (coilsets) para reactores de fusión de tipo stellarator a partir de un contorno de plasma y cuatro requisitos de ingeniería. Resuelve un problema clásico de diseño inverso en física de plasmas: dado un contorno de plasma objetivo, encontrar la geometría de bobinas que lo confina, algo que tradicionalmente requiere un bucle de optimización costoso. El modelo lo hace en un único pase forward de una red residual MLP de aproximadamente 2,3 millones de parámetros, con una latencia de unos 0,3 ms por diseño en 2 hilos de CPU.

El modelo está entrenado específicamente para el benchmark CoilStellaration y solo soporta la pista `fixed_shape`. Sustituye a la versión anterior coilfast-fixed, manteniendo la misma arquitectura pero ampliando la diversidad de formas de plasma y mejorando los objetivos de imitación. Según las métricas locales del autor sobre 2.191 diseños reservados, la factibilidad estricta sube del 20,6% al 29,7% y la puntuación media S pasa de 0,462 a 0,585.

Es relevante porque demuestra que una red neuronal pequeña puede sustituir parcialmente un optimizador iterativo en un dominio de física de alta complejidad, con un coste computacional mínimo y una licencia permisiva (MIT) que facilita su integración en pipelines de diseño. No es un modelo de lenguaje: es un surrogate model de física aplicada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP (red residual MLP) con ancho 512 y profundidad 4 |
| Parametros totales | ~2,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada | contorno de plasma + 4 requisitos de ingeniería |
| Salida | coilset (geometría de bobinas) |
| Pista soportada | fixed_shape |
| Latencia | ~0,3 ms por diseño en 2 hilos de CPU |

## Arquitectura y entrenamiento

La arquitectura es una ResMLP de ancho 512 y profundidad 4, con unos 2,3 millones de parámetros. El grafo ONNX mapea directamente un contorno de plasma y cuatro requisitos de ingeniería a un coilset en un único pase forward, sin bucle de optimización interno. El entrenamiento se divide en dos fases: primero 3.000 pasos de imitación de objetivos y después 60.000 pasos sobre una reimplementación diferenciable de la física del benchmark. Los términos físicos incluidos son el error de campo Biot–Savart sobre la superficie de equilibrio DESC, la distancia bobina-bobina y bobina-plasma, y la curvatura. La pérdida usa las violaciones normalizadas del propio benchmark con un pequeño margen de seguridad.

Los objetivos de imitación para los diseños de `train` de CoilStellaration son los coilsets que alcanza un refinamiento Levenberg–Marquardt de 12 pasos dentro del grafo, partiendo de la propuesta de la primera red; se usan cuando el coilset refinado puntúa al menos igual que la propuesta (98,9% de las filas) y los coilsets de referencia en el resto. Además, la mitad de cada lote de física proviene de 18.049 contornos extra de 3 periodos de campo del dataset público ConStellaration, filtrados para excluir todos los contornos del split de evaluación de CoilStellaration (711 IDs en la lista de eliminación, 316 entre los candidatos), los ya presentes en los datos de forma fija y 24 casi-duplicados (distancia de Fourier por debajo de 0,007 frente a una distancia típica al vecino más cercano de 0,037). A esos contornos extra se les asignan vectores de requisitos copiados del más cercano de los 5 contornos de entrenamiento, y solo se usan las filas que el refinamiento resuelve con puntuación de al menos 0,9 (42.317 de 59.166). El autor advierte de un sesgo: este filtro favorece requisitos más fáciles (mediana del requisito de error de campo de 0,060 en filas conservadas frente a 0,021 en descartadas). El checkpoint se eligió sobre 256 diseños reservados, resultando el último, en el paso 60.000.

## Capacidades

- Generación de coilsets completos para stellarators en un único pase forward, sin optimización iterativa.
- Mapeo directo de contorno de plasma y cuatro requisitos de ingeniería a geometría de bobinas.
- Evaluación rápida de factibilidad física: el modelo incorpora en su entrenamiento error de campo Biot–Savart, distancias bobina-bobina y bobina-plasma, y curvatura.
- Inferencia de muy baja latencia (~0,3 ms por diseño en 2 hilos de CPU), apta para barridos masivos de parámetros.
- Exportación a ONNX, lo que permite despliegue en entornos sin JAX ni GPU.
- Soporte limitado a la pista `fixed_shape` del benchmark CoilStellaration.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración de espacio de diseño de stellarators: generar miles de coilsets candidatos por segundo para un mismo contorno de plasma y filtrar después con un scorer físico completo, aprovechando la latencia de 0,3 ms para barridos amplios de los cuatro requisitos de ingeniería.
- Inicialización de optimizadores iterativos: usar el coilset propuesto como punto de partida de un optimizador clásico (por ejemplo, Levenberg–Marquardt o gradiente descendente sobre la física completa), reduciendo el número de iteraciones necesarias al partir de una solución casi factible.
- Prototipado rápido en investigación de fusión: evaluar la viabilidad de un contorno de plasma concreto en milisegundos antes de lanzar simulaciones DESC o VMEC++, lo que permite descartar configuraciones inviables de forma temprana.
- Integración en pipelines de diseño automatizado: al ser un grafo ONNX sin dependencias de JAX, puede incrustarse en herramientas de CI/CD o en servicios de backend ligeros para generar y validar coilsets de forma continua.
- Estudio de sensibilidad de requisitos: variar sistemáticamente los cuatro requisitos de ingeniería (error de campo, distancias, curvatura) y observar cómo cambia el coilset generado, para caracterizar compromisos de diseño.
- Docencia y divulgación: demostrar en un cuaderno interactivo cómo una red pequeña puede aproximar la física de confinamiento de un stellarator, con tiempos de ejecución compatibles con entornos de CPU modestos.
- Generación de datasets sintéticos: producir pares contorno-coilset etiquetados con el scorer oficial para ampliar corpus de entrenamiento de otros surrogates.

## Benchmarks y rendimiento

Métricas locales del autor sobre 2.191 diseños reservados de `train`, calculadas con su propio checker (que coincidió con el scorer oficial en todos los pass/fail de una comprobación de 72 casos). No son cifras oficiales.

| Modelo | Factibilidad estricta | Puntuación media S |
|---|---|---|
| coilfast-fixed (anterior) | 20,6% | 0,462 |
| coilfast-fixed-v2 (este) | 29,7% | 0,585 |

El autor indica que entrenar con el 25%, 50% y 100% de los contornos de plasma elevó la factibilidad estricta en reserva unos 4 puntos por cada duplicación, sin signos de saturación. No se han publicado resultados de benchmarks oficiales del leaderboard en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo (~2,3M parámetros) ocupa unos pocos megabytes en ONNX y puede ejecutarse en CPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna (RTX 4090, A100, H100) ejecutaría la inferencia de forma trivial, pero no aporta ventaja frente a CPU para este tamaño.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde; también en CPU con 2 hilos, que es el escenario documentado (~0,3 ms por diseño).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), cualquier runtime compatible con ONNX; no requiere vLLM, llama.cpp ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: ~0,3 ms por diseño en 2 hilos de CPU según el autor; el throughput escala aproximadamente con el número de hilos y el tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| coilfast-fixed-v2 | ~2,3M | ResMLP + física diferenciable, ONNX | MIT | Hugging Face |
| coilfast-fixed (anterior) | ~2,3M | Misma arquitectura, menos formas de plasma | MIT | Hugging Face |
| Optimizador clásico (Levenberg–Marquardt sobre física completa) | no aplica | Optimización iterativa | según implementación | no disponible como modelo |

No se dispone de información sobre otros surrogates neuronales comparables para CoilStellaration en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta la pista `fixed_shape` del benchmark CoilStellaration; no cubre otras pistas.
- Sesgo documentado en los datos extra: el filtro de puntuación ≥0,9 favorece requisitos más fáciles (mediana de error de campo 0,060 frente a 0,021 en descartados), lo que puede infrarepresentar configuraciones exigentes.
- Las métricas presentadas son locales del autor, no oficiales; el propio autor advierte que no son cifras del leaderboard.
- Divulgación de contaminación parcial: se consultaron puntuaciones del split de evaluación durante el desarrollo temprano de la primera red, y se conocían resultados públicos del leaderboard de entradas propias y ajenas durante el desarrollo.
- El script de exportación ONNX comparó salidas ONNX y JAX sobre 200 filas de evaluación tras el entrenamiento, sin calcular puntuaciones ni seleccionar nada a partir de ello; el script ya usa filas reservadas de `train`.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos dominios es inaplicable.
- Riesgo de que el modelo proponga coilsets casi factibles pero no estrictamente factibles; se recomienda validación con el scorer oficial antes de uso en producción.
- Licencia MIT permite uso comercial, pero la ausencia de garantías es la habitual en modelos publicados sin soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/christiandaly260/coilfast-fixed-v2
- Versión anterior: https://huggingface.co/christiandaly260/coilfast-fixed
- Benchmark CoilStellaration: https://github.com/proximafusion/coilstellaration
- Dataset ConStellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
