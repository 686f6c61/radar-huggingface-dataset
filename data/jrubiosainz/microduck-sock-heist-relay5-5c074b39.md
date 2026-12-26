# jrubiosainz/microduck-sock-heist-relay5-5c074b39

## Resumen

microduck-sock-heist-relay5-5c074b39 es una política (policy) para robótica simulada publicada por el usuario jrubiosainz dentro de la categoría Microduck Arena, en concreto la tarea "6 m Sock Heist". No es un modelo de lenguaje ni un controlador de robot real: según su propia model card, reproduce acciones grabadas sobre los cinco arranques oficiales de la prueba y no funciona como caminante general. El artefacto se distribuye en formato ONNX y se carga con la librería microduck, con pipeline de robótica.

Técnicamente, el modelo es un merge de dos políticas previas: DenRakEiw/microduck-sockrates-v12-4599 y alinalabaz/microduck-sock-heist-tape-v14. El autor indica que solo modificó los seeds 1 y 5 mediante una búsqueda propia, mejorando 15 ms y 5 ms respectivamente, mientras que los seeds 2, 3 y 4 provienen sin cambios de sockrates-v12-4599. El resultado reportado es un tiempo medio de 4,595 s sobre los cinco arranques, medido dos veces en Linux x86_64 con el runner 5 de la Arena.

Su relevancia es acotada pero ilustrativa: muestra el ecosistema de políticas ligeras para benchmark de locomoción en MuJoCo, con artefactos ONNX de tamaño reducido, reproducción determinista verificada mediante SHA-256 y una cadena de créditos y merges entre autores. No hay datos sobre arquitectura de red, parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política entrenada para simulación; se distribuye como ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible (las fuentes no declaran licencia; el autor no relicencia) |
| Formato de pesos | ONNX |
| Libreria / framework | microduck (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en la medición reportada) |
| Pipeline | robotics |
| Tarea | Microduck Arena 6 m Sock Heist |
| Tamano del repositorio | 0,0 GB (según Hugging Face) |
| SHA-256 de la política | 5c074b3927d20417f15b95930891735366d8751d7705bb6449d47d626d845939 |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna de la red (número de capas, dimensiones, tipo de red neuronal ni función de recompensa). La model card solo describe el procedimiento de construcción: es un merge que parte de DenRakEiw/microduck-sockrates-v12-4599 y alinalabaz/microduck-sock-heist-tape-v14, y el autor aplica una búsqueda propia para acelerar los seeds 1 y 5. Los seeds 2, 3 y 4 se conservan tal cual. La idea de búsqueda por vecino más cercano ("nearest-row lookup") sigue a a1rb4Ck/microduck-heist, lo que sugiere que parte de la política funciona por recuperación de filas de acciones grabadas más que por una red de control general.

La model card cita otros trabajos de los que proceden los datos o arranques: dafrost22 (sprint start para los seeds 1, 2 y 5), alinalabaz (tape-v14 y tape-v11) y rumezhak (composite-v20), además de los créditos del archivo `CREDITS` y las revisiones fijadas en `NOTICE`. No hay información sobre número de tokens, episodios de entrenamiento, RLHF, DPO ni ninguna técnica de aprendizaje por refuerzo aplicada directamente en este repositorio.

## Capacidades

- Ejecución de una política de locomoción simulada para la tarea "6 m Sock Heist" de la Microduck Arena.
- Reproducción determinista de acciones grabadas sobre los cinco arranques oficiales (seeds 1 a 5).
- Inferencia en ONNX Runtime con el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- Reproducibilidad verificada mediante hash SHA-256 de la política y un recibo `x86-replay-receipt.json` con los tiempos y la traza.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni uso como agente.
- No es un caminante general: no se garantiza su comportamiento fuera de los cinco arranques oficiales.

## Casos de uso

- Benchmark de locomoción en simulación: evaluar el tiempo de recorrido de 6 m en la Microduck Arena con el runner 5 y comparar la media (4,595 s) frente a otras entradas del ranking.
- Reproducción de resultados: ejecutar el recibo `x86-replay-receipt.json` en Linux x86_64 con las versiones fijadas de numpy, MuJoCo y ONNX Runtime para validar de forma determinista los tiempos reportados.
- Estudio de merges de políticas: analizar cómo un merge con búsqueda local sobre dos políticas previas mejora 15 ms y 5 ms en dos seeds sin tocar los otros tres.
- Base para búsqueda de hiperparámetros: usar los seeds 2, 3 y 4 como línea base estable mientras se optimizan los seeds 1 y 5, tal como hizo el autor.
- Docencia en robótica simulada: ilustrar el flujo completo de una política ligera (ONNX, MuJoCo, runner de Arena, hash de verificación) en un entorno controlado y de coste mínimo.
- Auditoría de procedencia y créditos: revisar `CREDITS` y `NOTICE` para trazar la cadena de autoría entre dafrost22, alinalabaz, DenRakEiw, rumezhak y a1rb4Ck.

## Benchmarks y rendimiento

Resultados reportados por el autor en la Microduck Arena (6 m Sock Heist), medidos dos veces en Linux x86_64 con el runner 5:

| Seed | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 4,460 | Base sockrates-v12-4599; búsqueda propia (-15 ms respecto a 4,475 s) |
| 2 | 4,915 | sockrates-v12-4599 sin cambios |
| 3 | 4,485 | sockrates-v12-4599 sin cambios |
| 4 | 4,490 | sockrates-v12-4599 sin cambios |
| 5 | 4,625 | Base sockrates-v12-4599; búsqueda propia (-5 ms respecto a 4,630 s) |
| Media | 4,595 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelos de lenguaje, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB en Hugging Face, por lo que cabe en CPU sin necesidad de GPU.
- GPU recomendadas: no se especifican; la ejecución reportada se hizo en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- GPU de consumo: no aplica; no hay requisito de GPU indicado.
- Opciones de despliegue: librería microduck con el runner 5 de la Microduck Arena y ONNX Runtime. No se indican soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; la model card solo reporta tiempos de recorrido de la tarea (4,460 s a 4,915 s por seed).

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio en Sock Heist | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrubiosainz/microduck-sock-heist-relay5-5c074b39 | Merge sobre DenRakEiw y alinalabaz con búsqueda propia | 4,595 s | no disponible | ONNX, Hugging Face |
| DenRakEiw/microduck-sockrates-v12-4599 | Política base | no disponible en la información proporcionada (referencia 4,475 s y 4,630 s en seeds 1 y 5) | no disponible | Hugging Face |
| alinalabaz/microduck-sock-heist-tape-v14 | Política base | no disponible | no disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Política con idea de nearest-row lookup | no disponible | no disponible | Hugging Face (citado como referencia del método) |

No hay datos suficientes para comparar parámetros, contexto o arquitectura de las alternativas.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse en hardware físico.
- No es un caminante general: reproduce acciones grabadas en los cinco arranques oficiales; no se garantiza su comportamiento en otras condiciones iniciales.
- Sin licencia declarada: las fuentes no declaran licencia y el autor no relicencia su trabajo. Antes de cualquier uso comercial o redistribución habría que contactar con los autores originales; el propio autor pide abrir una discusión si alguien presenta objeción.
- Créditos y procedencia complejos: la cadena de merges incluye trabajos de dafrost22, alinalabaz, DenRakEiw, rumezhak y a1rb4Ck; las revisiones exactas están fijadas en `NOTICE`.
- Rendimiento dependiente del entorno: los tiempos se midieron con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5); otras versiones pueden variar los resultados.
- Sin información de sesgos, alucinación o idioma: no aplica en el sentido habitual, pero tampoco hay evaluación de robustez fuera del benchmark.
- Validación externa mínima: 0 descargas y 0 likes en el momento de la consulta; solo consta la verificación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay5-5c074b39
- Modelo base 1: https://huggingface.co/DenRakEiw/microduck-sockrates-v12-4599
- Modelo base 2: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Referencia del método nearest-row lookup: https://huggingface.co/a1rb4Ck/microduck-heist
- Otros modelos citados en la model card: alinalabaz/microduck-sock-heist-tape-v11, rumezhak/microduck-composite-v20 (URLs no proporcionadas en la información disponible)
- Archivos citados en el repositorio: `CREDITS`, `NOTICE`, `x86-replay-receipt.json`
