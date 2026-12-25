# fql/Hy4-flash-1.9bit-Metal

## Resumen

Hy4-flash-1.9bit-Metal es una cuantizacion posterior al entrenamiento del modelo Hy4-flash de Tencent, un mixture-of-experts (MoE) de 512 expertos y aproximadamente 155.000 millones de parametros en su parte de lenguaje (148,6 B en expertos enrutados mas 6,5 B de trunk y cabeza de salida). El trabajo, publicado por el usuario fql, comprime los pesos a una media de 1,89 bits por peso y deja el modelo en 40,0 GB, frente a los 311 GB del checkpoint en BF16.

La relevancia tecnica esta en el esquema de cuantizacion: codigos de trellis con cierre de cola (*tail-biting*) sobre mosaicos de 16 x 16, realimentacion de error de segundo momento, escalas por fila y por columna y una transformada de Hadamard en un lado de la proyeccion `down`. Los codigos se disenaron junto con kernels de Metal para que una multiplicacion produzca hasta cuatro pesos sin tablas de consulta, lo que permite ejecutar el modelo en Macs con Apple silicon y 48 GB de memoria.

El repositorio ocupa 206,1 GB porque incluye ademas 126,7 GB de tablas de busqueda de n-gramas (`engram/`) que se mantienen sin cuantizar y que el motor lee directamente desde el SSD. El formato no es GGUF, MLX ni un checkpoint de Transformers: requiere el motor `hy4_engine` del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 512 expertos enrutados, trunk transformer, drafter (decodificacion especulativa), modulo de vision y tablas de busqueda de n-gramas (engram) |
| Parametros totales | No disponible en la informacion proporcionada; la parte de lenguaje suma 148,6 B (expertos) + 6,5 B (trunk y cabeza) + pesos pequenos |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona prompts de mas de 2048 tokens al describir un bug corregido del motor) |
| Tipos de cuantizacion | 1,89 bits/param de media en expertos (rango 1 a 4,5, una tasa por experto); 4,2 bits/param en trunk y cabeza (rango 2,5 a 6); 4 a 16 bits en embedding, drafter, vision y tensores pequenos; codigos trellis tail-biting con feedback de error de segundo momento |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License, Version 1.0 (con terminos adicionales en la seccion 10 para servicios comerciales a gran escala) |
| Formato de pesos | Formato propio `pack/` (no GGUF, no MLX, no safetensors de Transformers) + `engram/` en safetensors (identicos a los cuatro primeros shards de tencent/Hy4-flash-FP8) |

## Arquitectura y entrenamiento

El modelo hereda de `tencent/Hy4-flash` una arquitectura MoE de 512 expertos enrutados. La cuantizacion se aplica a los expertos enrutados, al trunk, a la cabeza de salida, al embedding, al drafter de decodificacion especulativa y al modulo de vision, mientras que las cuatro tablas de busqueda de n-gramas del modulo engram se conservan sin cambios. El esquema emplea codigos trellis tail-biting sobre mosaicos de 16 x 16 con realimentacion de error de segundo momento, escalas por fila y por columna y una transformada de Hadamard en uno de los lados de la matriz `down`. Con hasta 3 bits, un paso del codigo produce cuatro pesos; con 3,25 a 4,5 bits produce dos; y con 5 y 6 bits produce uno. No hay tablas de consulta: los codigos estan disenados para que un kernel de Metal calcule directamente sobre ellos.

No es un entrenamiento ni una destilacion: los pesos se codifican directamente desde el checkpoint en BF16. Del total de 20.992 expertos, se eliminaron 1.163 y se estrecharon 9.363. El texto de calibracion cubre razonamiento, contexto largo, codigo, tareas de agente, chat y otros idiomas, y la mayoria de las respuestas fueron generadas por el propio modelo en BF16. Las estadisticas de expertos incluyen tambien un conjunto anterior de 600 preguntas single-turn de BFCL, que quedan excluidas del resultado de BFCL single-turn reportado.

## Capacidades

- Generacion de texto y razonamiento en modo con y sin *thinking* (la model card muestra puntuacion distinta para IFBench en ambos modos).
- Programacion y resolucion de tareas de software (DeepSWE, LiveCodeBench).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond).
- Comprension de contexto largo (LongBench v2).
- Llamada a funciones y uso de herramientas, incluido BFCL en sus variantes single-turn, multi-turn y de memoria.
- Tareas de agente multi-paso y automatizacion (AutomationBench).
- Vision: el paquete incluye el modulo de vision cuantizado entre 4 y 16 bits.
- Decodificacion especulativa mediante un drafter propio empaquetado en `pack/`.
- Multilingue: el texto de calibracion incluye otros idiomas, pero no se detallan los idiomas soportados.

## Casos de uso

- Asistentes de codigo en local: el modelo mantiene resultados de LiveCodeBench v6 en torno al 69 % con solo 40 GB de pesos, lo que permite un asistente de generacion y edicion de codigo sobre un portatil con Apple silicon y 48 GB de RAM, sin depender de la nube.
- Automatizacion de tareas de ingenieria (agentes): los resultados de DeepSWE 1.1 (61,9 %) y AutomationBench (51,2 %) lo hacen adecuado para pipelines de agente que ejecutan comandos, editan repositorios y validan cambios de forma iterativa.
- Integracion con herramientas y APIs: BFCL single-turn 75,1, multi-turn 58,4 y memoria 83,2 permiten construir agentes que seleccionan funciones y mantienen estado de llamadas en conversaciones encadenadas.
- Analisis de documentos y conversaciones largas: LongBench v2 (64,6 %) lo situa como opcion para resumen y preguntas sobre documentos extensos, siempre que el motor admita el contexto necesario.
- Investigacion cientifica asistida: GPQA Diamond en 91,0 % lo hace util para exploracion de preguntas de nivel de posgrado en fisica, quimica y biologia, como borrador que despues se valida.
- Despliegue aislado en puestos de trabajo Mac: al ejecutarse completamente en local con Metal, encaja en entornos con requisitos de privacidad donde no se permiten llamadas a modelos externos.
- Evaluacion y experimentacion con cuantizacion sub-2-bit: el repositorio incluye `FORMAT.md` y `hy4_decode.py`, de modo que sirve como banco de pruebas para investigadores que quieran validar decodificadores o desarrollar kernels propios.

## Benchmarks y rendimiento

| Benchmark (% correcto) | FP8 release | Este modelo |
|---|---|---|
| DeepSWE 1.1 | 58,0 | 61,9 |
| AutomationBench | 50,3 | 51,2 |
| LiveCodeBench v6 | 68,3 | 69,0 |
| GPQA Diamond | 92,2 | 91,0 |
| LongBench v2 | 65,6 | 64,6 |
| IFBench, thinking | 76,5 | 77,8 |
| IFBench, no thinking | 37,0 | 35,9 |
| BFCL memory | 83,4 | 83,2 |
| BFCL multi-turn | 58,6 | 58,4 |
| BFCL single-turn | 74,5 | 75,1 |

Notas de metodologia segun la model card: en DeepSWE y AutomationBench se muestra el mejor de tres ejecuciones de este modelo; el FP8 ejecuto DeepSWE dos veces (se muestra la media) y AutomationBench una sola vez. El FP8 liberado usa 311 GB para el modelo de lenguaje, frente a 40,0 GB de pesos en esta version.

## Requisitos de hardware

- Memoria: el autor indica un Mac con Apple silicon y 48 GB de memoria como minimo para ejecutar el modelo con `hy4_engine`.
- Almacenamiento: 40,0 GB para `pack/` y 126,7 GB adicionales para `engram/`; la descarga completa son 167 GB y el repositorio ocupa 206,1 GB. El motor lee las tablas engram desde el SSD.
- GPUs: el formato esta disenado para Metal; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- Cabe en GPU de consumo: no hay informe de soporte en GPUs amd64 (RTX 4090, etc.); el requisito es un Mac con al menos 48 GB de memoria unificada.
- Opciones de despliegue: unicamente `hy4_engine` (Mac con Apple silicon). No funciona con vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: no disponibles.
- Ahorro de descarga: si ya se dispone de `tencent/Hy4-flash-FP8`, los cuatro primeros shards safetensors son identicos a `engram/`, por lo que se puede omitir con `--exclude "engram/*"`.

## Comparativa con modelos similares

| Modelo | Formato | Tamano de pesos | Bits/param | Licencia | Despliegue |
|---|---|---|---|---|---|
| Hy4-flash-1.9bit-Metal | `pack/` + `engram/` (formato propio) | 40,0 GB (167 GB con engram) | 1,89 en expertos | Tencent Hy License 1.0 | `hy4_engine` en Apple silicon, 48 GB |
| tencent/Hy4-flash (BF16) | safetensors | 311 GB (solo lenguaje) | 16 | Tencent Hy License 1.0 | infraestructura de gran memoria |
| tencent/Hy4-flash-FP8 | safetensors | no disponible | 8 | Tencent Hy License 1.0 | servidores con GPUs de 80 GB o similares |

No se dispone de datos sobre otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: no es GGUF, MLX ni Transformers; sin `hy4_engine` el modelo no se puede ejecutar. El decodificador de referencia `hy4_decode.py` solo devuelve pesos en coma flotante, no sirve para inferencia rapida.
- Dependencia del motor: la revision anterior de los pesos necesita el commit `ec34ff9` del motor; versiones posteriores leen mal posiciones de prompt por encima de 2048 tokens. Conviene fijar la revision exacta.
- Restricciones de licencia: Tencent Hy License 1.0 incluye terminos adicionales para servicios comerciales a gran escala (seccion 10); revisar `LICENSE` y `NOTICE.md` antes de un uso comercial.
- Caidas respecto al FP8: GPQA Diamond (-1,2), LongBench v2 (-1,0), IFBench sin thinking (-1,1), BFCL multi-turn (-0,2) y BFCL memory (-0,2). La cuantizacion agresiva a 1,89 bits no es gratuita.
- Eliminacion y estrechamiento de expertos: se retiraron 1.163 expertos y se estrecharon 9.363 de los 20.992; esto puede degradar tareas especializadas no representadas en el texto de calibracion.
- Calibracion autogenerada: la mayoria del texto de calibracion lo escribio el propio modelo en BF16, lo que puede sesgar las estadisticas hacia sus patrones.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el uso en dominios sensibles requiere verificacion externa.
- Idiomas: no se especifica la lista de idiomas soportados; no se debe asumir cobertura multilingue amplia.
- Sesgos: no se ha publicado informacion sobre sesgos del modelo base ni de la cuantizacion.
- Contexto largo: aunque se evalua LongBench v2, la longitud de contexto soportada no se documenta, y existe un error conocido del motor en prompts de mas de 2048 tokens en revisiones antiguas.
- Sin datos de rendimiento: no hay cifras de latencia, throughput ni consumo energetico, por lo que no se puede dimensionar un despliegue en produccion sin medir en el propio equipo.
- Repositorio de uso muy reciente y sin adopcion: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/fql/Hy4-flash-1.9bit-Metal
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Checkpoint FP8 del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Motor de ejecucion: https://github.com/fengql123/hy4_engine
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Paper QuIP#: https://arxiv.org/abs/2402.04396
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- EXL3 (exllamav3): https://github.com/turboderp-org/exllamav3
- Sushi (constantes de codigos, licencia MIT): https://github.com/beamivalice/sushi
