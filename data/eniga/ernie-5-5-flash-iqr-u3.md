# eniga/ernie-5.5-flash-iqr-u3

## Resumen

ERNIE-5.5-Flash IQR u3 es una cuantización de 3 bits del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`, publicada por el usuario `eniga`. No es un modelo entrenado desde cero, sino una conversión a un contenedor propietario denominado Radiance (extensión `.rad`), pensado para servidores de inferencia sobre GPU AMD con ROCm. Cada experto enrutado del modelo Mixture-of-Experts se codifica como un trellis IQR de 3 bits tras una rotación Walsh-Hadamard de 128 puntos, calibrado con GPTQ frente a matrices de Hessian registradas sobre el propio modelo.

El interés de esta ficha es doble: por un lado, documenta una de las cuantizaciones más agresivas publicadas para la familia ERNIE 5.5 Flash, con un tamaño de 114,7 GiB que la convierte en la variante más pequeña de las conversiones de `eniga`; por otro, ilustra el ecosistema emergente de formatos de cuantización específicos para hardware AMD, que no son compatibles con `transformers`, vLLM ni llama.cpp. La relevancia actual radica en que permite ejecutar un MoE de 43 capas y 512 expertos enrutados en un rig de dos GPU de consumo profesional (Radeon AI PRO R9700 de 32 GB), a costa de una pérdida de calidad medible frente a cuantizaciones de 4 bits.

El modelo conserva el contexto declarado del BF16 original: 1.048.576 tokens mediante YaRN ×16 sobre 65.536 posiciones entrenadas, aunque el autor lo sirve a 200.000 tokens mientras el modelo siga en estado de preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 43 capas, 512 expertos enrutados, 10 activos por token, hidden size 4096, seis capas de atención DSA y drafter DSpark de 7 tokens |
| Parametros totales | no disponible |
| Parametros activos | no disponible (10 de 512 expertos enrutados activos por token) |
| Longitud de contexto | 1.048.576 tokens (YaRN ×16 sobre 65.536 posiciones entrenadas); servido a 200.000 tokens en fase preview |
| Tipos de cuantizacion | Expertos enrutados: IQR trellis 3 bits (`u3`) con rotación Walsh-Hadamard de 128 puntos y GPTQ; tronco: IQ8R (int8, `fwht128`, grupo 256) con GPTQ; `lm_head`, compresor HCA y router: RTN IQ8R; MLA `kv_b` y proyecciones rope en bf16; mezcladores hyper-connection en f32; cabeza Markov de DSpark en bf16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (`ernie55-iqr-u3-dspark.rad`, 123,1 GB / 114,7 GiB); no carga en `transformers`, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de 43 capas con 512 expertos enrutados y 10 activos por token, dimensión oculta de 4096 y seis capas de atención DSA (Deep Sparse Attention). Incluye además un drafter DSpark de 7 tokens, lo que sugiere decodificación especulativa integrada en el formato. La conversión de `eniga` no reentrena el modelo: aplica una rotación Walsh-Hadamard de 128 puntos a los pesos de los expertos y después los cuantiza a 3 bits mediante códigos trellis IQR, con calibración GPTQ usando matrices de Hessian registradas sobre el propio modelo. El tronco se mantiene en IQ8R (int8 con rotación `fwht128` y grupo 256), también con GPTQ.

Algunos componentes se dejan sin calibrar por GPTQ y se cuantizan con RTN IQ8R: `lm_head`, el compresor HCA, el router y 31 pesos del tronco del drafter DSpark (capas 43 a 45). Otros se mantienen en precisión alta: las proyecciones `kv_b` de MLA y rope en bf16, los mezcladores hyper-connection en f32 y la cabeza Markov de DSpark en bf16. El modelo base fue entrenado por Baidu; no se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con soporte declarado para ambos idiomas en la model card.
- Razonamiento y matemáticas: el autor evalúa el modelo sobre el conjunto de test de GSM8K en su corpus de calibración, lo que indica capacidad para problemas aritméticos de varios pasos.
- Generación de código: evaluación con HumanEval+ (164 tareas, pass@1) con modo thinking desactivado y temperatura 0.
- Modo thinking: la evaluación de rendimiento se realiza con "thinking on", lo que implica que el modelo soporta un modo de razonamiento extendido mediante etiquetas think.
- Function calling y modo JSON: la calibración incluye conjuntos de Hermes function-calling y JSON-mode, lo que confirma soporte para llamadas a herramientas y salida estructurada.
- Decodificación especulativa: el drafter DSpark de 7 tokens está integrado en el contenedor, orientado a acelerar la generación.
- Contexto largo: ventana declarada de 1.048.576 tokens, servida a 200.000 en la configuración de referencia del autor.
- No se mencionan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Servicio de inferencia en GPU AMD con ROCm: el formato `.rad` está diseñado específicamente para el servidor Radiance sobre GPU AMD, por lo que es adecuado para entornos que ya operan con Radeon AI PRO R9700 u otras tarjetas ROCm y quieren ejecutar un MoE grande sin depender de CUDA.
- Atención al cliente multi-turno en inglés o chino: la ventana de 200.000 tokens servida permite mantener conversaciones largas con historial extenso, y el soporte de function calling habilita la integración con sistemas de ticketing o CRM.
- Generación de código asistida en pipelines de desarrollo: con 150/164 en HumanEval+ pass@1 y modo thinking, puede emplearse en tareas de autocompletado, generación de tests o revisión de código, siempre que el entorno de ejecución sea Radiance sobre AMD.
- Salida estructurada en JSON: el modo JSON evaluado en la calibración lo hace apto para extracción de datos, generación de informes estructurados o rellenado de formularios en flujos automatizados.
- Agentes con llamadas a herramientas: el soporte de function calling y el contexto largo permiten construir agentes que consulten APIs externas y mantengan estado a lo largo de muchas interacciones.
- Evaluación comparativa de cuantizaciones: por su tamaño reducido (114,7 GiB) y su documentación detallada de KL frente a referencia, es útil como punto de partida para medir el impacto de la cuantización de 3 bits en un MoE antes de decidir si migrar a `u4` o `u21`.
- Despliegue en rigs de dos GPU de 32 GB: el autor lo ejecuta en dos Radeon AI PRO R9700 con 128 GB de DDR5, lo que lo hace viable en estaciones de trabajo con memoria de sistema abundante y sin necesidad de clústeres de GPU de datacenter.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente a una referencia de 8 bits (no BF16, porque el BF16 no cabe en su rig) sobre un corpus retenido de 391 documentos y 170.695 posiciones, además de HumanEval+ y throughput.

| Metrica | u3 (este) | u4 | u21 (Changlang1) | IQ3R-S | Expertos MXFP4 de Baidu |
|---|---:|---:|---:|---:|---:|
| Tamano | 114,7 GiB | 148,4 GiB | 121,4 GiB | 120,1 GiB | no disponible |
| KL media vs referencia | 0,0960 | 0,0354 | 0,0857 | 0,0881 | 0,0902 |
| Acuerdo top-1 | 92,34 % | 95,40 % | 92,93 % | 92,83 % | 92,46 % |
| Perplejidad (ref. 3,368) | 3,521 | 3,423 | 3,527 | 3,526 | 3,478 |
| HumanEval+ pass@1 (de 164) | 150 | 147 | 152 | no disponible | no disponible |
| Decode combinado (t/s) | 62,6 | 41,1 | 52,0 | no disponible | no disponible |

Desglose de KL por fuente para u3: chat 0,046 / 92,3 %; GSM8K 0,063 / 96,1 %; JSON mode 0,081 / 93,0 %; WikiText 0,201 / 88,3 %; function calling de un turno 0,301 / 86,2 % (este último excluido de la media principal).

Rendimiento agregado de u3 a 1 / 2 / 4 / 8 peticiones concurrentes: 53,1 / 65,8 / 69,9 / 68,2 t/s. Medido en Radiance 2.9.0 con PR #1094, contexto de 200.000 tokens, 8 secuencias, temperatura 0,7, thinking activado y prefill desde caché de prefijo en frío, sobre dos Radeon AI PRO R9700 (32 GB, límite de 210 W, PCIe 5.0 x8, sin peer-to-peer) con Intel Core Ultra 7 270K Plus y 128 GB DDR5.

## Requisitos de hardware

- VRAM: el archivo ocupa 114,7 GiB, por lo que necesita al menos dos GPU de 32 GB (64 GB de VRAM en total) o una GPU con más de 115 GB de VRAM; el autor lo ejecuta en dos Radeon AI PRO R9700 de 32 GB.
- Memoria de sistema: el rig de referencia dispone de 128 GB de DDR5, lo que sugiere que parte del modelo o del pool de contexto se apoya en RAM del host.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) en configuración de dos unidades; no se documenta compatibilidad con A100, H100 ni RTX 4090, ya que el formato Radiance está orientado a AMD ROCm.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas de consumo de 16-24 GB; requiere al menos dos GPU de 32 GB o una GPU profesional de gran memoria.
- Software de despliegue: exclusivamente Radiance 2.9.0 con el pull request #1094 (o versión posterior que lo incluya); la versión 2.9.0 sin el parche falla en la primera petición ERNIE. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62,6 t/s de decode combinado; 53,1 t/s a 1 petición concurrente y hasta 69,9 t/s a 4 concurrentes en el rig de referencia.

## Comparativa con modelos similares

| Modelo | Tamano | KL vs referencia | HumanEval+ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| u3 (este) | 114,7 GiB | 0,0960 | 150/164 | Apache 2.0 | Hugging Face, formato `.rad` |
| u4 (`eniga/ernie-5.5-flash-iqr-u4`) | 148,4 GiB | 0,0354 | 147/164 | Apache 2.0 | Hugging Face, formato `.rad` |
| u21 (`Changlang1/ernie55-u21`) | 121,4 GiB | 0,0857 | 152/164 | no disponible | Hugging Face |
| IQ3R-S (`eniga/ernie-5.5-flash-iq3r-s`) | 120,1 GiB | 0,0881 | no disponible | Apache 2.0 | Hugging Face, formato `.rad` |

u3 es la variante más pequeña del conjunto y la que peor KL media obtiene, aunque supera a u21 e IQ3R-S en GSM8K, JSON mode y function calling. Frente a u4, la diferencia de calidad es notable (0,0960 frente a 0,0354 de KL) a cambio de 33,7 GiB menos de tamaño y mayor throughput (62,6 frente a 41,1 t/s). El autor recomienda u4 si la calidad prima sobre el tamaño y hay RAM de host suficiente.

## Limitaciones y advertencias

- La cuantización de 3 bits introduce una pérdida de calidad medible: KL media de 0,0960 frente a 0,0354 de u4, con especial degradación en WikiText (0,201) y function calling de un turno (0,301).
- El formato `.rad` es propietario de Radiance y no carga en `transformers`, vLLM, llama.cpp ni Ollama; cualquier integración exige el servidor Radiance sobre GPU AMD.
- Requiere Radiance 2.9.0 con el pull request #1094 o posterior; la versión 2.9.0 sin parche falla en la primera petición ERNIE con el error "draft pass N issued differently from its recording". No se ha probado en 2.8.0 ni anteriores.
- Solo soporta inglés y chino; no hay evidencia de capacidades multilingües más allá de esos dos idiomas.
- El modelo base está en estado preview y el autor lo sirve a 200.000 tokens en lugar de los 1.048.576 declarados, lo que sugiere inestabilidad o coste excesivo en contextos muy largos.
- El modelo base es de Baidu; la información disponible no detalla sesgos conocidos ni datos de entrenamiento, por lo que no se pueden evaluar sesgos específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un servidor de inferencia concreto (Radiance) y de hardware AMD condiciona la portabilidad en producción.
- Los resultados de HumanEval+ tienen una variabilidad de ±2 por el orden de las sumas en coma flotante con varias secuencias en vuelo a temperatura 0.

## Enlaces

- Hugging Face: https://huggingface.co/eniga/ernie-5.5-flash-iqr-u3
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Conversión u4: https://huggingface.co/eniga/ernie-5.5-flash-iqr-u4
- Conversión IQ3R-S: https://huggingface.co/eniga/ernie-5.5-flash-iq3r-s
- Conversión u21 (Changlang1): https://huggingface.co/Changlang1/ernie55-u21
- Contenedor IQ8R con expertos MXFP4 de Baidu: https://huggingface.co/gostar77/ernie-5.5-flash-iq8r-dspark-radiance
- Servidor Radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request #1094 de Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/1094
