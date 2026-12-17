# alinalabaz/microduck-roller-tape-v2

## Resumen

`alinalabaz/microduck-roller-tape-v2` es una política de control para robótica simulada publicada en Hugging Face dentro del ecosistema Microduck Arena, un entorno de competición de robots articulados (2 m Roller Sprint con ruedas montadas). No es un modelo de lenguaje ni una red neuronal: es un único fichero ONNX que implementa una política de lazo abierto basada en reproducción de trayectorias grabadas. Recibe 61 observaciones y devuelve 14 acciones por paso.

El autor (alinalabaz) lo describe explícitamente como un remix: recombina trayectorias ya publicadas por otros participantes (`rumezhak/microduck-roller-composite-v2` y `HlibPlakhtii/microduck-roller-quicksilver-v2`) sin búsqueda nueva. La política identifica la semilla oficial a partir de los ángulos articulares de la pose inicial y reproduce la cinta de acciones correspondiente, indexada por la acción emitida en el paso anterior.

Su relevancia es acotada pero ilustrativa: muestra cómo una política puramente determinista y sin aprendizaje puede igualar casi el rendimiento de políticas entrenadas en un benchmark de control, y sirve como ejemplo de reproducibilidad y atribución de trayectorias en competiciones abiertas. Solo es válido en simulación y únicamente sobre las cinco semillas oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de lazo abierto basada en tablas de acciones (sin red neuronal); fichero ONNX único con 61 entradas de observación y 14 salidas de acción |
| Parametros totales | No disponible (no hay pesos neuronales; el fichero contiene tablas de acciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la política indexa por la acción del paso anterior y la semilla detectada en la pose inicial |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible (el autor declara que no se declara licencia para las cintas upstream ni se otorga ninguna) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. La política es un fichero ONNX que contiene cinco cintas de acciones en lazo abierto, una por cada semilla oficial (1 a 5). En cada paso, el modelo reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, usando como índice la acción que emitió en el paso anterior. No existe red neuronal interna ni proceso de optimización.

Las cintas se obtuvieron ejecutando políticas publicadas por terceros sobre una réplica exacta x86-64 del evaluador de la Arena y almacenando las acciones emitidas. Las semillas 1, 2, 4 y 5 provienen de `rumezhak/microduck-roller-composite-v2@23301d45680e60c33cfc9349b9a727ffc5292a44`; la semilla 3 proviene de `HlibPlakhtii/microduck-roller-quicksilver-v2@8dc1408c8e856ed4d5b6f773e305fe1302e01899`. El autor señala que la semilla 3 se eligió deliberadamente para no reproducir exactamente la carrera líder de rumezhak, lo que introduce un retardo de un tick de 5 ms en esa semilla respecto al líder.

## Capacidades

- Reproducción determinista de trayectorias de control articular para el entorno 2 m Roller Sprint de Microduck Arena.
- Detección de semilla oficial a partir de los ángulos articulares de la pose inicial.
- Indexación de la cinta de acciones por la acción emitida en el paso anterior.
- Ejecución en formato ONNX, sin dependencias de framework de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No generaliza a semillas distintas de las cinco oficiales ni a entornos fuera del evaluador de la Arena.

## Casos de uso

- Evaluación reproducible en Microduck Arena: permite reproducir exactamente los tiempos de las cinco semillas oficiales en una réplica x86-64 del evaluador, útil como línea base determinista frente a políticas entrenadas.
- Referencia de atribución en competiciones abiertas: sirve para documentar de forma explícita qué trayectoria proviene de qué autor y commit, facilitando la trazabilidad de resultados.
- Pruebas de integración del pipeline de evaluación: al no contener red neuronal, se puede usar para validar el formato de observaciones (61 entradas), acciones (14 salidas) y el flujo de `arena.evaluate` sin variabilidad estocástica.
- Benchmark de latencia mínima: al ser una simple consulta de tabla en ONNX, permite medir el coste base del bucle de control y aislar la sobrecarga del evaluador.
- Docencia y demostración de control en lazo abierto: ilustra cómo una política sin aprendizaje puede aproximar el rendimiento de políticas entrenadas cuando el entorno es determinista y finito.
- Análisis de sensibilidad al tick: el retardo de 5 ms introducido en la semilla 3 permite estudiar el impacto de un único tick en el tiempo total de la carrera.

## Benchmarks y rendimiento

Evaluación con el evaluador oficial (`arena.evaluate`) en Linux x86-64, según la model card:

| Metrica | Valor |
|---|---|
| Tiempo medio | 0,884 s |
| Tiempos por semilla | [0,885; 0,880; 0,885; 0,890; 0,880] s |
| Semillas finalizadas | 5/5 |
| Comparación | 0,883 s para `rumezhak/microduck-roller-composite-v2` |

Los resultados son en muestra: solo se reproducen las cinco semillas oficiales y cualquier otra entrada no se evalúa. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX contiene tablas de acciones y no requiere GPU para inferencia.
- GPU recomendadas: no aplica; puede ejecutarse en CPU.
- Cabe en cualquier equipo consumer: sí, al no contener pesos neuronales.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) sobre CPU o GPU; el evaluador oficial `arena.evaluate` en Linux x86-64.
- Latencia y throughput: no se documentan cifras; el autor menciona un tick de 5 ms como unidad temporal del entorno, y el retardo introducido en la semilla 3 es de un tick.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (media 5 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-roller-tape-v2` | Tabla de acciones ONNX (lazo abierto) | No disponible (sin red neuronal) | No aplica | 0,884 s | No disponible | Hugging Face |
| `rumezhak/microduck-roller-composite-v2` | Política Microduck (combinación de trayectorias de varios autores) | No disponible | No aplica | 0,883 s | No disponible | Hugging Face |
| `HlibPlakhtii/microduck-roller-quicksilver-v2` | Política Microduck | No disponible | No aplica | No disponible en la información proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- Solo válido en simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Solo funciona con las cinco semillas oficiales; cualquier otra entrada no está evaluada y no se garantiza comportamiento alguno.
- El rendimiento es en muestra: reproduce trayectorias grabadas, no generaliza ni resuelve el entorno por sí mismo.
- No es una política entrenada: no hay red neuronal ni proceso de aprendizaje; el fichero contiene tablas de acciones.
- La semilla 3 es deliberadamente un tick (5 ms) más lenta que el líder público en esa semilla.
- Licencia no declarada: el autor no declara licencia para las cintas upstream ni otorga ninguna; el uso comercial queda sin marco claro y sujeto a posible objeción de los autores originales.
- Dependencia de atribución: las trayectorias pertenecen a `rumezhak` y `HlibPlakhtii`; el propio composite de rumezhak combina trabajo de varios participantes.
- Sin soporte de idiomas, tool calling ni razonamiento; no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-roller-tape-v2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-roller-composite-v2
- Modelo base 2: https://huggingface.co/HlibPlakhtii/microduck-roller-quicksilver-v2
