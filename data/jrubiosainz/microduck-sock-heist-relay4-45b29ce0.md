# jrubiosainz/microduck-sock-heist-relay4-45b29ce0

## Resumen

`jrubiosainz/microduck-sock-heist-relay4-45b29ce0` es una política de control para robótica simulada, etiquetada como entrada para la Microduck Arena en la tarea "6 m Sock Heist". Lo publica el usuario jrubiosainz y no es un modelo fundacional de lenguaje: se trata de un artefacto de policy con formato ONNX (librería `microduck`, pipeline `robotics`) que reproduce acciones grabadas sobre los cinco arranques oficiales de la arena. Su objetivo es recorrer una distancia de 6 metros (recogida de calcetines) en el menor tiempo posible dentro de la simulación.

Es un remix derivado por merge de dos modelos base: `DenRakEiw/microduck-sockrates-v12-4599` y `alinalabaz/microduck-sock-heist-tape-v14`. Según la model card, el único cambio propio del autor es una mejora de 5 milisegundos en el arranque 1 (de 4,475 s a 4,470 s), obtenida mediante búsqueda propia; el resto de tiempos provienen sin cambios de la cadena de créditos a DenRakEiw, alinalabaz, dafrost22 y rumezhak. El tiempo medio declarado es de 4,598 s, verificado dos veces en Linux x86_64 con el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

Su relevancia es acotada: es un ejemplo de cómo se compiten y combinan políticas de control en una arena de robótica simulada reproducible, con recibos de replay y control de revisiones exactas en `NOTICE`. No es un controlador para un robot real ni un caminante general, como advierte explícitamente la card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (policy de control con salida ONNX; la card no describe la red) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (las fuentes no declaran licencia) |
| Formato de pesos | ONNX (libreria `microduck`; SHA-256 de la policy `45b29ce0d383f96502c8fae830b764cb59f61c4dd53399fc9c22fb207f782c72`) |
| Tamano del repositorio | 0.0 GB |
| Tarea / pipeline | Robótica simulada (`robotics`, `microduck-policy`, `microduck-arena`) |
| Licencia de uso | No disponible; las fuentes no relicenciadas y sin permiso previo de los autores |
| Fecha de creacion | 2026-12-26 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna (capas, tipo de red, número de parámetros ni datos de entrenamiento). La model card únicamente indica que la policy se exporta a ONNX, que se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1, y que reproduce acciones grabadas sobre los cinco arranques oficiales de la arena. La idea técnica citada como inspiración es la de "nearest-row lookup", tomada de `a1rb4Ck/microduck-heist`, lo que sugiere un mecanismo de recuperación de acciones previamente registradas más que un controlador entrenado de forma general.

No hay información sobre el proceso de entrenamiento, número de tokens o episodios, composición del dataset, ni sobre ajuste por RLHF, DPO o métodos análogos. El autor señala que el único trabajo propio es una búsqueda que reduce 5 ms el tiempo del arranque 1; el resto de las trayectorias se hereda de la cadena de modelos base y de sus créditos. El repositorio original incluía recibos de verificación (`x86-replay-receipt.json`) y archivos `NOTICE` y `CREDITS` que fijan cada fuente a una revisión concreta.

## Capacidades

- Ejecución de una política de control en entorno de robótica simulada (MuJoCo) para la tarea 6 m Sock Heist de Microduck Arena.
- Replay determinista de acciones sobre los cinco arranques oficiales de la arena, con tiempos constantes verificados (media 4,598 s, medido dos veces).
- Salida en formato ONNX, portable a ONNX Runtime.
- No soporta tool calling ni function calling.
- No ofrece razonamiento multi-paso ni capacidades de agente.
- No soporta generación de texto, visión, audio ni matemáticas.
- No declara capacidades multilingües; no aplica en su dominio.
- No es un caminante general ni un controlador para robot real.

## Casos de uso

- Registro de referencia en Microduck Arena: se utiliza como entrada competidora en la tarea 6 m Sock Heist, ejecutándose con el runner 5 de la arena sobre los cinco arranques oficiales para medir tiempos comparables.
- Investigación en síntesis de políticas por merge: sirve para estudiar cómo combinar políticas base (`sockrates-v12-4599` y `sock-heist-tape-v14`) y cómo afecta a los tiempos de cada arranque.
- Reproducibilidad de experimentos: los recibos de replay (`x86-replay-receipt.json`) y el SHA-256 de la policy permiten verificar el mismo resultado en Linux x86_64 con las versiones fijadas de numpy, MuJoCo y ONNX Runtime.
- Búsqueda y optimización de trayectorias: el autor la usa como caso de búsqueda que reduce 5 ms en el arranque 1, mostrando un flujo de mejora incremental sobre políticas base existentes.
- Evaluación de políticas en simulación: activo de prueba para arneses de benchmarking en robótica simulada que no requieren un controlador real.
- Ejemplo pedagógico de créditos y cadenas de derivación: la card y los archivos `CREDITS`/`NOTICE` documentan el linaje de cada trayectoria y las revisiones exactas de las fuentes.
- Infraestructura de CI de benchmarks: dado que la ejecución es ONNX puro y reproducible en CPU/GPU x86_64, puede correr en pipelines de integración continua para detectar regresiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es el tiempo de finalización por arranque en la arena, con media de 4,598 s medido dos veces en Linux x86_64 (runner 5; numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

| Arranque (seed) | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4.470 | `DenRakEiw/microduck-sockrates-v12-4599`; búsqueda propia: 5 ms mejor que 4.475 s |
| 2 | 4.915 | `sockrates-v12-4599` sin cambios |
| 3 | 4.485 | `sockrates-v12-4599` sin cambios |
| 4 | 4.490 | `sockrates-v12-4599` sin cambios |
| 5 | 4.630 | `sockrates-v12-4599` sin cambios |
| Media | 4.598 | Verificado dos veces |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un artefacto de tamaño reducido que probablemente cabe en CPU.
- GPU recomendadas: no disponible; la card no lista GPU objetivo.
- Compatibilidad con GPU de consumo: no disponible.
- Entorno de ejecución declarado: Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 (runner 5 de la arena).
- Opciones de despliegue: ONNX Runtime como backend principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de policy).
- Latencia y throughput: no disponible más allá de los tiempos de ejecución de la tarea (media 4,598 s del arranque a la meta).

## Comparativa con modelos similares

| Modelo | Paramtros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-sock-heist-relay4-45b29ce0` | No disponible | No aplica | Media 4.598 s | No disponible | HF; 0 descargas, 0 likes |
| `DenRakEiw/microduck-sockrates-v12-4599` | No disponible | No aplica | Base de 5 de los 6 tiempos heredados | No disponible | HF (fuente base) |
| `alinalabaz/microduck-sock-heist-tape-v14` | No disponible | No aplica | No disponible | No disponible | HF (fuente base) |
| `a1rb4Ck/microduck-heist` | No disponible | No aplica | No disponible | No disponible | HF (inspirador de la idea lookup) |

## Limitaciones y advertencias

- Solo simulación: la card declara explícitamente que no es un controlador para robot real y que no es un caminante general.
- Replay sobre arranques concretos: reproduce acciones grabadas en los cinco arranques oficiales; fuera de ese conjunto no se garantiza comportamiento.
- Mejora marginal: el único aporte propio medido es de 5 ms en el arranque 1; el resto de los tiempos se hereda sin cambios.
- Licencia no disponible: las fuentes no declaran licencia y no se relicencian en este repositorio; el autor indica que no pidió permiso previo a los autores originales. Esto supone una advertencia importante para uso comercial o derivados.
- Reproducibilidad dependiente de versiones: los tiempos dependen de MuJoCo 3.10.0, numpy 2.4.1 y ONNX Runtime 1.24.4; versiones distintas podrían cambiar los resultados.
- Sin datasets, tokens ni metadatos de entrenamiento; no admite ajuste por prompting ni evaluación en benchmarks generales de IA.
- Sin datos de idioma ni sesgos declarados (no aplican en su dominio).
- Riesgo de alucinación no aplicable; el riesgo real es sobreajuste a los cinco arranques oficiales de la arena.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay4-45b29ce0
- Fuente base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v12-4599
- Fuente base 2: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Referencia de diseño (lookup): https://huggingface.co/a1rb4Ck/microduck-heist
