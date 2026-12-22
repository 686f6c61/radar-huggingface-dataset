# happypeepo/Nemotron-Labs-Cascade-3-30B-A3B-MLX-2.53bpw

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-2.53bpw es una cuantizacion mixta en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, preparada por el usuario happypeepo para su ejecucion offline en Apple Silicon. El modelo original es un Mixture-of-Experts de 30B parametros totales con 3B activados por token, disenado para tareas de generacion de texto, razonamiento y codigo agentico. Esta version comprime el checkpoint a 2,53 bits por peso de media, con todos los 128 expertos enrutados presentes por capa y seis seleccionados por token.

La relevancia practica de esta publicacion es que permite ejecutar un modelo MoE de 30B en un Mac con memoria unificada de 24 GB: el paquete de inferencia ocupa 9,98 GB en disco y el pico de asignacion medido con una ventana de 262.144 tokens fue de 13,55 GB. La contrapartida es una perdida de calidad documentada: en un subconjunto de 560 preguntas de MMLU-Pro, el modelo cuantizado obtuvo 211/560 (37,7 %) frente a 251/560 (44,8 %) del BF16 original en CUDA, es decir, un 84,1 % del rendimiento de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 bloques Mamba-2, 23 bloques MoE y 6 bloques de atencion grouped-query (52 bloques en total) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | 3B (segun la descripcion del modelo base: 30B MoE con 3B activados) |
| Longitud de contexto | 262.144 tokens probados como prefijo maximo |
| Tipos de cuantizacion | Mixta: expertos enrutados a 2 bits (codigos enteros), otras matrices entre 3 y 8 bits, escalas y offsets en BF16; media de 2,53 bpw |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (54 shards, 9.964.640.048 bytes con cabeceras) |

## Arquitectura y entrenamiento

El modelo base combina 23 capas Mamba-2 (modelo de estado recurrente) con 23 capas de mezcla de expertos y 6 capas de atencion grouped-query, una arquitectura hibrida que reduce el coste cuadratico de la atencion en contextos largos. Cada capa MoE dispone de 128 expertos enrutados, de los cuales se activan seis por token. El tokenizador original, la plantilla de chat y la estructura de enrutamiento se conservan intactos en esta cuantizacion. Los pesos del router, normalizaciones, convoluciones y escalares recurrentes mantienen la precision de origen, y la embedding y la cabeza de salida son matrices separadas.

La cuantizacion se realizo con 256 conversaciones sinteticas y un reparto de precision guiado por calibracion: cada proyeccion up de los expertos usa grupos de 128 y cada proyeccion down grupos de 64, con escalas y offsets en BF16. La rejilla afin de cada experto se ajusto de forma independiente antes de apilarla para la inferencia en MLX. No se aplico poda arquitectonica. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat compatible con `apply_chat_template`.
- Modo de razonamiento opcional mediante etiquetas think, activable con `enable_thinking=True` y un presupuesto de generacion mayor.
- Soporte de tool calling mediante el argumento `tools` de la plantilla de chat; se recomienda validar los argumentos generados antes de ejecutar cualquier herramienta.
- Capacidad de procesar prefijos muy largos: se ha probado un contexto de 262.144 tokens con 13,55 GB de asignacion pico en MLX.
- Generacion de codigo y tareas de razonamiento agentico segun la descripcion del modelo base de NVIDIA.
- Ejecucion completamente offline una vez descargado el repositorio, sin codigo de modelado personalizado ni checkpoint BF16 externo.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se carga con `mlx_lm.load` y funciona sin conexion a la red, lo que permite usarlo en entornos aislados o con requisitos de privacidad estrictos.
- Generacion de codigo asistida en el portatil: con tool calling y modo de razonamiento activable, puede integrarse en flujos de autocompletado o explicacion de codigo ejecutados localmente sobre Apple Silicon.
- Analisis de documentos largos: la ventana de 262.144 tokens probada permite resumir, extraer informacion o responder preguntas sobre repositorios, contratos o bases de codigo completas en una sola pasada.
- Agentes de un solo paso con herramientas: la plantilla de chat acepta esquemas de funciones, lo que permite construir prototipos de agentes que invocan APIs locales, con validacion previa de los argumentos.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye manifiestos de asignacion de precision (`manifests/precision.csv`), desglose de almacenamiento y sumas de verificacion, utiles para reproducir estudios de compresion extrema.
- Prototipado de chat conversacional multi-turno: el modelo conserva la plantilla de chat original y admite conversaciones con historial, adecuado para demos y pruebas de concepto en local.
- Inferencia con contexto largo en memoria unificada: el pico de 13,55 GB medido permite procesar ventanas muy grandes en equipos de 24 GB, algo inviable con el checkpoint BF16.

## Benchmarks y rendimiento

Evaluaciones direct-choice sobre MMLU-Pro con razonamiento desactivado, seleccionando la letra de respuesta con mayor logit. No son resultados oficiales de leaderboard.

| Muestra | Esta version en M4 | BF16 en L4 | Puntuacion relativa |
|---|---:|---:|---:|
| Piloto, 140 items | 57/140 (40,7 %) | 68/140 (48,6 %) | 83,8 % |
| Confirmacion, 560 items | 211/560 (37,7 %) | 251/560 (44,8 %) | 84,1 % |
| 560 items adicionales | 199/560 (35,5 %) | No disponible | No disponible |

El intervalo bootstrap estratificado por categoria para la puntuacion relativa en el conjunto de confirmacion fue del 76,6 % al 92,2 %. Una replica completa en CUDA del primer release obtuvo 213/560. En el piloto de 140 items, los controles convencionales de 2, 3 y 4 bits en CUDA obtuvieron 15, 25 y 62 aciertos frente a 54 de esta distribucion mixta.

Otras mediciones publicadas:

| Metrica | Resultado |
|---|---|
| Generacion corta en M4 (24 GB) | 53,2 tokens/s de mediana en la suite original de ocho sondas |
| Perplejidad | 72,38 sobre 1.751 posiciones next-token en 24 conversaciones sinteticas |
| Sondas de instruccion | 5 de 8 superadas; fallaron instruccion exacta, aritmetica directa y formato JSON estricto |
| Prefijo maximo probado | 262.144 tokens, pico de asignacion MLX de 13,55 GB |

## Requisitos de hardware

- Tamano en disco del paquete de inferencia: 9.982.025.910 bytes en 64 archivos (54 shards safetensors).
- Memoria unificada recomendada: 24 GB; la maquina de pruebas fue un Apple M4 con 24 GB. El uso pico de memoria es mayor que el tamano en disco.
- Pico de asignacion medido con 262.144 tokens de prefijo: 13,55 GB.
- Solo Apple Silicon con Metal; el repositorio no incluye pesos GGUF ni CUDA.
- Entorno probado: Python 3.13, MLX 0.32.4, MLX-LM 0.32.2 y macOS reciente.
- Despliegue: MLX-LM (`mlx_lm.load` y `mlx_lm.generate`), con descarga previa via `huggingface_hub` y verificacion con `SHA256SUMS.txt`.
- Throughput: 53,2 tokens/s de mediana en generacion corta sobre M4; no hay datos de latencia para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (BF16) | 31,58B totales, 3B activos | 262.144 tokens probados | openmdw-1.1 | Hugging Face, pesos BF16 para CUDA |
| Nemotron-Labs-Cascade-3-30B-A3B-MLX-2.53bpw | 31,58B totales, 3B activos | 262.144 tokens probados | openmdw-1.1 | Hugging Face, safetensors MLX, 9,98 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es frente al checkpoint BF16 del mismo modelo: la version MLX a 2,53 bpw rinde un 84,1 % en el subconjunto de confirmacion de MMLU-Pro y reduce el paquete de 10 GB, lo que la hace ejecutable en Apple Silicon de 24 GB.

## Limitaciones y advertencias

- Perdida de calidad documentada: 84,1 % del rendimiento BF16 en MMLU-Pro direct-choice, por debajo del objetivo de investigacion del 95 % declarado por el autor.
- La evaluacion cubre un unico test direct-choice; no estima rendimiento general en razonamiento, codigo o tareas agenticas.
- Fallos observados en las sondas: instruccion exacta, aritmetica directa y formato JSON estricto.
- La perplejidad de 72,38 se midio sobre una muestra pequena de 24 conversaciones sinteticas y no establece calidad general de modelado de lenguaje.
- La comparacion mezcla diferencias de compresion y diferencias numericas entre CUDA y Metal, por lo que no aisla el efecto de la cuantizacion.
- El rendimiento de 53,2 tokens/s solo aplica a la suite corta de generacion original.
- Solo funciona en Apple Silicon con Metal; no hay pesos GGUF ni CUDA en este repositorio.
- El uso de herramientas requiere validar y comprobar las llamadas generadas antes de ejecutarlas; las pruebas de tool calling se limitaron a una funcion y cuatro peticiones sin llamadas externas reales.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia openmdw-1.1: deben revisarse sus terminos antes de uso comercial en produccion.
- Idiomas soportados: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/happypeepo/Nemotron-Labs-Cascade-3-30B-A3B-MLX-2.53bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision concreta del modelo base citada en la model card: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/tree/69f8b672dd1512d2c3025183798d2276ef400c52
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro/tree/b189ec765aa7ed75c8acfea42df31fdae71f97be
- Documentacion interna del repositorio: `docs/method.md`, `docs/architecture.md`, `docs/optimization.md`, `docs/fixed-code.md`, `docs/pilot.md`, `manifests/precision.csv`, `manifests/storage.json`, `benchmarks/accuracy.svg`, `benchmarks/pareto.svg`, `SHA256SUMS.txt`
