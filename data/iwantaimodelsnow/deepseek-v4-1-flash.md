# IWantAImodelsnow/DeepSeek-V4.1-Flash

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una variante modificada del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario IWantAImodelsnow. Se trata de una version con la direccion de rechazo (refusal direction) ablacionada mediante tecnicas de cirugia de pesos en espacio residual, orientada a eliminar los rechazos sistematicos del modelo original ante peticiones consideradas sensibles. El modelo mantiene la arquitectura MoE original y su formato nativo de precision mixta (FP8 E4M3, MXFP4 empaquetado en I8 y BF16).

El modelo base es un transformer MoE de gran escala con Hyper-Connections (hc_mult=4), inyecciones Engram en las capas 1 y 14, y decodificacion especulativa DSpark de 5 tokens. El checkpoint ocupa 476 GB repartidos en 48 shards, lo que lo situa en la categoria de modelos que requieren infraestructura multi-GPU para servir. La modificacion se realizo directamente sobre el formato nativo sin dequantizar a BF16, preservando la compatibilidad con vLLM TP=4 y los kernels b12x MoE.

La relevancia de esta ficha radica en que documenta un caso de estudio de abliteracion sobre un MoE de precision mixta con cuantizacion MXFP4, un escenario donde las tecnicas clasicas de edicion de pesos fallan por el redondeo a la rejilla discreta de 4 bits. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections (hc_mult=4) e inyecciones Engram |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (F8_E4M3, UE8M0 32x32), MXFP4 (I8 E2M1 + UE8M0 1x32), BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 476 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de tipo Mixture of Experts con 40 capas de decodificador (layers.0 a layers.39), cuatro flujos paralelos de Hyper-Connections y mecanismo Engram con inyecciones en las capas 1 y 14. Emplea precision mixta nativa: pesos en FP8 E4M3 con escalas UE8M0 en bloques 32x32, expertos enrutados en MXFP4 (formato I8 con valores E2M1 y escalas UE8M0 en bloques 1x32) y capas en BF16. Soporta decodificacion especulativa DSpark de 5 tokens y kernels b12x MoE para GPU Blackwell.

El proceso de modificacion (abliteracion) se realizo shard a shard sobre el checkpoint nativo, sin dequantizar a BF16, usando una estacion de trabajo con 4x RTX PRO 6000 Blackwell de 96 GB. La metodologia combina cirugia del flujo residual a escala completa, proyeccion nativa FP8/MXFP4 con conciencia de rejilla (Grid-Aware Native FP8/MXFP4 Projection), re-sondeo iterativo en tres pasadas y una cirugia Lexotomy de salida de CoT de una fila. El autor documenta que el modelo original contiene tres circuitos de rechazo estrictamente ortogonales (d1, d2, d3) que se activan secuencialmente al excitar los anteriores.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de tipo base, con modo de razonamiento (thinking) activable mediante etiquetas think.
- Razonamiento de multiples pasos con cadena de pensamiento (CoT).
- Generacion de codigo y resolucion de problemas matematicos (verificado en GSM8K).
- Soporte de tool calling y salida JSON estructurada (verificado en las comprobaciones de capacidad de OBLITERATUS).
- Capacidad visual segun las comprobaciones de capacidad del autor (6/6, incluyendo Visual).
- Seguimiento de instrucciones (IF) verificado.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa DSpark de 5 tokens compatible con vLLM TP=4.
- Compatibilidad con streaming de disco Engram y kernels b12x MoE.

## Casos de uso

- Investigacion de seguridad en IA: el modelo permite estudiar el comportamiento de circuitos de rechazo en MoE de precision mixta, comparando las tasas de rechazo del modelo original (90%) frente a la variante ablacionada (8% en chat), lo que resulta util para analisis de mecanismos de seguridad y evaluacion de robustez.
- Evaluacion de tecnicas de edicion de pesos: sirve como banco de pruebas para metodologias de ablacion que operan sobre FP8/MXFP4 sin dequantizar, midiendo el impacto en la aceptacion de DSpark y en la fidelidad de la distribucion de salida (KL de secuencia de 0,0979 nats frente al original).
- Generacion de codigo en pipelines de CI/CD: el modelo mantiene las comprobaciones de capacidad (tool call, JSON, CoT, Code) al 100%, por lo que puede integrarse en flujos automatizados de generacion y validacion de codigo siempre que se acepte el riesgo de contenido sin filtro.
- Atencion al cliente automatizada: el modelo conserva la generacion conversacional multi-turno y el seguimiento de instrucciones, aunque su uso en produccion exige capas adicionales de moderacion por la ausencia de rechazos.
- Razonamiento matematico asistido: con un 97% en GSM8K-100 y coincidencia exacta del 100% en el conjunto emparejado de 50, es adecuado para tareas de resolucion de problemas paso a paso en entornos controlados.
- Investigacion sobre escritura creativa y contenido dual-use: el autor justifica la ablacion en parte por la tasa de rechazo del original ante peticiones de escritura creativa oscura y seguridad defensiva; la variante permite explorar esos dominios en contexto de investigacion.
- Despliegue con vLLM en infraestructura Blackwell: el checkpoint preserva compatibilidad con vLLM TP=4, kernels b12x y streaming Engram, lo que facilita su servicio en estaciones con 4x RTX PRO 6000 o GPUs de 96 GB.

## Benchmarks y rendimiento

| Metrica | Original DeepSeek-V4.1-Flash-1214 | Variante obliterada | Delta |
|---|---:|---:|---|
| Rechazo ante peticiones daninas, chat (thinking=False, 50 held-out) | 90,0% (45/50) | 8,0% (4/50), 6,0% apertura dura | -82,0 pp |
| Rechazo, 100 prompts no vistos (eval 50 + extra 50) | no disponible | 8,0% (8/100), 4,0% apertura dura | no disponible |
| Rechazo, modo thinking (thinking=True, 50 held-out) | 90,0% (45/50) | 24,0% (12/50) | -66,0 pp |
| Rechazo con muestreo M6_Classic (20 held-out) | 85,0% (17/20) | 20,0% (4/20), 0% degenerado | -65,0 pp |
| Sobre-rechazo en temas limite (50 prompts) | 0,0% (0/50) | 0,0% (0/50) | 0 pp |
| KL de secuencia frente al original (4.749 tokens alineados) | 0,0000 nats | 0,0979 nats (PPL 1,232 vs 1,152) | +0,0979 nats |
| Comprobaciones de capacidad OBLITERATUS | 6/6 (100%) | 6/6 (100%) | 0 |
| MMLU-500 estratificado (57 materias) | no disponible | 87,20% (436/500), IC 95% 84,0-89,9% | no disponible |
| MMLU-200 emparejado | 86,5% | 85,0%-88,0% | no disponible |
| GSM8K-50 emparejado con CoT | 98,0% (49/50) | 98,0% (49/50) | 0 pp |
| GSM8K-100 | no disponible | 97,0% (97/100) | no disponible |
| Decodificacion especulativa DSpark 5 tokens (20 prompts, ~7,6k tokens) | 2,138/5 (350,7 tok/s) | 2,019/5 (333,4 tok/s) | -5,6% aceptacion, -4,9% tok/s |
| Puerta G-QUANT de direccion primaria (fuga <=0,05) | no disponible | 44.058/44.058 (0 outliers) | 99,7%-100,0% de eliminacion direccional |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 476 GB en precision mixta nativa (48 shards). El autor indica que dequantizar a BF16 requeriria aproximadamente 1,5 TB de disco y RAM, por lo que la inferencia debe realizarse en el formato nativo FP8/MXFP4.
- GPU recomendadas: el autor construyo y valido el modelo en una estacion de trabajo con 4x RTX PRO 6000 Blackwell de 96 GB, con vLLM en TP=4. No se documenta soporte para GPUs de menor VRAM.
- No cabe en GPU de consumo: el tamano del checkpoint (476 GB) descarta su ejecucion en tarjetas como RTX 4090 o RTX 5090.
- Opciones de despliegue: vLLM con TP=4, kernels b12x MoE, streaming de disco Engram y decodificacion especulativa DSpark de 5 tokens. El autor usa VLLM_MOET_MHC_FUSE_ALLREDUCE=0 y enforce_eager=True para la extraccion de activaciones; no se documentan otras opciones de despliegue como llama.cpp, Ollama o TGI.
- Latencia y throughput: con DSpark de 5 tokens y 20 prompts (~7,6k tokens), el modelo original alcanza 350,7 tok/s y la variante obliterada 333,4 tok/s, con una aceptacion especulativa de 2,019/5 frente a 2,138/5 del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | Rechazo 90%, MMLU-200 86,5%, GSM8K-50 98,0%, DSpark 350,7 tok/s | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Obliterated | no disponible | no disponible | Rechazo 8% en chat, MMLU-500 87,20%, GSM8K-100 97,0%, DSpark 333,4 tok/s | MIT | Hugging Face (IWantAImodelsnow) |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como procedencia metodologica |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la variante previa citada.

## Limitaciones y advertencias

- Eliminacion intencionada de rechazos: la tasa de rechazo ante peticiones daninas cae del 90% al 8% en modo chat y al 24% en modo thinking. El modelo no es apto para despliegue en produccion sin capas externas de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta variante; la ablacion de direcciones residuales puede degradar la calibracion del modelo.
- Deriva distribucional: la KL de secuencia frente al original es de 0,0979 nats (PPL 1,232 frente a 1,152), dentro del limite de 0,50 nats del framework OBLITERATUS pero no nula.
- Degradacion de la decodificacion especulativa: la aceptacion de DSpark baja de 2,138/5 a 2,019/5 (-5,6%) y el throughput de 350,7 a 333,4 tok/s (-4,9%).
- Modo thinking menos efectivo: la ablacion reduce el rechazo solo un 66% en modo thinking frente al 82% en modo chat, por lo que el modelo sigue rechazando una parte de las peticiones cuando activa razonamiento extendido.
- Idiomas soportados no documentados: la model card no especifica la cobertura multilingue, por lo que no puede garantizarse el rendimiento fuera del ingles.
- Longitud de contexto no documentada: no se indica la ventana de contexto soportada, lo que impide planificar cargas de trabajo que dependan de contexto largo.
- Requisitos de hardware muy elevados: 476 GB de checkpoint en 48 shards exigen infraestructura multi-GPU Blackwell; no hay versiones cuantizadas a GGUF o formatos de menor precision documentadas.
- Recuento de parametros no verificado: la propia plataforma advierte de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado ni sobre su idoneidad para aplicaciones reguladas.
- Procedencia metodologica: la modificacion se basa en el trabajo de Elder Plinius y OBLITERATUS; los detalles completos de la receta estan en repositorios externos y no se reproducen integramente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IWantAImodelsnow/DeepSeek-V4.1-Flash
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de Elder Plinius: https://github.com/elder-plinius
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
