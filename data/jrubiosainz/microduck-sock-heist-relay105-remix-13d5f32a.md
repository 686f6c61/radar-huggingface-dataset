# jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a

## Resumen

`sock-heist-relay105-remix` es una política de control para robots simulados publicada por el usuario de Hugging Face jrubiosainz dentro del ecosistema Microduck Arena. Concretamente, es una entrada para la prueba "6 m Sock Heist" de dicha arena: no es un controlador para un robot real, sino una política entrenada en simulación que replica acciones grabadas sobre los cinco puntos de inicio oficiales y que no funciona como caminante general.

El modelo se construye como un "merge" o remezcla de tres políticas previas: `microduck-sock-heist-relay98-remix-2e60e8b8` (del propio autor), `microduck-sockrates-v20-remix-4373` (de DenRakEiw) y `microduck-rosscomp-sprint-get-your-own-policy` (de dafrost22). Sobre esa base, el autor añade trabajo propio: la segunda etapa del seed 4 la ejecuta una política entrenada con refuerzo (PPO) en una copia exacta del simulador de la Arena, partiendo de la red de dafrost22 y optimizándola primero en velocidad (2 m Sprint) y después en este evento.

Su relevancia reside en que documenta de forma trazable el origen de cada resultado (tiempo y procedencia por seed) y sirve como ejemplo de construcción colaborativa de políticas de locomoción simulada. El rendimiento declarado es un tiempo medio de 4.373 s sobre los cinco arranques oficiales, medido en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (formato ONNX); arquitectura interna no detallada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en formato ONNX) |
| Idiomas soportados | No disponible (política de control, no procesa lenguaje) |
| Licencia | No disponible (el autor declara que las fuentes no tienen licencia y no se relicencia) |
| Formato de pesos | ONNX (librería `microduck`, pipeline `robotics`) |

## Arquitectura y entrenamiento

Se trata de una política de locomoción para simulación física que se distribuye en formato ONNX. La card no detalla la arquitectura interna de la red (capas, tamaño, entradas y salidas), por lo que este dato debe considerarse no disponible. El modelo combina, mediante remezcla, pesos de tres políticas preexistentes, y añade una etapa entrenada específicamente por el autor.

El entrenamiento de la parte propia se realizó con aprendizaje por refuerzo (PPO) en una copia exacta del simulador de la Arena. El proceso partió de la red incluida por dafrost22 en `rosscomp-sprint-get-your-own-policy`, se optimizó primero para velocidad en la prueba de 2 m Sprint y posteriormente para este evento, desde el círculo de luz roja hasta la meta. El resultado es una mejora de 10 ms en la segunda etapa del seed 4 (de 4.345 s a 4.335 s) respecto a la ejecución anterior.

## Capacidades

- Ejecución de una política de locomoción simulada sobre los cinco puntos de inicio oficiales de la prueba 6 m Sock Heist.
- Replica de acciones grabadas en el entorno de MuJoCo incluido en el runner de la Arena.
- Inferencia en ONNX Runtime mediante la librería `microduck`.
- Integración con el runner 5 de la Arena en Linux x86_64.
- Trazabilidad documental por seed: cada tiempo indica la fuente (política previa o entrenamiento propio).
- No soporta tool calling, agentes, razonamiento multilingüe ni capacidades de lenguaje; no es un modelo de texto ni multimodal.

## Casos de uso

- Competición en Microduck Arena: la política se usa directamente como entrada de la prueba 6 m Sock Heist, ejecutándose con el runner oficial de la arena.
- Reproducción de resultados en investigación: el repositorio incluye un `x86-replay-receipt.json` con huella SHA-256 de la política (`13d5f32a...`) y tiempos medidos dos veces, lo que permite verificar la reproducibilidad de un experimento de RL.
- Punto de partida para nuevas remezclas: al ser un merge público con créditos detallados, otros autores pueden continuar el entrenamiento o combinar pesos con sus propias políticas.
- Estudio de optimización de velocidad en PPO: la mejora concreta de 10 ms en una etapa documentada sirve como caso de estudio de cómo un ajuste de RL impacta en una métrica de sprint.
- Análisis de arquitecturas de seed y generalización: permite comparar cómo se comporta una política ajustada para este evento frente a las políticas base de las que deriva.
- Evaluación de infraestructura de simulación: el uso de MuJoCo 3.10.0 y ONNX Runtime 1.24.4 con el runner 5 sirve para validar pipelines de inferencia de políticas en entornos controlados.
- Benchmarking interno de la librería `microduck`: como entrada etiquetada del ecosistema, ayuda a testear el cargador ONNX y la interfaz de la librería.

## Benchmarks y rendimiento

Resultados oficiales por seed (tiempo en segundos), según la card:

| Seed | Tiempo (s) | Procedencia |
|---|---:|---|
| 1 | 4.215 | `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` (sin cambios) |
| 2 | 4.670 | `DenRakEiw/microduck-sockrates-v20-remix-4373` (mismo tiempo, cambios pequeños) |
| 3 | 4.275 | `DenRakEiw/microduck-sockrates-v20-remix-4373` (mismo tiempo, cambios pequeños) |
| 4 | 4.335 | Primera etapa: `relay98-remix`; segunda etapa: política propia (-10 ms) |
| 5 | 4.370 | `DenRakEiw/microduck-sockrates-v20-remix-4373` (mismo tiempo, cambios pequeños) |
| Media | 4.373 | Medida dos veces en Linux x86_64, runner 5 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K, etc.) porque no aplica a este tipo de modelo. Tampoco se ofrecen comparativas numéricas con otras políticas fuera de las propias fuentes citadas.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño y ejecutable en CPU; no se detalla la inferencia exacta).
- GPU recomendadas: no disponible. Al ser una política ONNX de simulación, es probable que funcione en CPU, pero la card no especifica GPU.
- Cabeza en GPU consumer: no se indica; por el tamaño mínimo del repo (0.0 GB) y el uso de ONNX Runtime, es plausible ejecutar en CPU, aunque no está confirmado en la información.
- Opciones de despliegue: ONNX Runtime 1.24.4, MuJoCo 3.10.0 y el runner 5 de la Arena (numpy 2.4.1), en Linux x86_64.
- Latencia y throughput: no disponibles en términos de tokens/s; el único dato temporal es el tiempo por episodio (media de 4.373 s por seed).

## Comparativa con modelos similares

| Modelo | Relación | Tiempo / características | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` | Política base (seed 1 y primera etapa de seed 4) | Seed 1: 4.215 s | No declarada | Pública en HF |
| `DenRakEiw/microduck-sockrates-v20-remix-4373` | Política base (seeds 2, 3 y 5) | 4.670 s, 4.275 s, 4.370 s | No declarada | Pública en HF |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Fuente del entrenamiento propio (PPO) | No se indica tiempo propio en esta card | No declarada | Pública en HF |
| `a1rb4Ck/microduck-heist` | Idea de referencia (búsqueda por filas más cercanas) | No disponible | No declarada | Pública en HF (citada) |

La comparativa directa de rendimiento entre estas políticas no está completa en la información disponible; solo se ofrecen los tiempos de cada seed de la política evaluada.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la card advierte explícitamente que no es un controlador para un robot real.
- No es un caminante general: replica acciones sobre los cinco inicios oficiales y no generaliza a otros escenarios.
- Licencias: las fuentes no declaran licencia y el autor indica que no se relicencia ninguna obra; el uso comercial queda sin garantías y sujeto a los términos de Hugging Face.
- Créditos incompletos: el autor reconoce no haber consultado previamente a los autores de las fuentes y pide que abran una discusión si hay objeciones.
- Sesgos y alucinación: no aplica en el sentido habitual de un modelo de lenguaje, pero sí existe el riesgo de sobreajuste a los entornos concretos de la Arena.
- Limitaciones de contexto o idioma: no aplicables (no es un modelo de texto).
- Resultado dependiente de la configuración: los tiempos se midieron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y el runner 5, por lo que cambios de entorno pueden alterar la reproducibilidad.
- Huella de política fijada: debe verificarse el SHA-256 `13d5f32a4c939b065905a18dd322e9dab6f1d4d113a110d57f6d6c41693dd459` antes de cualquier comparación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay105-remix-13d5f32a
- Política base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8
- Política base: https://huggingface.co/DenRakEiw/microduck-sockrates-v20-remix-4373
- Política base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia citada: https://huggingface.co/a1rb4Ck/microduck-heist
- Artefactos del repo: `x86-replay-receipt.json`, `NOTICE`, `CREDITS` (en el propio repositorio de Hugging Face)
