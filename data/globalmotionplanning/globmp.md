# GlobalMotionPlanning/GlobMP

## Resumen

GlobMP es un repositorio de código de investigación, no un modelo de lenguaje. Corresponde a la implementación de referencia del artículo *Continuous-Time Constrained Motion Planning with Global Convergence Guarantees*, publicado por el autor bajo el identificador `GlobalMotionPlanning`. Resuelve un problema clásico de planificación de movimiento: generar trayectorias polinómicas a trozos que satisfagan restricciones de forma continua en el tiempo, no solo en puntos muestreados. Cada bloque de restricción (obstáculo esférico, separación entre robots, límite de velocidad, semiespacio, caja, elipsoide, superelipse) se representa como un polinomio en el tiempo, y la factibilidad se certifica comprobando que sus coeficientes de Bernstein pertenecen al cono de polinomios no negativos en el intervalo [0, 1].

El repositorio incluye dos algoritmos de primer orden: proyección de gradiente con reparación tras cada paso, y una reparación basada en el punto más cercano al conjunto convexo linealizado (ecuación 5 del artículo), que garantiza que cada iteración sea una trayectoria completamente factible. Además, incorpora una rutina de restauración para semillas infactibles y un certificado de optimalidad global mediante un test de autovalores sobre el hessiano del lagrangiano cuando todos los bloques son cuadráticos en la curva.

Es relevante para investigadores en robótica y planificación de movimiento porque ofrece garantías de convergencia global y verificación exacta de factibilidad continua, algo poco habitual en planificadores basados en muestreo (RRT, RRT*, GCS) o en optimización con puntos de colisión discretizados. El repositorio ocupa 93,6 GB, incluye código, datos, baselines y checkpoints de comparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de código de planificación de movimiento; no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio contiene código Python, datos y checkpoints de baselines |
| Tamano del repositorio | 93,6 GB |
| Dependencias | numpy, scipy, torch, cvxpy, clarabel; extras: ompl, drake, matplotlib |
| Entorno de ejecucion | CPU (los tests unitarios corren en aproximadamente 10 s en un núcleo) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de un solver numérico. La representación central es una curva polinómica a trozos en base de Bernstein, con `n` coordenadas (robots apilados), `M` segmentos de grado `d`, coste de mínimo jerk `int ||gamma^(k)||^2` (o coste de seguimiento configurable), derivadas en frontera fijadas hasta orden `ell` y continuidad `C^ell` en las uniones. Cada familia de restricción vive en su propio módulo dentro de `globmp/blocks/`: esfera, separación, móvil, elipsoide, velocidad, semiespacio, caja y superelipse.

El flujo algorítmico comprende cuatro piezas: INIT (Algoritmo 1 del artículo), que construye una curva inicial mediante camino más corto sobre las articulaciones para conjuntos de estados por articulación; la restauración (`restore.py`), que hace factible una semilla infactible con pasos de gradiente sobre distancias a los conos; la reparación de la ecuación 5 (`repair.py`), que resuelve el punto más cercano al conjunto convexo de restricciones linealizadas mediante una lista corta de instantes de contacto; y la proyección de gradiente (`gpa.py`), que acepta un paso solo si no incrementa el coste. La proyección sobre el cono de polinomios no negativos (`cone.py`, Algoritmo 4) usa búsqueda exacta de átomos. La verificación de factibilidad continua exacta está en `check.py` y el certificado de optimalidad global en `certificate.py`. No hay datos de entrenamiento ni RLHF: el repositorio no entrena ningún modelo.

## Capacidades

- Planificación de trayectorias polinómicas a trozos con factibilidad continua verificada exactamente en todo `t`, no solo en muestras.
- Soporte de familias de restricciones: esferas, separación robot-robot, obstáculos móviles, elipsoides, límites de velocidad, semiespacios, cajas y superelipses.
- Restauración de semillas infactibles desde cualquier punto de partida.
- Certificación de optimalidad global mediante test de autovalores en el hessiano del lagrangiano cuando todos los bloques son cuadráticos.
- Planificación multi-robot: escenarios sintéticos de 2 a 200 robots intercambiando posiciones entre esferas, arena Robotarium y suite simulada.
- Navegación en rejillas 2D (Maze2D) con baselines de difusión comparativos.
- Guiado (*steering*) de políticas diestras táctil-reactivas.
- Interfaz programática en Python (`Problem`, `init_waypoints`, `is_feasible`, `solve`) con ejemplo mínimo funcional.

## Casos de uso

- Planificación multi-robot en espacios compartidos: el solver genera trayectorias para flotas de 2 a 200 robots con restricciones de separación que se cumplen de forma continua, adecuado para almacenes y flotas de drones donde las colisiones en instantes intermedios no pueden tolerarse.
- Navegación de robots móviles en entornos con obstáculos esféricos y elipsoidales: el ejemplo mínimo del repositorio planifica una trayectoria de mínimo jerk en el plano rodeando un disco, directamente extensible a brazos manipuladores.
- Verificación de seguridad en producción: `check.py` permite comprobar de forma exacta la factibilidad de una trayectoria candidata antes de enviarla al controlador, como paso de validación en un pipeline de despliegue.
- Benchmarking de planificadores: los directorios `synthetic/`, `gridstart/`, `maze2d/` y `multi_robot/` incluyen baselines (RRT-Connect, RRT*, GCS, SDP-MP, diez baselines de difusión) con datos y checkpoints para reproducir comparativas.
- Guiado de políticas de manipulación diestra: el módulo `applications/steering/` emplea el planificador para conducir políticas táctil-reactivas hacia configuraciones objetivo.
- Investigación en optimización con garantías: el certificado de optimalidad global y la proyección exacta sobre conos de polinomios sirven como referencia para validar otros métodos de planificación con restricciones continuas.
- Planificación en rejillas de alta dimensión: INIT sobre la rejilla del Teorema 1 maneja 16 coordenadas libres y 5,9e18 puntos de rejilla con 208.929 tests exactos de piezas, útil para problemas combinatorios de rutas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y describen la reproducibilidad de los experimentos del artículo, no benchmarks de modelos de lenguaje.

| Escenario | Resultado reportado |
|---|---|
| Sección 4.1, 2/4/6/8 robots (mediana por instancia) | 0,45 / 0,69 / 0,79 / 0,92 s |
| Sección 4.1, todas las clases de ruta (2472 clases) | 0,9 / 1,1 / 1,2 / 1,4 s por clase; costes por instancia dentro de 7e-5 de las ejecuciones de la Fig. 2 |
| Sección 4.1, coincidencia con coste de la ejecución all-class | 80 de 80 instancias dentro de 1e-5 (77 de 80 sin el último paso de INIT) |
| Sección 4.1, 200 robots en CPU | 65 iteraciones de restauración en 70 s (artículo: 71 s) |
| Sección 3, INIT frente a rejilla simple | Mismo coste en 27 de 27 casos (misma curva salvo un empate); 5,9e18 puntos de rejilla, 208.929 tests exactos de piezas |
| Sección 4.2 y apéndice (Robotarium, suite simulada) | Misma tasa de éxito y longitud de camino que los baselines (detalle truncado en la información disponible) |

## Requisitos de hardware

- No requiere GPU: el método es numérico y los tests unitarios corren en CPU (aproximadamente 10 s en un núcleo).
- Dependencias principales: numpy, scipy, torch, cvxpy y clarabel; los baselines requieren ompl, drake y matplotlib.
- El repositorio completo ocupa 93,6 GB, por lo que conviene clonar con cuidado y descargar solo los subdirectorios necesarios.
- Despliegue mediante `pip install -e .` y ejecución de scripts en `globmp/` y `applications/`.
- El escenario de 200 robots se ejecuta en CPU en torno a 70 s, lo que da una idea del orden de magnitud de la carga computacional.
- No se dispone de datos de latencia o throughput para otros tamaños de problema más allá de los reportados.

## Comparativa con modelos similares

| Herramienta | Tipo | Garantia de factibilidad continua | Optimalidad global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobMP | Optimización con proyección y reparación | Si, verificacion exacta en todo t | Si, certificable en bloques cuadraticos | No disponible | Repositorio Hugging Face |
| RRT-Connect / RRT* | Muestreo | No (solo en muestras) | RRT* asintotica | No disponible en la informacion | Baselines incluidos en el repo |
| GCS | Optimizacion convexa por grafos | No (discretizacion) | Si, en el grafo | No disponible en la informacion | Baseline incluido en el repo |
| SDP-MP | Programacion semidefinida | Si, via sumas de cuadrados | Si (relajacion) | No disponible en la informacion | Baseline incluido en el repo |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo con pesos: cualquier uso como modelo generativo es un error de categoría.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin garantías legales hasta confirmación del autor.
- El certificado de optimalidad global solo aplica cuando todos los bloques son cuadráticos en la curva; un test fallido es inconcluso, no prueba no-optimalidad.
- La factibilidad se garantiza para las familias de restricciones implementadas; restricciones no representables como polinomios no negativos en [0, 1] quedan fuera del marco.
- El repositorio es de investigación: no hay pipeline declarado, cero descargas y una sola marca de like, lo que sugiere ausencia de validación por la comunidad.
- Los datos de la Sección 4.2 y del apéndice aparecen truncados en la información disponible, por lo que no se pueden verificar completamente.
- El tamaño de 93,6 GB y la dependencia de cvxpy, clarabel, ompl y drake complican el despliegue en entornos ligeros o contenedores.
- No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible, ni aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GlobalMotionPlanning/GlobMP
- Artículo de referencia: *Continuous-Time Constrained Motion Planning with Global Convergence Guarantees* (citado en la model card; no se proporciona URL directa en la información disponible)
- Documentación del código: módulos `globmp/` y `applications/` dentro del repositorio
- Benchmarks comparativos incluidos: `globmp/synthetic/`, `globmp/gridstart/`, `applications/maze2d/maze2d_baselines/`, `applications/multi_robot/robotarium/`
