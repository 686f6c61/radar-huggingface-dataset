# jrubiosainz/microduck-sock-heist-relay3-fa5e15dc

## Resumen

`microduck-sock-heist-relay3-fa5e15dc` es una política ONNX de robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck, orientada a la prueba Microduck Arena 6 m Sock Heist. No es un modelo de lenguaje ni un controlador generalista: la model card indica explícitamente que solo funciona en simulación, que no sirve para un robot real y que únicamente reproduce acciones grabadas en las cinco salidas oficiales de la prueba.

El artefacto es un "remix" (fusión declarada, `base_model_relation: merge`) de tres políticas publicadas por DenRakEiw y alinalabaz: `microduck-sockrates-v12-4599`, `microduck-sockrates-v10-4608` y `microduck-sock-heist-tape-v14`. El autor reconoce que no aporta nada nuevo y que las cinco trayectorias pertenecen a otros jugadores y se reproducen sin cambios, con un tiempo medio de 4,600 s medido dos veces en Linux x86_64.

Su relevancia es de nicho: sirve como ejemplo minimalista de empaquetado reproducer de políticas en formato ONNX con anticipo criptográfico de trazabilidad (SHA-256 de la política y fichero `x86-replay-receipt.json`). La librería declarada es `microduck`, el pipeline es `robotics`, el repositorio ocupa 0,0 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política ONNX del ecosistema Microduck; no se declara tipo de red) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (formato de inferencia ONNX, sin cuantización declarada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (etiqueta `onnx`; SHA-256 de la política `fa5e15dc8e2c4a9a521f48af74f8e5b6fb2cd886fed2d7662bc59543fbd65f0a`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red: la model card no publica capas, parámetros, entrada o salida. Lo único documentado es la mecánica de construcción declarada en los metadatos: una fusión de los pesos de tres modelos base, `DenRakEiw/microduck-sockrates-v12-4599`, `DenRakEiw/microduck-sockrates-v10-4608` y `alinalabaz/microduck-sock-heist-tape-v14`, etiquetada como `base_model_relation: merge`. El autor aclara que las cinco ejecuciones son replays de trayectorias publicadas por otros participantes y que no ha entrenado nada nuevo; la idea de búsqueda por fila más cercana procede de `a1rb4Ck/microduck-heist`.

El entrenamiento, los datos, el número de tokens o la existencia de RLHF/DPO no aplican en el sentido habitual y no están documentados. El sistema de evaluación sí está descrito: la política se ejecuta con el runner 5 de la Arena sobre numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en Linux x86_64, y se han registrado trazas y tiempos idénticos en dos medidas, con un recibo de replay reproducible.

## Capacidades

- Replay de trayectorias en simulación MuJoCo para las cinco salidas oficiales de la prueba Sock Heist de 6 m.
- Ejecución en inferencia mediante ONNX Runtime en Linux x86_64 con el runner 5 de la Arena.
- Reproducibilidad verificable: SHA-256 de la política y recibo de replay (`x86-replay-receipt.json`) con tiempos y trazas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente fuera del guion grabado.
- No es un generador de texto ni tiene capacidades multilingües.
- No es un walker generalista: la card niega explícitamente que pueda usarse como controlador de un robot real.

## Casos de uso

- Replicación de resultados en Microduck Arena: útil para verificar que un entorno de simulación concreto (MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre numpy 2.4.1) produce los mismos tiempos y trazas que los publicados por la tabla de la card.
- Validación de infraestructura de evaluación: cuando se configura un runner de la Arena, esta política sirve como referencia de tiempo medio 4,600 s con trazado reproducible para comprobar que el pipeline ejecuta correctamente.
- Pruebas de integración de ONNX Runtime en CI: el artefacto permite comprobar que las versiones de ONNX Runtime, numpy y MuJoCo instaladas en un entorno de integración ejecutan la política sin errores.
- Estudio del formato `microduck` y del empaquetado `microduck-policy`: es un ejemplo pequeño (repositorio de 0,0 GB) para inspeccionar qué metadatos, `NOTICE` y `CREDITS` se publican junto a una política.
- Auditoría de fusiones y trazabilidad de créditos: el fichero `NOTICE` fija cada fuente a su revisión exacta y ofrece un caso práctico de cómo documentar merged models con atribución a sus autores originales.
- Comparación de la mecánica de "búsqueda por fila más cercana" heredada de `a1rb4Ck/microduck-heist`, útil para entender un esquema de control no aprendido por el autor.
- Referencia educativa sobre alcance de un modelo sim-only: demuestra cómo se declaran limitaciones explícitas (no apto para robot real, no walker generalista) en la propia tarjeta.

## Benchmarks y rendimiento

La model card no publica benchmarks convencionales (MMLU, HumanEval, GSM8K u otros). Publica, en cambio, los tiempos de replay por salida oficial de la prueba Sock Heist de 6 m:

| Seed | Tiempo (s) | Fuente |
|---|---:|---|
| 1 | 4,475 | `DenRakEiw/sockrates-v12-4599` (sin cambios) |
| 2 | 4,920 | `DenRakEiw/sockrates-v10-4608` (sin cambios) |
| 3 | 4,485 | `DenRakEiw/sockrates-v12-4599` (sin cambios) |
| 4 | 4,490 | `DenRakEiw/sockrates-v12-4599` (sin cambios) |
| 5 | 4,630 | `DenRakEiw/sockrates-v12-4599` (sin cambios) |
| Media | 4,600 | Medida dos veces en Linux x86_64 con runner 5 |

Entorno de medición declarado: Linux x86_64, runner 5 de la Arena, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4. Las fuentes citadas por las tarjetas de los modelos base incluyen `dafrost22` (sprint start en las semillas 1, 2 y 5), `alinalabaz/tape-v14`, `alinalabaz/tape-v11` y `rumezhak/composite-v20`.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y no se publican requisitos de memoria, pero el formato ONNX y el entorno MuJoCo apuntan a ejecución en CPU sin aceleración obligatoria.
- GPU recomendadas: no disponibles. No se documenta uso de CUDA ni de aceleradores específicos.
- Ejecución en GPU de consumo: no hay datos concluyentes; la política se ha validado únicamente en Linux x86_64 con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre Python con numpy 2.4.1 y MuJoCo 3.10.0, ejecutando el runner 5 de la Arena. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles fuera del tiempo de la prueba; el recorrido completo se sitúa entre 4,475 s y 4,920 s según la semilla, con media de 4,600 s.

## Comparativa con modelos similares

| Modelo | Rol | Tiempo medio en Sock Heist 6 m | Licencia | Estado |
|---|---|---:|---|---|
| `jrubiosainz/microduck-sock-heist-relay3-fa5e15dc` | Remix ONNX (replay de fuentes ajenas) | 4,600 s | no disponible | Publicado (0 descargas, 0 likes) |
| `DenRakEiw/microduck-sockrates-v12-4599` | Modelo base citado | 4,485 s (semillas 1, 3, 4) y 4,630 s (semilla 5) | no disponible | Disponible en Hugging Face |
| `DenRakEiw/microduck-sockrates-v10-4608` | Modelo base citado | 4,920 s (semilla 2) | no disponible | Disponible en Hugging Face |
| `alinalabaz/microduck-sock-heist-tape-v14` | Modelo base citado | no disponible | no disponible | Disponible en Hugging Face |

No hay datos de parámetros ni de contexto para ninguno de los modelos de la comparativa, y no se conocen alternativas fuera de esta familia con las que contrastar.

## Limitaciones y advertencias

- Ámbito exclusivamente simulado: la card afirma explícitamente que no es un controlador para un robot real y que no es un walker generalista.
- Comportamiento acotado a cinco semillas: reproduce grabaciones en las cinco salidas oficiales de la prueba; fuera de ellas no existe evidencia de funcionamiento.
- Sin contenido propio: el autor declara que no aporta nada nuevo y que las trayectorias pertenecen a otros jugadores, reproducidas sin cambios.
- Licencia ambigua: los modelos fuente no declaran licencia, el autor no relicencia su trabajo y no pidió permiso a los autores originales antes de publicar; la card pide que abran una discusión si alguna persona autora se opone. Antes de cualquier uso público conviene resolver esta atribución.
- Reproducibilidad dependiente del entorno: los tiempos se han medido con versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5); distintas versiones o plataformas pueden alterar los resultados.
- Riesgo de falsa confianza: un tiempo de 4,600 s sobre cinco semillas no implica generalización ni robustez frente a perturbaciones.
- No disponible: sesgos conocidos, comportamiento multilingüe, política de alucinación y cualquier uso comercial o de producción más allá de la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay3-fa5e15dc
- Modelo base `DenRakEiw/microduck-sockrates-v12-4599`: https://huggingface.co/DenRakEiw/microduck-sockrates-v12-4599
- Modelo base `DenRakEiw/microduck-sockrates-v10-4608`: https://huggingface.co/DenRakEiw/microduck-sockrates-v10-4608
- Modelo base `alinalabaz/microduck-sock-heist-tape-v14`: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Referencia citada por la originalidad de la búsqueda por fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
