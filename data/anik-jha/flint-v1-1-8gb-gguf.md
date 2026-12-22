# anik-jha/Flint-v1.1-8GB-GGUF

## Resumen

Flint v1.1 8GB GGUF es una version podada por expertos (expert-pruned) del modelo RecursiveSI/flint-v1.1, publicada por el usuario anik-jha en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de 20.848.267.040 parametros totales, con 47 capas principales y 256 expertos por capa, del que se han eliminado la mitad de los expertos (128 por capa) mediante la tecnica REAP para reducir el tamano del archivo a 6,1 GB y permitir su ejecucion completa en una GPU de 8 GB con 32K de contexto.

El problema que resuelve es concreto: el archivo sin podar mas pequeno de Flint v1.1 (UD-IQ1_M de unsloth) ocupa 10,6 GB, demasiado para una GPU de 8 GB incluso antes de anadir espacio para la conversacion. Esta build elimina el 50% de los expertos por capa, seleccionados por su actividad sobre texto mayoritariamente de codigo, manteniendo el 87,6% de la puntuacion de HumanEval+ y el 90,8% de LiveCodeBench respecto al archivo Q8_0 sin podar de 39,4 GB.

Es relevante porque demuestra que el pruning estructurado de expertos en modelos MoE permite llevar modelos de ~20.000 millones de parametros a GPUs de consumo manteniendo una calidad util para tareas de programacion, con cuantizacion de 2 bits y cache KV en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 47 capas principales, 256 expertos por capa, 6 expertos activos por token y capa |
| Parametros totales | 20.848.267.040 (metadatos del Hub); tras podar el 50% de expertos, el archivo pesa 6,1 GB |
| Parametros activos | 6 de 128 expertos por capa tras el pruning (6 de 256 en el modelo base) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | UD-IQ2_XXS (2 bits, build de 8 GB) y UD-Q3_K_XL (3 bits, build de 12 GB); cache KV en q8_0 u 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 47 capas principales, cada una con un pool de 256 sub-redes pequenas llamadas expertos; para cada token el modelo activa solo 6 expertos por capa. Los expertos representan el 95% de los parametros de Flint, por lo que eliminar la mitad de ellos es lo que permite que el modelo quepa en 8 GB.

La seleccion de expertos se realizo con la tecnica REAP: se pasaron 6,4 millones de tokens (word pieces) por el archivo Q8_0 de unsloth y se registro la actividad de cada experto. El conjunto de datos de calibracion constaba de 2.047 conversaciones en el formato de chat propio de Flint (35% instrucciones de codigo, 30% chat general, 17,5% registros de sesiones de agente de codigo, 17,5% conversaciones de tool-use/function-calling) mas 768 respuestas de razonamiento generadas por el propio Flint v1.1. Cada experto recibio una puntuacion REAP que combina el grado de dependencia del modelo respecto a ese experto para cada token y la magnitud de su contribucion, promediada sobre los tokens en que se uso. Se conservaron los 128 expertos con mayor puntuacion en cada capa (llama.cpp exige el mismo numero de expertos en todas las capas). Todos los pesos restantes son copias byte a byte del archivo de unsloth del que se corto la build.

## Capacidades

- Generacion de texto conversacional con razonamiento previo obligatorio: Flint siempre razona antes de responder y su plantilla de chat no incluye un interruptor para desactivarlo.
- Generacion y resolucion de problemas de codigo en Python: evaluado en HumanEval+, MBPP+ y LiveCodeBench.
- Razonamiento multi-paso: las respuestas pueden incluir hasta 32.768 tokens de razonamiento y respuesta.
- Soporte de tool calling / function calling: el conjunto de calibracion incluye un 17,5% de conversaciones de tool-use.
- Soporte de agentes de codigo: el conjunto de calibracion incluye un 17,5% de registros de sesiones de agente de codigo.
- Capacidades multilingues: no disponible (el modelo esta enfocado en codigo y chat general, sin datos de idiomas publicados).
- Capacidad especial: build enfocada exclusivamente a codigo; los expertos se seleccionaron sobre texto mayoritariamente de codigo y solo se midio rendimiento en codigo.

## Casos de uso

- Asistente de programacion local en GPU de consumo: el modelo cabe en 6,8 GB de VRAM con 32K de contexto y cache KV en 8 bits, por lo que puede ejecutarse integramente en una GPU de 8 GB sin offload a CPU, con llama-server y `-ngl 99`.
- Generacion de codigo en pipelines de desarrollo: con soporte de tool calling y function calling, puede integrarse en flujos donde el modelo invoca herramientas (ejecucion de tests, consulta de documentacion) dentro de una sesion de agente.
- Resolucion de problemas de programacion competitiva: en LiveCodeBench resuelve 108 de 130 problemas (90,8% del rendimiento del Q8_0 sin podar), lo que lo hace util para entornos de practica y evaluacion de codigo.
- Chat tecnico con contexto largo: la ventana de 32K tokens permite mantener conversaciones multi-turno con fragmentos de codigo extensos o documentacion de proyecto dentro del contexto.
- Prototipado y experimentacion en investigacion: al ser un modelo MoE podado con seleccion de expertos documentada (`selections/flint11-reap50.json`) y trazabilidad completa (`eval/provenance.json`), sirve como caso de estudio reproducible de pruning de expertos.
- Despliegue en estaciones de trabajo con GPU de 12 GB: la build de 12 GB (Q3_K_XL, 9,5 GB de archivo, 10,0 GB de VRAM con 32K y KV en 8 bits) mantiene entre el 82,2% y el 94,1% de las puntuaciones del Q8_0 y es adecuada para tareas de codigo con mayor fidelidad.
- Evaluacion comparativa de cuantizaciones: permite medir en produccion la perdida de calidad entre 2, 3 y 8 bits sobre tareas de codigo concretas.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada problema se respondio una vez, con espacio para 32.768 tokens de razonamiento y respuesta. Los porcentajes son respecto al archivo Q8_0 de 8 bits sin podar (39,4 GB).

| Prueba | Q8_0 sin podar (39,4 GB) | UD-IQ2_XXS sin podar (11,1 GB) | Build 8 GB (REAP50) | Build 12 GB (REAP50) |
|---|---|---|---|---|
| HumanEval+, 164 problemas Python | 153 | 145 | 134 (87,6%) | 136 (88,9%) |
| MBPP+, 378 problemas Python | 298 | 290 | 237 (79,5%) | 245 (82,2%) |
| LiveCodeBench, 130 problemas de concurso | 119 | 123 | 108 (90,8%) | 112 (94,1%) |

Comparando la build de 8 GB con el archivo de 2 bits del que se corto (misma precision), el coste de eliminar la mitad de los expertos es de 11 problemas en HumanEval+, 53 en MBPP+ y 15 en LiveCodeBench. La build de 8 GB se queda a 2 problemas de superar el umbral autoimpuesto del 80% en MBPP+ (237 frente a 238,4).

## Requisitos de hardware

- VRAM estimada para inferencia (build de 8 GB, archivo de 6,1 GB): 6,8 GB con contexto de 32K y cache KV en 8 bits; 7,2 GB con contexto de 32K y cache KV en 16 bits; 6,5 GB con contexto de 16K y cache KV en 8 bits.
- VRAM estimada para inferencia (build de 12 GB, archivo de 9,5 GB): 10,0 GB con contexto de 32K y cache KV en 8 bits; 10,5 GB con contexto de 32K y cache KV en 16 bits; 9,8 GB con contexto de 16K y cache KV en 8 bits.
- GPU recomendadas: la build de 8 GB esta pensada para GPUs de 8 GB; la build de 12 GB para GPUs de 12 GB. No se publican recomendaciones de modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: si, en GPUs de 8 GB (build de 8 GB) y de 12 GB (build de 12 GB), con los requisitos de VRAM indicados.
- Opciones de despliegue: llama.cpp release b11803 o superior (primera con soporte para Flint; verificado con el commit `36cbf415`), mediante `llama-server` con `-ngl 99`, `-c 32768`, `-ctk q8_0 -ctv q8_0`, `-fa on`, `--temp 1.0 --top-p 0.95 --top-k 20`. LM Studio y Ollama no han sido probados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint v1.1 8GB GGUF (REAP50, UD-IQ2_XXS) | 20.848.267.040 (50% de expertos podados) | 32K | 134/164 HumanEval+, 237/378 MBPP+, 108/130 LiveCodeBench | Apache 2.0 | GGUF en Hugging Face; requiere llama.cpp b11803+ |
| Flint v1.1 12GB GGUF (REAP50, UD-Q3_K_XL) | 20.848.267.040 (50% de expertos podados) | 32K | 136/164 HumanEval+, 245/378 MBPP+, 112/130 LiveCodeBench | Apache 2.0 | GGUF en Hugging Face; requiere llama.cpp b11803+ |
| Flint v1.1 sin podar Q8_0 (unsloth) | 20.848.267.040 | 32K | 153/164 HumanEval+, 298/378 MBPP+, 119/130 LiveCodeBench | Apache 2.0 | GGUF de 39,4 GB |
| Flint v1.1 sin podar UD-IQ2_XXS (unsloth) | 20.848.267.040 | 32K | 145/164 HumanEval+, 290/378 MBPP+, 123/130 LiveCodeBench | Apache 2.0 | GGUF de 11,1 GB |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Build enfocada solo a codigo: los expertos se seleccionaron sobre texto mayoritariamente de codigo y solo se midieron tareas de codigo; el rendimiento en otras tareas (chat general, matematicas, tool calling) no ha sido evaluado.
- Riesgo de repeticion en respuestas largas: en una prueba de 200 peticiones (conjunto AdvBench) con respuestas limitadas a 8.192 tokens, 48 de las respuestas de la build de 8 GB acabaron repitiendo texto; anadir `--presence-penalty 0.5` lo redujo a 21. La build de 12 GB no se probo para este problema.
- Es obligatorio limitar la longitud de respuesta (`max_tokens` en la peticion o `-n` en el servidor) para evitar generaciones excesivamente largas.
- El razonamiento previo no se puede desactivar: la plantilla de chat de Flint no incluye un interruptor.
- Perdida de calidad por el pruning: la build de 8 GB pierde 11 problemas en HumanEval+, 53 en MBPP+ y 15 en LiveCodeBench respecto al archivo de 2 bits sin podar, y se queda justo por debajo del 80% del Q8_0 en MBPP+.
- Requiere llama.cpp release b11803 o superior; LM Studio y Ollama no han sido probados.
- Idiomas soportados: no disponible; no se publican datos de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, siempre que se cumplan los terminos de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/anik-jha/Flint-v1.1-8GB-GGUF
- Modelo base: RecursiveSI/flint-v1.1 (referenciado en los metadatos del Hub)
- Paper referenciado en los tags: arxiv:2607.16721 (REAP / expert pruning)
- Archivos incluidos en el repo: `Flint-v1.1-8GB-REAP50-UD-IQ2_XXS.gguf`, `Flint-v1.1-12GB-REAP50-UD-Q3_K_XL.gguf`, `selections/flint11-reap50.json`, `eval/provenance.json`
