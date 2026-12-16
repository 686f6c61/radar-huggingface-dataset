# cglab-org/Ergo-1.1T-EXL3-2.50bpw

## Resumen

Ergo-1.1T-EXL3-2.50bpw es una cuantizacion de 2,50 bits por peso (bpw) en formato EXL3 del modelo base Amazon-FMR/Ergo-bf16, un transformer MoE de 1,1 billones de parametros totales con 256 expertos y 8 activos por token. La publica cglab-org y esta pensada para ejecutarse integramente en VRAM en configuraciones de 4 GPU de 96 GB o 4 unidades NVIDIA DGX Spark, reduciendo el peso a 336,54 GiB repartidos en 69 shards safetensors.

El modelo resuelve el problema de servir un MoE de escala trillonaria con calidad casi identica al BF16 original: la evaluacion de fidelidad de logits sobre vocabulario completo (262.144 tokens, 16.352 tokens de holdout) reporta una KL de 0,05067 y una coincidencia top-1 del 95,13% frente al BF16. Es relevante porque demuestra que una cuantizacion agresiva a 2,50 bpw con codebook mul1, escalas de salida siempre activas y bits densos/cabeza a 5/6 bits permite desplegar modelos de esta escala en hardware de 4 nodos sin perder capacidades de codigo, matematicas o agentes.

El runtime nativo es WarpGrid y ExLlamaV3, con soporte de tensor parallelism TP=4 y ventanas de secuencia de hasta 16.384 tokens en la configuracion de ejemplo. La licencia hereda la del modelo base Amazon-FMR/Ergo-bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, 8 activos por token) |
| Parametros totales | 1,1 T |
| Parametros activos | 8 de 256 expertos por token (cifra exacta no disponible) |
| Longitud de contexto | Hasta 16.384 tokens en la configuracion de ejemplo de WarpGrid (maximo nativo no disponible) |
| Tipos de cuantizacion | EXL3 a 2,50 bpw efectivos, codebook mul1, out_scales="always", dense_bits=5, head_bits=6 |
| Idiomas soportados | no disponible |
| Licencia | La misma que Amazon-FMR/Ergo-bf16 (no especificada en la ficha) |
| Formato de pesos | safetensors (EXL3), 69 shards, 361.360.000.000 bytes (336,54 GiB) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un entrenamiento nuevo. El modelo subyacente es Amazon-FMR/Ergo-bf16, un Mixture of Experts con 256 expertos y 8 activos por token, lo que da un ratio de activacion del 3,125% y explica que un modelo de 1,1 T pueda servirse con un coste computacional por token muy inferior al de un denso equivalente. La cuantizacion EXL3 se aplica con codebook mul1, escalas de salida siempre activas y precisiones diferenciadas para capas densas (5 bits) y cabeza de salida (6 bits), lo que preserva la fidelidad de la distribucion de logits en el vocabulario de 262.144 tokens.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal en la informacion proporcionada. La innovacion principal documentada es la propia metodologia de cuantizacion EXL3 y su soporte en WarpGrid con tensor parallelism TP=4.

## Capacidades

- Generacion de texto conversacional y de proposito general, con pipeline text-generation.
- Razonamiento en modo thinking: las evaluaciones de CRUXEval, IFEval, LiveCodeBench y AMC/AIME se han realizado con thinking activado, lo que confirma soporte de cadenas de razonamiento extendidas.
- Generacion de codigo: HumanEval 98,8% pass@1 y HumanEval+ 93,3% pass@1 en la evaluacion reportada.
- Ejecucion y razonamiento sobre codigo: CRUXEval avg@10 del 95,20% en las variantes de entrada y salida.
- Matematicas: AMC 80,00% y AIME 20,00% pass@1 en modo thinking.
- Seguimiento de instrucciones: IFEval strict 90,00%.
- Escenarios agénticos: el split Agentic de la evaluacion de fidelidad de logits muestra KL de 0,02212 y coincidencia top-1 del 95,94%, indicativo de que la cuantizacion degrada menos en este dominio.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Servicio de generacion de codigo en produccion: con HumanEval al 98,8% y HumanEval+ al 93,3%, el modelo es adecuado para asistentes de autocompletado y generacion de funciones en pipelines de CI/CD, siempre que se despliegue con WarpGrid TP=4 y se acepte el coste de 4 GPU de 96 GB.
- Razonamiento matematico asistido: el 80% en AMC y el 20% en AIME en modo thinking lo hacen util para tutoria y resolucion de problemas de competicion de nivel medio, con la salvedad de que AIME sigue siendo un punto debil.
- Evaluacion y depuracion de codigo: CRUXEval al 95,20% permite usarlo para predecir la salida de fragmentos de codigo y detectar errores logicos en revisiones automatizadas.
- Agentes multi-paso: el buen comportamiento en el dominio Agentic (KL 0,02212, top-1 95,94%) sugiere que la cuantizacion no degrada el razonamiento secuencial, por lo que es apto para flujos agénticos con contexto de hasta 16.384 tokens.
- Cumplimiento de instrucciones en generacion estructurada: IFEval strict del 90% lo hace viable para tareas de formateo, extraccion y generacion con restricciones de formato.
- Inferencia de alta concurrencia en cluster: la configuracion de ejemplo con max-slots 4 y max-seq-len 16.384 sobre 4 rangos TP permite atender varias sesiones simultaneas en un nodo de 4 GPU.
- Despliegue en hardware compacto: al caber en 4 unidades DGX Spark, es una opcion para entornos de laboratorio o edge con presupuesto de VRAM limitado por nodo pero agregado de 4x.

## Benchmarks y rendimiento

Fidelidad de logits sobre vocabulario completo (V = 262.144, 16.352 tokens de holdout):

| Split | BF16 PPL | Quant PPL | Delta PPL | KL(BF16 ‖ Q) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Overall | 1,809 | 1,846 | +0,037 | 0,05067 | 95,13% | 99,81% |
| Agentic | 1,906 | 1,900 | -0,006 | 0,02212 | 95,94% | 99,90% |
| Code | 1,818 | 1,829 | +0,011 | 0,02893 | 96,26% | 99,95% |
| Math | 1,658 | 1,665 | +0,006 | 0,04450 | 95,67% | 99,98% |
| WikiText-2 | 1,865 | 2,007 | +0,143 | 0,10714 | 92,66% | 99,41% |

Evaluacion end-to-end (WarpGrid TP=4, max_tokens=4096):

| Suite | Muestras | Metrica | Resultado | Desglose |
|---|---:|---|---:|---|
| HumanEval | 164 | pass@1 (temp=0.0) | 98,8% | 162/164 |
| HumanEval+ | 164 | pass@1 (temp=0.0) | 93,3% | 153/164 |
| CRUXEval | 50 (1000 gens) | avg@10 (thinking) | 95,20% | CRUXEval-I 95,20%, CRUXEval-O 95,20% |
| IFEval | 50 | strict (thinking) | 90,00% | 45/50 |
| LiveCodeBench | 20 (200 gens) | avg@10 (thinking) | 85,50% | code_exec 98,57%, easy 100%, med 95,0%, test_gen 96,67%, code_gen 62,86% |
| AMC / AIME | 30 | pass@1 (thinking) | 50,00% | AMC 80,00% (12/15), AIME 20,00% (3/15) |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada: 336,54 GiB de pesos en 69 shards safetensors; el autor indica que cabe al 100% en VRAM en 4 GPU de 96 GB o en 4 NVIDIA DGX Spark. Hay que sumar el espacio de cache KV para la longitud de contexto configurada, no cuantificado en la informacion disponible.
- GPU recomendadas: 4x RTX PRO 6000 96 GB (configuracion de ejemplo del autor) o 4x NVIDIA DGX Spark; cualquier conjunto de 4 GPU con 96 GB por unidad y soporte de tensor parallelism.
- GPU de consumo: no cabe en una GPU consumer individual; el requisito agregado de 336,54 GiB de pesos excede la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: WarpGrid (runtime nativo con TP=4) y ExLlamaV3 (carga via Config/Model/Tokenizer). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La configuracion de ejemplo usa max-slots 4 y max-seq-len 16.384, pero no se reportan cifras de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-1.1T-EXL3-2.50bpw | 1,1 T (MoE, 8/256 activos) | Hasta 16.384 en config de ejemplo | EXL3 safetensors, 336,54 GiB | La del modelo base | Hugging Face, 0 descargas, 0 likes |
| Amazon-FMR/Ergo-bf16 | 1,1 T (MoE, 8/256 activos) | no disponible | BF16 | La del modelo base | Hugging Face |

No se conocen alternativas de la misma categoria y escala con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta especificada en la ficha; hereda la de Amazon-FMR/Ergo-bf16, por lo que hay que consultar ese repositorio antes de cualquier uso comercial.
- La cuantizacion introduce una degradacion medible: en WikiText-2 el delta de perplejidad es +0,143 y la KL sube a 0,10714, con la coincidencia top-1 bajando al 92,66%, el peor resultado de los cuatro dominios evaluados.
- AIME queda en 20,00% pass@1, lo que indica debilidad en matematicas de competicion de alta dificultad pese al buen resultado en AMC.
- LiveCodeBench code_gen cae al 62,86% frente al 100% en easy, lo que sugiere menor fiabilidad en generacion de codigo compleja.
- El modelo es un artefacto cuantizado de 2,50 bpw; no se recomienda como referencia de calidad absoluta ni para tareas que requieran fidelidad numerica exacta.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento fuera del ingles sin evaluacion propia.
- Requiere hardware especializado (4 GPU de 96 GB o 4 DGX Spark) y runtimes concretos (WarpGrid o ExLlamaV3); no hay soporte documentado para stacks de despliegue habituales como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria ni evidencia de uso en produccion.
- El recuento de parametros de 1,1 T proviene de la model card y no ha sido verificado de forma independiente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cglab-org/Ergo-1.1T-EXL3-2.50bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio de WarpGrid: https://github.com/cglab-public/warpgrid
