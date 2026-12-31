# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT

## Resumen

Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT es un paquete de pesos cuantizados del modelo Inkling 2 Mini, un modelo de lenguaje de arquitectura mixture-of-experts (MoE) desarrollado originalmente por Thinking Machines con 26,39 mil millones de parametros totales y una ventana de contexto configurada de 1.048.576 tokens. Recibe texto e imagenes como entrada (pipeline image-text-to-text).

Esta publicacion, creada por abliter8-ai, parte de una build abliterated (reduccion de rechazos) realizada por 3MPER0RR y aplica una cuantizacion FITQ 2.0 a 3,5 bits por peso (bpw) empaquetada en un unico contenedor nativo `.basalt` de 13,64 GB para el motor Basalt. Incluye un borrador especulativo DFlash2 y sumas SHA256.

Su relevancia radica en que permite ejecutar un MoE de 26,39B con contexto de 1M tokens en GPUs de consumo con 16 GB de VRAM, con tasas de generacion de hasta 199,1/215,7 tok/s en una RTX 5070 Ti y sin caidas registradas (0 stalls) en las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (looped-MoE), 128 expertos enrutados por capa con 8 seleccionados por token |
| Parametros totales | 26,39 mil millones (26,7B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (16.384 tokens usados en las pruebas ejecutadas) |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (9.360 matrices; codigos `fitq_t4`, `fitq_fq2`, `fitq_fq3`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor nativo `.basalt` (monoarchivo, 13,64 GB / 12,70 GiB) con borrador especulativo DFlash2 |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts apilado en bucle ("looped-MoE") de 26,39B parametros con 128 expertos enrutados por capa y 8 expertos seleccionados por token. Acepta entrada multimodal de texto e imagen y tiene una ventana de contexto configurada de 1.048.576 tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion FITQ 2.0: asignacion Trellis con 3,5 bpw sobre 9.360 matrices, que alcanza una perplejidad de 5,4853 frente a 5,5891 de la referencia BF16, con un KLD medio de 0,0394 (mediana 0,0173, p90 0,0898). El paquete incorpora un borrador especulativo DFlash2 para decodificacion especulativa. La build de partida aplica abliteration (reduccion de rechazos) del autor 3MPER0RR.

## Capacidades

- Generacion de texto con contexto largo de hasta 1.048.576 tokens configurados.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Comportamiento de refusal reducido por la build abliterated: 0,0% de rechazo segun evaluacion LLM-judge en las pruebas del autor.
- Decodificacion especulativa mediante el borrador DFlash2 integrado.
- Ajuste de instrucciones: resultados de IFEval de 9/10 en las pruebas declaradas.
- Razonamiento matematico y de codigo: MATH 10/10 y LiveCodeBench 6/10 en las pruebas declaradas.
- Conocimiento general evaluado con MMLU 10/10 en las pruebas declaradas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (la model card remite a un AGENTS.md de configuracion).

## Casos de uso

- Analisis de documentos extensos: el contexto configurado de 1.048.576 tokens permite procesar libros completos, expedientes o repositorios enteros en una sola pasada sin fragmentacion agresiva.
- Asistente multimodal de consulta de imagenes: el modelo acepta texto e imagenes, y su cuantizacion de 13,64 GB cabe en GPU de 16 GB, lo que resulta idoneo para despliegues locales de descripcion y pregunta-respuesta sobre capturas o fotografias.
- Despliegue local en equipos de consumo: con 13,64 GB de pesos, se puede ejecutar en RTX 5070 Ti o RTX 5060 Ti de 16 GB, con tasas declaradas de 199,1/215,7 tok/s y 128,2/134,6 tok/s respectivamente, adecuado para estaciones de trabajo individuales.
- Procesamiento por lotes en servidor: los datos del autor muestran un rendimiento de 344,1 tok/s con B=8 en RTX 5070 Ti y 1.998 pp/s en 16K NIAH, util para generacion masiva en pipelines offline.
- Aplicaciones que requieren baja tasa de rechazo: al tratarse de una build abliterated con 0,0% de refusal medido por LLM-judge, encaja en flujos creativos o de investigacion donde los filtros de negativa interfieren con la tarea.
- Evaluacion e investigacion comparativa: el paquete permite reproducir resultados de cuantizacion (PPL, KLD) frente a la referencia BF16 y estudiar el efecto de FITQ 2.0 a 3,5 bpw en un MoE de 26,39B.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad (PPL) | 5,4853 | Referencia BF16: 5,5891 |
| KLD medio | 0,0394 | Mediana 0,0173; p90 0,0898 |
| Uniforme 4K | 87,5% (35/40) | Grupo de pruebas del autor |
| Rechazo LLM-judge | 0,0% | Control MLX: 10,8% |
| LiveCodeBench | 6/10 | Pruebas del autor |
| MATH | 10/10 | Pruebas del autor |
| MMLU | 10/10 | Pruebas del autor |
| IFEval | 9/10 | Pruebas del autor |
| Throughput RTX 5070 Ti (s8) | 199,1 / 215,7 tok/s | B=8: 344,1 tok/s; 16K NIAH: 1.998 pp/s |
| Throughput RTX 5060 Ti (s8) | 128,2 / 134,6 tok/s | B=8: 198,3 tok/s |
| Throughput GB10 (s8) | 61,2 / 79,8 tok/s | C12: 201,8 tok/s |

Comparacion de flujos: 0 stalls en los tres equipos probados, frente a 7 stalls y 85,0% en el control Apple M1 Max Metal FA.

## Requisitos de hardware

- VRAM estimada: 13,64 GB de pesos (12,70 GiB) en el contenedor `.basalt`, mas memoria para el borrador DFlash2 y la cache KV; cabe en GPUs de 16 GB.
- GPUs probadas oficialmente: NVIDIA GeForce RTX 5070 Ti (16 GB GDDR7), NVIDIA GeForce RTX 5060 Ti (16 GB GDDR7) y NVIDIA GB10 Grace Blackwell Superchip (128 GB de memoria unificada).
- GPU de consumo: si, en modelos de 16 GB (serie RTX 50 de 16 GB).
- Opciones de despliegue: motor Basalt (engine `basalt-fitq2-7096f58500` y `basalt-fitq2-29120ad`). No se documentan opciones en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (hasta 215,7 tok/s en RTX 5070 Ti, 134,6 tok/s en RTX 5060 Ti, 79,8 tok/s en GB10).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT | 26,39B (MoE) | 1.048.576 | `.basalt` (FITQ 2.0, 13,64 GB) | Apache 2.0 | Este repositorio |
| 3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated | 26,39B (MoE) | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw | 26,39B (MoE) | 1.048.576 | FITQ 2.0 | Apache 2.0 | Hugging Face (modelo base) |

Las alternativas son variantes del mismo modelo (referencia BF16 y pack FITQ 2.0 sin motor Basalt). No se han proporcionado datos de otros modelos comparables de distinta familia.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica una eliminacion parcial de los filtros de seguridad; puede producir contenidos que la version original rechazaria. Se declara 0,0% de refusal en la evaluacion del autor.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de hallucinations especificas de esta cuantizacion.
- Idiomas soportados no disponibles en la informacion.
- La cuantizacion a 3,5 bpw introduce desviacion frente al BF16 (KLD medio 0,0394, p90 0,0898); no es una replica exacta del modelo original.
- El formato `.basalt` y el borrador DFlash2 son especificos del motor Basalt; no hay soporte documentado para otras librerias de inferencia.
- La licencia Apache 2.0 no impone restricciones comerciales en la informacion disponible, pero la cadena de builds (Thinking Machines, 3MPER0RR, abliter8-ai) conviene verificarla antes de produccion.
- Las cifras de rendimiento y calidad provienen de pruebas del propio autor (3 ejecuciones registradas); no se han publicado resultados independientes.
- La ventana de 1.048.576 tokens es la configuracion declarada, pero las pruebas registradas usaron 16.384 tokens; el rendimiento y la calidad en contextos cercanos a 1M no estan verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT
- Modelo base FITQ2: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Modelo de partida (3MPER0RR abliterated BF16): https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Motor Basalt: https://github.com/abliter8-ai/basalt
- Coleccion FITQ2 · Qwen 3.8 & Inkling 2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Archivo de pesos: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT/blob/ea2052480297de43170fff68511edb1074f6dff0/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT.basalt
- Arbol de archivos: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT/tree/ea2052480297de43170fff68511edb1074f6dff0
