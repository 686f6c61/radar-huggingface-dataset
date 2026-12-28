# Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-Compact-GGUF

## Resumen

Muse-Glimmer-1.5-30B-512K-Compact-GGUF es una cuantizacion GGUF en precision mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Joakimpalm-Zen. Su proposito es reducir el peso en disco y el uso de memoria de host frente a una version previa (P2) manteniendo el mismo plan de memoria en GPU. El ajuste consiste exclusivamente en bajar la tabla de embeddings de entrada de Q8_0 a Q4_K, con recogida (gather) de esas filas en el host durante la inferencia.

El modelo base tiene 27.854.794.240 parametros (27,85 mil millones) repartidos en 52 bloques transformer con atencion no estandar y FFN con escalado, y esta orientado a contexto largo: el build esta pensado para alcanzar 524.288 tokens sobre una GPU discreta de 16 GB mas RAM del sistema. El repo ocupa 15,8 GB e incluye un unico archivo GGUF de 15.806.148.896 bytes (nombre interno de prueba M4A), cuantizado como IQ4_XS-Q4_K con imatrix y precision mixta.

Es relevante para desarrolladores e investigadores que quieran desplegar un modelo de ~28 B con ventana de 512K en hardware de consumo o estaciones de trabajo con GPU de 16 GB, mediante el runner propio del autor (xyntetik-runner 1.30.0). La licencia Apache 2.0 del modelo base permite uso comercial, con la advertencia de que el autor publica una politica de uso adicional. Cabe senalar que la ficha no incluye datos de idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 bloques con patron de atencion especial y FFN con escalado (detalles de atencion no disponibles) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (incluye prompt, plantilla y tokens generados) |
| Tipos de cuantizacion | GGUF IQ4_XS / Q4_K en precision mixta; embeddings de entrada en Q4_K; cache KV Q8; donante UD-IQ3_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional del publicador) |
| Formato de pesos | GGUF (un unico archivo de 15.806.148.896 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Muse-Glimmer-1.5-30B: 52 capas, atencion con patron no convencional, FFN con escalado, cabecera de salida no ligada (untied output head) y esquema posicional completo. La cuantizacion Compact retiene la misma estructura que la version P2: vocabulario, patron de atencion, proyecciones y esquema posicional no cambian. El unico cambio de precision respecto a P2 es la tabla de embeddings de entrada, que pasa de Q8_0 a Q4_K; el runner recoge esas filas en el host. Los ahorros (672.415.744 bytes) se dan en tamano de archivo y memoria de host, no en la huella de pesos proyectada en GPU.

El proceso de reconstruccion se documenta en reproduce/recreate.py (Python 3.11 o superior): verifica los hashes de los modelos padre, copia la tabla de embeddings cuantizada a partir del donante Unsloth UD-IQ3_M, ajusta los offsets y comprueba el digest final, con coincidencia byte a byte. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o entrenamiento de contexto largo; el modelo base se distribuye por meta-models.

En cuanto a la evaluacion, se usa una referencia CPU float32 eager de los pesos del publicador y una comparacion KL top-20. Los resultados legitimos de calidad son: perdida media 1.99174316 sobre 3.609 etiquetas next-token, 231/232 de predicciones top claras y 286/300 globales (limites: 1.9930, 231 y 285); la perdida de P2 era ligeramente inferior (1.98835267). El KL medio frente a la referencia es 0,015246 en 400 posiciones y 0,016132 en 2.000, con acuerdo top-1 claro del 99,68 % en ambos casos.

## Capacidades

- Generacion de texto autoregresiva con pipeline text-generation y etiqueta conversational.
- Contexto largo verificado en asignacion de memoria: logits finitos en las posiciones 500.000 y 524.287 sobre M5 Mac 128 GB, aunque la prueba real de recuperacion mas larga fue de 19.980 tokens.
- No hay indicacion de vision, audio u otra modalidad: el tag es text-generation y el archivo es de texto.
- No se documenta soporte de tool calling ni de function calling en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.
- Capacidades multilingues no disponibles.
- Compatible con endpoints (etiqueta endpoints_compatible) y uso mediante el runner del autor con servidor HTTP (--serve).

## Casos de uso

- Recuperacion sobre documentos extensos: con una ventana de 524.288 tokens y una cache KV Q8, el modelo puede ingerir libros, informes o expedientes completos en una sola peticion, util para busqueda semantica in-context y QA sobre corpus largos. Requiere confirmar la recuperacion real a esa longitud, ya que en las pruebas solo se llego a 19.980 tokens de prompt.
- Analisis de codigo en repositorios: el contexto largo permite cargar varios ficheros y diffs en la misma ventana para revisiones, resumen de cambios o generacion de pruebas, siempre que el despliegue disponga de la memoria prevista por el plan (15,68 GB de VRAM proyectada mas 3,7 GB de cache global en RAM asignada).
- Despliegue en estacion de trabajo con GPU de 16 GB: el plan por defecto en CUDA coloca 52 bloques transformer y salida en dispositivo con una huella proyectada de 15.036.516.352 bytes, lo que permite inferencia local sin hardware de datacenter, aunque el autor solo probo Metal y no una tarjeta NVIDIA de 16 GB.
- Chat multi-turno via servidor: el runner permite --serve con un slot y plantilla de conversacion; el tag conversational indica uso de chat, aunque la calidad por idiomas no esta documentada.
- Investigacion sobre cuantizacion y fidelidad numerica: el repo incluye scripts de reproduccion y comparativas KL reproducibles frente a los pesos float32 del publicador, utiles como referencia metodologica o para validar otros builds.
- Generacion de resumenes y extraccion estructurada sobre entradas muy largas, aprovechando la cache Q8 y el coste por longitud reducido en capas globales solo parcialmente: hay que tener en cuenta que 13 capas globales atienden al historial completo y los prompts largos resultan caros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Los unicos numeros documentados son las metricas de fidelidad descritas arriba y las de velocidad.

Velocidad medida en tres procesos frescos sobre M5 Mac 128 GB (512 tokens de entrada, 64 de salida, batch 256, contexto 8.192, seed 1, temperatura 0, Metal y KV Q8):

| Metrica | Este modelo | Version P2 |
|---|---:|---:|
| Preprocesado de prompt (tokens/s) | 706,54 | 708,43 |
| Generacion (tokens/s) | 26,39 | 26,46 |

Estos tests miden el rendimiento a secuencia corta y no permiten estimar la velocidad a 512K; los prompts largos son costosos porque 13 capas globales atienden al historial completo.

## Requisitos de hardware

- VRAM proyectada en GPU discreta (plan CUDA por defecto, un slot): 15.683.835.904 bytes, con 15.036.516.352 bytes para 52 bloques transformer y salida, 48.881.664 bytes de cache Q8 local en 39 anillos de dispositivo, 61.566.976 bytes de reserva de runtime y planificador, y 536.870.912 bytes de margen.
- Memoria de host: cache Q8 global de 3.707.764.736 bytes en RAM mapeada y embeddings de entrada en host con 756.467.712 bytes, mas el modelo y el sistema operativo; se recomienda RAM de sistema amplia.
- GPU recomendadas: segun el autor, el objetivo es una GPU discreta de 16 GB con compute capability 12; no se probo una tarjeta NVIDIA de 16 GB (las pruebas de inferencia son en Metal sobre M5 Mac 128 GB). Con cache Q8 residente en dispositivo el planificador mete 45 de 52 capas en un presupuesto de 16.000.000.000 bytes.
- En consumer GPU: encaja en el objetivo de 16 GB, siempre que la asignacion real coincida con el plan y que el fallback del runner se fije en fail (RUNNER_GPU_FALLBACK=fail) para evitar ejecuciones silenciosas fuera de GPU. Una GPU integrada con memoria unificada de 16 GB queda fuera del objetivo.
- Opciones de despliegue: xyntetik-runner 1.30.0 (Metal, servidor con --serve y un solo slot) con parametros sugeridos -c 524288, -b 256, --kv q8, --kv-ring on; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 706,54 tokens/s de preprocesado de prompt y 26,39 tokens/s de generacion en M5 Mac a 512 de entrada y 64 de salida; no hay estimaciones para 512K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-512K-Compact-GGUF (este) | 27,85 B | 524.288 | GGUF IQ4_XS/Q4_K | Apache 2.0 | KL 0,0152-0,0161 frente a float32; 706,5/26,39 tok/s en M5 Mac |
| Muse-Glimmer-1.5-30B-512K-16GB-GGUF (P2) | 27,85 B | 524.288 | GGUF | Apache 2.0 | Perdida 1.98835267; 708,43/26,46 tok/s; 672 MB mas grande |
| Unsloth Muse-Glimmer-1.5-30B-GGUF (UD-IQ3_M) | 27,85 B | No disponible | GGUF UD-IQ3_M | Apache 2.0 | No disponible; usado como donante de la tabla de embeddings |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85 B | No disponible | Pesos del publicador | Apache 2.0 | Referencia float32 eager para KL |

## Limitaciones y advertencias

- No se ha verificado la recuperacion de informacion a lo largo de toda la ventana de 512K; la prueba real mas larga de recuperacion fue de 19.980 tokens. La prueba de frontera solo valido direccionamiento y asignacion repitiendo cuatro filas KV reales.
- El plan de 16 GB en CUDA es una proyeccion del planificador, no una medicion: no se probo una tarjeta NVIDIA de 16 GB, y la VRAM libre, el uso de escritorio y el bloqueo de paginas pueden alterar la colocacion. Sin RUNNER_GPU_FALLBACK=fail puede ejecutarse fuera de GPU sin aviso.
- Los prompts largos son caros en calculo porque 13 capas globales atienden al historial completo; no hay datos de rendimiento a 512K.
- Idiomas soportados no disponibles, por lo que no se puede garantizar calidad multilingue.
- No hay benchmarks estandar publicados; las metricas de calidad son internas, sobre conjuntos usados para filtrar variantes, y no comparables con MMLU o HumanEval.
- La perdida media (1.99174316) es ligeramente peor que la de la version P2 (1.98835267), aunque dentro de los limites fijados.
- Sesgos conocidos y riesgo de alucinacion no documentados en la informacion disponible; proceden del modelo base.
- Licencia Apache 2.0, pero el publicador anade USAGE_POLICY.md, que debe revisarse antes de uso comercial en produccion.
- Dependencia fuerte del runner del autor (version 1.30.0, commit concreto, binario macOS arm64) y de Python 3.11 o superior para reproducir el build; el repo no incluye cubiertas de otros backends GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-Compact-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Donante GGUF (Unsloth UD-IQ3_M): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Version previa P2 (512K 16 GB): https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-16GB-GGUF
- Runner (xyntetik-runner 1.30.0): https://github.com/Joakimpalm-Zen/xyntetik-runner/releases/tag/v1.30.0
- Carpeta de evaluacion: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-Compact-GGUF/tree/main/evaluation
- Carpeta de reproduccion: https://huggingface.co/Joakimpalm-Zen/Muse-Glimmer-1.5-30B-512K-Compact-GGUF/tree/main/reproduce
- Paper, blog o demo: no disponible
