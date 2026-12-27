# jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3

## Resumen

MicroDuck Sock Heist Relay67 Remix (identificador `jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3`) es una política de control para robótica simulación entrenada específicamente para la tarea "Sock Heist" de la competición Microduck Arena, con una ventana de 6 metros. Lo publica el usuario jrubiosainz el 27 de diciembre de 2026 como una entrada de tipo *remix* que fusiona y ajusta políticas anteriores.

El modelo no es un modelo de lenguaje ni un controlador para robots reales: es una política que reproduce acciones grabadas sobre los cinco arranques oficiales del entorno de simulación. La política se distribuye en formato ONNX y se ejecuta con la librería `microduck` bajo el pipeline `robotics`.

Su relevancia radica en que documenta de forma transparente el linaje de cada resultado (políticas de jrubiosainz y DenRakEiw) y mejora el mejor tiempo conocido de 4.285 s a 4.280 s mediante búsqueda propia sobre el arranque 1, con una media de 4.469 s medida dos veces en Linux x86_64 con el runner 5 de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para simulación (fichero ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (las fuentes declaran no tener licencia) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red (capas, dimensiones, tipo de entrada/salida). El autor describe el enfoque como una búsqueda/ajuste propio sobre políticas de *remix* previas y menciona que la idea de búsqueda por vecino más cercano (*nearest-row lookup*) sigue a `a1rb4Ck/microduck-heist`. No se indica el número de tokens, datos de entrenamiento, ni si hubo refuerzo o ajuste por preferencias, porque no aplica a este tipo de política.

El modelo parte de tres políticas base congeladas a revisiones concretas: `jrubiosainz/microduck-sock-heist-relay61-remix-e2847359`, `DenRakEiw/microduck-sockrates-v16-4473` y `jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a`. El fichero `NOTICE` fija cada fuente a su revisión exacta y el hash SHA-256 de la política es `df34c2b3251ecbf7d50965f8b6f4eb3a0628676f2d38968116f675f4c353eb33`.

## Capacidades

- Ejecución de una política de control en el entorno de simulación Microduck Arena, tarea "Sock Heist" a 6 metros.
- Reproducción de acciones grabadas sobre los cinco arranques oficiales de la competición.
- Mejora de tiempo sobre el mejor resultado previo en uno de los arranques (4.280 s frente a 4.285 s en el arranque 1).
- No soporta *tool calling*, razonamiento multi-paso, agentes ni capacidades multilingües.
- No es un modelo multimodal ni tiene modo de razonamiento (*thinking*).

## Casos de uso

- Competiciones de referencia en simulación: el modelo sirve como entrada reproducible para Microduck Arena 6 m Sock Heist, comparando tiempos en los cinco arranques oficiales (media 4.469 s).
- Análisis de linaje de políticas: los metadatos (`base_model_relation: merge`, `NOTICE`) permiten trazar qué parte de cada resultado proviene de qué política fuente.
- Experimentación de búsqueda sobre trayectorias: el autor indica que el arranque 1 se optimizó 5 ms mediante búsqueda propia, útil como caso de estudio de ajuste de políticas.
- Validación de entornos de ejecución: el fichero `x86-replay-receipt.json` permite verificar consistencia (mismos tiempos y traza) entre ejecuciones en Linux x86_64.
- Investigación sobre métodos de vecino más cercano en control: la política sigue la idea de *nearest-row lookup* de `a1rb4Ck/microduck-heist`, útil como artefacto de comparación.
- Educación y divulgación sobre fusiones de modelos/remixes: documenta cómo combinar varios modelos base y reportar créditos y licencias de forma explícita.

## Benchmarks y rendimiento

| Arranque (seed) | Tiempo (s) | Origen del resultado |
|---|---:|---|
| 1 | 4.280 | `sock-heist-relay61-remix-e2847359` (4.285 s); mejora de 5 ms por búsqueda propia |
| 2 | 4.775 | `sock-heist-relay61-remix-e2847359`, sin cambios |
| 3 | 4.370 | `DenRakEiw/sockrates-v16-4473`, sin cambios |
| 4 | 4.450 | `sock-heist-relay10-remix-5a91b38a`, sin cambios |
| 5 | 4.470 | `sock-heist-relay61-remix-e2847359`, sin cambios |
| Media | 4.469 | medida dos veces en Linux x86_64 |

Evaluación con el runner 5 de la Arena: numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete se distribuye como fichero ONNX y no se indica el tamaño del modelo.
- GPU recomendadas: no disponibles; el autor reporta mediciones en Linux x86_64 sin especificar aceleración por GPU.
- Cabe en GPU de consumo: no se puede confirmar con los datos proporcionados.
- Opciones de despliegue: ONNX Runtime 1.24.4 (utilizado en las mediciones), con el runner 5 de Microduck Arena y la librería `microduck`.
- Latencia y throughput estimados: no disponibles; solo se reportan tiempos de tarea (media 4.469 s por episodio en los cinco arranques).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio publicada | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sock-heist-relay67-remix-df34c2b3 | Política ONNX para Sock Heist | 4.469 s | no disponible | Repo Hugging Face, 0 descargas |
| microduck-sock-heist-relay61-remix-e2847359 | Política base previa de jrubiosainz | 4.285 s en seed 1 | no disponible | Repo Hugging Face |
| DenRakEiw/microduck-sockrates-v16-4473 | Política base | 4.370 s en seed 3 | no disponible | Repo Hugging Face |
| microduck-sock-heist-relay10-remix-5a91b38a | Política base previa de jrubiosainz | 4.450 s en seed 4 | no disponible | Repo Hugging Face |
| a1rb4Ck/microduck-heist | Idea de vecino más cercano | no disponible | no disponible | Repo Hugging Face |

## Limitaciones y advertencias

- Solo simulación: no es un controlador para robot real ni un caminante general.
- Reproduce acciones sobre los cinco arranques oficiales; no se garantiza generalización fuera de ellos.
- Licencia no disponible: los modelos fuente tampoco declaran licencia y el autor indica que no se relicencia su trabajo ni se pidió permiso a los autores previos, conforme a los Términos de Servicio de Hugging Face.
- Uso comercial: no se puede asegurar la legalidad sin aclaración de los autores originales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica; el modelo no genera texto.
- Contexto e idioma: no aplican; es una política de control.
- Caveat para producción: el repositorio tiene 0.0 GB reportados y 0 descargas, lo que sugiere que el paquete puede no estar completo o publicado hace muy poco (creado y actualizado el 27 de diciembre de 2026).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay67-remix-df34c2b3
- Modelo base 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay61-remix-e2847359
- Modelo base 2: https://huggingface.co/DenRakEiw/microduck-sockrates-v16-4473
- Modelo base 3: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay10-remix-5a91b38a
- Referencia metodológica: https://huggingface.co/a1rb4Ck/microduck-heist
