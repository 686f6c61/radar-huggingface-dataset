# Aconium/Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF es una cuantizacion GGUF de tipo mixto publicada por el usuario Aconium sobre el checkpoint abliterado AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF, derivado a su vez de Qwen/Qwen4-35B-A3B. El modelo es un transformer de arquitectura MoE (mezcla de expertos) con 56.376.690.560 parametros totales en pesos y aproximadamente 35B en la denominacion del autor (3B activos por token segun el sufijo A3B). El repositorio ocupa 31,4 GB e incluye un archivo principal de 30,5 GB mas un proyector de vision F16 de 0,9 GB.

El objetivo de esta variante no es mejorar la calidad respecto al original, sino optimizar el rendimiento en escenarios de offload de expertos a CPU sobre procesadores AVX2. Para ello sustituye los tipos i-quant (IQ3_S, IQ2, IQ3_XXS, IQ1_M) por K-quants (Q4_K, Q3_K) exclusivamente en los tensores de expertos enrutados (`ffn_up/gate/down_exps`) de las capas 0 a 24, que son las que se ejecutan en CPU con `--n-cpu-moe 24`. El resultado, segun el autor, es un 13-14 % mas rapido que el RCO IQ3_S original en una RTX 3060 de 12 GB con un Ryzen 5 5600G, con una divergencia KL equivalente (0,119 frente a 0,117) y usando 6 hilos en lugar de 11.

Es relevante para desarrolladores que quieran ejecutar un MoE de ~35B en GPUs de consumo de 12 GB mediante llama.cpp o LM Studio, sacrificando algo de fidelidad frente a Q8_0 (KLD 0,119) a cambio de velocidad y menor presion de CPU. Es un modelo "uncensored/abliterated", es decir, con las capas de rechazo modificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B en la denominacion del autor |
| Parametros activos | ~3B (sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | 64K segun la configuracion recomendada por el autor; maximo nativo no disponible |
| Tipos de cuantizacion | GGUF mixto: layout RCO IQ3_S con Q4_K/Q3_K en expertos enrutados de capas 0-24; Q8_0 en tensores BF16; iq4_nl en embeddings por capa; KV cache f16 o q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo MoE con aproximadamente 56,4 mil millones de parametros totales y unos 3 mil millones activos por token. Sobre ese checkpoint, AtomicChat aplico abliteration (eliminacion de direcciones de rechazo en los pesos) y una reorganizacion de cuantizacion denominada RCO. Aconium parte del Q8_0 del mismo checkpoint y mantiene la asignacion de tipos por tensor de RCO en todas las capas excepto en los expertos enrutados (`ffn_up/gate/down_exps`) de las capas 0-24, donde aplica Q4_K a los IQ3_S/IQ3_XXS y Q3_K a los IQ2_*/IQ1_M. La matriz de importancia (imatrix) es la de Unsloth para el modelo base, convertida al formato legado `.dat` para que la pudiera leer el cuantizador de ik_llama.cpp.

La innovacion tecnica clave es el analisis de cuellos de botella: el autor observa que IQ3_S (28,1 GB) rendia igual que IQ4_XS (35,4 GB) pese a ser mas pequeno, y mediante una prueba variando hilos (6, 9, 11, 12) demuestra que IQ4_XS esta limitado por memoria (rendimiento plano) mientras IQ3_S escala con hilos, lo que indica que esta limitado por computo al decodificar las rejillas de busqueda de los i-quants. Los K-quants se desempaquetan mucho mas barato en AVX2, de ahi la sustitucion solo en las capas que se ejecutan en CPU. La cuantizacion se realizo con el cuantizador de ik_llama.cpp (unos 16 minutos y 2 GB de RAM) y el resultado usa solo tipos estandar, por lo que carga en llama.cpp mainline y LM Studio. No se dispone de informacion sobre el dataset de entrenamiento, tokens vistos, RLHF/DPO ni detalles del proceso de abliteration.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, con etiquetas de razonamiento del modelo base (etiquetas think) segun el tag `conversational` y la naturaleza Qwen4.
- Razonamiento y matemematicas: capacidades heredadas del modelo base Qwen4-35B-A3B; no hay benchmarks publicados en esta ficha que las cuantifiquen.
- Generacion de codigo: capacidad esperable del modelo base, no verificada en esta cuantizacion.
- Vision: el repositorio incluye `mmproj-Qwen4-35B-A3B-F16.gguf` (0,9 GB) procedente del repo original, lo que habilita entrada de imagenes en llama.cpp/LM Studio; el autor probo respuestas identicas con mmproj Q8_0 frente a F16 en texto y graficos.
- Modo "uncensored/abliterated": el checkpoint base tiene las capas de rechazo modificadas, por lo que reduce las negativas a peticiones sensibles (ver limitaciones).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no reporta evaluacion por idioma.
- Modo de pensamiento explicito: no disponible como funcionalidad documentada en esta ficha.

## Casos de uso

- Inferencia local de un MoE de ~35B en GPU de 12 GB: con `--n-cpu-moe 24`, 6 hilos, KV f16 y flash attention, el modelo cabe en una RTX 3060 12 GB dejando ~640 MB de VRAM libre, lo que permite ejecutar un modelo de esta escala en hardware de consumo.
- Asistente conversacional de escritorio con contexto largo: la configuracion recomendada soporta 64K de contexto con KV f16, adecuada para sesiones de chat extensas o analisis de documentos largos en local.
- Analisis de imagenes y graficos: gracias al mmproj F16 incluido, se pueden pasar capturas, diagramas o graficos al modelo; el autor verifico respuestas identicas entre mmproj Q8_0 y F16 en imagenes de texto y graficos.
- Entornos con CPU limitada o compartida: al requerir solo 6 hilos en lugar de 11 (frente al RCO IQ3_S), deja mas CPU libre para otras tareas del sistema, util en estaciones de trabajo donde la CPU tambien se usa para compilacion o servidores ligeros.
- Prototipado de aplicaciones que requieren contenido sin filtros: el caracter abliterated lo hace adecuado para investigacion sobre seguridad, red teaming y evaluacion de modelos sin capas de rechazo, siempre con las advertencias legales correspondientes.
- Despliegue en LM Studio o llama.cpp mainline: al usar solo tipos GGUF estandar, se integra sin parches en LM Studio, llama.cpp y herramientas compatibles, lo que facilita pipelines de prueba locales.
- Comparacion de estrategias de cuantizacion: el repositorio documenta KLD, PPL y velocidades de varias cuantizaciones (IQ4_XS, RCO IQ3_S, C, B, A), por lo que sirve como referencia para decidir el equilibrio calidad/velocidad en MoE con offload.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no ejecuto benchmarks de tareas ni pruebas de rechazo sobre la variante C.

Si se publican metricas de calidad de cuantizacion (KLD frente a Q8_0 con llama-perplexity sobre 3 x 8192 tokens de Moby-Dick):

| Cuantizacion | Tamano | KLD medio | KLD 99% | Mismo top token | PPL (Q8 = 1,503) |
|---|---|---|---|---|---|
| IQ4_XS | 35,4 GB | 0,045 | no disponible | 96,4% | 1,530 |
| RCO IQ3_S | 28,1 GB | 0,117 | 2,45 | 93,7% | 1,608 |
| C (expertos CPU Q4_K/Q3_K) | 30,5 GB | 0,119 | 2,63 | 93,7% | 1,659 |
| B (solo tipos ik) | no disponible | 0,143 | 2,95 | 92,9% | 1,675 |
| A (expertos CPU Q3_K/Q2_K) | 27,9 GB | 0,150 | 3,18 | 92,9% | 1,695 |

Metricas de velocidad (LM Studio, KV f16, flash attention, contexto 64K, RTX 3060 12 GB + Ryzen 5 5600G):

| Configuracion | Capas de expertos en CPU | Hilos | Corto (tok/s) | Prompt (tok/s) | 30K ctx (tok/s) | VRAM libre |
|---|---|---|---|---|---|---|
| IQ4_XS (KV q8) | 28 | 6 | 31,8 | 956 | 27,0 | 360 MB |
| RCO IQ3_S | 23 | 11 | 32,4 | 1219 | 30,7 | 453 MB |
| C | 24 | 6 | 36,9 | 1093 | 34,8 | 642 MB |
| A | 23 | 6 | 39,7 | 1204 | 37,4 | 440 MB |

El autor senala que las barras de error del KLD medio son de aproximadamente ±0,005, por lo que C y RCO IQ3_S empatan en calidad, mientras que IQ4_XS sigue claramente mas cerca de Q8_0. Las velocidades son de una sola ejecucion, con una variacion esperada de ±1 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: con la configuracion recomendada (`--n-cpu-moe 24`, KV f16, flash attention) cabe en 12 GB dejando ~640 MB libres. El archivo principal ocupa 30,5 GB, por lo que el resto se ejecuta desde RAM del sistema via offload de expertos a CPU.
- GPU recomendadas: RTX 3060 12 GB es el hardware de referencia probado por el autor; se espera funcionamiento en cualquier GPU con >=12 GB (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100), aunque no hay mediciones publicadas en esas tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas, siempre que se acepte el offload de expertos a CPU.
- CPU recomendada: AVX2 como minimo (el autor usa Ryzen 5 5600G); con AVX-512 o RAM mas rapida el beneficio de la sustitucion de i-quants por K-quants podria ser menor.
- Opciones de despliegue: llama.cpp mainline y LM Studio (confirmados por el autor); ik_llama.cpp tambien carga el archivo pero el autor reporta peor rendimiento en 12 GB por el mayor buffer de computo (unos 2 GB extra de VRAM que fuerzan 3-5 capas adicionales de expertos a CPU). vLLM, TGI y Ollama no estan confirmados en la informacion disponible, aunque el formato GGUF estandar es compatible con Ollama.
- Latencia y throughput: 36,9 tok/s en generacion corta, 1093 tok/s en procesamiento de prompt y 34,8 tok/s con contexto de 30K, medidos en RTX 3060 12 GB + Ryzen 5 5600G con 6 hilos.
- Nota sobre KV cache: el autor mide que pasar de KV f16 a q8_0 tiene un KLD de 0,0099 con 98,0 % de mismo top token, por lo que es un ahorro de memoria casi gratuito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RCO-cpuC (esta ficha) | 56,4B totales / ~3B activos | 64K (configuracion recomendada) | 36,9 tok/s corto, KLD 0,119 vs Q8_0 (RTX 3060 12 GB) | Apache 2.0 | Hugging Face, GGUF |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF (RCO IQ3_S) | 56,4B totales / ~3B activos | no disponible | 32,4 tok/s corto, KLD 0,117 vs Q8_0 (mismo hardware) | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base original) | 56,4B totales / ~3B activos | no disponible | no disponible | Apache 2.0 (segun el autor) | Hugging Face |
| IQ4_XS del mismo checkpoint | 56,4B totales / ~3B activos | no disponible | 31,8 tok/s corto, KLD 0,045 vs Q8_0, 35,4 GB | Apache 2.0 | Hugging Face, GGUF |

El modelo se posiciona entre RCO IQ3_S (menos VRAM libre, mas hilos necesarios, misma calidad) e IQ4_XS (mejor calidad, mas tamano, limitado por RAM). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el checkpoint base ha sido sometido a abliteration, lo que elimina direcciones de rechazo y puede aumentar la probabilidad de respuestas daninas, sesgadas o inapropiadas. No hay evaluaciones de sesgo publicadas.
- Riesgo de alucinacion: no se han realizado evaluaciones de fidelidad ni de alucinacion en esta cuantizacion; el autor indica que no ejecuto benchmarks de tareas.
- Limitaciones de contexto o idioma: no se documenta el maximo nativo de contexto; 64K es la configuracion probada por el autor. No hay informacion sobre rendimiento por idioma ni sobre el espanol en particular.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter abliterated traslada al usuario la responsabilidad sobre el contenido generado y sobre el cumplimiento de normativa aplicable (por ejemplo, en la UE, el Reglamento de IA).
- Caveats para produccion: las mediciones de velocidad son de una sola maquina (RTX 3060 12 GB + Ryzen 5 5600G) y una sola ejecucion, con ±1 tok/s de ruido. El KLD se calculo sobre unos 25K tokens de una novela, por lo que el PPL absoluto es bajo y solo deben compararse rankings, no valores absolutos.
- El archivo se renombro para terminar en `IQ3_S` por compatibilidad de deteccion, pero su contenido es mixto (IQ3_S con K-quants en expertos CPU); algunas herramientas podrian clasificarlo incorrectamente.
- ik_llama.cpp rinde peor en 12 GB segun el autor (necesita ~2 GB extra de VRAM para el buffer de computo y fuerza mas capas de expertos a CPU); se recomienda llama.cpp mainline o LM Studio.
- En CPUs con AVX-512 o RAM mas rapida, la ventaja de esta cuantizacion frente a RCO IQ3_S podria reducirse o desaparecer.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aconium/Qwen4-35B-A3B-Uncensored-RCO-cpuC-GGUF
- Modelo base intermedio (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Modelo base original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor AtomicChat: https://huggingface.co/AtomicChat
- Perfil del autor Qwen: https://huggingface.co/Qwen
- Cuantizador ik_llama.cpp: no disponible como enlace en la informacion proporcionada
- imatrix de Unsloth: no disponible como enlace en la informacion proporcionada
