# ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro

## Resumen

SiliQwen-4-35B-A3B-8GB-B2-Pro es una derivacion cuantizada de forma agresiva del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 55,52 mil millones de parametros de texto (56,82 mil millones en total, incluyendo 20,48 mil millones de parametros de Per-Layer Embeddings n-gram en `layers.1.ple`). Lo desarrolla Moissanite Labs / Foundation-0, bajo el identificador de Hugging Face `ahrazzle`, y su proposito es demostrar que un modelo de ese tamano puede cargarse y ejecutarse dentro de una GPU de consumo de 8 GiB de VRAM mediante cuantizacion estratificada por capas sobre reticulos D4 y E8.

La relevancia tecnica esta en la receta de compresion: reduce los pesos BF16 de 103,41 GiB a un archivo de 14,67 GiB (factor de compresion 7,05x), con una tasa efectiva de 2,2696 bits por peso. Emplea un mapa de precision estratificado (routers y embeddings de tokens a 8,25 bits, proyecciones densas a 4,125 bits, expertos enrutados y tabla n-gram a 2,125 bits), un plegado de blanqueado `GL(128)^16` sobre los embeddings por capa, cuantizacion de reticulos `D4_SHIFT256 + H64`, equilibrado de gauge `PostTrain-KN` y un sidecar LoRA de rango 16 de 10,66 MiB que recupera calidad.

El modelo esta pensado exclusivamente para investigacion sobre inferencia de bits extremadamente bajos y envolventes de memoria, no para uso interactivo: el motor incluido es un descompresor de referencia en Python/PyTorch sin kernel CUDA fusionado, y la decodificacion alcanza unos 0,15 tok/s en un portatil con RTX 3080.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Per-Layer Embeddings n-gram (`layers.1.ple`), derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 56,82B en el modelo upstream (55,52B de texto empaquetado: 35,04B nucleo MoE/denso + 20,48B PLE n-gram) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 64K y 128K soportados, pero en portatil de 8 GiB requieren reducir los expertos residentes en GPU de 184 a 168 o 160 |
| Tipos de cuantizacion | Cuantizacion de reticulo estratificada: 8,25 bits (routers y embedding de tokens), 4,125 bits (proyecciones densas), 2,125 bits (expertos enrutados y tabla n-gram), pesos de normalizacion exactos; tasa efectiva 2,2696 bpw; formato `.slqw v4` |
| Idiomas soportados | en, zh, ar, multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `.slqw v4` (archivo empaquetado de 15.750.568.344 B / 14,67 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920`), un MoE hibrido con 35,04B de parametros en el nucleo de texto y 20,48B adicionales en `layers.1.ple`, una tabla de embeddings n-gram por capa. El modelo upstream tiene 56,82B de parametros totales, con 1,305B adicionales en componentes multimodales y MTP.

La compresion aplica varias tecnicas encadenadas. Primero, un plegado de blanqueado `GL(128)^16` sobre los embeddings por capa: un cambio de base lineal por cabeza que hace mas cuantizables las filas de embedding n-gram, elegido porque un SVD de rango 64 simple colapsa mal sobre estas tablas; el plegado es exacto, de modo que la funcion computada no cambia. Despues, cuantizacion de reticulo `D4_SHIFT256 + H64`: tras una rotacion de Hadamard, cada bloque de 4 dimensiones se ajusta al punto mas cercano entre 256 puntos desplazados del reticolo D4, un empaquetado denso de esferas con menos desperdicio de bits que una rejilla plana; el error de ida y vuelta en los bloques enviados es 0,0. Se aplica tambien equilibrado de gauge `PostTrain-KN` sobre 5.518.080 grados de libertad diagonales para repartir el error de redondeo de forma uniforme. Finalmente, un sidecar LoRA de rango 16 de 10,66 MiB, destilado con divergencia KL del profesor sobre tokens de validacion disjuntos, eleva la perplejidad en held-out de 15,521 (zero-shot) a 10,700.

La colocacion de expertos sigue un criterio Zipf-hot: 184 de los 256 expertos enrutados por capa permanecen en la GPU y 72 expertos frios se mapean en memoria desde la RAM del host, con una tasa de acierto del 98,13% en la calibracion held-out.

## Capacidades

- Generacion de texto y conversacion multi-turno, con `pipeline_tag: text-generation`.
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B, aunque degradados por la cuantizacion de 2,2696 bpw.
- Capacidades multilingues limitadas a los idiomas declarados: ingles, chino, arabe y multilingue.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no disponibles en esta derivacion (el modelo base upstream incluye componentes multimodales, pero esta version es solo de texto).

## Casos de uso

- Investigacion sobre inferencia de bits extremadamente bajos: el modelo sirve como banco de pruebas para estudiar el impacto de la cuantizacion de reticulo D4/E8 en modelos MoE de gran escala, comparando perplejidad y KL frente al profesor BF16.
- Validacion de envolventes de memoria en GPU de consumo: permite medir picos de VRAM (7,1561 GiB asignados en una RTX 3080 Laptop) y evaluar estrategias de offload de expertos frios a RAM del host.
- Desarrollo de kernels CUDA fusionados: al incluir un descompresor de referencia en Python/PyTorch sin kernel optimizado, es una base para implementar y validar kernels de descompresion `.slqw v4` en CUDA.
- Estudio de tecnicas de recuperacion de calidad: el sidecar LoRA de rango 16 y el equilibrado de gauge `PostTrain-KN` permiten investigar cuanto error de cuantizacion se recupera con un coste minimo de almacenamiento.
- Evaluacion de formatos de empaquetado: el archivo `.slqw v4` con verificacion CRC-32/SHA-256/IRIS y presupuestos de KV en `packed_q5` (5.845 B/tok) sirve para probar formatos de pesos comprimidos.
- Pruebas de contexto largo en hardware limitado: con `--vram-experts` en 168 o 160 se pueden experimentar ventanas de 64K y 128K en un portatil de 8 GiB, a costa de mayor latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (held-out) | 10,700 frente a 10,339 del profesor BF16 (+0,0344 NLL, +3,50%) |
| Perplejidad WikiText-2 zero-shot (sin LoRA) | 15,521 |
| Tasa efectiva de bits | 2,2696 bpw |
| Compresion | 7,05x frente a 103,41 GiB BF16 de texto (7,22x frente a 105,84 GiB multimodal+MTP) |
| Velocidad de prefill | 3,79 tok/s en RTX 3080 Laptop |
| Velocidad de decodificacion | 0,15 tok/s en RTX 3080 Laptop |
| VRAM pico | 7,1561 GiB asignados en GPU de 8 GiB |
| Tasa de acierto de expertos en GPU | 98,13% en calibracion held-out |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 7,1561 GiB asignados en pico sobre una GPU de 8 GiB (RTX 3080 Laptop con 7,7087 GiB utilizables por CUDA).
- RAM del host: 31 GiB necesarios para mapear los expertos frios.
- GPU recomendadas: cualquier NVIDIA con 8 GiB de VRAM; medido en RTX 3080 Laptop. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs de 8 GiB como la RTX 3080 Laptop.
- Opciones de despliegue: motor empaquetado propio del repositorio `Moissanite-Labs/qwen` con libreria `custom-cuda`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,79 tok/s en prefill y 0,15 tok/s en decodificacion; el motor es un descompresor de referencia en Python/PyTorch sin kernel CUDA fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B-8GB-B2-Pro | 56,82B totales (3B activos), 14,67 GiB empaquetados | 64K/128K con ajuste de expertos | WT2 PPL 10,700; 0,15 tok/s decode | Apache 2.0 | Hugging Face, formato `.slqw v4` |
| Qwen/Qwen4-35B-A3B (profesor) | 56,82B totales (3B activos), 105,84 GiB BF16 | No disponible | WT2 PPL 10,339 | Apache 2.0 | Hugging Face, BF16 |
| Alternativas de 8 GiB | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Velocidad no apta para uso interactivo: 0,15 tok/s en decodificacion con el motor de referencia.
- No hay kernel CUDA fusionado: el motor es un descompresor en Python/PyTorch, lo que limita el rendimiento.
- Perdida de calidad medible: +3,50% de perplejidad en WikiText-2 frente al profesor BF16.
- Requiere 31 GiB de RAM del host ademas de la GPU de 8 GiB, por el offload de 72 expertos frios por capa.
- El contexto de 64K o 128K en un portatil exige reducir los expertos residentes en GPU de 184 a 168 o 160, con impacto en rendimiento.
- Estado `[BLINDED PASS]`: el autor declara una auditoria ciega multi-arquitectura completada, pero el modelo no ha sido validado de forma independiente por terceros.
- Uso previsto exclusivamente de investigacion; el autor lo desaconseja para uso interactivo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero deben respetarse las condiciones del modelo Qwen upstream.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Cobertura multilingue limitada a en, zh, ar y multilingue; no se documenta el rendimiento en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Repositorio alternativo del autor: https://huggingface.co/ahrazzle/Qwen4-35B-A3B-SLQW4PLE-8GB-B2-Pro-mlabs
- Coleccion Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Dataset PLE y TokenPage: https://huggingface.co/datasets/ahrazzle/Qwen4-Linguistic-Tokenpage-PLE-mlabs
- Repositorio GitHub del formato `.slqw v4`: https://github.com/Moissanite-Labs/qwen
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
