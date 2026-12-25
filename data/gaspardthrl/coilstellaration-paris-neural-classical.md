# gaspardthrl/coilstellaration-paris-neural-classical

## Resumen

`coilstellaration-paris-neural-classical` es un modelo ONNX de código abierto (licencia MIT) desarrollado por el usuario de Hugging Face `gaspardthrl`, integrado en la familia PARIS (*Propose And Refine for Inverse Stellarator design*) para el diseño inverso de bobinas de stellarator sobre el benchmark CoilStellaration, en sus pistas `fixed_shape` y `variable_shape`. El modelo resuelve un problema de optimización geométrica inversa: dado un contorno de plasma toroidal, proponer e iterar la geometría de las bobinas que generan el campo magnético deseado respetando restricciones físicas (campo normal de Biot–Savart, holguras y curvatura).

La pieza central es un backbone auto-contenido en un único fichero ONNX de Opset-20, inferior a 50 MiB (36,93 MiB en las variantes evaluadas), con inferencia pura en CPU. El inicializador Fourier Transformer `G_reflow` tiene 15,86 M de parámetros y se combina con módulos clásicos dentro del propio grafo: guardas de enlace gaussiano, comprobaciones de física y una segunda etapa de Gauss–Newton IRLS sobre contactos múltiples para los casos que la etapa neuronal no resuelve.

Su relevancia actual radica en el rendimiento reportado por el autor: 88,52 % de estricto a tolerancia `1e-3` en `variable_shape` (n=8.058) y 88,67 % en `fixed_shape` (n=2.771), con un DESC medio de 0,9832 y 0,9831 respectivamente, y latencias de 296–331 ms por fila en CPU. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que estas cifras proceden únicamente del autor y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida neuronal-clásica: backbone Fourier Transformer toroidal (`G_reflow`) en grafo ONNX Opset-20 + solucionador numérico Gauss–Newton IRLS con penalización cuadrática y multiplicadores logarítmicos de corriente |
| Parametros totales | 15,86 M en `G_reflow` (el resto de módulos no son paramétricos o no se detalla su conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de optimización física, no de lenguaje); modos de contorno más allá de `(5, 9)` truncados |
| Tipos de cuantizacion | No disponible (artefacto ONNX; la etapa 1 opera en FP16) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (Opset-20), fichero único de 36,93 MiB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas dentro de un único grafo ONNX. La etapa 1 emplea `G_reflow`, un Fourier Transformer de cadena toroidal con 15,86 M de parámetros inicializado a partir de una superficie de arrollamiento conforme analítica (`X_wind`), acompañado de una guarda de enlace gaussiano de 3 ranuras dentro del grafo. Ejecuta 2 pasos en FP16 y un combinador Broyden `R8` con `H1 = 32`, resolviendo aproximadamente el 80 % de las instancias. El grafo incluye además comprobaciones físicas internas: campo normal de Biot–Savart sobre una rejilla de medio periodo de `(40, 48)` y `P = 256` comprobaciones de holgura y curvatura (con holguras de plasma `4x` `slot0` con stride 2), junto con parada temprana condicionada al objetivo.

La etapa 2 se activa solo en instancias no resueltas: un Gauss–Newton IRLS de contactos múltiples con penalización cuadrática conjunta sobre `(u, log I)`, con `H_gn = 28`, amortiguación de Levenberg–Marquardt y retroceso de dos puntos, evaluando `K = 4` puntos de pinzamiento geométrico separados circularmente por bobina mediante Biot–Savart vectorizado, Cholesky bloqueado BLAS-3 (`b = 16`) y guardas de enlace gaussiano. El entrenamiento se realizó sobre 6.578 contornos del split `train`, sin solapamiento con los contornos de evaluación oficial ni con la familia `tight` de evaluación (sí se comparten 29 familias `loose`/`medium`). No se detallan el número total de tokens ni el uso de RLHF o DPO, que no aplican a este dominio.

## Capacidades

- Predicción de geometrías de bobinas para reactores de tipo stellarator a partir de un contorno de plasma dado (diseño inverso).
- Cumplimiento de restricciones físicas evaluadas dentro del propio grafo: campo normal de Biot–Savart, holguras mínimas y curvatura.
- Guardas topológicas de enlace gaussiano de 3 ranuras para evitar configuraciones de bobinas inválidas.
- Modo de parada temprana condicionada al objetivo de diseño.
- Optimización numérica clásica acoplada (Broyden y Gauss–Newton IRLS con Levenberg–Marquardt) para refinar casos difíciles.
- Inferencia en CPU en un único fichero ONNX, sin dependencias de GPU ni de framework pesado.
- Soporte de las pistas `fixed_shape` y `variable_shape` del benchmark CoilStellaration.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Exploración rápida de configuraciones de bobinas en investigación de fusión: el modelo propone una geometría inicial en CPU en torno a 300 ms por caso, lo que permite barrer miles de contornos de plasma en minutos antes de lanzar optimizaciones de mayor fidelidad.
- Filtrado previo en pipelines de diseño inverso: dado que el modelo resuelve aproximadamente el 80 % de las instancias en la etapa neuronal y delega el resto a Gauss–Newton, sirve como primera etapa de un pipeline que solo invoca solvers costosos en los casos residuales.
- Integración en herramientas de simulación existentes mediante ONNX Runtime: al ser un artefacto ONNX Opset-20 auto-contenido de 36,93 MiB, se puede cargar en scripts de Python o C++ sin reentrenar ni portar código.
- Validación de benchmarks de CoilStellaration: el modelo reporta métricas sobre las pistas `fixed_shape` y `variable_shape` (88,67 % y 88,52 % de estricto a `1e-3`), por lo que puede usarse como línea base reproducible en comparaciones de nuevos métodos.
- Ejecución en entornos sin GPU: la inferencia en CPU (296–331 ms por fila) lo hace adecuado para clústeres de CPU, portátiles o contenedores sin aceleración hardware, por ejemplo en fases de prototipado o docencia.
- Generación de conjuntos de datos sintéticos de bobinas: al poder ejecutarse en lote sobre muchos contornos con coste bajo, puede emplearse para producir pares contorno–bobina que alimenten modelos posteriores más grandes o validaciones estadísticas.
- Comprobación de restricciones físicas en tiempo de inferencia: las comprobaciones de Biot–Savart y holgura integradas en el grafo permiten descartar diseños inválidos sin escribir código de validación adicional.

## Benchmarks y rendimiento

| Split de evaluacion | Tamano | Pistas | Estricto `1e-3` | DESC medio | Estricto `tight` | CPU (ms/fila) |
|---|---:|---|---:|---:|---:|---:|
| Oficial `variable_shape` | n = 8.058 | `variable_shape` | 88,52 % | 0,9832 | 79,67 % | 329,2 ms |
| Oficial `fixed_shape` | n = 2.771 | `fixed_shape` | 88,67 % | 0,9831 | 80,43 % | 296,4 ms |
| `dev_val` DESC | n = 300 (`L50 = 788`, 2/300 enlazados) | ambas | 88,7 % [84,8; 92,3] | 0,9838 [0,9737; 0,9918] | 76,0 % | 331 ms |

Los datos proceden exclusivamente de la model card del autor; no hay resultados independientes publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en inferencia estándar, ya que el artefacto es ONNX y se ejecuta en CPU; el fichero ocupa 36,93 MiB en disco y su huella en memoria es del orden de decenas de MiB, aunque el autor no publica cifras de RAM pico.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de ONNX Runtime (por ejemplo, A100, H100, RTX 4090) podría acelerar la ejecución, pero el autor solo reporta latencias en CPU.
- Cabe en GPU de consumo: sí, por tamaño del artefacto (36,93 MiB) es compatible con cualquier GPU de consumo actual, aunque no hay mediciones publicadas de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la vía natural; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 296,4 ms/fila en `fixed_shape`, 329,2 ms/fila en `variable_shape` y 331 ms/fila en `dev_val`, medidos en CPU; aproximadamente 3 casos por segundo en un núcleo o conjunto de núcleos no especificado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| `coilstellaration-paris-neural-classical` | ONNX híbrido neuronal-clásico | 15,86 M en `G_reflow` | No aplica | 88,52 % / 88,67 % estricto `1e-3` (autor) | MIT | Hugging Face |
| `PARIS-Neural-Grad` (misma familia) | ONNX, etapa 1 pura | No detallado | No aplica | Resuelve aproximadamente el 80 % de instancias | No disponible en el repositorio consultado | No disponible |
| `PARIS` (familia base) | Metodología neuronal | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables fuera de la propia familia PARIS en el material consultado.

## Limitaciones y advertencias

- Validación limitada: el repositorio tiene 0 descargas y 0 likes, y todas las cifras de rendimiento proceden del propio autor sin verificación independiente.
- Sesgo de dominio: el modelo está especializado exclusivamente en diseño de bobinas de stellarator sobre CoilStellaration; no es reutilizable para otras tareas.
- Truncamiento de modos: los modos de contorno superiores a `(5, 9)` se truncan, lo que puede degradar el rendimiento en configuraciones de alta frecuencia espacial.
- Solapamiento parcial de familias de evaluación: aunque no hay solapamiento de contornos ni de familias `tight`, se comparten 29 familias `loose`/`medium` entre entrenamiento y evaluación, lo que puede inflar ligeramente las métricas en esos regímenes.
- Dos instancias de 300 en `dev_val` presentan problemas de enlace gaussiano (`2/300 linked`), lo que indica que las guardas no son infalibles.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución con atribución y sin garantía; no se han publicado restricciones adicionales.
- Inferencia numérica: el autor indica que un pequeño porcentaje de casos queda sin resolver tras la etapa 1 y recurre a Gauss–Newton; en entornos de producción conviene contemplar tiempo de cómputo adicional para esos casos.
- Documentación incompleta: no se especifican idiomas, cuantizaciones, parámetros totales del sistema completo ni requisitos de memoria RAM, por lo que la planificación de despliegue debe hacerse con mediciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/gaspardthrl/coilstellaration-paris-neural-classical
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) distintos del anterior.
