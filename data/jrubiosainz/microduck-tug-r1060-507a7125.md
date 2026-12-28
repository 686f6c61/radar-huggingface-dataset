# jrubiosainz/microduck-tug-r1060-507a7125

## Resumen

`jrubiosainz/microduck-tug-r1060-507a7125` es una política de control para la simulación Tug of War de la Microduck Arena, un espacio de competición de Hugging Face gestionado por Pollen Robotics. El autor, jrubiosainz, publica este modelo como entrada de la arena: no es un controlador para un robot real, sino una política entrenada y evaluada exclusivamente en simulación. El repositorio se etiqueta con las categorías `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y `onnx`, y la librería declarada es `microduck`.

Técnicamente es un merge y un remix de búsqueda de hasta 20 modelos base de otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). La model card documenta cinco "rating bouts" (combates de evaluación) con distancias de arrastre entre 169,23 cm y 170,32 cm y una media de 169,722320 cm. La búsqueda propia añade cambios menores en las últimas acciones de algunos combates, revalidados contra el código de la Arena, manteniendo intactas las primeras 26 acciones de cada bout.

Su relevancia es acotada: se trata de un artefacto de competición con 0 descargas y 0 likes en el momento de la consulta, con un tamaño de repositorio de 0,0 GB y sin licencia declarada sobre la mayoría de sus fuentes. Resulta útil como ejemplo de pipeline de evaluación reproducible en robótica simulada (MuJoCo + ONNX Runtime) más que como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal exportada a ONNX; detalles de capas no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (pipeline de robótica, no de texto) |
| Licencia | No disponible (la model card indica que las fuentes no declaran licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelos base | 20 modelos (merge), incluidos `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r806-21fea38e`, `alinalabaz/microduck-tug-rating-v160`, `alinalabaz/microduck-tug-rating-v157`, `alinalabaz/microduck-tug-rating-v150` |
| SHA-256 de la politica | `507a7125640c014b6f6370172f09ac5ac0739bb7c1ac901da28c2cd40fbc30b4` |
| Tamano del repo | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, dimensiones o tipo de capa). Lo que sí se documenta es el procedimiento de construcción: este modelo es un **merge** de 20 checkpoints publicados por otros autores, sobre los que se ejecuta una **búsqueda local de acciones** («search remix»). El proceso parte del mejor bout publicado para cada semilla (seed), modifica unas pocas acciones cerca del final del combate, las reproduce con el código de la Arena y conserva el cambio únicamente si la puntuación resultante es superior. Las primeras 26 acciones de cada bout no se tocan.

El entrenamiento o evaluación se apoya en MuJoCo (versión 3.10.0), NumPy 2.4.1 y ONNX Runtime 1.24.4, ejecutados en Linux x86_64 sobre el runner 5 de la Arena. Como evidencia de reproducibilidad, dos procesos independientes obtuvieron las mismos cinco resultados y el mismo trazado, registrado en `x86-replay-receipt.json`. No hay información sobre volumen de datos de entrenamiento, composición del dataset, ni si se usaron técnicas como RLHF, DPO o refuerzo clásico; para el resto de bouts (incluidos los de la copa) la red utilizada es la de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de alinalabaz → rumezhak → DenRakEiw → songkran-duck-tug14.

## Capacidades

- Control de política en simulación MuJoCo para la tarea Tug of War (arrastre) de la Microduck Arena.
- Evaluación determinista por semilla: cinco bouts de rating con métricas en centímetros.
- Exportación en ONNX compatible con ONNX Runtime 1.24.4 sobre Linux x86_64.
- Merge e integración de checkpoints de múltiples fuentes (relación `merge` documentada).
- Búsqueda local de trayectorias con validación contra el simulador oficial de la Arena.
- Verificación de reproducibilidad mediante SHA-256 y receipt de replay.
- Etiquetado y trazabilidad de orígenes mediante el fichero `NOTICE`.
- No se documentan capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- **Competición en la Microduck Arena**: participar en la categoría Tug of War presentando esta política como entrada, comparando su media de 169,722320 cm frente a otras políticas publicadas en el espacio de la Arena.
- **Reproducción de experimentos en robótica simulada**: ejecutar el replay con MuJoCo 3.10.0, NumPy 2.4.1 y ONNX Runtime 1.24.4 para verificar de forma determinista los cinco resultados documentados.
- **Investigación en búsqueda de políticas**: estudiar el efecto de modificaciones locales en las últimas acciones de un episodio, dado que los autores reportan mejoras de entre 0,000197 cm y 0,004882 cm manteniendo intactas las primeras 26 acciones.
- **Estudio de merges multi-fuente**: analizar cómo combinar checkpoints de distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, jrubiosainz) afecta al rendimiento por semilla.
- **Documentación de procedencia y licencias**: el modelo incorpora un `NOTICE` con cada fuente y su revisión exacta, útil como plantilla para auditar atribución en modelos derivados.
- **Integración en pipelines de evaluación ONNX**: validar el formato ONNX como el estándar de exportación para competiciones de robótica simulada con runners reproducibles.
- **Referencia docente sobre evaluación determinista**: ejemplo didáctico de cómo registrar resultados, trazas y hashes para hacer reproducible una comparativa entre políticas.

## Benchmarks y rendimiento

Los únicos resultados publicados son los cinco bouts de rating de la medalla "tug-r1060 search remix":

| Bout | Distancia (cm) | Puntuación obtenida | Fuente base y aporte propio |
|---|---|---|---|
| Seed 1 | 169.71931 | Mejora propia | Parte de `alinalabaz/microduck-tug-rating-v123` (169.71912 cm); añade 0.000197 cm |
| Seed 2 | 169.23400 | Sin cambios | Parte de `jrubiosainz/microduck-tug-r806-21fea38e` (169.23400 cm) |
| Seed 3 | 170.01975 | Sin cambios | Parte de `alinalabaz/microduck-tug-rating-v160` (170.01975 cm) |
| Seed 4 | 170.31677 | Mejora propia | Parte de `alinalabaz/microduck-tug-rating-v157` (170.31189 cm); añade 0.004882 cm |
| Seed 5 | 169.32176 | Sin cambios | Parte de `alinalabaz/microduck-tug-rating-v150` (169.32176 cm) |
| Media | 169.722320 | — | — |

No se han publicado resultados de benchmarks en la informacion disponible para métricas de propósito general (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el repositorio ocupa 0.0 GB y no se reportan parámetros totales, por lo que no puede calcularse una horquilla fiable de memoria. El tamaño del ONNX será el factor determinante.
- **GPU recomendadas**: no disponibles. La evidencia publicada se generó en un runner Linux x86_64 con ONNX Runtime 1.24.4, sin especificar CPU/GPU.
- **Cabe en GPU de consumo**: no confirmado; al tratarse de una política pequeña (repo de 0.0 GB), es probable que pueda ejecutarse en CPU, pero no hay datos que lo respalden.
- **Opciones de despliegue**: ONNX Runtime 1.24.4 como runtime de referencia; integración con MuJoCo 3.10.0 para la simulación. Soporte de vLLM, llama.cpp, Ollama o TGI no aplica (no es un modelo de lenguaje).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

Comparativa con modelos de la misma competición de la que derivan las fuentes:

| Modelo | Valor reportado (cm) | Relación con este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | 169.71912 | Fuente base del bout Seed 1 | No declarada | HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | 169.23400 | Fuente base del bout Seed 2 | No declarada | HF |
| `alinalabaz/microduck-tug-rating-v160` | 170.01975 | Fuente base del bout Seed 3 | No declarada | HF |
| `alinalabaz/microduck-tug-rating-v157` | 170.31189 | Fuente base del bout Seed 4 | No declarada | HF |
| `alinalabaz/microduck-tug-rating-v150` | 169.32176 | Fuente base del bout Seed 5 | No declarada | HF |
| **`jrubiosainz/microduck-tug-r1060-507a7125`** | **Media 169.722320** | — | No disponible | HF |

El único caso con licencia declarada entre las fuentes documentadas es `alexhegit/microduck-tug-rocm` (Apache-2.0); el resto no declara licencia. No hay datos comparativos de parámetros, contexto ni latencia de estas alternativas.

## Limitaciones y advertencias

- **Solo simulación**: la model card indica explícitamente «Simulation only. Not a controller for a real robot». No debe trasladarse a hardware físico.
- **Mejora marginal**: las mejoras propias (0.000197 cm en Seed 1 y 0.004882 cm en Seed 4) son de escala despreciable frente a la variación entre seeds (169,23–170,32 cm).
- **Sin licencia clara**: la mayoría de fuentes no declara licencia y no se ha re-licenciado su trabajo; el autor indica que no contactó con los originadores antes de publicar y solicita que se abra una discusión si algún autor se opone. Esto supone un riesgo legal para uso comercial.
- **Sin especificaciones internas**: no se publican parámetros, arquitectura ni tamaño, lo que imposibilita estimar coste de despliegue o memoria más allá del tamaño del repo (0.0 GB).
- **Riesgo de alucinación no aplica** en el sentido convencional, pero el modelo puede sobreajustarse a las condiciones del simulador de la Arena (mismas versiones de MuJoCo, NumPy y ONNX Runtime), por lo que resultados fuera de ese entorno no están garantizados.
- **Reproducibilidad condicionada**: los resultados se validaron con MuJoCo 3.10.0, NumPy 2.4.1 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos pueden arrojar cifras distintas.
- **Metadatos incompletos**: 0 descargas, 0 likes y ausencia de idiomas o licencia declarados; útil para comparar con cautela.
- **Búsqueda limitada**: solo se modifican acciones al final de cada bout y las primeras 26 acciones permanecen fijas, lo que limita la mejora estructural que puede lograrse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1060-507a7125
- Espacio de la Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes destacadas del merge:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v160
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Fichero de evidencia: `x86-replay-receipt.json` (en el propio repositorio)
- Fichero de atribución: `NOTICE` (en el propio repositorio)
