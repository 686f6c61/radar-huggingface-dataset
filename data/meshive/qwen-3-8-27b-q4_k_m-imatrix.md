# meshive/Qwen-3.8-27B-Q4_K_M-Imatrix

## Resumen

Qwen-3.8-27B-Q4_K_M-Imatrix es una cuantizacion GGUF en Q4_K_M del modelo Qwen/Qwen3.8-27B, publicada por el usuario meshive y construida con una matriz de importancia (imatrix) personalizada. El modelo base es un transformer hibrido de 27.320.697.856 parametros con arquitectura `qwen35`: 65 bloques, de los cuales 48 son capas Gated DeltaNet de estado constante y 17 son capas de atencion completa. El vocabulario es de 248.320 tokens y el contexto entrenado alcanza los 262.144 tokens.

La relevancia de esta ficha reside en que el autor documenta metricas de degradacion medibles frente al modelo en F16: la matriz de importancia reduce la divergencia KL media un 31% respecto a la misma receta Q4_K_M sin imatrix, con una caida de perplejidad de +0.0092 frente a +0.0228. Ademas, la arquitectura hibrida mantiene el 69% del rendimiento de generacion a 128k de contexto, algo poco habitual en un modelo de 27B.

El repositorio ocupa 16,8 GB y el archivo de pesos pesa 15,65 GiB (16.810.714.624 bytes). La licencia es Apache 2.0 y los idiomas declarados por el autor son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen35`: 65 bloques (48 Gated DeltaNet de estado constante + 17 de atencion completa) |
| Parametros totales | 27.320.697.856 (27,32 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (contexto entrenado) |
| Tipos de cuantizacion | Q4_K_M con imatrix (tipos de tensor: Q4_K x439, Q6_K x67, F32 x360) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (16.810.714.624 bytes, 15,65 GiB) |
| Vocabulario | 248.320 tokens |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 27,32 B de parametros con 65 bloques: 48 capas Gated DeltaNet, que mantienen un estado constante y no acumulan KV cache creciente, y 17 capas de atencion completa con 4 cabezas KV y dimension de cabeza 512. Esta mezcla reduce el coste de memoria del contexto largo: solo 17 de los 65 bloques crecen en KV cache, lo que explica que la velocidad de generacion se mantenga en el 69% a 128k de contexto.

La cuantizacion se construyo a partir de un GGUF F16 con la misma receta Q4_K_M, diferenciandose unicamente en el uso de una matriz de importancia calibrada sobre texto en ingles (dataset declarado: wikitext, 326k tokens). El autor compara ambas variantes sobre el conjunto de test completo de Wikitext-2 (296.960 tokens, 580 chunks) y sobre Wikipedia en coreano (1.123.328 tokens). No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre si se aplicaron RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo: el modelo base es de la familia Qwen3.8, orientada a tareas de texto y codigo, aunque esta ficha no documenta capacidades especificas verificadas.
- Soporte de contexto largo: hasta 262.144 tokens entrenados, con degradacion moderada de velocidad gracias a la arquitectura hibrida.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, ko).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos e instrucciones de negocio extensas sin truncar. La arquitectura hibrida reduce el coste de memoria asociado a contextos largos.
- Generacion de codigo en pipelines de desarrollo: con 27 B de parametros y cuantizacion Q4_K_M, el modelo cabe en una GPU de 24 GB a partir de 8k de contexto, lo que permite desplegarlo en estaciones de trabajo para autocompletado, revision de codigo o generacion de tests.
- Analisis de documentos extensos: la ventana de 262.144 tokens permite procesar informes, contratos o expedientes completos en una sola pasada, con un KV cache estimado de unos 27 GB a 128k (o la mitad usando cache q8_0).
- Asistente de investigacion en coreano e ingles: el modelo declara soporte para ambos idiomas y el autor ha medido su comportamiento en Wikipedia en coreano, lo que lo hace adecuado para tareas bilingues en esos dos idiomas.
- Despliegue en servidor local compatible con OpenAI: mediante `llama-server` se expone una API compatible con OpenAI, util para integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Inferencia en CPU para entornos sin GPU: con 32 GB de RAM del sistema es posible ejecutar el modelo en modo CPU, aunque a menor velocidad, para prototipado o entornos de desarrollo.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta metodologia reproducible de comparacion F16 frente a Q4_K_M con y sin imatrix, lo que lo convierte en una referencia practica para investigadores que estudien compresion de modelos.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion frente al modelo en F16, medidas sobre Wikitext-2 (296.960 tokens, 580 chunks):

| Metrica | Este modelo (imatrix) | Mismo Q4_K_M sin imatrix | Mejora |
|---|---|---|---|
| Divergencia KL media (menor es mejor) | 0,017486 ± 0,000201 | 0,025196 ± 0,000291 | -31% |
| Acuerdo top-token | 94,18% ± 0,06 | 92,97% ± 0,07 | +1,21 pp |
| RMS Δp | 3,583% ± 0,034 | 4,305% ± 0,040 | -17% |
| Media Δp | -0,124% ± 0,009 | -0,195% ± 0,011 | -36% |
| Perplejidad | 6,9619 | 6,9755 | - |
| ΔPPL vs F16 | +0,0092 ± 0,0041 | +0,0228 ± 0,0050 | -60% |

Referencia F16: perplejidad 6,9527 ± 0,0450.

Comprobacion fuera de dominio (Wikipedia en coreano, 1.123.328 tokens):

| Metrica | F16 | Este modelo | Sin imatrix |
|---|---|---|---|
| Perplejidad | 6,8782 | 6,9485 | 6,9596 |
| Degradacion vs F16 | - | +1,02% | +1,18% |

Rendimiento medido en una RTX PRO 6000 Blackwell Workstation Edition (96 GB), CUDA 13.0, llama.cpp build `d077b4c21`, todas las capas descargadas en GPU:

| Profundidad de contexto | Prefill (pp4096) | Generacion (tg128) | tg retenido |
|---|---|---|---|
| 0 | 4.019 t/s | 79,85 t/s | 100% |
| 16.384 | 3.474 t/s | 73,83 t/s | 92% |
| 65.536 | 2.276 t/s | 64,37 t/s | 81% |
| 131.072 | 1.571 t/s | 54,85 t/s | 69% |

La generacion esta limitada por ancho de banda de memoria, a unos 1,29 TB/s (aproximadamente el 72% del pico teorico de la tarjeta). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 15,65 GiB; 16 GB no es suficiente segun el autor.
- VRAM total aproximada con KV cache en F16: ~18 GB a 8k, ~20 GB a 32k, ~23 GB a 64k y ~27 GB a 128k de contexto.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para el rendimiento medido; tarjetas de 24 GB para contexto hasta 64k; tarjeta de 32 GB para 128k.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090 o RTX 3090) con contexto de hasta 64k; para 128k hace falta una tarjeta de 32 GB o reducir el cache con `--cache-type-k q8_0 --cache-type-v q8_0`.
- Opciones de despliegue: llama.cpp (build reciente con soporte `qwen35`), `llama-server` con API compatible con OpenAI, Ollama mediante Modelfile. En CPU funciona con 32 GB de RAM del sistema.
- Latencia y throughput medidos: 79,85 t/s de generacion a contexto 0 y 54,85 t/s a 131.072 tokens en una RTX PRO 6000 Blackwell; el prefill cae de 4.019 t/s a 1.571 t/s en el mismo rango.
- Reducir el numero de capas descargadas con `-ngl` permite ejecutar en tarjetas mas pequenas a costa de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-3.8-27B-Q4_K_M-Imatrix (este) | 27,32 B | 262.144 | Apache 2.0 | GGUF Q4_K_M | Imatrix calibrada en ingles, 15,65 GiB |
| Qwen-3.8-27B Q4_K_M sin imatrix | 27,32 B | 262.144 | Apache 2.0 | GGUF Q4_K_M | Mismo tamano de tensor, KLD 0,025196 |
| Qwen-3.8-27B F16 (base) | 27,32 B | 262.144 | Apache 2.0 | GGUF F16 | Referencia de calidad, PPL 6,9527 |

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria (mismo tamano o misma tarea) distintos de las variantes del propio Qwen-3.8-27B.

## Limitaciones y advertencias

- La matriz de importancia se calibro sobre texto en ingles (326k tokens), por lo que la mejora medida en coreano es menor: la degradacion frente a F16 pasa de +1,18% a +1,02%, y el autor la califica de indicativa, no de efecto establecido.
- El modelo solo declara soporte para ingles y coreano; no se documenta comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no evaluado en la informacion disponible; el autor no publica benchmarks de tareas de razonamiento o factualidad.
- Requiere una build reciente de llama.cpp con soporte para la arquitectura `qwen35`; versiones anteriores fallan al cargar con errores de tensor o arquitectura.
- 16 GB de VRAM no son suficientes para los pesos; en tarjetas de 24 GB el contexto maximo practico ronda los 64k sin comprimir el KV cache.
- No se documenta soporte de tool calling, agentes ni vision, lo que limita su uso en pipelines que dependan de esas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base deben verificarse en el repositorio original de Qwen/Qwen3.8-27B.
- El repositorio tiene 278 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/meshive/Qwen-3.8-27B-Q4_K_M-Imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GPU cloud del autor (Meshive Pods): https://meshive.ai/pods?utm_source=huggingface&utm_medium=model_card&utm_campaign=Qwen-3.8-27B-Q4_K_M-Imatrix
- Documentacion de Meshive (Open WebUI + Ollama): https://docs.meshive.ai/recipes/llm-inference/ollama-open-webui/
