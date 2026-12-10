# karthikb19/kestrel-qwen3-4b

## Resumen

Kestrel es un modelo borrador (draft model) disenado especificamente para decodificacion especulativa sobre Qwen/Qwen3-4B como modelo objetivo. Lo desarrolla el usuario karthikb19 y sigue el enfoque DSpark: genera un bloque de 7 tokens en una sola pasada forward, lee los estados ocultos del modelo objetivo (capas 1, 9, 17, 25 y 33) y anade una cabeza Markov y una cabeza de confianza. Su rasgo diferencial es la arquitectura de atencion: frente a las cinco capas de atencion completa de DSpark, Kestrel combina 3 capas KDA (Kimi Delta Attention, atencion lineal con compuertas) con 1 capa de atencion completa sin codificacion posicional (NoPE).

El problema que resuelve es la degradacion de la tasa de aceptacion en contextos largos. Al mantener un estado de tamano fijo (1 MiB por capa KDA, 32 cabezas x 128 x 128 en bf16) en lugar de una KV cache que crece con el contexto, la aceptacion de Kestrel se mantiene estable a medida que los prompts se alargan, mientras que la de un borrador de atencion completa cae. Esto se traduce en mejoras de throughput de hasta 1,4x en el rango de 16 a 32k tokens.

A pesar de su nombre, el checkpoint contiene 1.034.556.737 parametros reales segun los safetensors, no 4B: es un borrador ligero que asiste al modelo objetivo de 4B. El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache 2.0. Es relevante ahora porque ataca uno de los cuellos de botella practicos del despliegue de LLM en produccion (latencia de decodificacion con contextos largos) sin modificar la salida del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 3 capas KDA (atencion lineal con compuertas) + 1 capa de atencion completa NoPE; cabeza Markov y cabeza de confianza; borrador para decodificacion especulativa |
| Parametros totales | 1.034.556.737 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como cifra oficial; evaluado en prompts de 16 a 32k tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kestrel es un borrador de decodificacion especulativa que sigue el diseno DSpark. En cada pasada forward propone un bloque de 7 tokens, condicionado por los estados ocultos del modelo objetivo Qwen3-4B en las capas 1, 9, 17, 25 y 33. Incorpora dos cabezas auxiliares: una cabeza Markov, que modela la dependencia entre tokens consecutivos del bloque propuesto, y una cabeza de confianza, que estima la probabilidad de aceptacion de cada token.

La innovacion principal reside en la sustitucion de capas de atencion completa por capas KDA (Kimi Delta Attention), una atencion lineal con compuertas. Cada una de las tres capas KDA mantiene un estado recurrente de tamano fijo de 1 MiB (32 cabezas x 128 x 128 en bf16) en lugar de una KV cache proporcional a la longitud del contexto. La cuarta capa es de atencion completa sin codificacion posicional (NoPE). Esta combinacion hace que la mayor parte de la memoria del borrador sea de tamano constante, lo que explica la estabilidad de la aceptacion en contextos largos. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa: propone bloques de 7 tokens por pasada forward para su verificacion por el modelo objetivo Qwen3-4B.
- Aceptacion estable en contextos largos: mantiene la tasa de aceptacion en prompts de 16 a 32k tokens gracias al estado de tamano fijo de las capas KDA.
- Edicion de documentos largos y de codigo: los resultados reportados muestran ventajas marcadas en tareas de edicion de documentos largos (tau de 4,91 frente a 2,31 del borrador DSpark-style).
- Integracion con vLLM mediante plugin: registra la clase KdaNopeDSparkModel y el metodo kda_nope_dspark a traves del sistema de entry points de plugins de vLLM.
- No es un modelo de proposito general: no genera respuestas de forma autonoma ni soporta tool calling, agentes o modos de razonamiento propios; hereda el comportamiento del modelo objetivo.
- Capacidades multilingues: no disponibles de forma independiente; dependen del modelo objetivo Qwen3-4B.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar Qwen3-4B con speculative_config apuntando a Kestrel y num_speculative_tokens=7 para reducir la latencia de decodificacion en un servidor H100, con ganancias de throughput de 1,23 a 1,34x en prompts de 8 a 16k tokens.
- Asistentes sobre documentos largos: en escenarios de resumen o pregunta-respuesta sobre contratos, informes o expedientes de 16 a 32k tokens, la aceptacion estable del borrador evita la degradacion de velocidad que sufren los borradores de atencion completa.
- Edicion de codigo en repositorios grandes: para tareas de modificacion de ficheros extensos, el tau de 3,66 en edicion de codigo (frente a 3,14 del baseline) se traduce en menos pasadas de verificacion por token aceptado.
- Edicion de documentos largos: con tau de 4,91 en edicion de documentos, resulta adecuado para pipelines que reescriben secciones extensas manteniendo coherencia con el contexto completo.
- Servicio de chat y generacion de codigo de proposito general: en prompts cortos mantiene un rendimiento practicamente identico al baseline (tau de 3,78 frente a 3,82), por lo que puede usarse como borrador unico para cargas mixtas.
- Reduccion de coste por token en inferencia bf16: al no requerir cuantizacion adicional y mantener el estado fijo, simplifica el aprovisionamiento de memoria en GPUs con VRAM limitada frente a borradores con KV cache creciente.

## Benchmarks y rendimiento

Resultados reportados en la model card, servidos en vLLM 0.34.0 con el plugin kestrel-vllm, decodificacion greedy y una GPU H100. Tau es el numero medio de tokens confirmados por cada pasada de verificacion del modelo objetivo, incluido el token bonus. El baseline es un borrador estilo DSpark (5 capas de atencion) entrenado con los mismos datos.

| Conjunto de prompts | Kestrel tau | DSpark-style tau |
|---|---|---|
| Prompts cortos: chat, codigo y matematicas (350) | 3,78 | 3,82 |
| Contexto largo, agrupado (318) | 3,67 | 3,36 |
| Contexto largo, 16-32k tokens | 3,42 | 2,60 |
| Edicion de documentos largos | 4,91 | 2,31 |
| Edicion de codigo (144) | 3,66 | 3,14 |

Throughput extremo a extremo relativo al borrador DSpark-style en la misma GPU: 0,95-0,99x en prompts cortos, 1,08-1,10x en 4-8k tokens, 1,23-1,34x en 8-16k, 1,2-1,4x en 16-32k y aproximadamente 1,0x en salidas largas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,1 GB en bf16; el estado fijo de las capas KDA anade 1 MiB por capa (3 MiB en total), independiente de la longitud del contexto. A esto hay que sumar la memoria del modelo objetivo Qwen3-4B.
- GPU recomendadas: unicamente probado en H100 con vLLM 0.34.0. Requiere GPU CUDA porque los kernels KDA estan implementados en Triton.
- Cabe en GPU de consumo: no confirmado; el borrador en si es pequeno, pero el requisito de kernels Triton y la falta de pruebas fuera de H100 impiden garantizarlo.
- Opciones de despliegue: vLLM 0.34.0 con el plugin kestrel-vllm (pip install "kestrel-vllm[vllm] @ git+https://github.com/karthikb19/kestrel-vllm"). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ganancia de throughput de 1,23-1,34x en 8-16k tokens y 1,2-1,4x en 16-32k frente al borrador DSpark-style; aproximadamente 1,0x en salidas largas y ligera perdida (0,95-0,99x) en prompts cortos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestrel (kestrel-qwen3-4b) | 1,03B | Evaluado hasta 32k | Borrador especulativo hibrido KDA + NoPE para Qwen3-4B | Apache 2.0 | Hugging Face, requiere plugin vLLM |
| Borrador DSpark-style (5 x atencion) | no disponible | no disponible | Borrador especulativo con atencion completa | no disponible | Baseline interno del autor, no publicado como checkpoint |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | Modelo objetivo de proposito general | no disponible en la informacion | Hugging Face |

No se dispone de datos publicos de otros borradores especulativos comparables (por ejemplo, variantes EAGLE o Medusa para Qwen3-4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU CUDA: los kernels KDA estan escritos en Triton y solo se han probado en H100 con vLLM 0.34.0; el soporte en otras GPU o versiones de vLLM no esta verificado.
- Entrenado y medido con el modo thinking de Qwen3-4B desactivado; su comportamiento con el modo thinking activo no esta documentado.
- No es un modelo autonomo: no debe usarse para generar respuestas finales, ya que su funcion es proponer tokens que el modelo objetivo verifica.
- La decodificacion especulativa no altera la salida del modelo objetivo salvo por diferencias de redondeo en bf16 entre una pasada de verificacion y una decodificacion normal.
- Solo se han publicado dos descargas y ningun like en el momento de la consulta, lo que indica una validacion externa muy limitada.
- No hay informacion sobre sesgos, riesgo de alucinacion propio (heredado del modelo objetivo), idiomas soportados ni cuantizaciones disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del plugin kestrel-vllm anade una pieza de software adicional cuyo mantenimiento y licencia conviene revisar por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikb19/kestrel-qwen3-4b
- Repositorio del plugin vLLM: https://github.com/karthikb19/kestrel-vllm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
