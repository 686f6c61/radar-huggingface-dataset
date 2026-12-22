# disillusioned/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una cuantizacion NVFP4 de un solo archivo del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de la familia Qwen4. La version abliterated reduce de forma sustancial el comportamiento de rechazo, y esta build la empaqueta para GPUs NVIDIA Blackwell con el runtime Basalt 0.10.0, incluyendo tokenizer, plantilla de chat, torre de vision y dos drafters de decodificacion especulativa (MTP y DFlash 2).

El modelo resuelve el problema de servir un MoE de 35B en una GPU de consumo: con cuantizacion NVFP4 de 4 bits y mapeo de expertos en memoria, cabe en una RTX 5090 de 32 GB de VRAM y alcanza entre 330 y 605 tokens/s en decodificacion en streaming segun el workload. Su relevancia actual radica en que combina capacidad agentica y de razonamiento con un despliegue local viable, si bien su naturaleza abliterated y las limitaciones de evaluacion documentadas exigen cautela en produccion.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con torre de vision y cabezal MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 32.768 tokens en los benchmarks; configuracion de contenedor con 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack Basalt de archivo unico (`.basalt`), con checksum SHA-256 |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture of Experts de Qwen4 con 35B de parametros totales y 3B activos por token, lo que permite un coste de inferencia por token propio de un modelo de 3B manteniendo la capacidad de representacion de un 35B. La build incluye una torre de vision (pipeline image-text-to-text), un cabezal MTP actualizado de OrcaRouter y dos drafters de decodificacion especulativa: MTP y DFlash 2. La cuantizacion NVFP4 se aplica a los pesos del modelo principal, y el runtime Basalt permite mapear los expertos en memoria (`--mmap-experts`) para reducir la huella de VRAM.

La model card documenta que esta build combina el cabezal MTP abliterated actualizado de OrcaRouter con el modelo principal calibrado original, manteniendo DFlash 2 sin cambios. Se menciona una build alternativa de recalibracion de function-call que fue descartada tras comparar resultados en 1.319 preguntas de GSM8K con decodificacion greedy: 1.273 correctas en esta build frente a 1.268 en la recalibrada, con una diferencia emparejada no concluyente (test de signos bilateral, p = 0,47). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; la model card remite a la ficha de OrcaRouter para el metodo de edicion y las evaluaciones.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo de pensamiento (etiquetas think), con esfuerzo de razonamiento configurable.
- Generacion de codigo y resolucion de problemas matematicos (la model card reporta 1.273/1.319 en GSM8K con decodificacion greedy).
- Capacidades agenticas: soporte de tool calling y function calling, con pruebas locales de esquema JSON, llamadas a herramientas y recuperacion de errores.
- Coordinacion multiagente: la model card reporta pruebas con cuatro workers y un coordinador, con 78/80 retornos de worker correctos pero solo 1/20 rondas coordinadas exitosas.
- Vision: pipeline image-text-to-text con torre de vision incluida.
- Decodificacion especulativa con dos drafters (MTP y DFlash 2) para acelerar la inferencia.
- Multilingue limitado a ingles y chino segun los metadatos de idioma.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles y chino con una ventana de 32.768 tokens en la configuracion de benchmark (hasta 262.144 en la configuracion de contenedor), suficiente para historiales largos y contexto de producto.
- Generacion de codigo en produccion: soporta tool calling y function calling con pruebas locales de esquema JSON y recuperacion de errores, lo que permite integrarlo en pipelines de CI/CD para generacion de parches, revision de codigo o ejecucion de tareas de agente.
- Agentes de automatizacion de tareas: con modo de razonamiento y llamadas a herramientas, puede encadenar pasos multi-step para tareas de red team o automatizacion interna, siempre con revision humana de las salidas.
- Asistente de vision para documentos e imagenes: la torre de vision integrada permite describir imagenes, extraer texto o responder preguntas sobre capturas en flujos de soporte o analisis documental.
- Razonamiento matematico asistido: su rendimiento en GSM8K (1.273/1.319 con greedy) lo hace adecuado para tutoria o verificacion de problemas aritmeticos en entornos educativos o de analisis financiero basico.
- Investigacion de seguridad y red teaming: la version abliterated esta pensada para evaluar comportamientos de rechazo y robustez, con la advertencia de que puede producir respuestas daninas o inexactas y requiere revision antes de actuar sobre ellas.
- Despliegue local en estacion de trabajo: con cuantizacion NVFP4 y mapeo de expertos cabe en una RTX 5090 de 32 GB, lo que permite prototipado y evaluacion sin infraestructura de servidor.

## Benchmarks y rendimiento

La model card publica resultados locales de Basalt en una RTX 5090 (32 GB VRAM, 64 GB RAM, SSD NVMe PCIe 5.0), con KV int8, ocho slots de peticion, contexto de 32.768 tokens, decodificacion greedy y semilla 42.

Decodificacion en streaming (mediana de 20 streams por workload, razonamiento desactivado, limite de 256 tokens):

| Basalt | Drafter | Prosa tok/s | Prosa TTFT (ms) | Codigo tok/s | Codigo TTFT (ms) |
|---|---|---:|---:|---:|---:|
| 0.7.3 | MTP | 381,4 | 54,5 | 545,5 | 61,9 |
| 0.8.0 | MTP | 400,4 | 51,9 | 580,9 | 59,2 |
| 0.8.0 | DFlash 2 | 332,0 | 56,2 | 605,0 | 59,5 |

Throughput concurrente (mediana de tokens/s agregados, 20 oleadas por numero de clientes, 256 tokens por peticion):

| Clientes | 0.7.3 MTP | 0.8.0 MTP | 0.8.0 DFlash 2 |
|---:|---:|---:|---:|
| 1 | 885,4 | 907,2 | 989,9 |
| 2 | 1.139,7 | 1.139,5 | 1.428,7 |
| 4 | 1.429,8 | 1.431,2 | 2.006,2 |
| 8 | 1.696,5 | 1.710,0 | 2.717,2 |

Comprobaciones funcionales locales (rondas multiagente con cuatro workers y un coordinador):

| Check | 0.7.3 MTP | 0.8.0 MTP | 0.8.0 DFlash 2 |
|---|---:|---:|---:|
| Precision de respuesta | 5/6 | 5/6 | 5/6 |
| Instrucciones | 0/2 | 0/2 | 0/2 |
| JSON | 2/2 | 2/2 | 2/2 |
| Esquema | 1/1 | 1/1 | 1/1 |
| Llamadas a herramientas | 5/5 | 5/5 | 5/5 |
| Recuperacion de herramientas | 2/2 | 2/2 | 2/2 |
| Retornos de worker | 78/80 | 78/80 | 78/80 |
| Rondas coordinadas | 1/20 | 1/20 | 1/20 |

La model card indica que existen 13 datasets de evaluacion de OrcaRouter con tamanos de muestra coincidentes, pero que la replicacion directa del BF16 original sigue pendiente y las diferencias de prompts, clasificadores y muestras impiden atribuir cambios de puntuacion a la cuantizacion. No se publican resultados comparativos de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack NVFP4 esta disenado para caber en una GPU de 32 GB; la model card lo prueba en una RTX 5090 con 32 GB de VRAM y 64 GB de RAM de sistema.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090 como referencia probada); el runtime Basalt 0.10.0 requiere drivers NVIDIA compatibles y cuBLAS 13.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB con mapeo de expertos en memoria (`--mmap-experts`).
- Opciones de despliegue: Basalt 0.10.0 (servidor `basalt serve` con drafter MTP o DFlash 2, KV int8, configuracion de contenedor con contexto de 262.144 tokens y puerto 8080). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Latencia y throughput: TTFT mediana de 51,9 a 59,5 ms en streaming; 332 a 605 tokens/s en decodificacion de un solo cliente; hasta 2.717,2 tokens/s agregados con ocho clientes usando DFlash 2.
- Almacenamiento: el repositorio ocupa 137,5 GB, aunque el pack de inferencia es un archivo unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (esta build) | 35B totales / 3B activos | 32.768 (benchmark) / 262.144 (contenedor) | 332-605 tok/s en RTX 5090; 1.273/1.319 GSM8K | Apache 2.0 | Hugging Face, pack `.basalt` |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Evaluacion BF16 en vLLM (resultados no reproducidos aqui) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-abliterated (build de recalibracion de function-call) | 35B totales / 3B activos | no disponible | 1.268/1.319 GSM8K | Apache 2.0 | Hugging Face (misma build, distinto commit) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce de forma sustancial el comportamiento de rechazo; el modelo puede producir respuestas daninas o inexactas, y la model card recomienda revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las pruebas funcionales muestran 5/6 en precision de respuesta y 0/2 en instrucciones, lo que indica debilidad en el seguimiento estricto de instrucciones.
- La coordinacion multiagente es debil: solo 1/20 rondas coordinadas exitosas en las pruebas locales, pese a 78/80 retornos de worker correctos.
- Idiomas limitados a ingles y chino; no se garantiza soporte de otros idiomas.
- La replicacion directa de la evaluacion BF16 de OrcaRouter esta pendiente; las diferencias de prompts y clasificadores impiden atribuir cambios de puntuacion a la cuantizacion.
- El despliegue esta ligado al runtime Basalt 0.10.0 y a GPUs NVIDIA Blackwell; no se documentan alternativas de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el caracter abliterated y las advertencias de seguridad deben considerarse antes de un despliegue en produccion.
- Los benchmarks se ejecutaron con una sola configuracion en orden fijo, por lo que el estado de cache y la carga del sistema pueden afectar la comparacion.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Model card del modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/blob/e21b34a6b62ace7287f2473efb86c395f5bc1823/README.md
- Commit del cabezal MTP actualizado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/commit/e21b34a6b62ace7287f2473efb86c395f5bc1823
- Build de recalibracion de function-call: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/tree/8b4e6553decb8cf9f691edbccc0f8a24660656ce
- Modelo principal calibrado original: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/tree/6d3f26b9270f79569a845009bb26307a34537881
- Runtime Basalt 0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
- Requisitos de Basalt: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/platforms.md#release-archives
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
