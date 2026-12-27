# DeepNarra/Paham

## Resumen

Paham 1.0 es un modelo de generacion de texto de tipo compacto, desarrollado por DeepNarra, con 4,17 millones de parametros en formato safetensors (60 tensores F32, 15,92 MB) y una version ternaria GGUF de 0,81 MB en cuantizacion BitNet b1.58 TQ1_0. Esta disenado como un modelo de borde ("edge") con una arquitectura propia denominada `DeepNarraPahamForCausalLM`, que combina un router de entropia de Shannon de tres marchas, atencion hibrida GLA/DSA y adaptadores laterales QLoRA sobre GGUF.

El modelo se presenta como relevante por su enfoque de computo elastico: segun la model card, la computacion activa por token varia entre aproximadamente 1,2M, 2,5M y 4,17M de parametros segun la marcha del router, con una velocidad medida de 1.680,7 tokens por segundo y 9,52 ms de latencia por paso en una GPU Tesla T4. Es un checkpoint experimental de un ecosistema mas amplio (DeepNarra/Paham-Experimental) y, aunque la model card declara una politica de "cero puntuaciones falsas", no se han ejecutado benchmarks academicos estandarizados sobre este checkpoint.

La relevancia practica del modelo reside en su huella binaria minima (0,81 MB en TQ1_0) y su licencia Apache 2.0, lo que lo hace apto para entornos con memoria muy restringida, aunque su tamano de 4,17M de parametros limita severamente la calidad de generacion frente a modelos de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepNarraPahamForCausalLM: router de entropia de Shannon de 3 marchas (Gear 1/2/3), atencion hibrida 75% GLA (Lyapunov) + 25% DSA (Dynamic Sparse Attention), espacio latente Coconut de 768 dimensiones |
| Parametros totales | 4.171.887 (4,17M) en F32; el config.json declara una familia objetivo de 758,8M |
| Parametros activos | ~1,2M (Gear 1), ~2,5M (Gear 2), 4,17M (Gear 3) segun el router de entropia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BitNet b1.58 TQ1_0 (1,58 bits por peso); safetensors en F32 |
| Idiomas soportados | ingles y multilingue (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 15,92 MB) y GGUF (model-TQ1_0.gguf, 0,81 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con innovaciones propias. El componente central es un router de entropia de Shannon de tres marchas que decide la profundidad de computo por token: Gear 1 (`GEAR_1_MAKO_REFLEX`, entropia H < 0,8) omite los bucles latentes pesados para emision reflexiva inmediata; Gear 2 (`GEAR_2_NARRA_STEADY`, 0,8 <= H < 2,0) activa la memoria recurrente GLA de Lyapunov para secuencias de complejidad media; y Gear 3 (`GEAR_3_COCONUT_SOVEREIGN`, H >= 2,0) dispara la deliberacion latente continua Coconut de 768 dimensiones. La atencion es hibrida: un 75% corresponde a Gated Linear Attention (GLA) con estado compacto de 6,0 B por recurrencia y un 25% a Dynamic Sparse Attention (DSA) de tipo GLM-5 IndexShare.

El entrenamiento se declara sobre los datasets HuggingFaceFW/fineweb-edu, CohereForAI/aya_collection y m-a-p/CodeFeedback-Filtered-Instruction, segun los metadatos del repositorio. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona ademas un motor de salto especulativo con prediccion multi-token latente (k=4 MTP) y Prompt Lookup Decoding (k=50 PLD), asi como adaptacion continua mediante adaptadores laterales GGUF-QLoRA con pesos ternarios congelados e inicializacion B = 0 y deriva delta = 0,0e+00.

## Capacidades

- Generacion de texto autoregresiva en ingles y soporte multilingue declarado.
- Razonamiento adaptativo por token mediante el router de entropia de tres marchas, con mayor profundidad de computo en secuencias de mayor entropia.
- Decodificacion especulativa integrada: prediccion multi-token (k=4) y Prompt Lookup Decoding (k=50).
- Aprendizaje continuo mediante adaptadores laterales QLoRA sobre GGUF, con pesos base congelados.
- Deliberacion latente continua en espacio de 768 dimensiones (modo Gear 3).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de pensamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en dispositivos de borde con memoria muy limitada: el GGUF TQ1_0 de 0,81 MB permite ejecutar el modelo en microcontroladores, Raspberry Pi o entornos embebidos donde no cabe ningun modelo de miles de millones de parametros, usando Ollama con el Modelfile incluido.
- Generacion de texto de baja latencia en produccion: los 1.680,7 tok/s y 9,52 ms por paso medidos en una Tesla T4 lo hacen adecuado para tareas de autocompletado o clasificacion de texto en tiempo real donde la latencia es critica.
- Prototipado y experimentacion de arquitecturas: el codigo y los pesos permiten investigar routers de entropia, atencion hibrida GLA/DSA y adaptadores QLoRA sin requerir infraestructura de GPU de gran escala.
- Filtrado y etiquetado de datos a gran volumen: su velocidad de generacion permite procesar grandes lotes de texto para tareas simples de clasificacion o extraccion, siempre que la precision requerida sea baja.
- Educacion y demostraciones de cuantizacion ternaria: sirve como ejemplo reproducible de BitNet b1.58 TQ1_0 y de inspeccion de safetensors con la API de Hugging Face.
- Aprendizaje continuo en el borde: los adaptadores laterales GGUF-QLoRA permiten incorporar conocimiento nuevo sin reentrenar los pesos base, util en entornos con conectividad intermitente.
- Integracion en pipelines de generacion asistida de codigo de baja complejidad, dado el dataset CodeFeedback-Filtered-Instruction empleado en el entrenamiento, aunque sin garantias de calidad comparables a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones academicas estandarizadas (MMLU, GSM8K, HumanEval, VQAv2) no se han ejecutado sobre este checkpoint y que solo se publican datos verificables de tamano de ficheros, conteo de parametros, telemetria de entrenamiento y mediciones de rendimiento en hardware.

| Metrica | Valor |
|---|---|
| Throughput medido | 1.680,7 tokens/s |
| Latencia por paso | 9,52 ms |
| Hardware de medicion | Tesla T4 (GPU unica) |
| MMLU / GSM8K / HumanEval | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en TQ1_0 (0,81 MB de pesos); aproximadamente 16 MB en safetensors F32 (15,92 MB), mas el coste del tokenizer (3,39 MB) y del estado de atencion.
- GPU recomendadas: cualquier GPU consumer, incluida una Tesla T4 (donde se midio el rendimiento), RTX 4090, o incluso CPU; el modelo cabe en GPUs integradas y en dispositivos sin GPU dedicada.
- Cabe en consumer GPU: si, en cualquier GPU consumer y en la mayoria de CPUs modernas; el cuello de botella es el tokenizer y el runtime, no los pesos.
- Opciones de despliegue: Ollama con el Modelfile incluido y el GGUF TQ1_0; inspeccion y carga con safetensors y huggingface_hub; no se documenta soporte de vLLM, TGI ni llama.cpp en la informacion disponible.
- Latencia y throughput estimados: 9,52 ms por paso y 1.680,7 tok/s en Tesla T4, segun medicion declarada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepNarra Paham 1.0 | 4,17M (F32), 0,81 MB TQ1_0 | no disponible | 1.680,7 tok/s en T4; sin benchmarks academicos | Apache 2.0 | Hugging Face, GGUF y safetensors |
| DeepNarra Paham-Experimental | 3,63 GB base + 75,11M overlay | 512 a 2048 (stage 4) | no disponible | no disponible en la informacion | Hugging Face |
| DeepNarra Narra 1.0 | 28,52M (F32), 5,85 MB TQ1_0 | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento de calidad con alternativas de la misma categoria; la comparativa se limita a huella de parametros, contexto declarado y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: con 4,17M de parametros y sin benchmarks academicos, la fiabilidad factual del modelo es muy limitada y no debe usarse en tareas que requieran precision.
- Sesgos conocidos: no se documentan analisis de sesgos; el entrenamiento sobre fineweb-edu y aya_collection puede heredar sesgos de esos corpus.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se declara en metadatos pero no se cuantifica su calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye como checkpoint experimental sin garantias.
- Caveat de configuracion: el config.json declara una familia objetivo de 758,8M de parametros mientras los pesos subidos contienen 4,17M, lo que puede provocar discrepancias al cargar con transformers.
- Caveat de evaluacion: la model card aplica una politica de "cero puntuaciones falsas" y no publica resultados de MMLU, GSM8K ni HumanEval, por lo que no hay evidencia externa de calidad.
- Caveat de despliegue: el soporte de Ollama se documenta con el Modelfile incluido, pero no se confirma compatibilidad con vLLM, TGI o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/DeepNarra/Paham
- Modelo experimental asociado: https://huggingface.co/DeepNarra/Paham-Experimental
- Organizacion DeepNarra: https://huggingface.co/DeepNarra
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset aya_collection: https://huggingface.co/datasets/CohereForAI/aya_collection
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
