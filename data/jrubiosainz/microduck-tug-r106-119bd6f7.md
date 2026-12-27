# jrubiosainz/microduck-tug-r106-119bd6f7

## Resumen

`microduck-tug-r106-119bd6f7` es una política de control para robótica simulada, publicada por el usuario `jrubiosainz` dentro del ecosistema Microduck y orientada a la competición Tug of War de la Microduck Arena (Hugging Face Spaces, Pollen Robotics). No es un modelo de lenguaje: es una política neuronal exportada en ONNX que, dada la observación del entorno simulado, emite acciones de control para el robot simulado "microduck" durante un episodio de tirar de la cuerda.

El modelo es un *remix* (fusión más búsqueda de acciones) construido a partir de 20 políticas y checkpoints publicados por otros usuarios de la comunidad (alinalabaz, DenRakEiw, rumezhak, alexhegit, entre otros). Para cada uno de los cinco "rating bouts" (semillas de evaluación), la política parte del mejor resultado publicado para esa semilla y aplica una búsqueda local que modifica un pequeño número de acciones cerca del final del episodio. El resultado declarado es una media de 169,007171 cm en los cinco bouts, con una ganancia marginal frente a las fuentes.

Su relevancia es acotada pero concreta: documenta un caso de optimización de políticas pequeñas mediante fusión de checkpoints y búsqueda de acciones verificada por repetición determinista, con evidencia reproducible (SHA-256 de la política y dos procesos independientes con idéntico resultado). El autor declara explícitamente que es solo simulación y que no sirve como controlador de un robot real. El repositorio ocupa 0,0 GB, lo que indica un artefacto muy pequeño o sin pesos publicados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para robótica, exportada en ONNX; arquitectura interna (capas, activaciones, tamaño de red) no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE; no aplica) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye como política ONNX |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible. El autor indica que ninguna de las fuentes (salvo alexhegit, Apache-2.0) declara licencia y que no se relicencia trabajo de terceros |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la politica | 119bd6f74f708379f074cf9f614617769656cd1cd82c447bff29c315d799d6a2 |

## Arquitectura y entrenamiento

La política se genera mediante un proceso de *merge* (`base_model_relation: merge`) sobre 20 modelos y checkpoints base publicados por distintos autores, más una fase de búsqueda local de acciones. El autor describe que la búsqueda "cambia unas pocas acciones cerca del final de un bout, lo reproduce con el propio código de la Arena y conserva el cambio cuando puntúa más"; las primeras 26 acciones de cada episodio no se modifican.

Los cinco bouts de rating arrancan de políticas concretas: `git-pull-force-v17t-169007` (semilla 1), `git-pull-force-v17v-169007` (semilla 2), el bout de `tug-rating-v23` (semilla 3), `git-pull-force-v17i-169006` (semilla 4) y `git-pull-force-v17r-169007` (semilla 5). Los bouts de copa se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, que a su vez parte de `songkran-duck-tug14` de DenRakEiw, con un ajuste menor del autor.

No hay información sobre volumen de datos de entrenamiento, composición del dataset, número de tokens ni sobre uso de RLHF o DPO, por no ser aplicables. La verificación experimental se realizó con dos procesos separados en Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza; se adjunta `x86-replay-receipt.json`.

## Capacidades

- Control de política en simulación para la tarea Tug of War de Microduck Arena: genera acciones a partir de la observación del entorno simulado.
- Ejecución determinista reproducible: la política se reproduce bit a bit en el entorno declarado (MuJoCo + ONNX Runtime).
- Integración en el flujo de la Arena: las acciones resultantes se validan con el propio código del espacio de evaluación.
- Composición mediante fusión de checkpoints y búsqueda local de acciones al final del episodio.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes, razonamiento multi-paso ni capacidades multilingües.
- Restricción explícita: uso solo en simulación; no apto como controlador de robot físico.

## Casos de uso

- Evaluación de políticas en Microduck Arena: sirve como entrada directamente jugable en el espacio de Hugging Face, sustituyendo al agente por defecto durante el Tug of War.
- Reproducción de experimentos de fusión de políticas: permite a investigadores verificar si el *merge* de 20 checkpoints más búsqueda local mejora los resultados de partida, comparando bout a bout con los modelos fuente.
- Investigación en optimización de acciones discretas al final de episodios: el procedimiento de reescritura local con validación en el simulador puede trasladarse a otros dominios de control continuo con puntuación determinista.
- Auditoría de linaje de checkpoints: los metadatos de `base_model` y `NOTICE` documentan revisiones exactas de cada fuente, útil como ejemplo de trazabilidad en pipelines de modelos comunitarios.
- Pruebas de integración de inferencia ONNX en entornos simulados: el par MuJoCo 3.10.0 y ONNX Runtime 1.24.4 está verificado en Linux x86_64, lo que sirve como referencia de versiones para otros despliegues.
- Benchmark de referencia para políticas ligeras: su resultado medio de 169,007171 cm constituye una línea base pública para nuevas variantes de la misma tarea.

## Benchmarks y rendimiento

| Rating bout | Resultado (cm) | Fuente del punto de partida | Ganancia de la busqueda |
|---|---|---|---|
| Seed 1 | 169,05843 | `git-pull-force-v17t-169007` (169,05842 cm) | +0,000006 cm |
| Seed 2 | 169,12681 | `git-pull-force-v17v-169007` (169,12681 cm) | Igual resultado, 9 valores de acción ajustados |
| Seed 3 | 168,82380 | `tug-rating-v23` (168,82331 cm) | +0,000489 cm |
| Seed 4 | 169,46883 | `git-pull-force-v17i-169006` (169,46826 cm) | +0,000572 cm |
| Seed 5 | 168,55798 | `git-pull-force-v17r-169007` (168,55797 cm) | +0,000012 cm |
| **Media** | **169,007171** | — | — |

No se han publicado resultados de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y se trata de una política ONNX pequeña, pero no se publica el tamaño de la red ni el fichero de pesos.
- GPU recomendadas: no disponibles. Dado el entorno verificado (numpy, MuJoCo, ONNX Runtime sobre Linux x86_64), la inferencia cabe presumiblemente en CPU, aunque el dato no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; se han publicado variantes con sufijo `rocm` de la misma familia, lo que sugiere ejecución en GPU AMD, pero no se detallan requisitos de memoria.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4) con entorno de simulación MuJoCo 3.10.0 y numpy 2.4.1; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles; la evaluación se realizó por repetición completa del episodio, no se reportan tiempos por acción.

## Comparativa con modelos similares

| Modelo | Relación | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r106-119bd6f7` (este) | Remix con búsqueda local | Media 169,007171 cm en 5 bouts | No disponible | Hugging Face, 0 descargas, 0 me gusta |
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | Fuente del bout Seed 1 | 169,05842 cm en Seed 1 | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v23` | Fuente del bout Seed 3 | 168,82331 cm en Seed 3 | No disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Fuente base, variante ROCm | No disponible | Apache-2.0 | Hugging Face |

La comparación directa no es concluyente: las mejoras de este modelo frente a sus fuentes son del orden de 10⁻⁶ a 10⁻⁴ cm, es decir, casi indistinguibles del ruido numérico declarado (por ejemplo, Seed 2 queda exactamente igual). No hay modelos comparables de propósito general en la información disponible.

## Limitaciones y advertencias

- Sesgo y sobreajuste a semillas: la búsqueda de acciones se valida únicamente en los cinco bouts de rating, por lo que la ganancia puede no generalizar a otros escenarios ni a los bouts de copa.
- Ganancia marginal: las mejoras reportadas (entre 0,000006 y 0,000572 cm) son prácticamente irrelevantes y, en un caso, nulas; el resultado medio apenas difiere del de las políticas fuente.
- Alucinación: no aplica en el sentido lingüístico, pero la política no tiene información fuera de la observación simulada y no puede detectar situación fuera de distribución.
- Restricción de uso: el autor advierte explícitamente de que el modelo es solo para simulación y no es un controlador para un robot real.
- Licencias: ninguna fuente salvo alexhegit (Apache-2.0) declara licencia y el autor indica que no relicencia trabajo de terceros y que no consultó a los autores; el uso comercial o la redistribución quedan sin garantías.
- Determinismo dependiente del entorno: la reproducibilidad se verificó con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones pueden alterar los resultados.
- Sesgo de procedencia comunitaria: el modelo hereda las decisiones y datos de entrenamiento de 20 checkpoints de distintos autores, sin documentación unificada de su procedencia.
- Artefacto vacío o incompleto: el repositorio figura con 0,0 GB, 0 descargas y 0 me gusta; conviene verificar que los ficheros de pesos y el `x86-replay-receipt.json` están efectivamente publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r106-119bd6f7
- Microduck Arena (Space de evaluación): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuente Seed 1: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
- Fuente Seed 2: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007
- Fuente Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Fuente Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Fuente Seed 5: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
- Red usada en los bouts de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de copa (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente Apache-2.0 (alexhegit): https://huggingface.co/alexhegit/microduck-tug-rocm
