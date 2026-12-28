# jrubiosainz/microduck-sock-heist-relay99-remix-15c20ad8

## Resumen

`microduck-sock-heist-relay99-remix` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` en el marco de Microduck Arena, concretamente para la prueba de 6 m denominada Sock Heist. No es un modelo de lenguaje ni un controlador para robots reales: es un artefacto de inferencia en formato ONNX que reproduce acciones grabadas sobre los cinco puntos de partida oficiales del evento y que, según la propia model card, no constituye un caminante general.

El modelo es un *merge* de seis políticas previas (propias y de terceros: `sock-heist-relay67-remix-df34c2b3`, `sockrates-v17-remix-4466`, `sock-heist-relay85-remix-aa66ea62`, `sock-heist-relay81-remix-753866ce`, `sock-heist-relay75-remix-75037cfc` y `rosscomp-sprint-get-your-own-policy`). Su aportación original es la segunda pierna del seed 3, resuelta con una política entrenada mediante refuerzo (PPO) en una copia exacta del simulador de la Arena. El resultado declarado es un tiempo medio de 4,446 s (medido dos veces en Linux x86_64 con el runner 5).

Su relevancia es acotada pero clara para quien siga la Microduck Arena: ilustra cómo una búsqueda automática sobre políticas existentes, combinada con RL ligero sobre un tramo concreto, puede mejorar una marca en una prueba puntual. No dispone de documentación sobre arquitectura interna, parámetros ni ventana de contexto, por lo que la ficha refleja únicamente lo verificable en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplicable (modelo de robótica; no procesa lenguaje) |
| Licencia | no disponible (los orígenes no declaran licencia; el autor indica que no se relicencia nada) |
| Formato de pesos | ONNX (inferencia vía ONNX Runtime 1.24.4) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| SHA-256 de la política | `15c20ad8aaf7b350b45dfaa7ec7b16dbae9b5198a300349c7ede851df81f2075` |
| Fecha de creacion | 2026-12-28 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (capas, tipo de política, entradas de observación o salidas de acción). Lo que sí documenta es el proceso de construcción: el artefacto es un *merge* de seis políticas previas y, para el segundo tramo del seed 3, una política propia entrenada con PPO en una réplica exacta del simulador de Microduck Arena. El entrenamiento partió de la red que `dafrost22` incluye en `rosscomp-sprint-get-your-own-policy` (cuya card invita a continuar el entrenamiento), se optimizó después para velocidad en la prueba Sprint de 2 m y finalmente se ajustó para este evento, desde el círculo de luz roja hasta la meta.

El resto de tramos reutiliza políticas ya publicadas sin cambios: relay67 (seed 1), sockrates-v17 (seed 2), relay85 con pequeños ajustes de búsqueda en la primera pierna del seed 3 (seed 3), relay81 (seed 4) y relay75 (seed 5). La idea de búsqueda por vecino más cercano (*nearest-row lookup*) se atribuye a `a1rb4Ck/microduck-heist`. No se detallan tamaños de lote, número de pasos de entrenamiento, hiperparámetros ni composición de datos más allá de la propia simulación.

Los tiempos declarados son:

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,280 | `jrubiosainz/sock-heist-relay67-remix-df34c2b3` (sin cambios) |
| 2 | 4,765 | `DenRakEiw/sockrates-v17-remix-4466` (sin cambios) |
| 3 | 4,285 | Primera pierna: `relay85-remix-aa66ea62` con pequeños cambios; segunda pierna: política propia con PPO (50 ms mejor que la referencia de 4,335 s) |
| 4 | 4,435 | `jrubiosainz/sock-heist-relay81-remix-753866ce` (sin cambios) |
| 5 | 4,465 | `jrubiosainz/sock-heist-relay75-remix-75037cfc` (sin cambios) |

Media declarada: **4,446 s**, medida dos veces en Linux x86_64 con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con los mismos tiempos y trazas; la evidencia está en `x86-replay-receipt.json`.

## Capacidades

- Replay determinista de acciones grabadas sobre los cinco puntos de partida oficiales de la prueba Sock Heist (6 m).
- Ejecución de una política entrenada con PPO para el segundo tramo del seed 3, desde el círculo de luz roja hasta la meta.
- Inferencia mediante ONNX Runtime sobre el simulador MuJoCo de la Arena (runner 5).
- Búsqueda por vecino más cercano sobre las acciones registradas, según el enfoque heredado de `a1rb4Ck/microduck-heist`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un caminante general: la propia card advierte de que solo funciona sobre los arranques oficiales.

## Casos de uso

- Evaluación de referencias en Microduck Arena: sirve como punto de comparación documentado (media de 4,446 s con traza y recibo de replay verificables) para nuevos intentos en Sock Heist.
- Reproducción de resultados competitivos: con el runner 5, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64 se obtienen los mismos tiempos y trazados que declara la card, lo que permite validar pipelines de evaluación.
- Arranque para experimentos de RL: la política PPO del seed 3 puede usarse como inicialización para seguir optimizando el tramo de 2 m Sprint o el recorrido completo del evento.
- Estudio de métodos de *merging* y búsqueda hiperparamétrica en robótica simulada: el artefacto documenta explícitamente qué tramo proviene de qué política base, lo que facilita analizar el efecto de la combinación.
- Banco de pruebas de integración ONNX/MuJoCo: permite comprobar la compatibilidad entre versiones concretas (ONNX Runtime 1.24.4, numpy 2.4.1, MuJoCo 3.10.0) antes de llevarlas a otros despliegues.
- Docencia y divulgación sobre RL aplicado a locomoción simulada: el caso muestra un ciclo completo (política base → PPO → ajuste de velocidad → integrar en un *merge*), con créditos y procedencia trazables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no pertenece a esa categoría. La única métrica disponible es el tiempo de finalización en la prueba Sock Heist:

| Seed | Tiempo (s) | Referencia previa (s) | Mejora |
|---|---:|---:|---:|
| 1 | 4,280 | no aplica (sin cambios) | — |
| 2 | 4,765 | no aplica (sin cambios) | — |
| 3 | 4,285 | 4,335 (`relay85-remix-aa66ea62` en el segundo tramo) | 0,050 s (50 ms) |
| 4 | 4,435 | no aplica (sin cambios) | — |
| 5 | 4,465 | no aplica (sin cambios) | — |
| **Media** | **4,446** | — | — |

Medición realizada dos veces con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) en Linux x86_64, misma traza en ambas ejecuciones.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según los metadatos y la inferencia es ONNX, por lo que previsiblemente cabe en cualquier CPU o GPU actual, pero la card no publica requisitos.
- GPU recomendadas: no disponibles. La medición oficial se hizo en Linux x86_64 con ONNX Runtime 1.24.4; no se menciona aceleración por GPU.
- Compatibilidad con GPU de consumo: no documentada; por tamaño y por el uso de ONNX Runtime es esperable que funcione en CPU, pero no hay confirmación oficial.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre el simulador MuJoCo 3.10.0 con numpy 2.4.1, empleando el runner 5 de la Microduck Arena. No se citan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y *throughput*: no disponibles; solo se reportan los tiempos de finalización de la prueba (4,446 s de media) y el recibo `x86-replay-receipt.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Sock Heist / Sprint | Licencia | Disponibilidad |
|---|---|---|---|---|
| `micRODUCK-sock-heist-relay99-remix-15c20ad8` (este) | Política ONNX para Sock Heist 6 m | Media 4,446 s en 5 seeds | no disponible | Hugging Face (`jrubiosainz`) |
| `jrubiosainz/sock-heist-relay85-remix-aa66ea62` | Política ONNX, entrada previa | 4,335 s en el tramo donde se compara (segundo tramo del seed 3) | no disponible | Hugging Face |
| `DenRakEiw/microduck-sockrates-v17-remix-4466` | Política ONNX | 4,765 s en seed 2 (sin cambios en este *merge*) | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política ONNX para Sprint 2 m; red base del entrenamiento PPO | No comparable directamente (otra prueba) | no disponible | Hugging Face |

No hay más datos públicos en la información disponible para comparar parámetros, contexto o rendimiento en otras pruebas.

## Limitaciones y advertencias

- Solo simulación: la card indica explícitamente que no es un controlador para un robot real.
- No es un caminante general: reproduce acciones grabadas sobre los cinco arranques oficiales; fuera de esos casos no hay garantías de funcionamiento.
- Sin arquitectura documentada: no se informan parámetros, capas, entradas de observación ni salidas de acción, lo que dificulta la auditoría técnica.
- Licencias sin declarar: los modelos de origen no especifican licencia y el autor indica que no relicencia nada. El uso comercial queda en zona gris; cualquier autor que se oponga puede abrir una discusión en la página del modelo.
- Créditos y procedencia: la mayor parte del trabajo pertenece a `jrubiosainz`, `DenRakEiw`, `dafrost22` y a los autores listados en `CREDITS`, según la propia card. La idea de búsqueda por vecino más cercano se atribuye a `a1rb4Ck/microduck-heist`.
- Reproducibilidad dependiente del entorno: los resultados se validaron solo con runner 5, numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64; otros entornos podrían no dar los mismos tiempos.
- Sin datos de sesgo, alucinación o idioma: no aplican conceptos de modelos generativos, pero tampoco se documenta robustez frente a variaciones de la semilla o del simulador.
- Repositorio de tamaño 0,0 GB en los metadatos: conviene verificar la descarga real antes de integrarlo en un pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay99-remix-15c20ad8
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v17-remix-4466
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay85-remix-aa66ea62
- Modelo base 4: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay81-remix-753866ce
- Modelo base 5: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay75-remix-75037cfc
- Modelo base 6: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Referencia del enfoque de búsqueda por vecino más cercano: https://huggingface.co/a1rb4Ck/microduck-heist
- Evidencia de replay: `x86-replay-receipt.json` en el repositorio del modelo
- Otros ficheros citados en la card: `CREDITS`, `NOTICE`
