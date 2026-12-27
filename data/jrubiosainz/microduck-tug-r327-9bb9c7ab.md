# jrubiosainz/microduck-tug-r327-9bb9c7ab

## Resumen

`microduck-tug-r327-9bb9c7ab` es una política neuronal de control publicada por el usuario de Hugging Face jrubiosainz para el concurso Tug of War de la Microduck Arena, un entorno de simulación de robótica basado en MuJoCo. No es un modelo de lenguaje ni un controlador para un robot físico: la model card lo declara explícitamente como "Simulation only" y "Not a controller for a real robot". Su pipeline declarado es `robotics` y se distribuye con la librería `microduck` y pesos en formato ONNX.

Se trata de un "remix" que fusiona el trabajo de varios autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit) y añade una búsqueda propia sobre las acciones finales de cada combate. El resultado son cinco combates de evaluación ("rating bouts") con puntuaciones entre 168,55804 cm y 169,47002 cm y una media de 169,011463 cm. La relevancia actual es acotada: sirve como entrada reproducible y verificable en una competición de simulación, con un SHA-256 de política documentado y una réplica independiente en dos procesos Linux x86_64.

La información disponible es muy limitada en cuanto a arquitectura, tamaño y entrenamiento: la model card no describe la red neuronal, no indica número de parámetros, capas, entradas, salidas ni datos de entrenamiento, y el tamaño del repositorio figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para control robótico en simulación; arquitectura interna no descrita) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No aplica; la política actúa sobre observaciones por paso, longitud de secuencia de acciones no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible para el modelo propio; las fuentes de terceros no declaran licencia salvo alexhegit, que es Apache-2.0 |
| Formato de pesos | ONNX (según la etiqueta `onnx` y el uso de ONNX Runtime 1.24.4 en la verificación) |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | Tug of War (Microduck Arena) |
| Relacion con modelos base | merge (20 modelos base listados) |
| SHA-256 de la politica | `9bb9c7ab271445c383e5f4ff3eb0c2b3f36eb89662dc176edfd3c58abb9ec9fd` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de la red: no se especifican tipo de capas, dimensiones de entrada y salida ni función de activación. Por el contexto (control robótico en MuJoCo para una tarea de arrastre de "tug of war" y el uso de ONNX Runtime), se trata de una política que mapea observaciones del entorno a acciones discretas o continuas, pero el detalle técnico no está disponible en la información proporcionada.

El método de construcción es una fusión de modelos seguida de una búsqueda local sobre la política resultante. Los cinco combates de rating parten del mejor combate publicado para cada semilla: las semillas 1, 4 y 5 parten de combates de DenRakEiw (`git-pull-force-v17zs-169009`, `v17zm-169009` y `v17zt-169011`), y las semillas 2 y 3 de combates de alinalabaz (`tug-rating-v66` y `tug-rating-v69`). La búsqueda propia modifica únicamente unas pocas acciones cerca del final de cada combate (la semilla 5 tiene 25 valores de acción ajustados), dejando intactas las primeras 26 acciones, y se conserva el cambio solo si la repetición en el código de la Arena obtiene una puntuación superior. El resto de combates, incluidos todos los de "cup", los juega la red de `microduck-tug-cup8-a66-g66-centre`. No se indica si hubo entrenamiento con refuerzo, número de tokens o composición de dataset, que en este dominio no aplican.

## Capacidades

- Control de política para la tarea Tug of War en el simulador Microduck Arena (robótica simulada en MuJoCo).
- Fusiona y mejora políticas publicadas por otros autores de la comunidad mediante búsqueda local sobre acciones finales.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza.
- Ejecución mediante ONNX Runtime.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador válido para un robot real.

## Casos de uso

- Competición en la Microduck Arena: la política se carga como entrada en el espacio `microduck-arena` para disputar combates de Tug of War con las puntuaciones documentadas por semilla.
- Reproducción de resultados experimentales: gracias al SHA-256 de la política y al fichero `x86-replay-receipt.json`, se puede replicar exactamente cada combate en el runner de la Arena y comparar trazas.
- Investigación en fusión de políticas: sirve como caso de estudio de cómo una búsqueda local sobre unas pocas acciones finales (0,000334 cm a 0,001132 cm de mejora en las semillas 1, 2 y 4) modifica ligeramente el rendimiento de políticas ya publicadas.
- Punto de partida para nuevos remixes comunitarios: otro autor puede partir del mejor combate de este repositorio para seguir optimizando por semilla, tal como se documenta en la tabla de fuentes.
- Evaluación de robustez de políticas: al cubrir cinco semillas con puntuaciones entre 168,55 cm y 169,47 cm, permite estudiar la variabilidad del resultado según la semilla inicial.
- Integración en pipelines de simulación robótica con MuJoCo y ONNX Runtime para experimentos académicos o educativos sobre aprendizaje por refuerzo aplicado al control.

## Benchmarks y rendimiento

Resultados de los cinco combates de rating documentados en la model card:

| Combate | Resultado (cm) | Fuente base | Mejora de esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,07257 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001132 cm |
| Seed 2 | 169,13284 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,000334 cm |
| Seed 3 | 168,82384 | alinalabaz `tug-rating-v69` (168,82384 cm) | sin cambios |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000668 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | mismo resultado, 25 valores de acción ajustados |
| **Media** | **169,011463** | | |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio figura como 0.0 GB y la model card no indica número de parámetros; las políticas de este tipo suelen ocupar del orden de kilobytes o pocos megas en ONNX, por lo que es muy probable que quepan en CPU, pero es una estimación no documentada.
- GPU recomendadas: no disponible. La verificación documentada se ejecutó en Linux x86_64 con ONNX Runtime 1.24.4 sobre CPU en el runner de la Arena; no se menciona GPU.
- Cabe en GPU de consumo (RTX 4090, etc.): no disponible, aunque por el tamaño aparente y el uso de ONNX Runtime es esperable, sin dato oficial.
- Opciones de despliegue: ONNX Runtime (versión 1.24.4 usada en la evidencia) con numpy 2.4.1 y MuJoCo 3.10.0; la librería `microduck` del pipeline. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto o tarea | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r327-9bb9c7ab` | Política ONNX para Tug of War | 5 semillas de rating | Media 169,011463 cm | No disponible | Hugging Face (0 descargas, 0 likes) |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX | Combates de cup | No disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política | Rating | 169,13251 cm (seed 2) | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política | Rating | 169,46935 cm (seed 4) | No disponible | Hugging Face |

No hay datos de parámetros ni de arquitectura de las alternativas que permitan una comparativa técnica más profunda.

## Limitaciones y advertencias

- Restringido exclusivamente a simulación: no debe usarse como controlador de un robot físico.
- Licencia no disponible: la model card indica que las fuentes de terceros no declaran licencia salvo alexhegit (Apache-2.0), que su trabajo no se relicencia y que no se pidió permiso a los autores antes de publicar; existe un procedimiento para que los autores expresen objeciones mediante una discusión en el repositorio. Para uso comercial hay incertidumbre legal.
- Mejoras muy pequeñas: las ganancias sobre los modelos base oscilan entre 0 y 0,001132 cm, lo que limita el valor práctico fuera de la competición.
- Dependencia de terceros: 20 modelos base listados y una cadena de dependencias (rumezhak, alinalabaz, DenRakEiw, GinDuck, alexhegit) cuya licencia y mantenimiento no se garantizan.
- Sesgos y alucinación: no aplican en el sentido habitual de un LLM; el riesgo equivalente es la sobreajuste a las cinco semillas evaluadas (solo 5 combates de rating).
- No hay información sobre robustez ante perturbaciones, cambios de entorno o condiciones fuera de las evaluadas en la Arena.
- Popularidad nula: 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El tamaño del repositorio figura como 0.0 GB, lo que puede deberse a que los artefactos no se hayan subido o a una contabilización incompleta; conviene verificar los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r327-9bb9c7ab
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelo base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Modelo base `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Modelo base `alexhegit/microduck-tug-rocm` (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
