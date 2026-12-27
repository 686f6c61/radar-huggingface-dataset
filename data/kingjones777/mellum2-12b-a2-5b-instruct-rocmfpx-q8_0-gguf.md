# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF

## Resumen

Mellum2-12B-A2.5B-Instruct es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por JetBrains, orientado principalmente a generacion y completado de codigo, y distribuido bajo licencia Apache 2.0. El modelo cuenta con aproximadamente 12.150 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite una inferencia comparativamente mas eficiente que la de un modelo denso del mismo tamano.

Esta ficha corresponde a una cuantizacion de 8 bits en formato GGUF realizada por el usuario kingjones777, denominada ROCmFPX-Q8_0, dirigida especificamente a GPU AMD con arquitectura gfx1151 (Ryzen AI MAX+ 395 / Strix Halo) bajo entorno ROCm. El archivo pesa 11,70 GiB (12.560.020.128 bytes) con una media de 8,27 bits por peso (BPW) y ftype `Q8_0_ROCMFPX` (tipo 111).

Su relevancia practica radica en que permite ejecutar el modelo en hardware AMD de consumo/APU de gama alta con un rendimiento medido de 72,76 tok/s en decodificacion, pero con la advertencia critica de que requiere una build especifica de llama.cpp (el fork ROCmFPX) que combine la arquitectura `mellum` y los tipos de tensor ROCmFP4, ya que ni la arquitectura Mellum ni estos tipos estan integrados en el llama.cpp upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), arquitectura `mellum`, PR de llama.cpp #23966 no fusionada |
| Parametros totales | 12.149.923.072 (aprox. 12,15 mil millones) |
| Parametros activos | 2,5 mil millones (segun nombre del modelo A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX (ftype 111), 8,27 BPW medio; variantes adicionales Q8_0_ROCMFPX_AGENT (ftype 115, 8,39 BPW) y ROCmFP4 4-bit (ftype 102, 4,59 BPW) en repos separados |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de precision del archivo:

| Parte del modelo | Tipo de almacenamiento | Bits por peso | Tamano |
|---|---|---|---|
| Expertos, atencion | ROCmFPX, 8 bits | 8,25 | 12,06 GB |
| Cabeza de salida, embedding de entrada | Q8_0 | 8,5 | 0,48 GB |
| Routers, normas y escalas | FP32 | 32 | 18 MB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 12,15 mil millones de parametros totales y 2,5 mil millones activos por token. La implementacion del soporte de la arquitectura `mellum` en llama.cpp no esta fusionada upstream (PR #23966), lo que implica que cualquier build que cargue este GGUF debe incluir dicha arquitectura.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otra fase de alineamiento. El modelo base es `JetBrains/Mellum2-12B-A2.5B-Instruct`, derivado de un GGUF BF16 de origen de 24.311.968.416 bytes que el autor del cuantizado describe como fuente sin perdida, verificada byte a byte frente al blob original. No se menciona ninguna innovacion especifica adicional como decodificacion especulativa o MTP (de hecho, la model card indica explicitamente que Mellum2 no tiene cabeza MTP).

## Capacidades

- Generacion de texto y completado de codigo, con orientacion declarada a tareas de programacion (`code`, `code-completion` en los tags).
- Modo conversacional (`conversational` en pipeline/tags), apto para intercambios tipo instruct.
- Razonamiento con etiquetas think: la model card menciona que un presupuesto insuficiente de tokens hace que el modelo gaste todo el presupuesto dentro de las etiquetas think y devuelva un campo `content` vacio; por tanto requiere presupuestos de generacion suficientemente amplios (se valida con 1024 tokens).
- Matematicas basicas verificadas por el autor: 17x23 = 391.
- Conocimiento factual verificado por el autor: capital de Japon = Tokio, dias de 2024 = 366.
- Soporte de tool calling / function calling: no disponible (no evaluado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no evaluado).
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de programacion en solitario sobre APU AMD: un desarrollador con un Ryzen AI MAX+ 395 puede servir el modelo localmente mediante empotrado de llama-server con la build ROCmFPX, obteniendo 72,76 tok/s de decodificacion en 8 bits y sin depender de la nube.
- Autocompletado y generacion de codigo en editorrales: el modelo esta orientado a `code-completion`, por lo que puede integrarse en plugins de IDE via API compatible con endpoints de llama.cpp para generacion de fragmentos y funciones a partir de contexto breve.
- Exploracion de presuprecision frente a velocidad: al existir variantes 4-bit (104,99 tok/s) y 8-bit (72,76 tok/s) del mismo modelo, permite A/B testing interno para elegir cuanta exactitud numerica se necesita en tareas de codigo con verificacion automatica posterior.
- Evaluacion experimental de cuantizaciones GGUF no estandar: util para investigadores que quieran medir el impacto de ROCmFPX frente a Q8_0 clasico en un MoE de 12B sobre gfx1151.
- Inferencia local en entornos sin GPU NVIDIA: el inusual soporte de ROCmFPX para gfx1151 lo hace candidato para prototipos en hardware Strix Halo donde CUDA no esta disponible.
- Prototipos de chat conversacional monoidioma (ingles): con presupuesto de generacion de al menos 1024 tokens para evitar respuestas vacias por consumo en etiquetas think, puede emplearse como chatbot local para experimentacion.
- Banco de pruebas de builds no oficiales de llama.cpp: el modelo solo carga en el fork ROCmFPX, por lo que sirve como caso de prueba para validar la combinacion de arquitectura mellum y tipos ROCmFP4 duples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unicas metricas medidas publicadas por el autor del cuantizado (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4, mediana de 3 ejecuciones, descartado calentamiento):

| Variante | ftype | Tamano | BPW | Decodificacion (mediana, tok/s) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 | 104,96 - 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,93 | 74,93 - 74,97 |
| 8-bit plain (este repo) | 111 | 11,70 GiB | 8,27 | 72,76 | 72,61 - 72,79 |

Comprobaciones funcionales publicadas: 17x23 = 391 (correcto), capital de Japon = Tokio (correcto), dias de 2024 = 366 (correcto), con presupuesto de 1024 tokens. El autor indica explicitamente que no se realizaron mediciones de perplejidad, ni A/B de calidad frente al modelo original, ni pruebas de contexto largo, ni evaluacion de tool calling.

## Requisitos de hardware

- VRAM estimada: 11,70 GiB para el fichero GGUF Q8_0 en 8 bits (12.560.020.128 bytes); el repositorio completo pesa 12,6 GB. La variante 4-bit requiere aproximadamente 6,49 GiB.
- Hardware objetivo declarado: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), con ROCm 7.2.4 y entorno de compilacion hip.
- GPU NVIDIA (A100, H100, RTX 4090): no disponible; los tipos ROCmFP4/ROCmFPX son especificos de ROCm y la model card solo documenta ejecucion en gfx1151.
- GPU de consumo: disenado para APU Strix Halo; no se han documentado pruebas en otras GPU de consumo AMD ni en RTX.
- Despliegue: no funciona con llama.cpp upstream (se reporta `invalid ggml type 103` y falta de la arquitectura mellum). Requiere el fork `kingjones30/ROCmFPX` compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. Binarios incluidos: llama-server y llama-quantize. vLLM, Ollama y TGI no estan documentados para este archivo.
- Latencia y throughput: 72,76 tok/s de decodificacion (mediana de 3, rango 72,61-72,79) en Ryzen AI MAX+ 395. La variante AGENT ofrece 74,93 tok/s y la 4-bit 104,99 tok/s en el mismo entorno. No se publica latencia de prefill ni tiempo hasta el primer token.

## Comparativa con modelos similares

| Aspecto | Mellum2-12B-A2.5B-Instruct (Q8 ROCmFPX) | Variante 4-bit ROCmFP4 mismo modelo | Variante 8-bit AGENT mismo modelo |
|---|---|---|---|
| Categoria | MoE orientado a codigo | Mismo modelo, menor precision | Mismo modelo, 8 bits alternativo |
| Parametros totales / activos | 12,15B / 2,5B | 12,15B / 2,5B | 12,15B / 2,5B |
| Contexto | no disponible | no disponible | no disponible |
| Tamano en disco | 11,70 GiB | 6,49 GiB | 11,88 GiB |
| BPW | 8,27 | 4,59 | 8,39 |
| Decodificacion (gfx1151) | 72,76 tok/s | 104,99 tok/s | 74,93 tok/s |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

No se dispone de datos para comparar con otros modelos de la categoria (mismo tamano o misma tarea) como los de la familia Qwen o DeepSeek orientados a codigo; no disponible.

## Limitaciones y advertencias

- Requiere si o si el fork `kingjones30/ROCmFPX` de llama.cpp; llama.cpp upstream no carga ni la arquitectura `mellum` ni los tipos de tensor ROCmFPX (ftype 111/115). Ignorar las instrucciones autogeneradas de "Use this model" en Hugging Face.
- Restriccion de hardware: los tipos ROCmFP4/ROCmFPX son para ROCm y estan pensados para gfx1151; no hay evidencia de funcionamiento en CUDA ni en otras GPU AMD.
- Calidad no validada: no se ha medido perplejidad ni comparado contra el modelo base, no hay prueba de contexto largo ni de tool calling; las unicas comprobaciones son hechos memorizados.
- Etiquetas think: con presupuestos de generacion cortos el modelo consume todo en razonamiento interno y devuelve `content` vacio; hay que fijar, al menos, 1024 tokens.
- Idiomas: solo ingles; no apto como modelo multilingue.
- Sesgo y alucinacion: el autor del cuantizado no documenta evaluaciones de sesgo ni tasas de alucinacion; el riesgo es inherente a un modelo instructivo de 12B sin evaluaciones publicadas de seguridad en este repositorio.
- Licencia: Apache 2.0 heredada del modelo base; uso comercial permitido por la licencia, pero debe verificarse la model card del repositorio `JetBrains/Mellum2-12B-A2.5B-Instruct` para cualquier condicion adicional.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada; planificar despliegues asumiendo contexto no verificado.
- Fecha de validacion del autor: la build se verifico el 2026-08-27 sobre gfx1151 con 0 errores de compilacion; cambios posteriores en ROCm o en el fork pueden romper la compatibilidad.
- Rendimiento: el 8-bit AGENT es marginalmente mas rapido que el 8-bit plain (74,93 frente a 72,76 tok/s), pero como Mellum2 no tiene cabeza MTP, la ventaja de precision del tipo AGENT no se traduce en una mejora sustancial de la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF
- Variante 4-bit: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Fork de llama.cpp con soporte mellum y ROCmFPX: https://github.com/kingjones30/ROCmFPX
- Fork original de ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp para la arquitectura mellum: https://github.com/ggml-org/llama.cpp/pull/23966
