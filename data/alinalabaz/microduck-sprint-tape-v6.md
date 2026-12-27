# alinalabaz/microduck-sprint-tape-v6

## Resumen

`alinalabaz/microduck-sprint-tape-v6` es una entrada para la Microduck Arena de Pollen Robotics, una competición de robótica simulada en la que un pequeño robot bípedo debe completar una carrera de sprint de 2 metros. A diferencia de una política neuronal convencional, este repositorio contiene un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida que no incluye ninguna red neuronal: almacena cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial, y se limita a reproducirlas.

El modelo lo publica el usuario `alinalabaz` y es un remix puro: las cinco trayectorias provienen de políticas publicadas por `jrubiosainz` (concretamente `microduck-sprint-d60-own-policy-2d36c605` y `microduck-sprint-d58-remix-d83ffe07`), grabadas ejecutándolas sobre una réplica exacta del evaluador de la Arena en x86-64 Linux. No aporta entrenamiento propio, sino que selecciona, semilla a semilla, la cinta más rápida disponible.

Su relevancia es acotada pero ilustrativa: con 0,770 s de media en el evaluador oficial y 5/5 episodios completados, supera por una milésima al líder previo (`rosscomp-sprint-get-your-own-policy` de dafrost22, 0,771 s). Es un ejemplo de sobreajuste extremo a las semillas de evaluación y de política sin aprendizaje, útil como referencia metodológica y como advertencia sobre qué mide realmente un benchmark de agentes simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal; política de reproducción de cintas de acciones en bucle abierto (lookup con reconocimiento de semilla por ángulos articulares de la pose inicial) |
| Parametros totales | No disponible (no contiene pesos de red neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica; 5 cintas de acciones, una por semilla oficial, indexadas por la acción del paso anterior |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (no se declara licencia; el autor indica que no se afirma ni concede licencia alguna sobre las cintas originales) |
| Formato de pesos | ONNX (un único archivo) |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura neuronal. El archivo ONNX implementa una función determinista: recibe 61 observaciones (incluidos los ángulos articulares de la pose inicial), identifica a qué semilla oficial corresponde y emite las 14 acciones de la cinta asociada, usando como clave la acción emitida en el paso anterior para avanzar en la secuencia. Las cinco cintas se obtuvieron ejecutando las políticas de `jrubiosainz` sobre una réplica exacta del evaluador de la Arena en x86-64 Linux y almacenando las acciones producidas.

La selección por semilla escoge la trayectoria publicada más rápida entre las disponibles: las semillas 1, 2 y 4 provienen de `microduck-sprint-d60-own-policy-2d36c605@bf08c8726f035988995e46cf70a6387268070202`, y las semillas 3 y 5 de `microduck-sprint-d58-remix-d83ffe07@f48f8dcb67f48948cd156890de98083cb5a0b2d7`. Según la model card, la construcción y la medición las realizó un asistente de IA en una ejecución no supervisada.

## Capacidades

- Replay determinista de cinco trayectorias de locomoción de sprint de 2 m en simulación, una por semilla oficial.
- Identificación de semilla a partir de los ángulos articulares de la pose inicial.
- Emisión de 14 acciones por paso a partir de 61 observaciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.
- Uso exclusivo en simulación: no es un controlador válido para un robot físico.

## Casos de uso

- Evaluación de referencia en la Microduck Arena: sirve para medir el rendimiento del evaluador oficial con una entrada que obtiene 0,770 s de media y 5/5 episodios completados.
- Estudio de sobreajuste a semillas: permite ilustrar cómo una política de memorización (sin red neuronal) puede superar a políticas entrenadas cuando las condiciones de evaluación son fijas.
- Análisis de réplicas de evaluador: el proceso de grabación sobre una réplica exacta en x86-64 Linux sirve como método para auditar la reproducibilidad de resultados de otras entradas.
- Docencia sobre políticas en bucle abierto: ejemplo didáctico de la diferencia entre una política reactiva y una secuencia precalculada.
- Pruebas de integración de la librería `microduck` y del pipeline `robotics`: un archivo ONNX pequeño y determinista es útil para validar el cargador y el bucle de inferencia.
- Auditoría de atribución y licencias en remixes: el repositorio documenta explícitamente el origen de cada cinta, lo que sirve de plantilla para trazabilidad en competiciones comunitarias.

## Benchmarks y rendimiento

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 0,770 | `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605@bf08c8726f035988995e46cf70a6387268070202` |
| 2 | 0,770 | `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605@bf08c8726f035988995e46cf70a6387268070202` |
| 3 | 0,770 | `jrubiosainz/microduck-sprint-d58-remix-d83ffe07@f48f8dcb67f48948cd156890de98083cb5a0b2d7` |
| 4 | 0,770 | `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605@bf08c8726f035988995e46cf70a6387268070202` |
| 5 | 0,770 | `jrubiosainz/microduck-sprint-d58-remix-d83ffe07@f48f8dcb67f48948cd156890de98083cb5a0b2d7` |

Resultado oficial (`arena.evaluate`, x86-64 Linux): media de 0,770 s, rango [0,77, 0,77, 0,77, 0,77, 0,77] y 5/5 finalizados, frente a los 0,771 s de `rosscomp-sprint-get-your-own-policy` de dafrost22, líder en el momento de la construcción. La medición es en muestra: solo se reproducen las cinco semillas oficiales y no se evalúa ninguna otra condición. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y el archivo ONNX es muy pequeño, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no disponible; al ser un archivo ONNX pequeño no requiere GPU dedicada. Ejecución en CPU x86-64 Linux.
- Compatibilidad con GPU de consumo: sí, en cualquier GPU convencional; también en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) o la librería `microduck` con el pipeline `robotics`, en el entorno de evaluación de la Microduck Arena.
- Latencia y throughput: no disponibles. El resultado de referencia es el tiempo de episodio del evaluador oficial: 0,770 s por semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio (s) | Finalizados | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `alinalabaz/microduck-sprint-tape-v6` | Replay de cintas en ONNX (5 semillas) | 0,770 | 5/5 | No disponible | Pública en Hugging Face |
| `dafrost22/rosscomp-sprint-get-your-own-policy` | Política publicada para la Arena | 0,771 | No disponible | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-sprint-d60-own-policy-2d36c605` | Política base | No disponible | No disponible | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-sprint-d58-remix-d83ffe07` | Política base (remix) | No disponible | No disponible | No disponible | Pública en Hugging Face |

## Limitaciones y advertencias

- Solo simulación: no es un controlador para un robot real.
- Sobreajuste severo a las cinco semillas oficiales: fuera de ellas no se evalúa y el comportamiento es indefinido.
- Sin red neuronal: no generaliza a poses iniciales, perturbaciones ni condiciones distintas de las grabadas.
- Licencia no declarada: el autor indica que no afirma ni concede licencia sobre las cintas de origen; cualquier uso comercial o redistribución presenta incertidumbre legal y depende de los autores originales.
- Crédito íntegro a terceros: el contenido proviene de políticas de `jrubiosainz`, algunas a su vez remixes de otros; la trazabilidad completa queda en las model cards de origen.
- Construcción y medición realizadas por un asistente de IA en ejecución no supervisada, según la propia model card; conviene verificar los resultados de forma independiente.
- No soporta idiomas, texto, visión ni tool calling; los campos de idiomas y licencia aparecen como no disponibles en los metadatos.
- Los tiempos comparados con el líder previo difieren en una milésima de segundo (0,770 frente a 0,771), diferencia dentro del ruido de una sola ejecución por semilla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v6
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Modelo base 2: https://huggingface.co/jrubiosainz/microduck-sprint-d58-remix-d83ffe07
