# ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw

## Resumen

SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw es una cuantizacion de 4,5044 bits por peso (bpw) del modelo multimodal google/gemma-4-E4B-it, publicada por el usuario ahrazzle. No es un modelo nuevo: es una copia comprimida de los pesos originales en la que las 342 proyecciones lineales del bloque de lenguaje (3.945.267.200 pesos) se reempaquetan en una retícula de Gosset E8, mientras que embeddings, normas, torres de vision y audio y cabezas no lineales permanecen en bfloat16. El checkpoint pasa de 16,04 GiB a 10,76 GiB (1,49x mas pequeno en conjunto y 3,55x en las capas de lenguaje).

La relevancia practica es que permite cargar un modelo multimodal de 6.887.229.258 parametros en una GPU de 12 GiB (9,540 GiB asignados, 10,165 GiB de pico) mediante un runtime Triton incluido. El precio es una perdida de calidad moderada (MMLU 32,50 % frente a 35,83 % del original en FP16) y, segun las mediciones del autor, una velocidad de generacion menor en el kernel empaquetado (7,945 tok/s frente a 20,580 tok/s sin empaquetar en una H200). Es una release de investigacion sobre cuantizacion, no un modelo base nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con torres de vision y audio; pesos lineales del bloque de lenguaje empaquetados en reticula E8 |
| Parametros totales | 6.887.229.258 (metadatos del Hub); 3.945.267.200 en las 342 proyecciones lineales cuantizadas |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,5044 bpw (formato SQ4_E8Y: 144 bytes por 256 pesos, 128 bytes de nibbles de 4 bits con paridad par, superescala FP32, 8 subescalas uint8, mascara de coset de 32 bits y escalas inversas de columna en FP16); embeddings, normas y torres en bfloat16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Tamano del checkpoint | 10,76 GiB (original 16,04 GiB); repo 11,6 GB |
| Modelo base | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E4B-it, un modelo de generacion condicional de Gemma 4 con instrucciones y entrada de texto e imagen. Esta release no entrena ni ajusta los pesos: aplica un unico pase de cuantizacion sobre las 42 capas de lenguaje y sus 342 proyecciones lineales, que incluyen proyecciones estrechas como per_layer_input_gate, per_layer_projection y proyecciones de atencion de baja anchura. El autor documenta que estas capas producen matrices de Gram de activacion con rango efectivo tan bajo como 1,00 (114 de 342 proyecciones por debajo de 32, mediana 99,13), lo que rompe la cuantizacion hessiana estandar.

El pase combina cuatro mecanismos: amortiguacion Wishart ridge (covarianza amortiguada H_col + 0,015·h̄I y realimentacion de error con H_a = H + 0,15·h̄I en precision FP64), escalado por canal guiado por error realizado aplicado estrictamente antes de la rotacion Hadamard de bloque de 8 ((W·D_α)·H_8, sin conmutar), un respaldo estatico de bajo rango que sustituye la realimentacion de error GPTQ por proyeccion E8 precondicionada cuando el rango efectivo baja de 32 (228 capas GPTQ y 114 capas con respaldo, 0 fallos de Cholesky, frente a 18 en el metodo sin amortiguar), y empaquetado directo en registros de la reticula E8 de Gosset con paridad par verificable (493.158.400 bloques, 0 violaciones de paridad, diferencia maxima de redondeo de escala FP16 de 0,00390625).

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida; el autor recomienda usarla al construir los prompts.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidades de audio heredadas del modelo base (la torre de audio se mantiene en bfloat16).
- Razonamiento y matematicas en la medida en que las conserva el modelo base tras la cuantizacion; no hay evaluacion especifica publicada en la model card.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documenta soporte de tool calling, function calling ni uso en agentes en la informacion disponible.
- Inferencia en CPU posible si se compila la biblioteca C incluida; inferencia en GPU mediante el runtime Triton empaquetado.

## Casos de uso

- Inferencia multimodal en GPU de consumo: el checkpoint empaquetado cabe en una GPU de 12 GiB (9,540 GiB asignados, 10,165 GiB de pico), lo que permite ejecutar un modelo de vision-lenguaje de 6,9B en equipos que no pueden cargar los 16,04 GiB del original.
- Prototipado de investigacion en cuantizacion: la release sirve como caso de estudio reproducible de reticulas E8, amortiguacion Wishart y respaldos de bajo rango, con verificacion de paridad offline documentada.
- Evaluacion de compromisos memoria-calidad: util para medir el impacto de un esquema de 4,5 bpw sobre un modelo multimodal concreto comparando perplejidad y MMLU frente al original en FP16.
- Despliegue en entornos con memoria muy restringida: el autor indica que el kernel Triton empaquetado compra memoria, no velocidad; es adecuado cuando la restriccion es la VRAM y no el throughput.
- Experimentos de inferencia en CPU: la biblioteca C incluida permite ejecutar el modelo sin GPU, a costa de mayor latencia.
- Linea base para comparar metodos de cuantizacion: los datos de fallos de Cholesky y rango efectivo de las capas estrechas de Gemma 4 E4B permiten contrastar otros esquemas (GPTQ, round-to-nearest) sobre la misma arquitectura.

## Benchmarks y rendimiento

| Metrica | SQ4_E8Y (4,5 bpw) | Original 16 bits |
|---|---|---|
| Perplejidad WikiText-2 | 66,9615 | 68,8386 |
| Perplejidad C4 | 59,8317 | 62,5761 |
| MMLU | 32,50 % (39/120) | 35,83 % |
| Velocidad en H200 (kernel Triton empaquetado) | 7,945 tok/s | no aplica |
| Velocidad en H200 (ruta sin empaquetar) | no aplica | 20,580 tok/s |

Datos adicionales de la model card: con cuantizacion hessiana sin amortiguar (a = 0) se producen 18 fallos de factorizacion de Cholesky y la perplejidad en C4 sube de 224,35 a 253,72; con redondeo escalar de 4 bits, WikiText-2 pasa de 115,68 a 175,58 y MMLU baja de 35,83 % a 24,17 %. El autor reporta 0 fallos de Cholesky y 0 violaciones de paridad en su metodo.

## Requisitos de hardware

- VRAM en inferencia con el runtime empaquetado: 9,540 GiB asignados y 10,165 GiB de pico, segun el autor.
- Tamano del checkpoint en disco: 10,76 GiB (frente a 16,04 GiB del original).
- GPU: cabe en una GPU de 12 GiB con el runtime Triton incluido; el autor mide en una H200 (7,945 tok/s empaquetado, 20,580 tok/s sin empaquetar).
- El original en FP16 necesita 16,04 GiB solo de pesos, por lo que no cabe en GPU de 12 GiB.
- Opciones de despliegue: transformers con el runtime Triton incluido para el formato empaquetado; biblioteca C incluida para CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 7,945 tok/s en H200 con el kernel empaquetado; 20,580 tok/s en la ruta sin empaquetar. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw | 6.887.229.258 | no disponible | MMLU 32,50 %; WikiText-2 66,9615; C4 59,8317 | apache-2.0 | Hugging Face, 38 descargas |
| google/gemma-4-E4B-it (original FP16) | 6.887.229.258 | no disponible | MMLU 35,83 %; WikiText-2 68,8386; C4 62,5761 | no disponible en la informacion proporcionada | Hugging Face |
| Cuantizacion hessiana sin amortiguar sobre el mismo base | 6.887.229.258 | no disponible | 18 fallos de Cholesky; C4 253,72 | no aplica | no disponible |
| Round-to-nearest escalar 4 bits sobre el mismo base | 6.887.229.258 | no disponible | MMLU 24,17 %; WikiText-2 175,58 | no aplica | no disponible |

## Limitaciones y advertencias

- Perdida de calidad medible: MMLU cae 3,33 puntos porcentuales (35,83 % a 32,50 %) y la evaluacion se hizo sobre solo 120 preguntas (39/120), muestra pequena.
- El kernel Triton empaquetado es mas lento que la ruta sin empaquetar (7,945 frente a 20,580 tok/s en H200); la compresion no aporta velocidad.
- Solo ingles segun los metadatos; no hay evaluacion multilingue.
- No se documenta soporte de tool calling, agentes ni contexto largo; la longitud de contexto no esta disponible.
- Es una release de investigacion con 38 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La licencia declarada es apache-2.0, pero la model card no detalla restricciones adicionales heredadas del modelo base; conviene revisar los terminos de google/gemma-4-E4B-it antes de uso comercial.
- El formato SQ4_E8Y requiere el runtime Triton o la biblioteca C incluidos; no es compatible con herramientas estandar de cuantizacion como llama.cpp o vLLM segun la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion proporcionada; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/ahrazzle/SiliGemma-4-E4B-E8Y-PCWSC-C2-4.5bpw/blob/main/LICENSE
