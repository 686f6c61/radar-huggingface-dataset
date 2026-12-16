# FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF

## Resumen

Inkling 2 Mini Vortiax Flow GGUF es un empaquetado del modelo base Inkling 2 Mini de Thinking Machines, cuantizado por Unsloth en formato UD-Q2_K_XL y adaptado por FJ-Martinez para funcionar con Vortiax Flow, un fork de llama.cpp que permite la ejecución de modelos MoE mediante streaming de expertos desde el SSD. El modelo tiene 26.200 millones de parámetros totales con 3.400 millones activos por token (5.400 millones efectivos con el bucle de capas), lo que lo sitúa en la categoría de modelos MoE de tamaño medio.

La innovación principal es que, pese a sus 26B parámetros, el modelo puede ejecutarse completamente offline en un iPhone 18 Pro Max con 12 GB de memoria, manteniendo solo ~1 GB de pesos residentes y una caché de ~4 GB de expertos, mientras el resto de los ~7,9 GB de expertos se lee bajo demanda desde el SSD. El rendimiento medido alcanza 19,1 tokens por segundo en generación con prompts cortos y 291 tokens por segundo en prefill con prompts largos (2.763 tokens).

Es relevante porque demuestra la viabilidad de ejecutar modelos MoE de gran tamaño en dispositivos móviles mediante streaming de expertos, abriendo la puerta a aplicaciones de IA de alta calidad sin conexión y con privacidad total. El archivo GGUF incluye optimizaciones específicas: reorganización de tensores, cabeza de salida podada y un predictor aprendido de expertos que anticipa qué expertos se usarán en la siguiente capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con bucle de capas (capas 6-17 aplicadas 3 veces por token) |
| Parametros totales | 26.200 millones (26.369.574.096 según metadatos del Hub) |
| Parametros activos | 3.400 millones por token (5.400 millones efectivos con el bucle de capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-Q2_K_XL (sin recuantizar respecto al original de Unsloth) |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con predictor integrado en tensor I8 `vx.pred.n1`; predictor también en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini de Thinking Machines emplea una arquitectura MoE (Mixture of Experts) con 26,2B parámetros totales y 3,4B activos por token. Una característica distintiva es el bucle de capas: las capas centrales (6-17) se aplican tres veces por token, resultando en 48 aplicaciones de capa sobre 24 capas físicas, lo que eleva los parámetros efectivos a 5,4B. Esta arquitectura recurrente permite aumentar la profundidad efectiva sin incrementar el número de capas físicas.

La cuantización UD-Q2_K_XL de Unsloth mantiene los valores de pesos originales sin recuantizar; el repackaging para Vortiax Flow solo reorganiza los tensores (tensores residentes primero, expertos enrutados al final), añade una copia podada de la cabeza de salida y un predictor aprendido de expertos. El predictor (`vx.pred.n1`, 14 MB) es un modelo ridge por transición de capa entrenado sobre 164 conversaciones (100 de texto, 64 de código; inglés y español) trazadas en este modelo, con una tasa de acierto top-8 del 72,6% en conversaciones reservadas frente al 58,6% de reutilizar el router. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Razonamiento y respuesta a prompts multi-turno (etiquetas think mencionadas en la model card del modelo base, aunque no se detallan en la información disponible).
- Ejecución offline completa en dispositivos móviles (iOS/iPhone) mediante streaming de expertos desde SSD.
- Inferencia con cuantización agresiva (Q2_K_XL) manteniendo calidad cercana a Q8 (86,4% de coincidencia en top token, KLD medio de 0,093).
- Capacidad de escribir únicamente en alfabeto latino con la cabeza podada por defecto (inglés, español, francés, alemán, portugués, italiano); para otros scripts (chino, japonés, cirílico) es necesario activar la cabeza completa con `LLAMA_VOCAB_FULL_HEAD=1`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede gestionar conversaciones multi-turno completamente sin conexión a internet, manteniendo ~1 GB de pesos residentes y leyendo expertos desde el SSD bajo demanda. Es adecuado para aplicaciones de privacidad donde los datos no deben salir del dispositivo.
- Generación de texto en español técnico: el modelo ha sido evaluado con ~15.000 tokens de texto técnico en español, mostrando una perplejidad solo un 6,9% superior a la cuantización Q8, lo que lo hace viable para documentación técnica y asistencia en español.
- Prototipado de aplicaciones de IA en dispositivos con recursos limitados: gracias al streaming de expertos, desarrolladores pueden probar modelos de 26B parámetros en hardware con 12 GB de RAM, algo inviable con carga completa en memoria.
- Investigación sobre predicción de expertos en MoE: el predictor aprendido (`vx.pred.n1`) se publica por separado en `predictors/` (formatos VPR2 y safetensors BF16), permitiendo estudiar, reutilizar o reentrenar el predictor sin parsear el GGUF.
- Evaluación de cuantizaciones agresivas: el archivo permite comparar el rendimiento de UD-Q2_K_XL frente a Q8_K_XL mediante `llama-perplexity --kl-divergence`, con métricas publicadas (KLD medio 0,093, mediana 0,054, p99 0,655).
- Despliegue en entornos con memoria muy restringida: el formato GGUF es compatible con llama.cpp y sus derivados, y el modelo puede ejecutarse en GPUs consumer o en CPU con las limitaciones de velocidad correspondientes.
- Generación de código en conversaciones: el predictor fue entrenado con 64 conversaciones de código, lo que sugiere capacidad para asistencia de programación, aunque no se publican benchmarks específicos de código.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Generacion (prompt 82 tokens, iPhone 18 Pro Max) | 19,1 tok/s |
| Generacion (prompt 762 tokens) | 17,8 tok/s |
| Generacion (prompt 2.763 tokens, v0.2) | 18,8 tok/s |
| Prefill (prompt 82 tokens) | 47 tok/s |
| Prefill (prompt 762 tokens) | 107 tok/s |
| Prefill (prompt 2.763 tokens, v0.2) | 291 tok/s |
| Time to first token (prompt 82 tokens) | 1,8 s |
| Time to first token (prompt 762 tokens) | 7,1 s |
| Time to first token (prompt 2.763 tokens, v0.2) | ~9,5 s |
| Mejor generacion con prompt corto (telefono frio) | 19,9 tok/s |

Calidad de cuantizacion (referencia: Unsloth UD-Q8_K_XL, ~15.000 tokens de texto tecnico en espanol):

| Metrica | UD-Q2_K_XL (este archivo) | Ora 2.6 bpw (comparacion) |
|---|---|---|
| Tamano | 9,14 GB | 8,45 GB |
| KLD medio | 0,093 | 0,139 |
| KLD mediana | 0,054 | 0,084 |
| KLD p99 | 0,655 | 0,939 |
| Mismo top token que Q8 | 86,4% | 82,9% |
| PPL / PPL(Q8) | 1,069 | 1,086 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF ocupa 9,25 GB (9.246.769.152 bytes). En iPhone 18 Pro Max (12 GB), el motor mantiene ~1 GB de pesos residentes y una caché de ~4 GB de expertos en memoria GPU compartida; el resto (~7,9 GB de expertos) se lee desde el SSD bajo demanda.
- GPU recomendadas: no se especifican GPU de escritorio en la informacion proporcionada. El caso de uso principal documentado es iPhone 18 Pro Max (A20 Pro, 12 GB).
- Cabe en GPU consumer: no disponible en la informacion proporcionada (el modelo esta disenado para streaming de expertos, no para carga completa en VRAM).
- Opciones de despliegue: Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD, repositorio en GitHub). Compatible con llama.cpp en general para el formato GGUF, aunque las optimizaciones de streaming y el predictor solo las lee Vortiax Flow.
- Latencia y throughput estimados: en iPhone 18 Pro Max, 19,1 tok/s de generacion con prompt de 82 tokens y 291 tok/s de prefill con prompt de 2.763 tokens (v0.2). El prefill se procesa en lotes; prompts de 1.024 tokens o mas usan prefill de capa completa (lotes de 2.048 tokens) desde la version v0.2 del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Vortiax Flow GGUF (este) | 26,2B totales / 3,4B activos (5,4B efectivos) | No disponible | Apache 2.0 | Hugging Face (GGUF) | Optimizado para streaming de expertos en iPhone |
| Inkling 2 Mini (base, Thinking Machines) | 26,2B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar ni optimizar para movil |
| Inkling 2 Mini GGUF (Unsloth) | 26,2B totales / 3,4B activos | No disponible | Apache 2.0 | Hugging Face | Cuantizaciones UD-Q2_K_XL, UD-Q8_K_XL, etc. sin predictor ni reorganizacion |
| Ora 2.6 bpw (comparacion en model card) | No disponible | No disponible | No disponible | No disponible | Cuantizacion alternativa de 8,45 GB con peor KLD (0,139 vs 0,093) |

## Limitaciones y advertencias

- La cabeza de salida podada por defecto limita la escritura a alfabeto latino (ingles, espanol, frances, aleman, portugues, italiano); no puede escribir chino, japones ni cirilico salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, lo que aumenta el uso de memoria en ~100 MB.
- La cuantizacion Q2_K_XL introduce perdida de calidad medible: KLD medio de 0,093 frente a Q8, con un 13,6% de tokens donde el top token difiere de Q8. La evaluacion se realizo solo con texto tecnico en espanol (~15.000 tokens), por lo que el comportamiento en otros dominios o idiomas no esta caracterizado.
- El predictor de expertos tiene una tasa de acierto top-8 del 72,6% en conversaciones reservadas; el 27,4% restante implica lecturas de SSD no anticipadas que pueden aumentar la latencia.
- El modelo esta disenado para Vortiax Flow; otras implementaciones de llama.cpp no aprovecharan el predictor ni la reorganizacion de tensores, y podrian requerir cargar el archivo completo en memoria.
- El rendimiento medido (19-20 tok/s) corresponde a un iPhone 18 Pro Max con 12 GB y A20 Pro; en dispositivos con menos memoria o SSD mas lento el rendimiento puede degradarse significativamente.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada, pero son inherentes a modelos de lenguaje de este tipo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion de Unsloth deben cumplir sus propias condiciones (ambos Apache 2.0 segun la informacion disponible).
- No se dispone de datos sobre longitud de contexto maxima, soporte de tool calling, capacidades de agentes ni benchmarks estandar, lo que limita la evaluacion para casos de uso avanzados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/FJ-Martinez/Inkling-2-Mini-VortiaxFlow-GGUF
- Modelo base (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor Vortiax Flow (GitHub): https://github.com/FJ-Martinez/vortiax-flow
- Predictores publicados: carpeta `predictors/` dentro del repositorio de Hugging Face (archivos `inkling2-mini_n1.vpr` y `inkling2-mini_n1.bf16.safetensors`)
