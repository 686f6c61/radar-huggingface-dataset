# GlobalMotionPlanning/GlobMP

## Resumen

GlobMP (Global Motion Planning) es un framework de planificación de movimiento en tiempo continuo con garantías de convergencia global, desarrollado por el autor GlobalMotionPlanning y publicado junto al artículo *Continuous-Time Constrained Motion Planning with Global Convergence Guarantees*. No es un modelo de lenguaje ni una red neuronal entrenada: es un método numérico y un repositorio de código que genera trayectorias polinómicas a trozos sujetas a restricciones que deben cumplirse en todo instante t, y no solo en puntos muestreados.

El enfoque representa cada bloque de restricción (obstáculos esféricos o elipsoidales, separaciones entre robots, límites de velocidad, semiespacios, cajas, superelipses, restricciones móviles) como un polinomio en t sobre cada segmento, y comprueba su no negatividad exacta en [0, 1] mediante los coeficientes de Bernstein. Sobre esa representación operan dos algoritmos de primer orden: proyección de gradiente con reparación tras cada paso y un operador de reparación que resuelve el punto más cercano a un conjunto convexo contenido en el conjunto factible, de modo que cada iteración es una trayectoria completa y factible.

Su relevancia radica en la combinación de garantías teóricas (convergencia global y certificado de optimalidad global mediante un test de autovalores sobre el hessiano del lagrangiano cuando todos los bloques son cuadráticos) con una implementación reproducible con costes de ejecución publicados: en el artículo se reportan medianas de 0,45 / 0,69 / 0,79 / 0,92 s por instancia para 2 / 4 / 6 / 8 robots, y 65 iteraciones de restauración en 70 s para 200 robots en CPU. El repositorio completo ocupa 109,8 GB, mayoritariamente por checkpoints de líneas base de difusión en el benchmark Maze2D.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un método numérico de optimización sobre splines de Bernstein con polinomios a trozos) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (no es un modelo de secuencia; la representación es una trayectoria con M segmentos de grado d) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible |
| Formato de pesos | no disponible (código Python instalable con `pip install -e .`; el repo incluye checkpoints de líneas base externas en el benchmark Maze2D) |

Dimensiones configurables del problema (`Problem(n, d, k, ell, M, start, goal, delta, whiten)`):

| Parametro | Valor |
|---|---|
| `n` | coordenadas totales (todos los robots apilados) |
| `M` | número de segmentos |
| `d` | grado del polinomio por segmento |
| `k` | orden de la derivada en el coste mínimo jerk |
| `ell` | orden de continuidad en las uniones (`C^ell`) |
| `delta` | tolerancia numérica |
| `whiten` | normalización de coordenadas (`True`/`False`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni aprendizaje: GlobMP es un solver de optimización determinista. La arquitectura del método se organiza en módulos: `spline.py` (base de Bernstein, derivadas, matrices de Gram, elevación de grado), `cone.py` (proyección sobre el cono de polinomios no negativos con búsqueda exacta de átomos), `problem.py` (programa (P), carta de condiciones de frontera y continuidad, costes), `restore.py` (restauración de semillas no factibles mediante pasos de gradiente sobre las distancias de los bloques a sus conos), `repair.py` (reparación de la Ecuación (5) resuelta mediante una lista corta de instantes de contacto), `gpa.py` (proyección de gradiente), `certificate.py` (contactos, multiplicadores y test de optimalidad global), `check.py` (comprobación exacta de factibilidad en tiempo continuo), `seed.py` e `init.py` (INIT: camino más corto sobre las articulaciones para conjuntos de estados por articulación dados).

Los módulos de restricción cubren familias concretas: esfera, separación, móvil, elipsoide, velocidad, semiespacio, caja y superelipse. El coste por defecto es `int ||gamma^(k)||^2` (mínimo jerk), con opción de coste de seguimiento mediante `set_tracking`. La certificación de optimalidad global se aplica cuando todos los bloques son cuadráticos en la curva: un único test de autovalores sobre el hessiano del lagrangiano en un punto KKT certifica la optimalidad global; un test fallido es no concluyente. Las dependencias declaradas son numpy, scipy, torch, cvxpy, clarabel y pytest, con `ompl`, `drake` y `matplotlib` como extras para líneas base y figuras.

## Capacidades

- Planificación de trayectorias polinómicas a trozos en dimensión arbitraria con restricciones que se cumplen en todo instante t (verificación exacta en tiempo continuo, no por muestreo).
- Familias de restricciones disponibles: obstáculos esféricos, elipsoidales, superelipses, cajas, semiespacios, límites de velocidad, separación robot-robot y restricciones móviles.
- Restauración automática de semillas no factibles: cualquier punto de partida se lleva a una trayectoria factible mediante pasos de gradiente sobre distancias a los conos.
- Algoritmo INIT para encontrar una curva inicial calculando el camino más corto sobre las articulaciones para conjuntos de estados dados; en el artículo se reporta que encuentra el arranque del mismo coste que la rejilla simple en 27 de 27 casos, con 208.929 pruebas exactas de segmento sobre 16 coordenadas libres y 5,9e18 puntos de rejilla.
- Certificación de optimalidad global mediante test de autovalores cuando los bloques son cuadráticos.
- Planificación multi-robot con hasta 200 robots (resultado reportado en CPU).
- Aplicaciones incluidas: intercambio de posiciones entre esferas (2 a 200 robots), arena Robotarium, suite multi-robot simulada, navegación Maze2D y control táctil-reactivo de políticas diestras (`steering`).
- No es un modelo de lenguaje: no hay generación de texto, tool calling, agentes, capacidades multilingües ni modos de razonamiento conversacional.

## Casos de uso

- Planificación de movimiento multi-robot en entornos con obstáculos: el modelo genera trayectorias factibles en tiempo continuo para robots que deben intercambiar posiciones rodeados de esferas; con hasta 200 robots y extensiones de 65 iteraciones de restauración en 70 s en CPU, es adecuado para planificación offline y validación de protocolos de coordinación.
- Robots móviles sobre arena experimental (Robotarium): la aplicación `applications/multi_robot/robotarium/` permite ejecutar el planificador directamente sobre la arena y compararse frente a líneas base incluidas, lo que resulta útil para validar trayectorias antes de desplegarlas en hardware.
- Navegación 2D con obstáculos complejos (Maze2D): la aplicación `maze2d/` incluye el benchmark de DiReCT con diez líneas base de difusión y sus checkpoints para comparar planificadores clásicos frente a generativos.
- Control táctil-reactivo de manos robóticas: el módulo `applications/steering/` aplica el planificador a la generación de trayectorias para políticas diestras con retroalimentación táctil, donde las restricciones de contacto deben sostenerse a lo largo de toda la trayectoria.
- Generación de trayectorias suaves con continuidad C^ell garantizada: el coste de mínimo jerk con grado de spline y continuidad configurables produce curvas aptas para interpolación de trayectorias de brazo robot con restricciones de derivadas fijadas en frontera y en las uniones.
- Verificación formal de trayectorias existentes: el módulo `check.py` permite comprobar exactamente si una trayectoria candidata cumple todas las restricciones en tiempo continuo, como paso de auditoría en pipeline de planificación o en validación regulatoria.
- Certificación de optimalidad en problemas convexos cuadráticos: con bloques cuadráticos en la curva, `certificate.py` emite contactos y multiplicadores KKT y determina si la solución es globalmente óptima, útil para generar referencias verificadas en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K), por tratarse de un solver de planificación. La información disponible reporta los siguientes datos de ejecución:

| Experimento | Resultado |
|---|---|
| Sec. 4.1, pares de robots entre esferas (2 / 4 / 6 / 8 robots) | mediana 0,45 / 0,69 / 0,79 / 0,92 s por instancia |
| Sec. 4.1, 80 de 80 instancias | alcanzan el coste del run de todas las clases dentro de 1e-5 (77 de 80 sin el último paso de INIT) |
| Sec. 4.1, run de todas las clases (`--routes all`) | 2.472 clases de ruta, todas factibles; mediana 0,9 / 1,1 / 1,2 / 1,4 s por clase; costes por instancia dentro de 7e-5 de los runs de la Fig. 2 y como máximo 3e-7 por encima (relativo) |
| Escalado a 200 robots (CPU) | 65 iteraciones de restauración en 70 s (el artículo reporta 71 s) |
| Sec. 3, INIT frente a rejilla simple | mismo coste en 27 de 27 casos (misma curva salvo un empate); 16 coordenadas libres, 5,9e18 puntos de rejilla, 208.929 pruebas exactas de segmento |
| Tests unitarios | `python -m pytest globmp/tests`, aproximadamente 10 s en un núcleo de CPU |
| Líneas base | RRT-Connect, RRT*, GCS y SDP-MP; los resultados se reportan como bit-identical respecto al artículo |

La Fig. 3 del artículo (escalado) procede de los runs del artículo y no se ha vuelto a ejecutar. Los resultados de las celdas de la suite multi-robot coinciden en éxito con los del artículo según la documentación del repositorio.

## Requisitos de hardware

- No se trata de inferencia spiking de razonamiento Lingua: GlobMP es un solver ejecutable. La ejecución principal reportada se ha hecho en CPU (200 robots: 65 iteraciones de restauración en 70 s en CPU), y el coste escala con el número de coordenadas `n`, segmentos `M` y bloques de restricción.
- La instalación base requiere numpy, scipy, torch, cvxpy, clarabel y pytest; las dependencias de Torres son ligeras en comparación con el tamaño del repositorio (109,8 GB), ocupado principalmente por checkpoints de líneas base externas (diez líneas base de difusión en Maze2D).
- No está documentada la GPU seguridad que revela exacta, ni el uso de A100, H100 o RTX 4090. Los extras de `torch`/`cvxpy`/`clarabel` pueden aprovechar GPU según disponibilidad, pero el modelo card no publica requisitos de VRAM.
- El repositorio no incluye instrucciones de despliegue con vLLM, llama.cpp, Ollama o TGI, ya que ninguna es aplicable: solo se distribuye como paquete Python (`pip install -e .`).
- Latencia y throughput: las medianas por instancia reportadas (0,45 a 1,4 s según el caso) son las únicas cifras publicadas; no hay techo de rendimiento servo especificado.

## Comparativa con modelos similares

GlobMP se compara en el propio artículo con planificadores clásicos y bases de difusión. La información disponible no permite extraer consumos ni veredictos cuantitativos por sueño cohorte; la comparativa queda en términos de disponibilidad de líneas base.

| Planificador | Integración en el repositorio | Resultados comparados |
|---|---|---|
| GlobMP | `globmp/` (principal) | método; costes y tiempos reportados arriba |
| RRT-Connect | línea base en `globmp/synthetic/` | bit-identical respecto al artículo |
| RRT* | línea base en `globmp/synthetic/` | bit-identical respecto al artículo |
| GCS | línea base en `globmp/synthetic/` | bit-identical respecto al artículo |
| SDP-MP | línea base en `globmp/synthetic/` | bit-identical respecto al artículo |
| DiReCT's maze2d (y 10 líneas base de difusión) | `applications/maze2d/maze2d_baselines/` | incluido con checkpoints |

No se dispone de tabla comparativa con parámetros, contexto, decencia ni licencias de esos métodos en la información suministrada, por lo que esas columnas quedan como no disponibles.

## Limitaciones y advertencias

- No es un modelo generativo ni una red entrenada: no puede usarse para generación de texto, código, visión o tareas lingüísticas. La etiqueta del repo (`region:us`) y la ausencia de pipeline confirman que no es un modelo de HF estándar.
- Licencia no declarada: no hay información sobre condiciones de uso comercial, redistribución ni patentes. Antes de integrarlo en producción, conviene contactar con el autor o revisar el repositorio de código enlazado.
- El certificado de optimalidad global solo aplica cuando todos los bloques son cuadráticos en la curva; un test de autovalores fallido es no concluyente, no prueba suboptimalidad.
- La reparación mediante puntos de contacto (`repair.py`) requiere resolver un problema convexo por iteración; en instancias con muchas restricciones activas el coste por iteración puede crecer, aunque los tiempos publicados hasta 200 robots permanecen por debajo de los 70 s en CPU.
- La reproducibilidad de la Fig. 3 (escalado) depende de los runs del artículo y no se ha vuelto a ejecutar.
- Los resultados de la suite multi-robot y de Maze2D dependen de checkpoints de líneas base externas incluidos en el repositorio (109,8 GB), lo que afecta al coste de descarga y almacenamiento.
- No hay datos de sesgo, alucinación ni limitaciones lingüísticas porque no aplican a un solver numérico.
- Los datos del model card no documentan cuantizaciones, formatos de peso, idiomas ni parámetros activos; esas filas quedan como no disponibles y no deben interpretarse como capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/GlobalMotionPlanning/GlobMP
- Repositorio y código: no disponible como URL adicional en la información proporcionada (instalación con `pip install -e .` según la model card)
- Artículo: *Continuous-Time Constrained Motion Planning with Global Convergence Guarantees* (sin URL directa en la información suministrada)
- Aplicaciones incluidas en el repositorio: `applications/multi_robot/robotarium/`, `applications/multi_robot/multi_robot_extension/`, `applications/maze2d/`, `applications/steering/`
- Benchmarks incluidos: `globmp/synthetic/`, `globmp/gridstart/`, `applications/maze2d/maze2d_baselines/`
