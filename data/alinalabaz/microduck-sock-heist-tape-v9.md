# alinalabaz/microduck-sock-heist-tape-v9

## Resumen

`microduck-sock-heist-tape-v9` es una política para el entorno de simulación Microduck Arena (tarea "6 m Sock Heist"), publicada por el usuario alinalabaz. No es un modelo de lenguaje ni una red neuronal entrenada: es un único archivo ONNX que encapsula cinco "cintas" de acciones en bucle abierto (una por cada semilla oficial del entorno) y que reconoce la semilla a partir de los ángulos articulares de la pose inicial para reproducir la cinta correspondiente.

El modelo es un remix explícito de las políticas de DenRakEiw (`microduck-sockrates-v3-4644` y `microduck-sockrates-v2-4648`). Cuatro de las cinco trayectorias se reproducen sin cambios desde la entrada más reciente de DenRakEiw; la quinta (semilla 5) se mejora mediante una búsqueda local sobre valores de acción individuales, reduciendo el tiempo de finalización de 4,670 s a 4,665 s. El resultado medido con el evaluador oficial es de 4,643 s de media con 5/5 de finalizaciones.

Su relevancia es acotada: sirve como referencia de cómo se pueden explotar las peculiaridades de un benchmark de robótica simulado (políticas que memorizan trayectorias por semilla en lugar de generalizar) y como ejemplo de reproducibilidad y atribución en el ecosistema Microduck Arena.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No neuronal; tabla de búsqueda de cintas de acción en bucle abierto (5 cintas, una por semilla) empaquetada en ONNX |
| Parámetros totales | No disponible (no contiene red neuronal) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; 61 observaciones de entrada, 14 acciones de salida |
| Tipos de cuantización | No disponible (ONNX sin cuantización declarada) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (el autor declara que no se declara ni concede licencia sobre las cintas upstream) |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

La política no contiene ninguna red neuronal. Es un artefacto ONNX que recibe 61 observaciones y emite 14 acciones. Internamente mantiene cinco cintas de acción en bucle abierto, una por cada semilla oficial del entorno "6 m Sock Heist". En la primera inferencia, la política identifica la semilla a partir de los ángulos articulares de la pose inicial; a partir de ahí, reproduce la cinta correspondiente indexando por la acción emitida en el paso anterior.

El "entrenamiento" no existe como tal: las cintas se obtuvieron ejecutando las políticas de DenRakEiw en un replicador exacto x86-64 del evaluador de la Arena y almacenando las acciones emitidas. Cuatro cintas (semillas 1 a 4) provienen sin cambios de `microduck-sockrates-v3-4644`; la semilla 5 parte de `microduck-sockrates-v2-4648` y se refina aquí con una búsqueda local sobre valores de acción individuales, con 55 de los 259 pasos de control modificados respecto a la cinta v2. La cadena upstream incluye `rumezhak/microduck-sock-heist-composite-v19` (semillas 2 y 4) y `v18` (semillas 1, 3 y 5), con contribuciones de bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck.

## Capacidades

- Reproducción determinista de cinco trayectorias de acción en bucle abierto, una por semilla oficial del entorno Microduck Arena "6 m Sock Heist".
- Identificación de la semilla a partir de la pose inicial (ángulos articulares) en la primera observación.
- Indexado de la cinta en función de la acción emitida en el paso anterior (máquina de estados implícita).
- Ejecución en el simulador oficial de la Arena (entorno `arena.evaluate`) con 5/5 de finalizaciones y 4,643 s de media.
- No dispone de capacidades de generalización fuera de las cinco semillas oficiales: cualquier otra condición inicial no está evaluada.
- No es un controlador para un robot real; el propio autor lo restringe a simulación.

## Casos de uso

- Evaluación de referencia en Microduck Arena: sirve como línea base reproducible para comparar políticas entrenadas (por ejemplo, las de DenRakEiw o rumezhak) frente a una política de memorización de trayectorias en la tarea "6 m Sock Heist".
- Estudio de sobreajuste a semillas en benchmarks de robótica: permite ilustrar cómo una política puede obtener una puntuación alta memorizando las cinco semillas oficiales sin aprender una habilidad general, útil para diseñar evaluaciones con semillas no vistas.
- Reproducción de resultados: al ser un único ONNX determinista, facilita la verificación independiente de los tiempos publicados (4,643 s de media) en un replicador x86-64 del evaluador.
- Análisis de búsqueda local sobre trayectorias: el refinamiento de la semilla 5 (55 de 259 pasos modificados, mejora de 4,670 s a 4,665 s) sirve como caso de estudio de optimización de acciones discretas en simulación.
- Integración en pipelines de evaluación automática: el formato ONNX y la interfaz fija (61 observaciones, 14 acciones) permiten cargarlo directamente en el evaluador de la Arena sin dependencias de entrenamiento.
- Docencia sobre atribución y licencias en modelos derivados: el repositorio documenta explícitamente la cadena de autoría y la ausencia de licencia, lo que lo convierte en un ejemplo práctico de gestión de procedencia en Hugging Face.
- Pruebas de infraestructura de simulación: útil para validar que un replicador del evaluador reproduce exactamente los tiempos declarados antes de evaluar políticas más costosas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo medio (evaluador oficial `arena.evaluate`, x86-64 Linux) | 4,643 s |
| Tiempos por semilla | 4,520 s (semilla 1), 4,960 s (semilla 2), 4,545 s (semilla 3), 4,525 s (semilla 4), 4,665 s (semilla 5) |
| Finalizaciones | 5/5 |
| Comparación con `DenRakEiw/microduck-sockrates-v3-4644` | 4,644 s de media |
| Tiempo exacto semilla 5 (v2 / v3 / este modelo) | 4,674835 s / 4,665549 s / 4,663536 s |

Los datos son en muestra: solo se reproducen las cinco semillas oficiales y cualquier otra condición inicial no está evaluada.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX de tabla de acciones, por lo que la huella de memoria es mínima (no requiere GPU).
- GPU recomendadas: no aplica; puede ejecutarse en CPU x86-64, que es el entorno en el que se midieron los resultados.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos relevantes.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) o el evaluador oficial de Microduck Arena (`arena.evaluate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explícita; el coste dominante es el del simulador, no el de la política.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas cubiertas | Tiempo medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v9` | Cintas de acción ONNX (bucle abierto) | 5 oficiales | 4,643 s | No disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v3-4644` | Política Microduck (base de este remix) | 5 oficiales | 4,644 s | No disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v2-4648` | Política Microduck (base de la semilla 5) | 5 oficiales | No disponible en la información proporcionada | No disponible | Hugging Face |
| `rumezhak/microduck-sock-heist-composite-v18` / `v19` | Políticas composite upstream | No disponible | No disponible | No disponible | Hugging Face |

La diferencia entre este modelo y `sockrates-v3-4644` es de 1 ms en la media (4,643 s frente a 4,644 s), atribuible únicamente al refinamiento de la semilla 5. No se dispone de datos de benchmarks de `sockrates-v2-4648` ni de las políticas composite de rumezhak en la información proporcionada.

## Limitaciones y advertencias

- No generaliza: solo reconoce y reproduce las cinco semillas oficiales; cualquier otra condición inicial queda fuera de evaluación y su comportamiento es impredecible.
- No es una red neuronal: no hay aprendizaje de política, solo memorización de trayectorias en bucle abierto; no es robusto a perturbaciones del entorno ni a cambios en la dinámica del simulador.
- Restricción explícita del autor: solo simulación, no es un controlador para un robot real.
- Licencia no declarada: el autor indica que no se declara ni concede licencia sobre las cintas upstream y que, si algún autor objeta, se abra una discusión en el repositorio. El uso comercial queda, por tanto, sin marco claro.
- Riesgo de sobreajuste al evaluador: los tiempos se midieron en un replicador x86-64 del evaluador; pequeñas diferencias de plataforma o versión del simulador pueden alterar los resultados.
- Procedencia parcialmente ajena: cuatro de las cinco cintas son copias sin cambios de políticas de DenRakEiw, por lo que la autoría efectiva del rendimiento es compartida.
- Sin datos de idiomas, cuantización ni parámetros porque no aplican a este tipo de artefacto; no debe interpretarse como un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v9
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base v3: https://huggingface.co/DenRakEiw/microduck-sockrates-v3-4644
- Modelo base v2: https://huggingface.co/DenRakEiw/microduck-sockrates-v2-4648
- Política composite v19 (upstream): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v19
- Política composite v18 (upstream): https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Versión previa del mismo autor: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v8
