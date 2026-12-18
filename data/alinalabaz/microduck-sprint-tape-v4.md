# alinalabaz/microduck-sprint-tape-v4

## Resumen

`microduck-sprint-tape-v4` es una política de control para robótica simulada publicado por el usuario alinalabaz en Hugging Face, diseñada específicamente como entrada para la competición Microduck Arena (prueba de sprint de 2 metros) de Pollen Robotics. No es un modelo de lenguaje ni una red neuronal entrenada: es un artefacto ONNX que encapsula cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial del evaluador, y que reproduce trayectorias grabadas de otras políticas publicadas por la comunidad.

El modelo resuelve un problema muy acotado: maximizar el rendimiento en los cinco episodios fijos del evaluador oficial sin realizar búsqueda ni entrenamiento nuevo. Reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, condicionando cada acción en la acción anterior. Su relevancia es metodológica más que técnica: ilustra cómo un "remix" de trayectorias ajenas puede igualar o superar ligeramente a las políticas originales en un benchmark cerrado, y plantea preguntas sobre atribución y licencias en entornos de competición abiertos.

El modelo declara explícitamente que es solo para simulación y que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal: tabla de acciones en bucle abierto (open-loop action tapes) empaquetada en ONNX |
| Parametros totales | No disponible (no hay red neuronal; el artefacto almacena cinco cintas de acciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones por paso |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que no se declara licencia para las cintas upstream ni se concede ninguna) |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

No existe entrenamiento en el sentido habitual. El artefacto contiene cinco cintas de acciones grabadas ejecutando políticas publicadas por otros autores sobre un replicador exacto x86-64 del evaluador de la Arena (runner versión 5). En tiempo de inferencia, la política lee la pose inicial (61 observaciones), identifica la semilla oficial a partir de los ángulos articulares y reproduce la cinta correspondiente indexada por la acción emitida en el paso anterior. No hay red neuronal, ni pesos aprendidos, ni optimización.

Las cintas provienen de cinco fuentes: la semilla 1 de `rumezhak/microduck-sprint-composite-v3`, la semilla 2 de `bp-tsuji/microduck-lab-sprint-aacc8fc8`, las semillas 3 y 4 de `Daviw/microduck-sprint-2m-remix`, y la semilla 5 de `rumezhak/microduck-sprint-composite-v4`. Esta última es la aportación novedosa: es la primera ejecución pública registrada en 0,810 s para esa semilla. Las políticas de origen son a su vez remixes, y sus model cards documentan sus propias fuentes.

## Capacidades

- Reproducción determinista de cinco trayectorias de sprint de 2 metros, una por semilla oficial del evaluador.
- Identificación de la semilla a partir de la pose inicial (ángulos articulares).
- Control en bucle abierto condicionado por la acción previa.
- Ejecución en el evaluador oficial `arena.evaluate` bajo MuJoCo 3.10.0 en Linux x86-64.
- No incluye generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.
- No generaliza fuera de las cinco semillas oficiales: cualquier otra condición no está evaluada.

## Casos de uso

- Participación en la Microduck Arena (prueba de 2 m Sprint): el modelo sirve como entrada directa en el espacio de competición de Pollen Robotics, con un tiempo medio medido de 0,812 s.
- Línea base reproducible para comparar políticas: al ser determinista y de código mínimo, permite fijar un suelo de rendimiento frente al cual medir políticas entrenadas de nuevo.
- Estudio de remixes y atribución en benchmarks abiertos: sirve como caso práctico para analizar cómo se combinan trayectorias de terceros y qué obligaciones de crédito y licencia implica.
- Validación de pipelines de evaluación: al ejecutarse en el evaluador oficial con MuJoCo 3.10.0, puede usarse para verificar que un entorno de evaluación replica fielmente los resultados publicados.
- Docencia sobre control en bucle abierto: ejemplo claro de política sin red neuronal que iguala a políticas entrenadas en un dominio cerrado.
- Análisis de sobreajuste a semillas: ilustra el riesgo de optimizar exclusivamente contra un conjunto fijo de episodios de evaluación.

## Benchmarks y rendimiento

Evaluador oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0:

| Metrica | Valor |
|---|---|
| Tiempo medio | 0,812 s |
| Tiempos por semilla | [0,810, 0,810, 0,820, 0,810, 0,810] s |
| Episodios completados | 5/5 |
| Comparativa declarada | 0,813 s para `bp-tsuji` Microduck Lab 2m y para `rumezhak` composite-v4 |

El autor advierte que la evaluación es in-sample: solo se reproducen las cinco semillas oficiales y cualquier otra condición queda sin evaluar.

## Requisitos de hardware

- VRAM: no aplica; el artefacto es un archivo ONNX con tablas de acciones, sin red neuronal.
- GPU: no requiere GPU. La ejecución se realiza en CPU x86-64 Linux con MuJoCo 3.10.0.
- Compatibilidad con GPU de consumo: irrelevante, no hay inferencia neuronal.
- Despliegue: evaluador `arena.evaluate` de la Microduck Arena; el modelo se carga como política ONNX en el runner versión 5.
- Latencia y throughput: no disponibles de forma explícita; el tiempo de episodio medido es de 0,810-0,820 s por semilla en el evaluador oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-sprint-tape-v4` | Cintas ONNX en bucle abierto | 0,812 | No disponible | Hugging Face |
| `bp-tsuji` Microduck Lab 2m | Política publicada | 0,813 | No disponible | Hugging Face |
| `rumezhak/microduck-sprint-composite-v4` | Política publicada (remix) | 0,813 | No disponible | Hugging Face |

Los tres compiten en la misma prueba de 2 m Sprint de la Microduck Arena. La diferencia de rendimiento entre ellos es de 1 ms en la media, dentro del margen de las semillas oficiales.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Evaluación in-sample: únicamente se replayed las cinco semillas oficiales; no hay garantía de comportamiento en condiciones distintas.
- Sin red neuronal: no hay capacidad de generalización ni de adaptación a perturbaciones.
- Licencia no declarada: el autor señala que no se declara licencia para las cintas upstream ni se concede ninguna, y que cualquier autor que objete puede abrir una discusión en el repositorio.
- Atribución obligada: el crédito de cada trayectoria pertenece a los autores originales (rumezhak, bp-tsuji, Daviw); el modelo solo añade la combinación.
- Dependencia de un entorno de evaluación concreto: los resultados se midieron con MuJoCo 3.10.0 y el runner versión 5 en x86-64 Linux; otras versiones pueden variar.
- Riesgo de sobreajuste al benchmark: al optimizar exclusivamente contra semillas fijas, el rendimiento no es representativo de capacidades generales de control.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v4
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-sprint-composite-v3`: https://huggingface.co/rumezhak/microduck-sprint-composite-v3
- Modelo base `rumezhak/microduck-sprint-composite-v4`: https://huggingface.co/rumezhak/microduck-sprint-composite-v4
- Modelo base `bp-tsuji/microduck-lab-sprint-aacc8fc8`: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Modelo base `Daviw/microduck-sprint-2m-remix`: https://huggingface.co/Daviw/microduck-sprint-2m-remix
