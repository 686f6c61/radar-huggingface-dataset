# nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF

## Resumen

Inkling-2-Mini Uncensored fast es una cuantizacion GGUF personalizada del modelo thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con capacidad de vision y 26.976 millones de parametros totales. La variante "uncensored" procede de un fine-tune de AtomicChat que elimina la capa de rechazo del modelo original mediante una LoRA de rango 1 aplicada sobre las proyecciones de salida de atencion, las proyecciones down de los expertos y el embedding de tokens. Este repositorio, publicado por nahcmon, redistribuye ese modelo en un unico fichero de 9,24 GB que, junto con el proyector de vision (0,35 GB), cabe integramente en una GPU de 12 GB de VRAM con cache KV de 128k tokens.

La relevancia de esta ficha esta en la ingenieria de cuantizacion: el autor combina cuantizacion con compensacion de error estilo GPTQ, escalas de bloque aprendidas por capa, pesos "plegados" (folded) que fusionan proyecciones que leen la misma entrada y un motor llama.cpp modificado (inkling-fast) para lograr velocidades de decodificacion de 73-82 tok/s en una RTX 3080 Ti, frente a 12,2 tok/s del modelo original con cuantizacion UD-Q4_K_M en llama.cpp estandar. El modelo base es de noviembre de 2026 y la licencia es Apache 2.0.

El modelo esta pensado para despliegue local en hardware de consumo con contexto largo y entrada de imagenes, y su naturaleza "uncensored" implica que responde a peticiones que el original rechaza (lenguaje soez, ficcion oscura y otros), sin capa de seguridad adicional. Los pesos estan repackados para el motor inkling-fast y no cargan en llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (proyector multimodal), atencion con sesgo de posicion relativa ("banded flash attention") |
| Parametros totales | 26.976.357.376 (26,98 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (128k) |
| Tipos de cuantizacion | Fichero unico de 9,24 GB con expertos gate/up en IQ2_XXS..IQ2_S y expertos down en IQ2_XXS..IQ3_XXS por grupo de capas, atencion en Q5_K, cache KV en q4_0; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repackado/folded para el motor inkling-fast; no carga en llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con modulos de vision, derivado de thinkingmachines/Inkling-2-Mini. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esa informacion no esta disponible en el material proporcionado. Lo que si se documenta es el proceso de cuantizacion y ajuste, que constituye la innovacion tecnica principal de este repositorio.

El pipeline de cuantizacion aplica, por este orden: cuantizacion por sensibilidad medida por capa (expertos gate/up en IQ2_XXS..IQ2_S ponderados por matriz de importancia, expertos down en IQ2_XXS..IQ3_XXS por grupo de capas con filas rellenadas, atencion en Q5_K); compensacion de error estilo GPTQ sobre los expertos gate/up usando la covarianza de entrada de la capa (KLD de 0,0491 a 0,0428 al mismo tamano); escalas de bloque aprendidas por capa con codigos congelados y recalibracion con un conjunto 3x mayor de chat y documentos (KLD de 0,0428 a 0,0391); y fusion del edit uncensored de AtomicChat a precision completa (LoRA de rango 1 sobre salida de atencion, proyecciones down de expertos y embedding), recuantizando solo esos tensores. El motor inkling-fast anade pesos plegados (una matmul en lugar de varias), kernel fusionado de mezcla de profundidad, atencion "banded flash" con sesgo relativo calculado dentro del kernel y tiles KV q4_0 descomprimidos al cargar, una mascara de atencion compartida por grafo, kernels fusionados de activacion SiTU, convolucion corta con actualizacion de estado y residual, convolucion dinamica de K/V, clip L2 por fila y router MoE, y un kernel MoE sin gate para multiples conversaciones.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagenes mediante proyector de vision (fotos, capturas de pantalla, pegado de imagenes).
- Procesamiento de contexto largo: 128k tokens con cache KV q4_0 en 12 GB de VRAM.
- Servicio concurrente: hasta 8 peticiones simultaneas con cache KV compartida.
- Modo "uncensored": responde a peticiones que el modelo original rechaza (lenguaje soez, ficcion oscura y contenidos similares).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con contexto largo: con 128k tokens de ventana y cache KV q4_0 en 12 GB de VRAM, permite cargar documentacion extensa, historiales de chat largos o bases de codigo completas en una sola GPU de consumo, sin depender de la nube.
- Analisis de imagenes y capturas: el proyector de vision Q8_0 permite procesar fotos, capturas de pantalla y pegado de imagenes a velocidades de 855-1842 tok/s de lectura en una RTX 3080 Ti, adecuado para tareas de descripcion, OCR asistido o interpretacion de diagramas.
- Servicio multi-usuario en hardware modesto: con 8 peticiones concurrentes y 196,5 tok/s agregados, puede desplegarse como backend de un pequeno equipo o de una aplicacion interna con un unico servidor de 12 GB de VRAM.
- Escritura creativa sin restricciones: la variante uncensored esta orientada a ficcion oscura, dialogos con lenguaje soez y generos que el modelo original rechaza, con el usuario como unico responsable del contenido generado.
- Prototipado de pipelines de agentes conversacionales: el tiempo hasta el primer token de 131-219 ms en conversaciones en curso (con historiales de hasta 42k tokens) lo hace viable para interfaces interactivas que requieren respuesta percibida como inmediata.
- Investigacion sobre cuantizacion extrema: el repositorio documenta el proceso completo (GPTQ, escalas aprendidas, KLD medido, top-1) y sirve como referencia reproducible para estudiar el impacto de cuantizaciones agresivas en modelos MoE con vision.
- Despliegue en entornos sin conectividad: al caber en una GPU de consumo y funcionar con llama.cpp, es apto para escenarios de borde o air-gapped donde no se puede usar un servicio en la nube.

## Benchmarks y rendimiento

Rendimiento medido en RTX 3080 Ti 12 GB con Windows 11, contexto de 128k, 8 slots, KV q4_0 y vision cargada:

| Metrica | Uncensored fast | Release anterior (fast-9.3-tuned) |
|---|---:|---:|
| Lectura foto / captura / pegado (tok/s) | 855 / 1001 / 1842 | 843 / 973 / 1805 |
| Decodificacion primera respuesta / seguimiento (tok/s) | 82,5 / 73,5 | 82,1 / 73,4 |
| KLD medio vs referencia Q8 uncensored | 0,0376 | 0,0400 |
| Top-1 vs referencia Q8 uncensored | 93,3% | 93,0% |

Comparativa con el modelo original en llama.cpp estandar (primera release, contexto 64k, una conversacion):

| Metrica | Original (UD-Q4_K_M, llama.cpp stock) | inkling-fast |
|---|---:|---:|
| Decodificacion, prompt corto | 12,2 tok/s (27,4 ajustado a mano) | 76,7 tok/s |
| Decodificacion tras prompt de 48k tokens | 12,5 tok/s | 56,0 tok/s |
| Prefill de prompt de 48k tokens | 199 tok/s | 1632 tok/s |
| VRAM | 10,6 GB (resto en RAM del sistema) | 11,9 GB, todo en GPU |

Otras metricas: 8 peticiones simultaneas de 256 tokens arrojan 26,7 tok/s por peticion y 196,5 tok/s agregados; el tiempo hasta el primer token en un chat en curso es de 131 ms (historial corto) a 219 ms (historial de 42k tokens). La cuantizacion nativa de mayor calidad (nahcmon/Inkling-2-Mini-native-GGUF) alcanza 31-43 tok/s con un 99% de concordancia top-1 con la aritmetica float. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,24 GB (modelo) + 0,35 GB (proyector de vision) + cache KV q4_0 para 128k, todo dentro de 12 GB; el autor reporta 11,9 GB en uso con vision cargada y aplicaciones de escritorio abiertas.
- GPU recomendadas: RTX 3080 Ti 12 GB (medida por el autor), RTX 4070 Ti / 4080 / 4090 con 12-24 GB, A100 y H100 para mayor concurrencia o contexto.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 12 GB de VRAM; por debajo de 12 GB no esta garantizado con contexto de 128k.
- Opciones de despliegue: exclusivamente el motor inkling-fast (nahcmon/inkling-fast-llama.cpp); los pesos estan plegados y no cargan en llama.cpp estandar, por lo que Ollama, vLLM o TGI no son opciones directas sin reconversion.
- Latencia y throughput: 82,5 tok/s de decodificacion en primera respuesta y 73,5 tok/s en seguimiento; 196,5 tok/s agregados con 8 peticiones concurrentes; TTFT de 131-219 ms segun longitud del historial; prefill de 1632 tok/s para 48k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored fast (este) | 26,98 mil millones | 128k | Apache 2.0 | GGUF folded / inkling-fast | 9,24 GB, vision, 8 slots, 73-82 tok/s en 12 GB |
| Inkling-2-Mini-native-GGUF | 26,98 mil millones | no disponible | Apache 2.0 | GGUF / llama.cpp | Prioriza calidad sobre velocidad: 31-43 tok/s, 99% top-1 vs float |
| Inkling-2-Mini (original, thinkingmachines) | 26,98 mil millones | no disponible | no disponible | safetensors / GGUF | Modelo base con capa de seguridad; rechaza parte de las peticiones |
| Inkling-2-Mini-Uncensored-GGUF (AtomicChat) | 26,98 mil millones | no disponible | Apache 2.0 | GGUF | Fine-tune uncensored del original; base de este repositorio |

## Limitaciones y advertencias

- Sin capa de seguridad: el modelo responde a peticiones que el original rechaza (lenguaje soez, ficcion oscura y otros contenidos). El usuario es responsable del uso y de las salidas generadas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva (IQ2_XXS..IQ3_XXS en expertos) introduce una divergencia medible respecto a Q8 (KLD 0,0376, top-1 93,3%), por lo que la fidelidad no es total.
- Dependencia de un motor no estandar: los pesos estan plegados para inkling-fast y no cargan en llama.cpp estandar ni en otras herramientas habituales (Ollama, vLLM, TGI), lo que limita la portabilidad y el soporte comunitario.
- Requisito de 12 GB de VRAM para el contexto completo de 128k; con menos memoria habria que reducir contexto o mover expertos a CPU, con la penalizacion de velocidad correspondiente.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue ni de cobertura de idiomas distintos del ingles.
- Sin datos publicados de benchmarks academicos (MMLU, HumanEval, GSM8K) ni de soporte de tool calling o agentes; la evaluacion disponible se limita a KLD, top-1 y metricas de velocidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al desplegador la responsabilidad legal y etica sobre el contenido generado.
- Modelo base de noviembre de 2026 con actualizacion en diciembre de 2026; la informacion sobre el modelo original (datos de entrenamiento, sesgos conocidos) no esta disponible en el material proporcionado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nahcmon/Inkling-2-Mini-Uncensored-fast-GGUF
- Modelo base (fine-tune uncensored): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones Unsloth del modelo base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante de alta calidad (native GGUF): https://huggingface.co/nahcmon/Inkling-2-Mini-native-GGUF
- Motor inkling-fast para llama.cpp: https://github.com/nahcmon/inkling-fast-llama.cpp
