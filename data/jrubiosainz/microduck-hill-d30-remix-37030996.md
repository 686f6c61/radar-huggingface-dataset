# jrubiosainz/microduck-hill-d30-remix-37030996

## Resumen

`microduck-hill-d30-remix-37030996` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en Hugging Face, etiquetada con el pipeline `robotics` y la librería `microduck`. Es una entrada para la competición Microduck Arena 1.5 m Hill Climb, un entorno de simulación en MuJoCo donde un robot bípedo debe ascender una colina de 1,5 metros. El modelo no es un controlador para un robot físico ni un caminante general: reproduce acciones grabadas sobre los cinco arranques oficiales de la Arena.

El artefacto es un merge de tres modelos base: `DenRakEiw/microduck-songkran-duck-hill-climb-0734`, `rumezhak/microduck-hill-remix-leader5` y `alinalabaz/microduck-hill-tape-v2`. El autor indica que solo una parte (el seed 3, acelerado 5 ms mediante búsqueda propia) contiene trabajo original; el resto se mantiene sin cambios respecto a las fuentes originales. El resultado agregado es un tiempo medio de 0,733 s en los cinco arranques.

Su relevancia es limitada y muy específica: sirve como referencia reproducible de un pipeline de evaluación de políticas de control en simulación (formato ONNX, runner de la Arena, receipt x86_64) y como ejemplo de composición de políticas mediante merge. El repositorio ocupa 0,0 GB declarados, lo que sugiere un artefacto de tamaño muy pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para simulación, distribución ONNX; librería `microduck`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (artefacto en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (las fuentes declaran que no tienen licencia; el autor no relicencia su trabajo) |
| Formato de pesos | ONNX (según los tags del repositorio) |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna de la política: la model card no describe capas, parámetros ni tipo de red. Los metadatos indican que el modelo es un merge de tres políticas base (`base_model_relation: merge`) y que el autor aplicó una búsqueda propia sobre el seed 3 que redujo su tiempo de 0,735 s a 0,730 s (5 ms de mejora, arranque incluido). El resto de seeds proviene sin cambios de los modelos de DenRakEiw y rumezhak.

La model card señala que la idea de búsqueda por fila más cercana (*nearest-row lookup*) sigue al proyecto `a1rb4Ck/microduck-heist`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni métodos de ajuste tipo RLHF o DPO, que además resultan ajenos a este tipo de política de control. La evaluación se realizó dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados idénticos en tiempo y traza; se adjunta `x86-replay-receipt.json` y un SHA-256 de la política: `3703099622ea42e84085b70aa20f6c600cfb73c40096ede666b92649694a3d55`.

## Capacidades

- Reproducción determinista de cinco trayectorias de arranque oficiales en el entorno Microduck Arena 1.5 m Hill Climb.
- Política de control en formato ONNX ejecutable con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0.
- Ejecución de trayectorias con tiempos por seed entre 0,730 s y 0,740 s y una media de 0,733 s.
- Compatibilidad con la infraestructura de evaluación de la Microduck Arena (runner 5) y con el ecosistema de la librería `microduck`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es una política de control específica.

## Casos de uso

- Reproducción de resultados de la Arena: utilizar el modelo como entrada de referencia en el runner 5 para verificar el tiempo medio de 0,733 s y comparar trazas en MuJoCo 3.10.0.
- Validación de pipelines de evaluación de políticas: integrado en un flujo de CI con ONNX Runtime 1.24.4 y numpy 2.4.1 para comprobar que un runner produce tiempos y trazas idénticos en x86_64.
- Estudio de composición de políticas por merge: analizar cómo combinar tres políticas base y una búsqueda local de 5 ms afecta al tiempo agregado en los cinco arranques.
- Benchmarking de nuevos controladores en el escenario Hill Climb: usar los 0,733 s medios como línea base contra la que medir políticas candidatas.
- Investigación sobre búsqueda por fila más cercana (*nearest-row lookup*): replicar el enfoque inspirado en `a1rb4Ck/microduck-heist` y estudiar su efecto en la velocidad de ascenso.
- Trazabilidad y auditoría de procedencia: emplear los ficheros `NOTICE`, `CREDITS` y el receipt de replay para documentar el origen exacto de cada revisión de las políticas mergeadas.

## Benchmarks y rendimiento

La model card publica los tiempos por seed en el entorno Microduck Arena 1.5 m Hill Climb:

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,730 | `DenRakEiw/songkran-duck-hill-climb-0734` (sin cambios) |
| 2 | 0,740 | `DenRakEiw/songkran-duck-hill-climb-0734` (sin cambios) |
| 3 | 0,730 | Desde `DenRakEiw/songkran-duck-hill-climb-0734` (0,735 s), mejorado 5 ms por búsqueda propia |
| 4 | 0,730 | `rumezhak/hill-remix-leader5` (sin cambios) |
| 5 | 0,735 | Desde `DenRakEiw/songkran-duck-hill-climb-0734` con cambios menores propios |
| **Media** | **0,733** | Medida dos veces en Linux x86_64 con runner 5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio declara 0,0 GB y el artefacto es ONNX, por lo que el requisito de memoria será reducido.
- GPU recomendadas: no disponible; el entorno de evaluación documentado es Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: no confirmado en la documentación, pero el tamaño del repositorio (0,0 GB) indica que la inferencia es viable en hardware modesto.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 dentro del runner 5 de la Arena; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: los tiempos publicados (0,730–0,740 s por arranque, media 0,733 s) corresponden a la duración de la trayectoria en el entorno; no se informa de latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Tiempo en Arena (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-hill-d30-remix-37030996` | Merge de políticas, ONNX | No aplica | 0,733 (media) | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-hill-climb-0734` | Política base | No aplica | 0,735 (seed 3 sin búsqueda) | No disponible | Hugging Face |
| `rumezhak/microduck-hill-remix-leader5` | Política base | No aplica | 0,730 en seed 4 | No disponible | Hugging Face |
| `alinalabaz/microduck-hill-tape-v2` | Política base | No aplica | No disponible en la información proporcionada | No disponible | Hugging Face |

Las tres políticas base aparecen citadas como modelos fuente del merge; no se dispone de más métricas comparativas que las ya indicadas.

## Limitaciones y advertencias

- Solo para simulación: la model card la declara explícitamente como no apta para un robot real.
- No es un caminante general: reproduce acciones grabadas en los cinco arranques oficiales y no generaliza a otros escenarios.
- Entorno restringido: los resultados solo se han medido en Linux x86_64 con runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no se documentan resultados en otras plataformas.
- Procedencia y licencias: las fuentes originales no declaran licencia y el autor no relicencia su trabajo; el autor admite no haber consultado a los autores de las políticas base antes de publicar.
- Riesgo de atribución: solo 5 ms del seed 3 corresponden a trabajo propio; el resto de resultados debe acreditarse a DenRakEiw, rumezhak y alinalabaz.
- Sesgos, alucinación y limitaciones de idioma: no aplican al uso previsto, pues no es un modelo generativo de lenguaje.
- Repositorio sin descargas ni likes registrados en el momento de la ficha; no hay validación externa más allá del receipt del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-hill-d30-remix-37030996
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-hill-climb-0734
- Modelo base: https://huggingface.co/rumezhak/microduck-hill-remix-leader5
- Modelo base: https://huggingface.co/alinalabaz/microduck-hill-tape-v2
- Proyecto citado por la idea de *nearest-row lookup*: https://huggingface.co/a1rb4Ck/microduck-heist
