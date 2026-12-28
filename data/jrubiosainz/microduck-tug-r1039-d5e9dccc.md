# jrubiosainz/microduck-tug-r1039-d5e9dccc

## Resumen
microduck-tug-r1039-d5e9dccc es una política de control entrenada por un usuario independiente (jrubiosainz) para la tarea de "Tug of War" del Microduck Arena, un entorno de simulación robótica alojado en Hugging Face Spaces por Pollen Robotics. No es un modelo de lenguaje ni un controlador para robots reales: es una red neuronal en formato ONNX que genera acciones de control en un entorno simulado con MuJoCo.

El modelo es un remix construido sobre una larga cadena de fusiones (merges) de políticas anteriores de múltiples autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, jrubiosainz). La aportación propia consiste en una búsqueda local que modifica unas pocas acciones al final de cada "bout" (combate) y conserva el cambio si mejora la puntuación en el simulador de la Arena. Las cinco semillas reportadas promedian 169,721415 cm, con mejoras marginales sobre las políticas de origen.

Es relevante porque representa un caso extremo de modelo de política para benchmarking competitivo en robótica simulada, con verificación reproducible (dos procesos Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produjeron los mismos cinco resultados y la misma traza). El repositorio ocupa 0.0 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico en simulación (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | no disponible (los orígenes en su mayoría no declaran licencia; alexhegit declara Apache-2.0) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB |
| Modelo base | merge de 20 políticas (ver sección de enlaces) |
| SHA-256 de la política | d5e9dccc78b2f0fb0e67e38bb8253bad3b240cc70bdff13f1cab92c52e625956 |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red (capas, tipos de activación, tamaño de entrada o salida). Se sabe que el resultado se exporta en ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0, lo que indica una política de control compacta orientada a inferencia en bucle cerrado en el entorno de la Microduck Arena.

El entrenamiento no sigue un proceso de preentrenamiento de lenguaje ni RLHF. Se trata de un ensamblaje por fusión (merge) de veinte políticas publicadas en la comunidad, y sobre ese conjunto el autor aplica una búsqueda iterativa: dos combates de "rating" comienzan desde el mejor bout publicado de cada semilla, y la búsqueda modifica unas pocas acciones cerca del final del combate. Cada propuesta se vuelve a evaluar con el propio código de la Arena y solo se conserva si mejora la puntuación. Las primeras 26 acciones de cada combate permanecen intactas. El resto de combates (todos los de copa) usa la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

## Capacidades
- Control de política en el entorno simulado "Tug of War" de la Microduck Arena.
- Generación de acciones de control en bucle cerrado dentro de MuJoCo.
- Búsqueda local sobre secuencias de acciones al final de cada combate.
- Reproducibilidad verificada mediante replay x86_64 (dos procesos coincidentes, misma traza).
- Evaluación de rendimiento en cinco semillas de "rating bout" (169,21931; 169,23400; 170,01961; 170,31239; 169,32176 cm; media 169,721415 cm).
- Soporte de ejecución en ONNX Runtime.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.

## Casos de uso
- Evaluación competitiva en Microduck Arena: inscripción como entrada de la competición "Tug of War" del espacio de Pollen Robotics, con métrica en centímetros y evaluación sobre cinco semillas documentadas.
- Investigación en búsqueda local sobre políticas: usar el método de "modificar unas pocas acciones al final del combate y revalidar" como baseline reproducible para experimentos de optimización de trayectorias.
- Replay y auditoría de resultados: verificar los resultados declarados ejecutando el ONNX con ONNX Runtime 1.24.4, numpy 2.4.1 y MuJoCo 3.10.0 en un entorno Linux x86_64 idéntico.
- Comparación de cadenas de fusión: analizar el linaje de merges (alinalabaz, DenRakEiw, rumezhak, alexhegit) para estudiar cómo se propaga la mejora entre políticas antecesoras.
- Docencia sobre benchmarking reproducible: ejemplo de ficha técnica con SHA-256 de política, arnés de ejecución y recibo de replay verificable.
- Pruebas de infraestructura de simulación: validar un despliegue de MuJoCo + ONNX Runtime frente a una referencia de resultados conocidos y detectar desviaciones numéricas.

## Benchmarks y rendimiento
Resultados declarados en la model card para los cinco combates de "rating":

| Semilla | Puntuación (cm) | Origen | Mejora del remix (cm) |
|---|---|---|---|
| 1 | 169.71931 | alinalabaz `tug-rating-v123` (169.71912) | +0.000197 |
| 2 | 169.23400 | jrubiosainz `tug-r806-21fea38e` (169.23400) | 0.0 (sin cambios) |
| 3 | 170.01961 | alinalabaz `tug-rating-v139` (169.62747) | +0.392139 |
| 4 | 170.31239 | alinalabaz `tug-rating-v157` (170.31189) | +0.000501 |
| 5 | 169.32176 | alinalabaz `tug-rating-v150` (169.32176) | 0.0 (sin cambios) |
| Media | 169.721415 | — | — |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible; este modelo no es aplicable a esas métricas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta en CPU, por lo que el respaldo en memoria de pesos es mínimo.
- GPU recomendadas: no disponibles; la evidencia se generó en Linux x86_64 con ONNX Runtime 1.24.4 sobre CPU.
- Cabe en GPU de consumo y en CPU: sí, dado el tamaño nulo del repositorio y el uso de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (versión de referencia 1.24.4); también aparece alexhegit/microduck-tug-rocm como antecedente, lo que sugiere compatibilidad ROCm en algún punto de la cadena. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Se documenta que la evaluación se ejecuta con MuJoCo 3.10.0 y numpy 2.4.1, pero sin cifras de rendimiento.

## Comparativa con modelos similares
No hay datos de parámetros, contexto, benchmarks ni licencia de los comparables en la información disponible; se listan solo las referencias directas del linaje.

| Modelo | Relación | Contexto / parámetros | Rendimiento (cm) | Licencia |
|---|---|---|---|---|
| microduck-tug-r1039-d5e9dccc | Este modelo | no disponible | Media 169.721415 | no disponible |
| alinalabaz/microduck-tug-rating-v139 | Fuente de la semilla 3 | no disponible | 169.62747 | no disponible |
| alinalabaz/microduck-tug-rating-v157 | Fuente de la semilla 4 | no disponible | 170.31189 | no disponible |
| jrubiosainz/microduck-tug-r806-21fea38e | Fuente de la semilla 2 | no disponible | 169.23400 | no disponible |
| alexhegit/microduck-tug-rocm | Fuente del linaje | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias
- Solo simulación: la propia model card advierte de que no es un controlador para un robot real.
- Rendimiento altamente dependiente del simulador: MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4 son versiones de referencia; cambios de versión pueden alterar resultados.
- Licencias no aclaradas: los orígenes, salvo alexhegit (Apache-2.0), no declaran licencia, y el autor indica explícitamente que no ha relicenciado el trabajo ajeno ni pidió permiso a los autores.
- Riesgo de conflicto por autoría: la model card invita a abrir una discusión si algún autor original objeta, lo que implica una incertidumbre sobre la continuidad del repositorio.
- Mejoras marginales: tres de los cinco combates muestran incrementos por debajo de 0.001 cm, y dos no cambian; el remix aporta muy poco respecto a las fuentes.
- Verificación limitada al runner 5 de la Arena en x86_64; no se reportan reproducciones en ARM ni en otras plataformas.
- Sin datos de parámetros, arquitectura, contexto ni cuantizaciones; imposible estimar coste computacional o requisitos de memoria a priori.
- Sin soporte multilingüe, contexto de texto ni capacidades generativas: no aplicar métricas ni expectativas de modelos de lenguaje.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1039-d5e9dccc
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Orígenes del linaje (modelos base): https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre, https://huggingface.co/alinalabaz/microduck-tug-rating-v123, https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e, https://huggingface.co/alinalabaz/microduck-tug-rating-v139, https://huggingface.co/alinalabaz/microduck-tug-rating-v157, https://huggingface.co/alinalabaz/microduck-tug-rating-v150, https://huggingface.co/alinalabaz/microduck-tug-rating-v22, https://huggingface.co/alinalabaz/microduck-tug-rating-v21, https://huggingface.co/alinalabaz/microduck-tug-rating-v20, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004, https://huggingface.co/alinalabaz/microduck-tug-cup8, https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/alinalabaz/microduck-tug-rating-v19, https://huggingface.co/alinalabaz/microduck-tug-rating-v7, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa, https://huggingface.co/alexhegit/microduck-tug-rocm
- Evidencia de replay: x86-replay-receipt.json y NOTICE en el repositorio
- No se encontraron papers, blogs ni demos adicionales en la información proporcionada.
