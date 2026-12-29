# jrubiosainz/microduck-tug-r1262-5de5951d

## Resumen

`jrubiosainz/microduck-tug-r1262-5de5951d` es una política neuronal para robótica ligera (etiquetas `microduck`, `microduck-policy`, `microduck-arena`, `robotics` y formato `onnx`) publicada por jrubiosainz como entrada para la competición **Tug of War** de la Microduck Arena (pollen-robotics). Se presenta explícitamente como una simulación: no es un controlador para un robot real. Su propósito es maximizar la distancia de arrastre ("cm") en un episodio de pulsación contra el agente rival dentro del simulador MuJoCo del arena.

El modelo es un *remix* por fusión (`base_model_relation: merge`) que agrupa 20 políticas publicadas por distintos autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit). La model card detalla que cada una de las cinco "rating bouts" (semillas 1 a 5) parte de la mejor salida conocida para esa semilla, y que la búsqueda propia del autor retoca acciones cerca del final del episodio, manteniendo intactas las primeras 26 acciones de cada bout. La media declarada de las cinco semillas es de **169,726809 cm**.

Su relevancia ahora es de tipo comunitario y experimental: el repositorio aparece con 0 descargas y 0 *likes*, creado y actualizado el 29 de diciembre de 2026, con un tamaño de repositorio de 0,0 GB (probablemente pesos no contabilizados o empaquetados aparte). Las cifras exactas por semilla y un `SHA-256` de la política (`5de5951d005ff126677782e6348c70298d6a2f3cb5c889cd20b364b758c50e50`) permite reproducibilidad en el runner del arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control; exportada en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponibles (modelo de control robótico, sin capacidades lingüísticas documentadas) |
| Licencia | no disponible (la card indica que las fuentes de terceros no declaran licencia salvo alexhegit, Apache-2.0; ninguna obra se relicencia) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Modelo base | merge de 20 políticas (lista completa en la card y en metadatos) |
| Tamano del repositorio | 0.0 GB |
| Relevancia | entrada para Microduck Arena, Tug of War |
| Semillas evaluadas | 5 (media 169,726809 cm) |

Resultados declarados por semilla:

| Semilla | Resultado (cm) | Punto de partida |
|---|---|---|
| 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm); búsqueda añade 0,000197 cm |
| 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e`; sin cambios |
| 3 | 170,02007 | alinalabaz `tug-rating-v176`; sin cambios |
| 4 | 170,33882 | alinalabaz `tug-rating-v157` (170,31189 cm); la búsqueda añade 0,026929 cm |
| 5 | 169,32185 | alinalabaz `tug-rating-v187`; sin cambios |

## Arquitectura y entrenamiento

No se documenta la arquitectura interna de la red (número de capas, tipo de tronco, tamaño de las observaciones ni de las acciones). El único dato estructural es que la política se exporta y ejecuta en ONNX Runtime 1.24.4 y se ha evaluado con MuJoCo 3.10.0 y numpy 2.4.1 en Linux x86_64. Por el contexto (Tug of War con Microduck) se trata de una policy de control de acciones discretas, pero la card no confirma dimensiones, capas ni número de parámetros.

En cuanto al "entrenamiento", el proceso documentado es evolutivo/mixto: se parte de las mejores políticas publicadas para cada semilla y se aplica una búsqueda local (post-procesado de acciones tardías) evaluada con el código del arena; se conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada bout permanecen sin tocar. Las cinco puntuaciones se han reproducido en dos procesos Linux x86_64 independientes en el runner 5, con trace e identidad coincidentes; la evidencia se guarda en `x86-replay-receipt.json`.

Los restantes bouts (todos los de *cup*) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/songkran-duck-tug14`, con un pequeño ajuste del autor. La card no documenta datasets, número de tokens de entrenamiento ni procesos de RLHF/DPO (no aplicables a este tipo de modelo) y no aporta innovaciones de inferencia como decodificación especulativa.

## Capacidades

- Control de acciones para un episodio de Tug of War en el simulador Microduck Arena, con puntuación expresada en centímetros.
- Política fusionada a partir de 20 políticas base; aptitud para ser evaluada como entrada de competición de arena.
- Ejecución portable a través de ONNX Runtime (formato de pesos ONNX; sin dependencias de un framework de deep learning propietario).
- Reproducibilidad atestiguada: dos ejecuciones independientes en el runner 5 producen el mismo trace y los mismos cinco resultados.
- Soporte de las cinco semillas de "rating bout"; para los bouts de *cup* hay que usar la política de `microduck-tug-cup8-a66-g66-centre` (la card no indica que esta incluya la capacidad de cup).
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües (no son propias de este modelo).

## Casos de uso

- **Investigación en políticas de control robótico simulado**: usar la política como punto de partida o referencia en experimentos de búsqueda evolutiva en el simulador, aprovechando la media documentada (169,726809 cm) como baseline comparable.
- **Evaluación reproducible en Microduck Arena**: desplegar el ONNX en el runner oficial y verificar con el SHA-256 indicado que se reproducen los cinco resultados declarados (por ejemplo, 169,71931 cm en semilla 1).
- **Fusión de políticas comunitarias**: servir como ejemplo documentado de merge de 20 políticas con `base_model_relation: merge` y `NOTICE` con revisiones exactas, útil para estudiar pipelines de recombinación de pesos o de episodios.
- **Metodología de post-procesado de episodios**: emular la técnica descrita (dejar fijas las primeras 26 acciones, cambiar solo las acciones tardías y quedarse con el cambio solo si mejora la puntuación) en tareas de optimización de trayectorias cortas.
- **Benchmarking cruzado de runners**: comparar el rendimiento del modelo entre distintas configuraciones de ONNX Runtime (versiones, backends, hilos) manteniendo fijo el modelo, ya que la card aporta números por semilla muy detallados (precisión hasta 10⁻⁶ cm).
- **Docencia y divulgación sobre competiciones de robótica blanda**: explicar el efecto de las fusiones y del ajuste fino en una política existente (`songkran-duck-tug14` → `cup7-tug14-search-own` → `cup8-a66-g66-centre`) y sus efectos medibles en la distancia de arrastre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye los resultados de arena de las cinco semillas descritos arriba, que no son benchmarks de MMLU, HumanEval, GSM8K ni equivalentes de modelos de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: no disponible; la card no documenta tamaño de la red ni memoria de ejecución. El repositorio figura como 0,0 GB.
- **GPU recomendadas**: no disponibles. La model card únicamente reporta ejecuciones en el runner del arena en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), sin especificar acelerador.
- **Compatibilidad con GPU de consumo**: no documentada.
- **Opciones de despliegue**: ONNX Runtime (1.24.4 en el runner), MuJoCo 3.10.0 para la simulación. No se mencionan vLLM, llama.cpp, Ollama, TGI ni backend de inferencia alternativo.
- **Latencia y throughput**: no disponibles.
- **Reproducibilidad**: se ha ejecutado en dos procesos Linux x86_64 separados en el runner 5 con resultados idénticos; no se han publicado tiempos.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Resultado / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1262-5de5951d` | objeto de esta ficha | no disponible | no aplica | media 169,726809 cm en 5 semillas | no disponible (fuentes sin licencia salvo Apache-2.0 de alexhegit) | publicado en HF (0 descargas, 0 likes) |
| `alinalabaz/microduck-tug-rating-v123` | base, semilla 1 | no disponible | no aplica | 169,71912 cm en la semilla 1 | no disponible | publicado por alinalabaz en HF |
| `alinalabaz/microduck-tug-rating-v157` | base, semilla 4 | no disponible | no aplica | 170,31189 cm en la semilla 4 | no disponible | publicado por alinalabaz en HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | base, semilla 2 | no disponible | no aplica | 169,23400 cm en la semilla 2 | no disponible | publicado por jrubiosainz en HF |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | base, usado para bouts de cup | no disponible | no aplica | no disponible | no disponible | publicado por jrubiosainz en HF |

No hay modelos de lenguaje comparables: la categoría es de políticas de control para benchmarking simulado, y la información pública disponible se limita a los resultados de cada política en el arena.

## Limitaciones y advertencias

- **Uso no real**: la card advierte de forma explícita "Simulation only. Not a controller for a real robot."; no debe emplearse fuera del simulador.
- **Alcance**: la política está asociada a una tarea concreta (Tug of War) y a resultados de rating; para los bouts de cup hay que usar otra política (`microduck-tug-cup8-a66-g66-centre`).
- **Licencia incierta**: varias fuentes no declaran licencia y la card indica que ninguna obra de terceros se relicencia; antes de un uso comercial conviene revisar los avisos de Hugging Face y los repositorios originales. Solo `alexhegit` declara Apache-2.0.
- **Sesgos**: no se documentan; el modelo solo funciona dentro de la distribución del simulador de la arena.
- **Alucinación**: no aplica en el sentido lingüístico; el equivalente aquí es la fragilidad de la política ante cambios de simulador, versión de MuJoCo u observaciones fuera de su rango de entrenamiento, aspecto no evaluado en la card.
- **Idiomas y contexto**: no hay capacidades lingüísticas ni ventana de contexto, dado que no es un LLM.
- **Dependencias de entorno**: los resultados reportados se obtuvieron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); usos con otras versiones pueden dar resultados distintos.
- **Reproducibilidad y comunidad**: el repositorio lleva etiqueta falsa de 0 descargas/0 likes; no hay discusiones ni hoja de ruta, y los cambios propios de la búsqueda son de magnitud pequeña (0,000197 cm y 0,026929 cm en dos semillas), por lo que su mejora sobre las bases es marginal.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jrubiosainz/microduck-tug-r1262-5de5951d
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política de cup usada para los bouts de cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Baselines y créditos citados en la card: alinalabaz (`microduck-tug-rating-v123`, `v157`, `v176`, `v187`), DenRakEiw (`microduck-songkran-duck-tug14`), rumezhak (`microduck-tug-cup7-tug14-search-own`), alexhegit (`microduck-tug-rocm`), jrubiosainz (`microduck-tug-r806-21fea38e`)
