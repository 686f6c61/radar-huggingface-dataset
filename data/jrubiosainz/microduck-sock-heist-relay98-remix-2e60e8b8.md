# jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8

## Resumen
microduck-sock-heist-relay98-remix es una política robótica orientada a simulación, publicada por el usuario jrubiosainz en Hugging Face dentro del ecosistema Microduck Arena. Se trata de un controlador entrenado específicamente para el evento "6 m Sock Heist" y distribuido en formato ONNX, con librería `microduck` y pipeline `robotics`. Su relevancia radica en que combina trayectorias heredadas de varios modelos base con una política propia entrenada mediante aprendizaje por refuerzo (PPO) en una copia exacta del simulador.

El modelo no es un modelo de lenguaje ni un controlador para un robot físico: la model card indica explícitamente que es solo simulación, que reproduce acciones grabadas sobre cinco arranques oficiales y que no es un caminante general. Los datos disponibles no incluyen arquitectura, número de parámetros, longitud de contexto ni idiomas, por lo que la ficha se limita a los datos verificables.

El resultado publicado es un tiempo medio de 4.380 s sobre los cinco seeds evaluados, medido con el runner 5 de la Arena sobre Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4). La política se identifica con el SHA-256 `2e60e8b8fa0500becefa64045b4e72b58d941e8de101fc5c5d984dfda346858c`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal serializada en ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (las fuentes declaran que no se re-licencia el trabajo ajeno) |
| Formato de pesos | ONNX |

Metadata adicional: `library_name: microduck`, `pipeline_tag: robotics`, base models declarados con `base_model_relation: merge` (DenRakEiw/microduck-sockrates-v17-remix-4466, dafrost22/microduck-rosscomp-sprint-get-your-own-policy y cuatro variantes sock-heist-relay de jrubiosainz). Tamaño del repositorio: 0.0 GB. Descargas: 0. Likes: 0.

## Arquitectura y entrenamiento
No se dispone de detalles de arquitectura interna (capas, dimensiones, función de activación ni tipo de red). La model card describe únicamente el proceso de construcción: el modelo es un merge (`base_model_relation: merge`) de seis modelos base más una política propia entrenada con refuerzo por política proximal (PPO) en una copia exacta del simulador de la Arena.

El entrenamiento propio se realizó en tres fases según la model card: primero el agente aprendió a caminar a partir de la red que dafrost22 incluye en `rosscomp-sprint-get-your-own-policy`, después se optimizó la velocidad en el Sprint de 2 m y finalmente se entrenó para el evento Sock Heist, desde el círculo de luz roja hasta la meta. La model card menciona que la idea de búsqueda por vecino más cercano (`nearest-row lookup`) sigue el enfoque de `a1rb4Ck/microduck-heist`. No se especifican número de tokens, composición de dataset, ni si hubo RLHF o DPO; se trata de un contexto de control robótico, no de texto.

## Capacidades
- Control de política en simulación para el evento Microduck Arena 6 m Sock Heist.
- Reproducción determinista de acciones grabadas sobre los cinco arranques oficiales (seeds 1 a 5).
- Ejecución de la primera pierna (first leg) mediante las políticas base y la segunda pierna mediante la política propia entrenada con PPO.
- Inferencia en ONNX Runtime (versión 1.24.4 citada en la model card) bajo el runner 5 de la Arena.
- No es un caminante general: la model card advierte que el modelo no generaliza más allá de los arranques oficiales.
- No es un controlador para robot real.
- No se declaran capacidades de lenguaje, visión, tool calling, agentes ni multilingüismo.

## Casos de uso
- Evaluación comparativa dentro de Microduck Arena: el modelo sirve para medir mejoras de velocidad frente a las políticas base, con un tiempo medio registrado de 4.380 s.
- Investigación en aprendizaje por refuerzo continuo: la model card invita a continuar el entrenamiento desde la política de dafrost22, por lo que este modelo puede usarse como punto de partida para nuevas iteraciones de PPO.
- Reproducción de experimentos: el repositorio incluye `x86-replay-receipt.json` y un SHA-256 de la política, lo que permite verificar reproducibilidad sobre Linux x86_64 con numpy, MuJoCo y ONNX Runtime en versiones fijadas.
- Ensayos de simulación a simulación (sim-to-sim): integrar la política ONNX en un pipeline de MuJoCo para validar el comportamiento del controlador en un entorno controlado antes de cualquier trabajo ulterior.
- Benchmarking de infraestructura de inferencia: al ser un ONNX pequeño, puede usarse para medir latencia del runner 5 de la Arena con distintas versiones de MuJoCo u ONNX Runtime.
- Docencia y prototipado en robótica: serviría como ejemplo práctico de merge de políticas y de entrenamiento PPO sobre un simulador de una competición.

Ninguno de estos casos implica uso sobre hardware físico: la model card prohíbe explícitamente su uso como controlador de robot real.

## Benchmarks y rendimiento
Los únicos datos disponibles son los tiempos por seed publicados en la model card, medidos dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4):

| Seed | Tiempo (s) | Origen de la primera pierna | Comparación con el modelo base |
|---|---:|---|---|
| 1 | 4.215 | jrubiosainz/sock-heist-relay67-remix-df34c2b3 | 65 ms más rápido que 4.280 s |
| 2 | 4.680 | DenRakEiw/sockrates-v17-remix-4466 | 85 ms más rápido que 4.765 s |
| 3 | 4.285 | jrubiosainz/sock-heist-relay85-remix-aa66ea62 | 50 ms más rápido que 4.335 s |
| 4 | 4.345 | jrubiosainz/sock-heist-relay81-remix-753866ce | 90 ms más rápido que 4.435 s |
| 5 | 4.375 | jrubiosainz/sock-heist-relay75-remix-75037cfc | 90 ms más rápido que 4.465 s |

Media: 4.380 s. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es 0.0 GB y no se indica el tamaño real de los pesos ONNX.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, ejecutado mediante el runner 5 de la Arena sobre Linux x86_64. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica en ONNX).
- Latencia y throughput: no se reportan; la model card solo indica que el resultado se midió dos veces con los mismos tiempos y traza.

## Comparativa con modelos similares
La model card cita varios modelos relacionados dentro del mismo ecosistema Microduck Arena. Los datos cuantitativos solo están disponibles como tiempo de referencia en el evento:

| Modelo | Rol en la comparativa | Tiempo de referencia (s) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| microduck-sock-heist-relay98-remix (este) | Entrada propia con política PPO para la segunda pierna | 4.380 (media) | no disponible | Hugging Face, ONNX |
| jrubiosainz/sock-heist-relay67-remix-df34c2b3 | Modelo base (seed 1) | 4.280 | no disponible | Hugging Face |
| DenRakEiw/microduck-sockrates-v17-remix-4466 | Modelo base (seed 2) | 4.765 | no disponible | Hugging Face |
| jrubiosainz/sock-heist-relay85-remix-aa66ea62 | Modelo base (seed 3) | 4.335 | no disponible | Hugging Face |
| jrubiosainz/sock-heist-relay81-remix-753866ce | Modelo base (seed 4) | 4.435 | no disponible | Hugging Face |
| jrubiosainz/sock-heist-relay75-remix-75037cfc | Modelo base (seed 5) | 4.465 | no disponible | Hugging Face |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Origen de la red de arranque para PPO | no disponible | no disponible | Hugging Face |

No se dispone de parámetros, contexto ni resultados de benchmarks comparables más allá de los tiempos de la Arena.

## Limitaciones y advertencias
- El modelo es exclusivamente de simulación; la model card lo declara explícitamente no apto como controlador de robot real.
- No es un caminante general: reproduce acciones sobre los cinco arranques oficiales y no generaliza fuera de ese conjunto.
- Sesgos conocidos: no se documentan. Al ser un modelo de simulación, el sesgo relevante es el posible sobreajuste a las condiciones del simulador y a los cinco iniciales.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de reproducir exactamente la traza entrenada en vez de resolver el evento en condiciones distintas.
- Licencias: las fuentes declaran no tener licencia y la model card indica que no se re-licencia el trabajo ajeno ni se pidió permiso previo a los autores originales. El uso comercial queda, por tanto, indeterminado.
- La model card pide que cualquier autor que se oponga abra una discusión en el repositorio.
- La dependencia de versiones muy concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) puede afectar a la reproducibilidad exacta de los tiempos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix
- Modelo base DenRakEiw: https://huggingface.co/DenRakEiw/microduck-sockrates-v17-remix-4466
- Modelo base dafrost22: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Modelo base jrubiosainz (relay67): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3
- Modelo base jrubiosainz (relay75): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay75-remix-75037cfc
- Modelo base jrubiosainz (relay81): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay81-remix-753866ce
- Modelo base jrubiosainz (relay85): https://huggingface.co/jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62
- Referencia de idea de búsqueda por vecino más cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card (no enlazados directamente): `x86-replay-receipt.json`, `CREDITS`, `NOTICE`
