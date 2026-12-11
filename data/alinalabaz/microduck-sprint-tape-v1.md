# alinalabaz/microduck-sprint-tape-v1

## Resumen

microduck-sprint-tape-v1 es una política de control para robótica presentada como entrada a la Microduck Arena, una competición de simulación de robótica con patas organizada por Pollen Robotics. El modelo lo publica el usuario alinalabaz y está diseñado exclusivamente para la prueba de sprint de 2 metros dentro de dicho entorno simulado. No es un controlador para un robot físico y su propio autor lo advierte explícitamente en la model card.

A diferencia de una política neuronal convencional, este artefacto no contiene ninguna red neuronal. Es un único fichero ONNX que recibe 61 observaciones y emite 14 acciones, y que internamente almacena cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial de la Arena. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexándola por la acción emitida en el paso anterior.

Su relevancia es acotada y de naturaleza metodológica: se trata de un remix que recombina trayectorias publicadas por otros participantes (HlibPlakhtii, rumezhak y GinDuck) y que demuestra que es posible igualar el rendimiento de políticas entrenadas mediante simple reproducción de trayectorias cuando el evaluador es determinista. El autor reconoce que no supera a la mejor entrada pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: tabla de reproducción de acciones en bucle abierto (5 cintas, una por semilla), empaquetada en ONNX |
| Parametros totales | No disponible (no contiene pesos neuronales) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (61 observaciones de entrada, 14 acciones de salida por paso) |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de aprendizaje profundo. Se compone de un fichero ONNX que implementa una lógica de selección y reproducción: en el primer paso, la política inspecciona los ángulos articulares de la pose inicial para identificar la semilla oficial (de 1 a 5); a partir de ahí, reproduce la cinta de acciones asociada a esa semilla, usando como índice la acción que emitió en el paso anterior. La entrada consta de 61 observaciones y la salida de 14 acciones por tick.

Las cintas provienen de trayectorias grabadas de otras políticas: las semillas 1, 2 y 3 se grabaron de HlibPlakhtii/microduck-sprint-quicksilver-v5; la semilla 4, de rumezhak/microduck-sprint-composite-v1; y la semilla 5, de GinDuck/microduck-gin-sprint-c19. Para la semilla 2 se aplicó además una búsqueda estocástica local sobre la cinta usando una réplica exacta en x86-64 del evaluador de la Arena (versión 5 del runner). Según el autor, esa búsqueda movió el tiempo de cruce muy por debajo de un milisegundo y no alteró el tick de 5 ms con el que la Arena mide, por lo que el mérito de esa semilla sigue correspondiendo a la fuente original. No hay entrenamiento con datos, RLHF ni DPO en el sentido habitual.

## Capacidades

- Control locomotor de sprint de 2 metros en simulación MuJoCo dentro de la Microduck Arena.
- Identificación de semilla a partir de la pose inicial (ángulos articulares).
- Reproducción determinista de trayectorias en bucle abierto, sin realimentación sensorial más allá del indexado por acción previa.
- Entrada de 61 observaciones y salida de 14 acciones por tick de 5 ms.
- Ejecución como fichero ONNX único, sin dependencias de frameworks de aprendizaje profundo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No soporta visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: sirve como entrada de referencia para la prueba de sprint de 2 m y permite medir la brecha frente a políticas entrenadas como quicksilver-sprint-v5 (0,818 s frente a 0,816 s de media).
- Estudio de robustez de evaluadores deterministas: al reproducir trayectorias fijas, permite analizar hasta qué punto un evaluador con semillas fijas puede ser explotado mediante grabación y reproducción.
- Reproducción de resultados de terceros: las cintas grabadas de otras políticas permiten replicar sus tiempos en un entorno x86-64 con MuJoCo 3.10.0 sin necesidad de ejecutar sus modelos originales.
- Docencia sobre control en bucle abierto: ilustra de forma extrema las limitaciones de una política sin realimentación, útil para comparar con políticas neuronales reales.
- Pruebas de integración de pipelines ONNX en robótica simulada: al ser un único fichero con entradas y salidas bien definidas (61 a 14), sirve para validar infraestructura de inferencia en el runner de la Arena.
- Análisis de atribución de mérito en competiciones: la tabla de procedencia por semilla documenta qué autor aporta cada trayectoria, lo que facilita estudios sobre crédito y remezclas en benchmarks.

## Benchmarks y rendimiento

| Metrica | microduck-sprint-tape-v1 | HlibPlakhtii/microduck-sprint-quicksilver-v5 |
|---|---:|---:|
| Tiempo medio (s) | 0,818 | 0,816 |
| Semillas completadas | 5/5 | No disponible |

Medición con el evaluador oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0. Desglose por semilla del propio modelo: semilla 1, 0,810 s; semilla 2, 0,815 s; semilla 3, 0,825 s; semilla 4, 0,820 s; semilla 5, 0,820 s.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto es un fichero ONNX sin pesos neuronales y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no se requiere GPU; la inferencia es una búsqueda en tabla.
- Cabe en cualquier GPU consumer e incluso en CPU; el cuello de botella es el simulador MuJoCo, no la política.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) dentro del runner de la Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma aislada; el evaluador mide con tick de 5 ms y la ejecución completa del sprint ronda los 0,82 s.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Semillas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| alinalabaz/microduck-sprint-tape-v1 | Reproducción ONNX en bucle abierto | 0,818 | 5/5 | No disponible | Hugging Face |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política de sprint (fuente de semillas 1-3) | 0,816 | No disponible | No disponible | Hugging Face |
| rumezhak/microduck-sprint-composite-v1 | Política de sprint (fuente de semilla 4) | No disponible | No disponible | No disponible | Hugging Face |
| GinDuck/microduck-gin-sprint-c19 | Política de sprint (fuente de semilla 5) | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No supera a la mejor entrada pública; su tiempo medio (0,818 s) es ligeramente peor que el de quicksilver-sprint-v5 (0,816 s).
- Política en bucle abierto sin red neuronal: no generaliza a poses iniciales, perturbaciones ni semillas distintas de las cinco oficiales.
- Dependencia fuerte del evaluador: el rendimiento está calibrado contra la versión 5 del runner y MuJoCo 3.10.0; cambios en el evaluador o en las semillas invalidan las cintas.
- Riesgo de atribución: parte del mérito corresponde a los autores originales de las trayectorias; el propio autor lo reconoce.
- Licencia no disponible, lo que impide confirmar condiciones de uso comercial o redistribución.
- Idiomas no disponibles y sin capacidades de lenguaje, por lo que no aplican sesgos lingüísticos ni riesgo de alucinación textual.
- Sin datos publicados sobre sesgos, robustez ante ruido o comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Modelo base 2: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Modelo base 3: https://huggingface.co/GinDuck/microduck-gin-sprint-c19
