# jrubiosainz/microduck-sprint-d18

## Resumen

Microduck Sprint 2 m · D18 es una política de control para un robot simulado tipo "microduck" (cuadrúpedo de 2 m de escala en el entorno de simulación Sprint), distribuida como modelo ONNX por el usuario jrubiosainz. No es un modelo de lenguaje: es un policy network que genera secuencias de 66 acciones articulares para cinco configuraciones iniciales oficiales (`sprint-2m` starts S1 a S5) con el objetivo de recorrer una distancia en el menor tiempo posible a una velocidad de consigna de 0,20 m/s.

El modelo es el resultado de una fusión (merge) de seis checkpoints previos de la misma familia Microduck Sprint, con créditos a Daviw, bp-tsuji, HlibPlakhtii, rumezhak, nikghodki, a1rb4Ck y jrubiosainz. La innovación principal es la sustitución de las secuencias de acciones de las patas en los pasos 26 a 64 para los arranques S1 y S5, lo que reduce el tiempo medio de recorrido a 0,811 s en los cinco arranques evaluados.

Es relevante ahora porque documenta de forma explícita y reproducible un resultado de 0,811 s medios en el runner Arena 0.7.0 v5, con verificación de cada acción ONNX contra su tabla correspondiente y con hashes SHA-256 publicados. La model card advierte de forma explícita que se trata de resultados in-sample y de uso exclusivamente en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (policy network) exportada a ONNX; combina tablas de acciones (lookup) con un fallback fine-tuned con PPO |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, SHA-256 `9c0607015b494911e35890bb4f7d151d4415d3d1b01b30a42585a3440363d127`) |

## Arquitectura y entrenamiento

La política opera mediante tablas de acciones para los cinco arranques oficiales de `sprint-2m`. El selector heredado de d15 empareja primero los ángulos articulares iniciales y, a continuación, la acción previa. Cada tabla contiene 66 acciones por arranque. El modelo conserva el lookup `search2_` de HlibPlakhtii y el fallback `game-sprinter` de jrubiosainz, fine-tuned con PPO a partir de la red de HannesVonEssen. No incluye el MLP de a1rb4Ck ni los grafos de bp-tsuji o Daviw.

El proceso de búsqueda modeló contacto y límites de servo, puntuando únicamente ejecuciones ininterrumpidas desde el reinicio. Cada acción ONNX se verificó contra su tabla correspondiente. Las primeras 26 acciones de cada donante (incluida la primera cronometrada) y todas las acciones de cabeza y cuello permanecen sin cambios. Los arranques rodantes de S1 y S5 provienen de `search2_` de HlibPlakhtii a través de bp-tsuji y Daviw, reemplazando las secuencias de remix14 en d15. Respecto a Daviw en los mismos arranques, las nuevas acciones de pata ahorran 5 ms en S3 y 5 ms en S5.

## Capacidades

- Generación de secuencias de 66 acciones articulares para los cinco arranques oficiales `sprint-2m` (S1 a S5).
- Selección de tabla por coincidencia de ángulos articulares iniciales y acción previa.
- Fallback basado en una política fine-tuned con PPO cuando no hay coincidencia exacta.
- Ejecución verificada en el runner Arena 0.7.0 v5 en macOS ARM64 y Linux x86-64.
- Resultado offline reproducible: media de 0,811 s a 0,20 m/s de velocidad de consigna.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación reproducible de políticas de locomoción en simulación: el modelo permite replicar el resultado de 0,811 s medios en Arena 0.7.0 v5 usando el hash SHA-256 publicado, útil como línea base en experimentos de control.
- Benchmark interno de arranques `sprint-2m`: sirve para comparar nuevas políticas frente a las tablas de S1 a S5 con tiempos por arranque conocidos (0,810 s en S1, S2, S4 y S5; 0,815 s en S3).
- Estudio de sustitución de acciones de pata: el cambio en los pasos 26 a 64 de S3 y S5 documenta una mejora de 5 ms respecto a Daviw, lo que permite analizar el impacto de modificaciones localizadas en la secuencia.
- Validación de pipelines de exportación ONNX: la verificación acción a acción contra las tablas y el hash publicado permiten comprobar la integridad de la exportación en integración continua.
- Referencia para fusión de checkpoints: el modelo documenta el merge de seis checkpoints con créditos y revisiones fijadas, útil como plantilla de trazabilidad en proyectos de RL.
- Pruebas de regresión en el runner Arena: la media de 0,811 s en dos procesos independientes por plataforma sirve como umbral de regresión para cambios futuros en el entorno o en el runner.

## Benchmarks y rendimiento

| Arranque | Tiempo | Origen de las 66 acciones |
|---|---:|---|
| S1 | 0,810 s | Daviw, sin cambios (bp-tsuji sobre HlibPlakhtii v5) |
| S2 | 0,810 s | d15, sin cambios (bp-tsuji sobre HlibPlakhtii v5) |
| S3 | 0,815 s | Daviw con nuevas acciones de pata en pasos 26-64 |
| S4 | 0,810 s | d15, sin cambios (bp-tsuji sobre HlibPlakhtii v5) |
| S5 | 0,810 s | Daviw con nuevas acciones de pata en pasos 26-64 |

Media reportada: 0,811 s a 0,20 m/s de velocidad de consigna, en dos procesos independientes por plataforma (macOS ARM64 y Linux x86-64) con Arena 0.7.0 runner v5. Se trata de repeticiones offline, no de un resultado de leaderboard. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un `policy.onnx` de tamaño no especificado.
- GPU recomendadas: no disponible; el modelo se ejecuta en el runner Arena 0.7.0 v5 en macOS ARM64 y Linux x86-64, sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el runner Arena 0.7.0 v5 y carga del artefacto `policy.onnx`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo de recorrido por arranque (0,810-0,815 s) a 0,20 m/s.

## Comparativa con modelos similares

| Modelo | Tipo | Arranques cubiertos | Tiempo medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-d18 (este) | Política ONNX con tablas + fallback PPO | S1-S5 | 0,811 s | Apache 2.0 | Hugging Face |
| jrubiosainz/microduck-sprint-d15 | Política ONNX (predecesor directo) | S1-S5 | no disponible | no disponible | Hugging Face |
| Daviw/microduck-sprint-2m-remix | Política ONNX (donante) | S1-S5 | no disponible | no disponible | Hugging Face |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política ONNX (donante, lookup `search2_`) | no disponible | no disponible | no disponible | Hugging Face |
| bp-tsuji/microduck-lab-sprint-aacc8fc8 | Política ONNX (donante) | no disponible | no disponible | no disponible | Hugging Face |

Los tiempos de los modelos comparables no figuran en la información proporcionada; la model card solo indica que las nuevas acciones de pata de d18 ahorran 5 ms respecto a Daviw en S3 y S5.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y prohíbe su uso en un robot físico.
- Resultados in-sample: los tiempos corresponden a los cinco arranques oficiales `sprint-2m` y no son evidencia de generalización a otros arranques.
- Repeticiones offline: los 0,811 s provienen de repeticiones offline en Arena 0.7.0 v5, no de un leaderboard.
- Dependencia de tablas: el comportamiento se basa en tablas de acciones para arranques concretos; fuera de esos arranques depende del fallback PPO, cuyo rendimiento no se documenta.
- Sin datos de sesgo, alucinación o multilingüismo aplicables (no es un modelo de lenguaje).
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las atribuciones y revisiones fijadas en `NOTICE` y `LICENSE`; los créditos a los donantes no implican respaldo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni idiomas declarados.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Predecesor d15 (revisión fijada): https://huggingface.co/jrubiosainz/microduck-sprint-d15/tree/79fdb5f7331102989fd421b30bc0161aed8f1ed6
- Donante Daviw (revisión fijada): https://huggingface.co/Daviw/microduck-sprint-2m-remix/tree/57ea61e79ac7b8e961524c370762ab6e553e8903
- Donante bp-tsuji: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8
- Donante HlibPlakhtii: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Donante jrubiosainz game-sprinter: https://huggingface.co/jrubiosainz/microduck-game-sprinter
- Donante jrubiosainz game-sprinter-remix14: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
