# JoaoZaokk/eagle-spark-lfm3-1.7b

## Resumen

EAGLE-Spark es un modelo borrador (drafter) para decodificación especulativa diseñado específicamente para acelerar la inferencia del modelo base LiquidAI/LFM3-1.7B sin modificar ninguno de sus pesos. Lo desarrolla Joao Zao (usuario JoaoZaokk) y se publica bajo licencia Apache 2.0. El artefacto no es un modelo generativo autónomo, sino un cabezal de 4 capas y 147,87 millones de parámetros que se acopla a las capas internas del modelo congelado para proponer tokens candidatos que el modelo grande verifica en paralelo.

La relevancia técnica reside en que demuestra que es posible obtener ganancias de velocidad significativas en arquitecturas híbridas (convolución, atención de ventana deslizante y atención completa) sin reentrenar ni alterar el modelo base. El sistema introduce dos innovaciones: invariancia posicional por anclaje-desplazamiento (anchor-offset), que permite extrapolar a contextos mucho más largos de los vistos en entrenamiento, y enrutamiento Markoviano Top-64 para el borrador. Según el autor, alcanza 298,07 tok/s en FP16 con paridad exacta respecto a la decodificación densa, sobre una única RTX 3090.

El modelo se distribuye como un repositorio de 0,3 GB con pesos del drafter, el informe técnico y el código del motor con CUDA Graphs. No incluye el modelo base, que debe obtenerse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer drafter de 4 capas acoplado a capas tap [2, 14, 22, 23] de LFM3-1.7B; decodificación especulativa con Windowed-MTP (S=64 sink + W=4096 ventana local) |
| Parametros totales | 147,87 M (solo el drafter) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana local de 4096 tokens con sink de 64; extrapolación evaluada hasta offset de 128K |
| Tipos de cuantizacion | No disponible (el autor reporta FP16 y BF16 nativos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,3 GB; se menciona motor propio con CUDA Graphs) |

## Arquitectura y entrenamiento

El drafter es un Transformer de 4 capas que consume las activaciones de las capas 2, 14, 22 y 23 del LFM3-1.7B congelado. Emplea una variante de multi-token prediction con ventana (Windowed-MTP): un sink de 64 tokens más una ventana local de 4096 posiciones. La innovación clave es la invariancia posicional anchor-offset, que desacopla la posición absoluta del token del cálculo del drafter y permite extrapolar a offsets de 64K y 128K pese a haberse entrenado solo con contextos de 2K a 4K. El enrutamiento Markoviano Top-64 selecciona los candidatos del borrador.

El entrenamiento se realizó exclusivamente sobre secuencias de 2K a 4K tokens, según el autor. No se especifica el volumen de tokens de entrenamiento ni la composición del dataset. Tampoco se detalla si hubo RLHF o DPO, algo esperable dado que el drafter se entrena por destilación de aceptación y no por preferencias. La integración con el modelo base no muta ningún peso (0% base weight mutation), lo que simplifica el despliegue y elimina el riesgo de degradar el modelo original.

## Capacidades

- Aceleración de la decodificación del LFM3-1.7B mediante propuesta especulativa de tokens verificados por el modelo base.
- Aceptación codiciosa (greedy) de τ = 5.000 en validación retenida, con E[τ] = 4.795 a temperatura 0,6 y 31,25% de rachas completas de 8/8.
- Extrapolación zero-shot a contexto largo: τ = 5.400 con offset de 64K y τ = 5.417 con offset de 128K.
- Mantenimiento de la calidad en tareas de tool calling (puntuación 8,15/9,0 en el escenario evaluado).
- Invariancia de rollback del 100% (72/72) sobre cachés híbridas de convolución, atención de ventana deslizante y atención completa.
- Compatibilidad con FP16 y BF16 nativos.
- No es un modelo de propósito general: no genera texto de forma autónoma ni soporta tool calling por sí mismo; hereda las capacidades del LFM3-1.7B subyacente.

## Casos de uso

- Servicio de inferencia de bajo coste para LFM3-1.7B: desplegar el drafter junto al modelo base para multiplicar el throughput en una sola GPU de consumo, sin reentrenar ni tocar los pesos originales.
- Asistentes conversacionales con requisitos de latencia estrictos: la aceleración de 1,99× a 2,53× sobre decodificación densa reduce el tiempo hasta el primer token efectivo en diálogos multi-turno.
- Pipelines de tool calling en producción: el rendimiento pico de 429,7 tok/s en escenarios de 8K con tool_call lo hace adecuado para agentes que emiten llamadas estructuradas a funciones.
- Procesamiento de documentos largos: la extrapolación validada hasta 128K permite atender prompts extensos manteniendo la tasa de aceptación del borrador.
- Inferencia en hardware consumer: cabe en una RTX 3090 junto con el modelo base, lo que habilita despliegues locales o en estaciones de trabajo sin clústeres.
- Evaluación e investigación en decodificación especulativa: el repositorio incluye el informe técnico y el motor con CUDA Graphs, útil para reproducir y extender el método a otras arquitecturas híbridas.
- Reducción de costes en entornos cloud con GPU: al mejorar el throughput por GPU, disminuye el coste por token servido en comparación con la decodificación densa estándar.

## Benchmarks y rendimiento

| Metrica | FP16 | BF16 |
|---|---|---|
| Throughput global (45 prompts × 96 tokens) | 298,07 tok/s | 291,74 tok/s |
| Aceleración vs. CG Dense | 1,99× | 1,98× |
| Aceleración vs. HF Dense | 2,53× | 2,77× |
| Pico (8K, tool_call) | 429,7 tok/s | — |
| Aceleración pico vs. CG Dense | 2,89× | — |
| Aceleración pico vs. HF Dense | 3,66× (FP16) / 4,15× (BF16) | 4,15× |
| Coincidencia exacta greedy | 43/45 (2 empates de bits FP16 a 0,0000) | — |
| Invariancia de rollback | 72/72 (100%) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas reportadas son de aceptación y throughput del drafter.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa aproximadamente 0,3 GB en FP16; debe sumarse la del LFM3-1.7B completo (del orden de 3,4 GB en FP16), por lo que el conjunto requiere alrededor de 4 GB de VRAM.
- GPU recomendada por el autor: una única RTX 3090 para las mediciones reportadas.
- Cabe en GPU de consumo: sí, en RTX 3090 y previsiblemente en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: motor propio del autor con CUDA Graphs (github.com/JoaoZaokk/eagle-spark); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 298,07 tok/s globales en FP16 y pico de 429,7 tok/s en escenarios de 8K con tool_call sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EAGLE-Spark (LFM3-1.7B) | 147,87 M (drafter) | Ventana 4096 + sink 64; extrapolación a 128K | Decodificación especulativa EAGLE con anchor-offset | Apache 2.0 | Hugging Face |
| EAGLE (original) | Depende del modelo base | Depende del modelo base | Decodificación especulativa con árboles de draft | Varía | Repositorios públicos |
| Medusa | Cabezales adicionales sobre el base | Depende del modelo base | Múltiples cabezales de predicción | Varía | Repositorios públicos |
| Lookahead decoding | No aplica (método) | Depende del modelo base | Decodificación paralela sin drafter entrenado | No aplica | Implementaciones públicas |

La comparación directa con EAGLE, Medusa o Lookahead no está disponible en la información proporcionada; los datos de rendimiento de esta ficha son específicos para el acoplamiento con LFM3-1.7B y no son trasladables a otros modelos base.

## Limitaciones y advertencias

- El modelo es un drafter, no un generador autónomo: sin el LFM3-1.7B congelado no produce salidas útiles.
- Solo se ha validado con el modelo base LiquidAI/LFM3-1.7B; no hay evidencia de que funcione con otras arquitecturas.
- El entrenamiento se limitó a contextos de 2K–4K; la extrapolación a 64K y 128K es zero-shot y podría degradarse en dominios distintos a los evaluados.
- No se especifican los idiomas soportados ni la composición del dataset de entrenamiento, por lo que el comportamiento multilingüe es desconocido.
- No hay datos publicados de benchmarks estándar de calidad (MMLU, HumanEval, GSM8K); las métricas reportadas miden aceptación y velocidad, no corrección de la salida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación independiente por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base LFM3-1.7B tiene sus propios términos que deben verificarse por separado.
- El soporte de despliegue se limita al motor propio del autor; no hay integración documentada con frameworks estándar de serving.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/eagle-spark-lfm3-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Código y motor CUDA Graphs: https://github.com/JoaoZaokk/eagle-spark
- Informe técnico: tech_report_eagle_spark.pdf (incluido en el repositorio de Hugging Face)
