# jrubiosainz/microduck-tug-r266-6888087d

## Resumen

`microduck-tug-r266-6888087d` es una politica neuronal para robots simulados, entrenada especificamente para la disciplina de Tug of War de la Microduck Arena, un espacio de competicion alojado en Hugging Face Spaces por Pollen Robotics. Lo publica el usuario `jrubiosainz` el 27 de diciembre de 2026 y se distribuye como un modelo de tipo `microduck-policy` en formato ONNX, orientado exclusivamente a inferencia sobre el motor de simulacion MuJoCo.

Se trata de un "remix" combinatorio: el autor parte de las mejores rondas publicadas para cada una de las cinco semillas de evaluacion por otros participantes (DenRakEiw, alinalabaz y rumezhak) y aplica una busqueda propia que modifica un numero reducido de acciones al final de cada ronda. El resultado son cinco puntuaciones de arrastre (distancia en centimetros) con una media de 169,011 cm, ligeramente superior a las referencias de las que parte.

La relevancia es acotada pero clara: muestra como las competiciones de politicas simuladas en simulacion fisica permiten mejoras incrementales mediante busqueda sobre trayectorias ya existentes, un patron de "evolucion distributiva" aplicado a control robótico. El modelo no es un controlador valido para un robot real, tal como advierte explicitamente la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica neuronal ONNX; no se detalla capa o tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la tarea usa ventanas de acciones sobre la ronda) |
| Tipos de cuantizacion | no disponible (distribucion ONNX sin cuantizacion declarada) |
| Idiomas soportados | no disponibles (no aplica; modelo de control robótico) |
| Licencia | no disponible (fuentes sin licencia declarada; Apache-2.0 solo en la contribucion de alexhegit) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| SHA-256 de la politica | `6888087dfee4c27dd65571bb45976dfde7f0f169515bfcdd42f12389b2f11b29` |

## Arquitectura y entrenamiento

La model card no detalla arquitectura de red, numero de capas, dimensiones de entrada o salida, ni volumen de datos de entrenamiento. Se describe como una `microduck-policy`, etiqueta propia de la libreria `microduck`, con salida en ONNX pensada para ejecutarse en el runner de la Arena con ONNX Runtime 1.24.4 y numpy 2.4.1 sobre MuJoCo 3.10.0.

El proceso de generacion del modelo es un "search remix". Para cada una de las cinco semillas de evaluacion se parte de la mejor ronda publicada por otros autores (las rondas de `git-pull-force-v17zs-169009`, `git-pull-force-v17zp-169009`, `tug-rating-v23`, `git-pull-force-v17zm-169009` y `tug-rating-v49`) y el autor aplica una busqueda que altera unas pocas acciones cerca del final de cada ronda. Las 26 primeras acciones de cada ronda se mantienen sin tocar. El cambio se re-ejecuta sobre el codigo de la Arena y solo se conserva si mejora la puntuacion. Las mejoras reportadas frente a la referencia de partida son pequenas: +0,000435 cm, +0,004524 cm, +0,000495 cm, +0,000548 cm y +0,000012 cm respectivamente. El modelo base listado agrega mas de 20 politicas previas mediante fusion (`base_model_relation: merge`).

## Capacidades

- Control de politicas en simulacion fisica para la disciplina Tug of War de la Microduck Arena.
- Ejecucion de inferencia en ONNX Runtime compatible con el runner de la Arena (x86_64, Linux, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Reproducibilidad verificada en dos procesos independientes con la misma traza y los mismos cinco resultados, segun `x86-replay-receipt.json`.
- Generacion de trayectorias de acciones de una ronda de Tug of War en el entorno simulado.
- No implementa capacidades de lenguaje, vision, audio, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Investigacion en sintesis de politicas por busqueda: usar la ronda almacenada como semilla y aplicar busqueda local sobre acciones finales para obtener ganancias marginales, en linea con lo que hace el autor.
- Evaluacion comparativa de politicas en simulacion: emplear las cinco puntuaciones de semilla como referencia base para medir mejoras de nuevas politicas dentro de la Microduck Arena.
- Reproduccion de experimentos: cargar el ONNX con ONNX Runtime y ejecutar el runner de la Arena para verificar el SHA-256 y la traza reportada.
- Benchmark de pipelines de simulacion: utilizar este modelo como entrada fija para medir la varianza y el rendimiento de distintos entornos de ejecucion (versiones de MuJoCo y numpy).
- Docencia sobre evoluccion de politicas: ilustra como una fusion de politicas existentes y una busqueda de bajo coste producen mejoras medibles en un dominio simulado.
- Competicion en la Microduck Arena: enviar esta politica como entrada para la clasificacion por distancia de arrastre en Tug of War.

## Benchmarks y rendimiento

| Ronda (semilla) | Distancia (cm) | Referencia de partida (cm) | Mejora (cm) | Origen |
|---|---|---|---|---|
| Seed 1 | 169.07187 | 169.07144 | 0.000435 | DenRakEiw `git-pull-force-v17zs-169009` |
| Seed 2 | 169.13148 | 169.12695 | 0.004524 | DenRakEiw `git-pull-force-v17zp-169009` |
| Seed 3 | 168.82381 | 168.82331 | 0.000495 | alinalabaz `tug-rating-v23` (sobre `git-pull-force-v16-169004`) |
| Seed 4 | 169.46990 | 169.46935 | 0.000548 | DenRakEiw `git-pull-force-v17zm-169009` |
| Seed 5 | 168.55802 | 168.55801 | 0.000012 | alinalabaz `tug-rating-v49` |
| **Media** | **169.011015** | **no disponible** | **no disponible** | — |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 0,0 GB y la distribucion es ONNX, por lo que el modelo cabe en CPU.
- GPU recomendadas: no aplica; el runner de la Arena reportado es x86_64 Linux con ONNX Runtime sobre CPU.
- Uso en GPU de consumo: probablemente innecesario dado el tamano minimo; no se reporta hardware requerido.
- Opciones de despliegue: ONNX Runtime 1.24.4 con numpy 2.4.1 y MuJoCo 3.10.0, segun la model card.
- Latencia y throughput estimados: no disponibles.
- Compatibilidad fuera del runner: dependiente de la libreria `microduck` y de la API de la Arena; no se garantiza portabilidad a otros powertrains.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `microduck-tug-r266-6888087d` (este modelo) | Politica ONNX para Tug of War | Media 169.011015 cm en 5 semillas | no disponible | Publico en HF |
| DenRakEiw `microduck-git-pull-force-v17zs-169009` | Politica base | 169.07144 cm (seed 1) | no disponible | Publico en HF |
| alinalabaz `microduck-tug-rating-v49` | Politica base | 168.55801 cm (seed 5) | no disponible | Publico en HF |
| rumezhak `microduck-tug-cup7-tug14-search-own` | Politica base (usada en cup bouts) | no disponible | no disponible | Publico en HF |
| alexhegit `microduck-tug-rocm` | Politica base | no disponible | Apache-2.0 | Publico en HF |

La comparativa se limita a politicas de la misma familia Microduck Tug of War; no existen modelos publicos de control robótico comparables fuera del ecosistema `microduck` con datos en la informacion disponible.

## Limitaciones y advertencias

- La propia model card advierte: "Simulation only. Not a controller for a real robot." No debe desplegarse en robotica fisica.
- La licencia no esta declarada. La model card indica que las fuentes originales no declaran licencia y que este repositorio no relicencia su trabajo; solo se incluye el texto Apache-2.0 de alexhegit.
- El autor invita a otros autores a abrir una discusion si tienen objeciones; no solicitó permiso previo.
- La mejora frente a las politicas base es marginal (del orden de 10^-5 a 10^-3 cm), lo que sugiere que la generacion del modelo es de bajo valor incremental.
- Riesgo de alucinacion: no aplica; no es un modelo de lenguaje.
- Sesgos conocidos: no disponibles.
- Dependencia fuerte de la version de MuJoCo (3.10.0) y ONNX Runtime (1.24.4) reportadas; cambios de version pueden alterar resultados.
- El modelo es un "merge" sobre mas de 20 politicas previas; la procedencia exacta por revision esta en el archivo `NOTICE`, no reproducible solo con la model card.
- No hay soporte documentado para otros dominios de la Arena fuera de Tug of War (los cup bouts los juega el modelo `microduck-tug-cup8-a66-g66-centre`, no este).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r266-6888087d
- Microduck Arena (Hugging Face Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Politicas base citadas (entre otras): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009, https://huggingface.co/alinalabaz/microduck-tug-rating-v49, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/alexhegit/microduck-tug-rocm
- Revisiones de origen: archivo `NOTICE` del repositorio
- Recibo de reproduccion: `x86-replay-receipt.json` del repositorio
