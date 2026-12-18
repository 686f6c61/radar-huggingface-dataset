# mjsxi/Inkling-2-Mini-MLX-4bit-Compact

## Resumen

Inkling-2-Mini-MLX-4bit-Compact es una cuantizacion mixta en 4 bits del modelo Thinking Machines Inkling 2 Mini, publicada por el usuario mjsxi y optimizada para Apple Silicon mediante MLX-Serve. El modelo base es una arquitectura MoE (Mixture of Experts) con 26.400 millones de parametros totales y 3.400 millones activos, disenada para tareas de razonamiento multimodal (image-text-to-text) con un contexto arquitectonico maximo de 1.048.576 tokens.

La cuantizacion reduce el peso principal de 18,18 GiB a 14,77 GiB (un 18,8% menos) manteniendo los expertos enrutados NVFP4 originales y el cabezal de borrador DSpark byte a byte, mientras que las proyecciones de atencion pasan a 4 bits afines y los embeddings y el cabezal de salida a 8 bits. El resultado es un modelo que cabe en Macs de gama alta con memoria unificada y que acelera la decodificacion un 38% respecto al original (124,1 tok/s frente a 89,9 tok/s en un M5 Max).

Es relevante ahora porque demuestra que es posible comprimir un MoE multimodal de 26B a ~15 GiB con una perdida minima de fidelidad (aumento de perplejidad del 1,5% y acuerdo top-1 del 93,6%), habilitando inferencia local de contexto largo en hardware de consumo Apple. El autor marca esta version como obsoleta y recomienda la variante iQ Compact.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion y torre de vision; decodificacion especulativa DSpark |
| Parametros totales | 26.400 millones |
| Parametros activos | 3.400 millones |
| Longitud de contexto | 1.048.576 tokens (maximo arquitectonico); validacion completa no verificada |
| Tipos de cuantizacion | Mixta: NVFP4 nativo (expertos capas 0-19), 4 bits afines (expertos 20-23, proyecciones de atencion), 8 bits afines (embeddings, cabezal de salida), BF16 sin cambios (torre de vision), DSpark sin cambios; grupo 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); 1.567 tensores en tres shards |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 26,4B de parametros totales y 3,4B activos por token, lo que permite un coste de computo por token cercano al de un modelo denso de ~3,4B pese a la capacidad total. Incorpora una torre de vision para entrada image-text-to-text y un cabezal de borrador DSpark que habilita decodificacion especulativa nativa, verificada con caches KV de BF16, 8 bits y 4 bits. La cuantizacion conserva los expertos enrutados NVFP4 originales (capas 0-19) y el DSpark byte a byte, y aplica cuantizacion afin de 4 y 8 bits con tamano de grupo 64 al resto de componentes; la arquitectura, el tokenizador y la plantilla de chat no se modifican.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La unica evaluacion de fidelidad publicada es una comparacion KLD sobre 14.438 posiciones de token con teacher forcing de ocho ficheros de corpus congelados: perplejidad 5,509 en el original frente a 5,589 en el compacto, con un KLD medio de 0,0199 y un 93,6% de acuerdo top-1. El autor advierte que estas metricas miden fidelidad de cuantizacion, no precision en tareas downstream.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal image-text-to-text mediante torre de vision (soporte retenido pero no evaluado en benchmarks).
- Razonamiento analitico y ejecucion de analisis asistido por herramientas, segun el benchmark sintetico del autor.
- Decodificacion especulativa nativa DSpark para reducir latencia en generacion autoregresiva.
- Contexto arquitectonico de hasta 1.048.576 tokens, adecuado para documentos y conversaciones extensas.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el benchmark de analisis asistido por herramientas sugiere uso con herramientas.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con hasta 1.048.576 tokens de contexto arquitectonico, el modelo puede procesar informes, contratos o bases de codigo extensas en un Mac con memoria unificada suficiente, manteniendo el dato dentro del dispositivo.
- Atencion al cliente automatizada multi-turno: el contexto largo permite conservar historiales de conversacion extensos sin truncamiento, y el MoE de 3,4B activos mantiene un coste de generacion moderado por turno.
- Asistente de analisis de datos con herramientas: el benchmark del autor evalua escenarios de analisis asistido por herramientas y ejecucion analitica, donde el modelo completo alcanzo un 100% de precision en los ensayos completados; encaja en flujos de interpretacion estadistica asistida.
- Prototipado de aplicaciones multimodales en Apple Silicon: la entrada image-text-to-text permite construir demos de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados sin salir del ecosistema MLX.
- Inferencia local con privacidad en portatiles de gama alta: el modelo cabe en Macs con 64 GB o mas de memoria unificada usando cache KV de 8 bits (unos 16,9 GiB a 64K de contexto), lo que habilita despliegues offline en entornos con requisitos de confidencialidad.
- Evaluacion de cuantizacion y reproducibilidad: el repositorio incluye el script del conversor y detalles de cuantizacion, util para investigadores que quieran reproducir la conversion o comparar variantes de cuantizacion sobre el mismo modelo base.
- Generacion de codigo y razonamiento tecnico: aunque no hay benchmarks de codigo publicados, el modelo base de 26,4B con 3,4B activos y contexto de 1M es aplicable a tareas de asistencia de codigo en editor, siempre que se valide la calidad en el caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion y de rendimiento de inferencia:

| Metrica | Original | Compact | Diferencia |
|---|---:|---:|---:|
| Pesos principales | 18,18 GiB | 14,77 GiB | -18,8% |
| Perplejidad | 5,509 | 5,589 | +1,5% |
| KLD medio | — | 0,0199 | — |
| Acuerdo top-1 | — | 93,6% | — |
| Decode (tok/s, M5 Max) | 89,9 | 124,1 | +38,0% |
| Prefill (tok/s, M5 Max) | 640,0 | 714,5 | +11,6% |

Rendimiento de cache KV medido en M5 Max a ~4K de contexto con DSpark activado:

| Precision KV | Decode (tok/s) | Prefill (tok/s) |
|---|---:|---:|
| BF16 | 137,8 | 3.658,8 |
| 8 bits (recomendado) | 118,6 | 3.647,1 |
| 4 bits | 118,6 | 3.658,8 |

Benchmark sintetico de razonamiento analitico (300 ensayos, 23 escenarios sinteticos, BF16 KV, temperatura 0,2, top-p 0,95):

| Metrica | Original | Compact |
|---|---:|---:|
| Ensayos completados | 65/75 | 62/75 |
| Tasa de finalizacion | 86,7% | 82,7% |
| Precision en ensayos completados | 100% | 100% |

El autor advierte que el benchmark sintetico tiene repeticiones limitadas, puntuacion automatizada imperfecta y metadatos incompletos; ambos modelos fallaron en descubrir relaciones retardadas y no lineales, y el compacto rindio peor en el escenario de confusores (16,7% frente a 63,3%).

## Requisitos de hardware

- VRAM/memoria unificada estimada con cache KV de 8 bits y DSpark activado: ~16,2 GiB a 32K, ~16,9 GiB a 64K, ~18,2 GiB a 128K, ~20,8 GiB a 256K, ~26,1 GiB a 512K y ~36,6 GiB a 1M de contexto (estimaciones teoricas, sin buffers temporales ni sobrecarga del sistema).
- GPU recomendadas: Apple Silicon con memoria unificada; verificado en un Apple M5 Max con 128 GB. El autor no recomienda Macs de 24 GB por fallos observados de admision de memoria y sugiere 64 GB o mas para intentar inferencia a contexto completo con KV de 8 bits.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada suficiente (64 GB o mas para contexto largo); no hay datos de compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX-Serve (v26.12.2 probado, via CLI o app macOS); compatibilidad fuera de MLX-Serve no validada. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 124,1 tok/s de decodificacion y 714,5 tok/s de prefill en M5 Max con 128 GB; con KV de 8 bits a ~4K de contexto, 118,6 tok/s de decode y 3.647,1 tok/s de prefill. El rendimiento real varia con hardware, contexto y ajustes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-4bit-Compact | 26,4B totales / 3,4B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Cuantizacion 4 bits mixta, 14,77 GiB de pesos; obsoleto segun el autor |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B totales / 3,4B activos | 1.048.576 | Apache 2.0 | Hugging Face | Pesos principales 18,18 GiB; 89,9 tok/s decode en M5 Max |
| Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated | No disponible | No disponible | Apache 2.0 (segun enlace del autor) | Hugging Face (MLX) | Variante recomendada por el autor en lugar de esta |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor marca esta ficha como obsoleta y recomienda la variante Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated.
- El contexto maximo estable y los requisitos minimos de hardware no estan verificados; el uso de memoria a contexto completo es una estimacion teorica.
- La calidad de la cache KV y el rendimiento en contexto largo no se han evaluado de forma independiente.
- El soporte de vision se conserva pero no se ha evaluado en benchmarks.
- La compatibilidad fuera de MLX-Serve no se ha validado; no hay soporte documentado para otros motores de inferencia.
- No recomendado para Macs de 24 GB por fallos de admision de memoria observados.
- El benchmark de razonamiento analitico es sintetico, con repeticiones limitadas y puntuacion automatizada imperfecta; el compacto rindio peor en el escenario de confusores (16,7% frente a 63,3%).
- Las metricas de fidelidad (KLD, perplejidad, acuerdo top-1) no miden precision en tareas downstream.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las condiciones del modelo base y de los componentes derivados.
- No hay datos de tool calling, function calling ni modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/mjsxi/Inkling-2-Mini-MLX-4bit-Compact
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante recomendada: https://huggingface.co/mjsxi/Inkling-2-Mini-MLX-Serve-iQ-4bit-Compact-Abliterated
- MLX-Serve (repositorio): https://github.com/ddalcu/mlx-serve
- Script de conversion: https://github.com/ddalcu/mlx-serve/blob/v26.12.2/tests/convert_inkling2.py
