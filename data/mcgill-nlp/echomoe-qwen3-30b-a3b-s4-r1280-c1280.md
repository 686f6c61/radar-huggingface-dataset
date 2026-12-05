# McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r1280-c1280

## Resumen

EchoMoE-Qwen3-30B-A3B-s4-r1280-c1280 es un checkpoint de investigacion desarrollado por McGill-NLP que aplica la tecnica EchoMoE sobre Qwen3-30B-A3B. EchoMoE es un metodo de retrofit que modifica un modelo de mezcla de expertos (MoE) preentrenado para que, bajo paralelismo de expertos, los nodos intercambien menos bytes: en lugar de enviar cada estado oculto completo, se envia una diferencia comprimida respecto a un estado de referencia que se refresca cada pocas capas. El objetivo no es mejorar la calidad del modelo, sino reducir el coste de comunicacion en despliegues distribuidos multi-nodo.

El checkpoint parte del modelo base Qwen3-30B-A3B-Base (48 capas, 128 expertos con 8 activos, hidden size 2048) y de un teacher afinado sobre datos de instruccion Dolci. La configuracion concreta de esta variante usa una referencia cada 4 capas (12 de 48), un codigo de dispatch de 1280 dimensiones y un codigo de combine de 1280 dimensiones. El resultado es un modelo de 36.188 millones de parametros totales en bf16, con 32.768 tokens de contexto y licencia Apache 2.0.

Su relevancia es fundamentalmente de sistemas: en paralelismo de expertos 32 sobre 4 nodos de 8 H100, reduce un 32% los bytes entre nodos y mejora el throughput un 2,5% en la carga 4096 a 256 tokens, a costa de 1,4 puntos de media en 18 benchmarks respecto al teacher sin comprimir. Es un artefacto para estudiar el compromiso entre compresion de comunicacion y calidad, no un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) con retrofit EchoMoE |
| Parametros totales | 36.188.215.296 (36,19 mil millones) |
| Parametros activos | 8 de 128 expertos por capa (detalle exacto de activos no disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (pesos publicados); FP8 solo para los codigos de dispatch y combine en la variante medida |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo remoto de transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3-30B-A3B: un transformer de 48 capas con 128 expertos por capa y 8 activos por token, hidden size de 2048. EchoMoE introduce dos mecanismos de compresion en la comunicacion entre nodos bajo paralelismo de expertos. Primero, un estado de referencia que se refresca cada 4 capas (12 referencias en total en las 48 capas). Segundo, dos codigos de baja dimension: un dispatch code de 1280 dimensiones y un combine code de 1280 dimensiones, que sustituyen el envio de los estados ocultos completos por diferencias comprimidas respecto a la referencia. El modelo resultante se carga en transformers mediante codigo remoto del repositorio, en PyTorch plano y sin paralelismo de expertos.

El entrenamiento es una destilacion desde el teacher Qwen3-30B-A3B-SFT-EchoMoE-teacher (el base afinado sobre Dolci-Instruct-SFT), sobre 4.300 millones de tokens, con todos los pesos entrenados. Los datasets declarados son allenai/Dolci-Instruct-SFT y allenai/dolma3_dolmino_mix-10B-1025. No se documenta en la informacion disponible el uso de RLHF o DPO adicionales. La innovacion tecnica central es la reduccion del trafico inter-nodo: un 32% menos de bytes en paralelismo de expertos 32, explotando la correlacion entre estados ocultos de capas proximas.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat de Qwen3.
- Razonamiento de conocimiento general, matematicas e instrucciones, evaluado en 18 benchmarks agrupados en cuatro dominios.
- Generacion de codigo, con un rendimiento medio del 58,1% en el dominio de codigo de la evaluacion del autor.
- Seguimiento de instrucciones multi-turno mediante chat template.
- Modo no-thinking de Qwen3 recomendado para chat (temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5 en vLLM); decodificacion greedy por defecto.
- Soporte de paralelismo de expertos en vLLM con el plugin EchoMoE y el runtime del repositorio sobre DeepEP.
- Capacidades de tool calling, function calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en sistemas distribuidos: servir el modelo con paralelismo de expertos 32 sobre 4 nodos de 8 H100 para medir el ahorro de ancho de banda (32% menos bytes) frente al teacher sin comprimir, usando el runtime del repositorio.
- Despliegue en enlaces de red lentos: en TCP con 8 peticiones por GPU y carga 4096 a 256, el modelo logra un 48,8% mas de throughput que el teacher, lo que lo hace adecuado para clusters con interconexion limitada.
- Evaluacion academica de tecnicas de compresion de comunicacion: comparar la perdida de calidad (1,4 puntos de media en 18 benchmarks) con la ganancia de throughput en distintas cargas y anchos de banda.
- Prototipado de asistentes conversacionales en ingles: con 32.768 tokens de contexto y chat template de Qwen3, permite conversaciones multi-turno con historial largo en una sola GPU de 80 GB mediante transformers.
- Experimentos de cuantizacion mixta: la variante con dispatch y combine en FP8 permite estudiar el impacto de la precision en los codigos de comunicacion sobre la calidad y el rendimiento.
- Base para destilacion o fine-tuning posterior: al estar todos los pesos entrenados y publicarse en safetensors con licencia Apache 2.0, sirve como punto de partida para adaptaciones de dominio en ingles.
- Benchmarking de infraestructura vLLM: el checkpoint incluye instrucciones de servicio con data-parallel-size 8, expert-parallel y FlashInfer, util para validar configuraciones de CUDA graphs y max-num-seqs en produccion.

## Benchmarks y rendimiento

Precision media (%) sobre 18 benchmarks por dominio, con la variacion respecto al teacher entre parentesis:

| Dominio | Teacher | EchoMoE | EchoMoE + FP8 |
|---|---|---|---|
| Conocimiento y razonamiento | 77,6 | 76,2 (−1,4) | 76,1 (−1,5) |
| Matematicas | 50,7 | 49,1 (−1,6) | 49,2 (−1,5) |
| Codigo | 59,2 | 58,1 (−1,1) | 57,5 (−1,7) |
| Seguimiento de instrucciones | 55,6 | 54,5 (−1,1) | 54,1 (−1,5) |
| Media | 66,9 | 65,5 (−1,4) | 65,4 (−1,5) |

Throughput relativo al teacher, ambos con vLLM 0.29 y DeepEP, paralelismo de expertos 32 sobre 4 nodos de 8 H100:

| Carga (entrada → salida) | Red | Peticiones por GPU | Ganancia BF16 | Ganancia FP8 |
|---|---|---|---|---|
| 128 → 1.024 | RDMA | 512 | −2,6% | −0,2% |
| 1.024 → 128 | RDMA | 512 | +2,4% | −4,8% |
| 4.096 → 256 | RDMA | 128 | +2,5% | −4,2% |
| 16.384 → 512 | RDMA | 32 | +1,3% | −3,5% |
| 4.096 → 256 | RDMA, enlace 2x mas lento | 128 | +3,4% | −3,8% |
| 4.096 → 256 | RDMA, enlace 2,5x mas lento | 128 | +11,5% | +5,6% |
| 4.096 → 256 | TCP | 8 | +48,8% | +86,6% |

La ganancia se reduce con lotes menores, hasta −10,3% en la carga 128 → 1.024 con 16 peticiones por GPU. Los resultados completos por lote estan en el CSV del repositorio de codigo.

## Requisitos de hardware

- VRAM para inferencia en bf16: los pesos ocupan aproximadamente 72,4 GB, por lo que caben en una GPU de 80 GB (A100 80 GB, H100 80 GB) con transformers y codigo remoto.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16 sin cuantizacion; no se publican pesos GGUF ni cuantizaciones de 4 u 8 bits en la informacion disponible.
- Despliegue recomendado en vLLM 0.21 con el plugin EchoMoE y data-parallel-size 8 sobre un nodo de 8 GPUs; el rendimiento multi-nodo usa vLLM 0.29 con DeepEP.
- Para throughput medido: 4 nodos de 8 H100 con paralelismo de expertos 32 y asignacion equilibrada de expertos.
- Opciones alternativas de despliegue (llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada.
- Ajuste de arranque: usar max-num-seqs 256 para que la captura de CUDA graphs no supere el tiempo de espera de 600 segundos del servidor de API en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad media (18 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoMoE-Qwen3-30B-A3B-s4-r1280-c1280 | 36,19 mil millones (8 de 128 expertos activos) | 32.768 | 65,5 | Apache 2.0 | Hugging Face, codigo remoto |
| Qwen3-30B-A3B-SFT-EchoMoE-teacher | no disponible | no disponible | 66,9 | no disponible | Hugging Face |
| Qwen3-30B-A3B-Base | 30B clase A3B (48 capas, 128 expertos, 8 activos) | no disponible | no disponible | no disponible | Hugging Face |

La comparacion con alternativas fuera de la familia EchoMoE no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad sistematica: 1,4 puntos de media en 18 benchmarks respecto al teacher, con el mayor descenso en matematicas (1,6 puntos).
- La ganancia de throughput depende de la carga y del ancho de banda: es negativa en algunas configuraciones (hasta −10,3% en lotes pequenos) y empeora con FP8 en enlaces RDMA rapidos.
- Solo soporta ingles segun la model card; no se documentan capacidades multilingues.
- Contexto limitado a 32.768 tokens, inferior al de otras variantes de la familia Qwen3.
- Requiere codigo remoto (trust_remote_code) y plugin especifico de vLLM; no es un checkpoint plug-and-play en stacks estandar.
- El modelo esta disenado y evaluado para escenarios de paralelismo de expertos multi-nodo; su valor practico en un solo nodo o GPU es limitado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3 y de los datasets de destilacion antes de un uso comercial.
- El checkpoint es un artefacto de investigacion con 399 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/McGill-NLP/EchoMoE-Qwen3-30B-A3B-s4-r1280-c1280
- Paper: https://arxiv.org/abs/2611.22215
- Codigo: https://github.com/McGill-NLP/EchoMoE
- Pagina del proyecto: https://mcgill-nlp.github.io/EchoMoE/
- Coleccion EchoMoE: https://huggingface.co/collections/McGill-NLP/echomoe-6afcbfa10b38185f87cbd0ac
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Teacher: https://huggingface.co/McGill-NLP/Qwen3-30B-A3B-SFT-EchoMoE-teacher
- Resultados de throughput: https://github.com/McGill-NLP/EchoMoE/blob/main/results/throughput/throughput.csv
