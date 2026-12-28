# jrubiosainz/microduck-tug-r706-a64c63a8

## Resumen

`microduck-tug-r706-a64c63a8` es una política neuronal para el escenario Tug of War de Microduck Arena, un entorno de simulación robótica de código abierto impulsado por la comunidad. Lo publica el usuario de Hugging Face jrubiosainz y no es un modelo de lenguaje, sino un controlador entrenado para una tarea concreta de tracción robótica en simulación, empaquetado en formato ONNX y con la librería `microduck`.

El modelo es una fusión (merge) de 19 políticas previas publicadas por otros autores de la arena, entre ellas las de alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz. Sobre 5 semillas de evaluación obtiene una media de 169,195706 cm, partiendo en cada una del mejor resultado publicado hasta la fecha y añadiendo una búsqueda propia que modifica unas pocas acciones cerca del final de cada combate.

Su relevancia es acotada pero clara dentro del ecosistema Microduck: documenta de forma reproducible una mejora incremental sobre el estado del arte de la arena, con trazas verificadas en dos procesos independientes (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y un SHA-256 de la política. No está pensado para controlar un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control) |
| Tipos de cuantizacion | no disponible; exportado a ONNX |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (los pesos de origen no declaran licencia; alexhegit usa Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base (merge) | 19 políticas de Microduck Arena (ver enlaces) |
| SHA-256 de la política | `a64c63a8a0008af59176a611591695b9c56fa3698d2d393e25bfec3f16c9ec0c` |
| Tamano del repositorio | 0.0 GB (según metadatos de HF) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de capas). Se sabe que es una política neuronal exportada a ONNX y ejecutada con ONNX Runtime en el entorno de evaluación de la arena. No hay información sobre datos de entrenamiento, número de tokens ni técnicas de RLHF o DPO, ya que no es un modelo de lenguaje.

El proceso de construcción es una fusión de políticas (`base_model_relation: merge`) sobre 19 modelos base, seguida de una búsqueda local guiada por puntuación. Para cada una de las 5 semillas de rating, el punto de partida es el mejor resultado publicado hasta la fecha: 26 acciones iniciales se conservan sin cambios y la búsqueda modifica únicamente acciones próximas al final del combate, reejecutando la traza con el código oficial de la arena y aceptando el cambio solo si mejora la puntuación. Las semillas que no son de rating (incluidas todas las de copa) utilizan la red del modelo `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Control de política para la tarea Tug of War de Microduck Arena (simulación robótica).
- Ejecución en ONNX Runtime sobre Linux x86_64 (probado con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4).
- Mejora específica y verificada sobre el mejor resultado publicado por semilla en 5 semillas de rating.
- Reproducibilidad verificada en dos procesos independientes con la misma traza (`x86-replay-receipt.json`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, audio, tool calling ni agentes.
- No está diseñada como controlador de un robot físico.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: sirve como referencia (baseline) actualizada para medir nuevas políticas en la tarea Tug of War con las 5 semillas de rating documentadas.
- Investigación en fusión de políticas: el README detalla el linaje exacto de 19 modelos base y la ganancia incremental de cada semilla, útil para estudiar técnicas de merge en políticas de control.
- Benchmark de simulación reproduciblre: el SHA-256 de la política y el recibo de repetición permiten replicar resultados en entornos con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Competición comunitaria en el Space de Microduck Arena: el modelo se sube como entrada del ranking Tug of War en el Arena.
- Estudio de búsqueda local en políticas de control: el método "replay + keep if higher" sobre las últimas acciones es un caso práctico de optimización post-entrenamiento.
- Verificación de pipelines ONNX: útil como ejemplo de despliegue de una política neural en un entorno de simulación concreto.

## Benchmarks y rendimiento

Resultados de los 5 bouts de rating (distancia en cm) declarados por el autor:

| Semilla | Resultado (cm) | Punto de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71880 | 169,19082 (alinalabaz/tug-rating-v88) | 0,527978 |
| Seed 2 | 169,23262 | 169,13251 (alinalabaz/tug-rating-v66) | 0,100112 |
| Seed 3 | 168,93792 | 168,93774 (alinalabaz/tug-rating-v88) | 0,000179 |
| Seed 4 | 169,47381 | 169,46935 (DenRakEiw/git-pull-force-v17zm-169009) | 0,004464 |
| Seed 5 | 168,61537 | 168,55829 (alinalabaz/tug-rating-v94) | 0,057083 |
| **Media** | **169,195706** | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del ONNX no figura en los metadatos; el repositorio aparece con 0.0 GB).
- GPU recomendadas: no disponible; el entorno de evaluación documentado es Linux x86_64 con ONNX Runtime 1.24.4, sin requisito de GPU especificado.
- Compatibilidad con GPU de consumo: no confirmada; al tratarse de una política de control de tamaño reducido, es esperable que quepa en cualquier GPU de consumo, pero no hay datos del autor.
- Opciones de despliegue: ONNX Runtime (verificado en CPU x86_64 con numpy 2.4.1 y MuJoCo 3.10.0). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado rating (cm) | Licencia | Rol |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r706-a64c63a8` | Política ONNX (merge + búsqueda) | 169,195706 (media 5 semillas) | no disponible | Esta ficha |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX | no disponible | no disponible | Modelo base; ejecuta todos los bouts que no son de rating |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX | 169,19082 (seed 1) / 168,93774 (seed 3) | no disponible | Fuente de las semillas 1 y 3 |
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX | 168,55829 (seed 5) | no disponible | Fuente de la semilla 5 |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX | 169,46935 (seed 4) | no disponible | Fuente de la semilla 4 |
| `alexhegit/microduck-tug-rocm` | Política ONNX | no disponible | Apache-2.0 | Fuente con licencia explícita |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencia indeterminada: el modelo no declara licencia propia y los 18 modelos base distintos de alexhegit tampoco declaran licencia. El autor aclara que no relicencia ese trabajo y que no pidió permiso a los autores; si alguno objeta, pide abrir una discusión. Para uso comercial, la situación legal es incierta.
- Ganancia marginal en algunas semillas: en la semilla 3 la mejora es de 0,000179 cm, esencialmente ruido de precisión.
- No hay especificaciones de arquitectura, tamaño de parámetros ni información de entrenamiento más allá del linaje de merges.
- Los resultados se han verificado solo en un entorno concreto (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones pueden alterar la traza.
- No dispone de idiomas, contexto, razonamiento ni otras capacidades de modelo de lenguaje; no es aplicable ninguna advertencia de sesgo o alucinación en ese sentido.
- El repositorio aparece con 0 descargas y 0 likes, lo que indica una publicación reciente y sin validación externa adicional.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r706-a64c63a8
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (cup8): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base (rating-v88): https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Modelo base (rating-v66): https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base (rating-v94): https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Modelo base (git-pull-force-v17zm-169009): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base (tug-rocm, Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Modelo base (songkran-duck-tug14): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base (tug-cup7-tug14-search-own): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
