# jrubiosainz/microduck-tug-r844-523053ba

## Resumen

`jrubiosainz/microduck-tug-r844-523053ba` es una política de control entrenada para la competición Tug of War de la Microduck Arena, un entorno de simulación robótica alojado en Hugging Face Spaces por Pollen Robotics. No es un modelo de lenguaje ni un controlador para un robot físico: es una política neuronal que genera acciones de control a partir de observaciones de la simulación, exportada en ONNX y publicada con la librería `microduck`. El autor, usuario `jrubiosainz`, la presenta como un "remix" (fusión) de políticas previas elaboradas por otros participantes de la arena.

Técnicamente destaca por ser el resultado de una búsqueda sobre cinco episodios de rating ("bouts"), cada uno de los cuales parte de la mejor política publicada para su semilla y añade ajustes locales. El modelo consigue una media de 169,475402 cm en la componente de rating, con mejoras marginales sobre las políticas origen (desde 0,000191 cm hasta 0,688970 cm). Para el resto de episodios (los de copa) utiliza la red de `microduck-tug-cup8-a66-g66-centre`, una política de fusión previa del mismo autor.

Su relevancia es acotada pero ilustrativa: muestra cómo se están combinando técnicas de *model merging*, búsqueda de acciones y evaluación reproducible en entornos de robótica simulada de código abierto, con evidencias verificables (hash SHA-256 del policy y recibo de replay en dos procesos independientes). Conviene señalar que el repositorio tiene un tamaño de 0,0 GB y cero descargas, y que no se declara licencia para la mayor parte de las fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para control robótico; no se documenta topología) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX exportado) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (las fuentes no declaran licencia; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (según tags y pipeline `robotics`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: se limita a indicar que es una *policy* ONNX para el entorno Tug of War de Microduck Arena, con pipeline `robotics` y librería `microduck`. Por los detalles del proceso se infiere que es una política de control que mapea observaciones del simulador (MuJoCo 3.10.0) a acciones continuas, pero no hay información sobre número de capas, dimensiones, función de activación ni tamaño del vector de observación.

El entrenamiento no se documenta como tal: lo que se describe es un procedimiento de **fusión y búsqueda local**. La política combina 20 modelos base (procedentes de `alinalabaz`, `DenRakEiw`, `rumezhak`, `alexhegit` y del propio `jrubiosainz`), todos ellos a su vez fusiones de políticas previas. Sobre esa base, el autor ejecuta una búsqueda que modifica unas pocas acciones cerca del final de cada episodio, reproduce el episodio con el código del Arena y conserva el cambio sólo si la puntuación mejora. Las primeras 26 acciones de cada episodio no se tocan. La evaluación se verificó con dos procesos separados en Linux x86_64 (numpy 2.4.1, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y el mismo trazado (`x86-replay-receipt.json`).

## Capacidades

- Generación de acciones de control en el entorno simulado Microduck Arena (Tug of War).
- Especialización en cinco episodios de rating (semillas 1 a 5) con resultados optimizados localmente.
- Reutilización de la red de `microduck-tug-cup8-a66-g66-centre` para el resto de episodios, incluidos los de copa.
- Exportación en ONNX para inferencia con ONNX Runtime.
- Reproducibilidad verificada: policy con SHA-256 `523053ba520c679364a349660c8d7cfd3f8c34d348c506e500315c8ac2c11955` y recibo de replay adjunto.
- No dispone de capacidades de lenguaje natural, visión, tool calling, agentes ni razonamiento multi-paso: no es un modelo de ese tipo.

## Casos de uso

- **Competición en Microduck Arena**: la política está diseñada específicamente para competir en Tug of War; se carga como participante del espacio de Pollen Robotics y se evalúa en los bouts de rating y de copa.
- **Punto de partida para fusiones posteriores**: por su naturaleza de "remix" con 20 modelos base, sirve como fuente para que otros participantes construyan nuevas fusiones que partan de las puntuaciones aquí publicadas.
- **Investigación sobre model merging en robótica simulada**: permite estudiar hasta qué punto pequeñas búsquedas locales en acciones (modificar unas pocas acciones al final de un episodio) mejoran el rendimiento de una fusión sin reentrenar.
- **Validación de pipelines de evaluación reproducibles**: el recibo de replay en dos procesos x86_64 con las mismas versiones de librerías (numpy, MuJoCo, ONNX Runtime) sirve como caso de estudio de control de reproducibilidad en competiciones de IA.
- **Benchmark educativo de sintonización fina sin gradientes**: la estrategia de búsqueda discreta sobre acciones (en lugar de optimización por descenso de gradiente) es un ejemplo didáctico de optimización por búsqueda en un espacio de acciones de un simulador.
- **Análisis de licencias en modelos derivados**: al declarar explícitamente que ninguna de las fuentes de las que bebe tiene licencia (excepto el componente Apache-2.0 de alexhegit), es un caso práctico para estudiar los problemas de trazabilidad legal en los *model remixes* comunitarios.

## Benchmarks y rendimiento

La model card reporta resultados de la métrica propia del Arena en centímetros (distancia/desplazamiento del episodio) para cinco bouts de rating:

| Bout | Resultado (cm) | Fuente origen | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912) | +0.000191 |
| Seed 2 | 169.23400 | `alinalabaz/tug-rating-v66` (169.13251) | +0.101489 |
| Seed 3 | 169.62671 | `alinalabaz/tug-rating-v88` (168.93774) | +0.688970 |
| Seed 4 | 169.47539 | `alinalabaz/tug-rating-v126` (169.47539) | 0 (sin cambios) |
| Seed 5 | 169.32160 | `alinalabaz/tug-rating-v130` (169.32160) | 0 (puntuación igual; 7 acciones ajustadas) |
| Media | 169.475402 | — | — |

No hay otros benchmarks publicados (MMLU, HumanEval, GSM8K, etc. no aplican). El resto de episodios (copas) usa la red de `microduck-tug-cup8-a66-g66-centre`, pero no se publican sus puntuaciones en esta tarjeta.

## Requisitos de hardware

- No se indica el tamaño de la red ni el número de parámetros; el repositorio declara 0,0 GB, por lo que se presume muy pequeña y compatible con CPU.
- GPU no requerida: el autor valida la inferencia en procesos Linux x86_64 con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, sin mención a GPU.
- Si la política es del orden de kilobytes o megabytes (como sugiere el tamaño de repo), cabría con holgura en cualquier GPU de consumo e incluso en CPU.
- Despliegue: ONNX Runtime (verificado por el autor) y el entorno Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.
- Entorno verificado: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5 del Arena.

## Comparativa con modelos similares

| Modelo | Resultado medio en rating | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r844-523053ba` (este) | 169.475402 cm | Política ONNX, fusión + búsqueda | No declarada | Pública, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | 169.71912 cm (seed 1) | Política ONNX | No declarada | Pública |
| `alinalabaz/microduck-tug-rating-v66` | 169.13251 cm (seed 2) | Política ONNX | No declarada | Pública |
| `microduck-tug-cup8-a66-g66-centre` | No reportado | Política ONNX | No declarada | Pública |

La comparativa se limita a las políticas citadas en la propia model card, ya que no se dispone de datos consolidados de otros participantes del Arena en la información proporcionada.

## Limitaciones y advertencias

- **Sólo simulación**: tal como advierte la propia tarjeta, no es un controlador para un robot físico.
- **Especialización muy estrecha**: las mejoras de búsqueda se aplican sólo a cinco episodios de rating (semillas 1–5); el resto de episodios usa la red de `cup8-a66-g66-centre`, por lo que el conjunto no debe interpretarse como una política general.
- **Sin licencia clara**: las fuentes (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia; sólo alexhegit es Apache-2.0. No se relicencia el trabajo de terceros; su uso comercial puede ser problemático sin permiso previo de los autores.
- **Dependencia fuerte de las versiones**: los resultados se obtienen en un entorno concreto (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). Cambios en estas librerías pueden alterar los resultados.
- **Riesgo de sobreajuste a los bouts reportados**: las mejoras son de hasta 0,689 cm sobre una base de 168,9 cm y sólo en los cinco bouts evaluados; no hay evidencia de que la mejora generalice a nuevas semillas.
- **Sin parámetros ni arquitectura documentados**: imposible reproducir el entrenamiento sin acceso al código del autor; el único recibo público es el replay x86.
- **Cero tracción**: 0 descargas y 0 likes en el momento de creación de la ficha; la única validación independiente es la del propio autor.
- **Procedimiento ético**: el autor reconoce explícitamente no haber pedido permiso a los autores fuente antes de publicar; si alguno objeta, pide abrir discusión en el repositorio.

## Enlaces

- [Página de Hugging Face del modelo](https://huggingface.co/jrubiosainz/microduck-tug-r844-523053ba)
- [Microduck Arena en Hugging Face Spaces](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
