# ahrazzle/SiliGemma-1.0

## Resumen

SiliGemma-1.0 es un checkpoint de investigación publicado por ahrazzle (bajo el sello Moissanite Labs / Foundation-0) que empaqueta el modelo de texto `google/gemma-4-E2B-it` junto con un motor de inferencia propio escrito en C++20 y CUDA, sin dependencias de Python, PyTorch, `transformers` ni `cuBLAS` en la fase de decodificación. El objetivo declarado no es entrenar un modelo nuevo, sino ofrecer una ruta de ejecución "bare-metal" con numericos exactos y un presupuesto de memoria fijo sobre GPUs Ampere (`sm_86`).

El archivo de pesos ocupa 2,1 GB (1,95 GiB) y usa un esquema de cuantización propio denominado `A_16 Block-H4` (Extended Hamming, 4,5 bits por peso, grupo de 32), con un motor de 33 kernels CUDA sin spills de registros. El autor reporta paridad de logits frente a una referencia FP32 de `6.51e-5` de error máximo, 873,20 tok/s con lote de 16 y 135,02 tok/s en flujo único sobre una RTX 3080 Laptop.

Es relevante ahora como ejemplo de ingeniería de inferencia de bajo nivel aplicada a un modelo de 2B: demuestra cuantización con corrección de errores (SECDED) y un bucle recurrente sin caché KV adicional, aunque el propio autor lo etiqueta como iteración de investigación y no como release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, exportación solo texto del decodificador) |
| Parametros totales | 2B (según la nomenclatura E2B del modelo base; no se detalla el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K (presupuesto de arena estática de 2,33 GiB) |
| Tipos de cuantizacion | `A_16 Block-H4` propio: Extended Hamming `[16, 11, 4]`, 4,5 bpw, `g=32`, formato `.slgb` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de gemma-4-E2B-it, con enlace a la licencia de Gemma 4) |
| Formato de pesos | `.slgb` (archivo empaquetado propio); repo de 2,1 GB |

## Arquitectura y entrenamiento

No se ha entrenado un modelo desde cero: es un finetune/exportación del decodificador de texto de `google/gemma-4-E2B-it`. La contribución técnica está en el runtime y en el formato de pesos. El motor compila 33 kernels CUDA especializados para `sm_86` con `nvcc -arch=sm_86 -O3 --Werror all-warnings`, con un máximo de 48 registros por kernel, 0 bytes de pila, 0 spills y 0 instrucciones `LDL`/`STL` en SASS. La multiplicación se resuelve por dos caminos: en `B=1`, un producto escalar entero exacto con activaciones partidas en tres limbs en base 128 (`dp4a22`); en `B=16`, un camino con Tensor Cores en pares FP16 (`mma.sync.m16n8k16`).

Entre las innovaciones declaradas destacan: una arena estática de 2,33 GiB que sirve 128K de contexto sin asignación dinámica durante más de 1.000 pasos; un mecanismo de "hub steering" Cayley-Woodbury que mantiene una inversa de 8x8 en 256 B de memoria constante para guiar el hub compartido de clave/valor de las capas L10..L14 (20x shared_KV) con un 1,89% de sobrecoste; y un bucle recurrente "zero-KV" que reejecuta las capas 25..33 sin caché KV ni pesos adicionales. El empaquetado de pesos incluye corrección de errores Hamming SECDED e instrumentación IRIS (3/3 SEC, 3/3 DED, 1/1 trampas de troyano, 0 errores no inyectados en 142.467.072 palabras de código).

## Capacidades

- Generación de texto y conversación en inglés (pipeline `text-generation`, tags `conversational`).
- Razonamiento y conocimiento general heredados del modelo base Gemma 4 E2B instruct.
- Ejecución de inferencia con numericos cercanos a FP32 (error máximo de logits `6.51e-5`, coseno `0.9999999999993` en `B=1`).
- Procesamiento por lotes con Tensor Cores (`B=16` a 873,20 tok/s).
- Contexto largo de hasta 128K tokens con presupuesto de VRAM fijo.
- Bucle recurrente sin caché KV adicional en las capas 25..33.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito; el modelo es una exportación solo texto.

## Casos de uso

- Inferencia de baja latencia en GPU de consumo: el motor cabe en 2,33 GiB de VRAM con 128K de contexto sobre una RTX 3080 Laptop, lo que permite desplegar un modelo de 2B en portátiles con GPU Ampere sin depender de PyTorch.
- Servicio de chat en inglés con presupuesto de memoria determinista: la arena estática evita picos de asignación dinámica durante más de 1.000 pasos, útil en entornos con memoria limitada y cargas sostenidas.
- Procesamiento por lotes de documentos largos: con 128K de contexto y 873,20 tok/s en `B=16`, es adecuado para resumir o clasificar lotes de textos extensos en una sola pasada.
- Reproducibilidad numérica en investigación: la paridad de logits frente a FP32 (`6.51e-5`) permite usar el checkpoint como referencia verificable en estudios de cuantización y de corrección de errores en pesos.
- Evaluación de esquemas de cuantización con ECC: el formato `A_16 Block-H4` con Hamming SECDED sirve para experimentar con tolerancia a fallos en memoria de pesos en GPUs sin ECC.
- Integración en pipelines C++/CUDA existentes: al no requerir Python ni `transformers` en decodificación, encaja en servicios nativos donde el stack Python no es viable.
- Estudio de técnicas de compartición de KV y recurrencia: el hub compartido L10..L14 y el bucle zero-KV de las capas 25..33 son puntos de partida para investigar eficiencia de memoria en contextos largos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Throughput `B=16` | 873,20 tok/s (K=1) |
| Throughput `B=1` | 135,02 tok/s (por debajo del suelo pre-registrado de 150 tok/s) |
| Error maximo de logits vs FP32 (`B=1`) | 6.509e-5, coseno 0.9999999999993, 6/6 top-1 exactos |
| Error maximo de logits vs FP32 (`B=16`) | 1.125e-4, coseno 0.9999999999987, 48/48 top-1 exactos |
| Perplejidad WikiText-2 | 128,413 (con hub y bucle ajustados) |
| Consumo (`B=1`) | 73,49 W, 0,54624 J/tok |
| VRAM a 128K de contexto | 2.388,06 MiB (2,33 GiB), 0 B de asignación dinámica en 1.000 pasos |
| Stalls DMA asíncronos PLE | 0,802% |
| Integridad de codewords | 0 errores no inyectados en 142.467.072 codewords |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 2,33 GiB a 128K de contexto con el formato `.slgb` (4,5 bpw); el archivo de pesos ocupa 1,95 GiB.
- GPU objetivo: Ampere `sm_86`; el autor valida sobre una NVIDIA RTX 3080 Laptop.
- Cabe en GPU de consumo Ampere (RTX 30xx); no se documenta compatibilidad con otras arquitecturas (Ada, Hopper o anteriores a Ampere) al estar compilado específicamente para `sm_86`.
- Despliegue: motor propio C++20/CUDA del repositorio Moissanite-Labs/gemma; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 135,02 tok/s en `B=1` y 873,20 tok/s en `B=16`; 73,49 W y 0,54624 J/tok en flujo único.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SiliGemma-1.0 | 2B | 128K | Apache 2.0 (heredada) | Motor CUDA propio `sm_86`, cuantización 4,5 bpw con ECC, solo inglés |
| google/gemma-4-E2B-it | 2B | no disponible | Licencia Gemma 4 | Modelo base original; runtime estándar PyTorch/transformers |
| Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-v1-mlabs | 2B | no disponible | Apache 2.0 (heredada) | Release previo del mismo autor, referenciado en la model card |

El checkpoint se posiciona como una variante de inferencia del modelo base, no como un modelo con capacidades nuevas; la comparación relevante es de runtime y formato de pesos, no de calidad de modelo.

## Limitaciones y advertencias

- Es una iteración de investigación: el autor indica que el checkpoint se conserva por reproducibilidad y puede estar superado por otros releases.
- Solo soporta inglés (`language: en`); no hay cobertura multilingüe documentada.
- No se documentan capacidades multimodales, tool calling ni modo de razonamiento.
- El rendimiento en flujo único (135,02 tok/s) queda por debajo del suelo de 150 tok/s fijado por el propio autor, por sincronización de normas por capa y baja ocupación.
- El motor está compilado exclusivamente para `sm_86`; no hay garantía de funcionamiento en otras GPUs sin recompilación.
- La licencia Apache 2.0 se declara heredada, pero el enlace apunta a la licencia de Gemma 4; conviene verificar las condiciones reales de uso comercial del modelo base.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación; son los esperables en un modelo de 2B sin datos específicos.
- El formato de pesos `.slgb` y el runtime son propietarios del autor; la portabilidad a otros stacks no está soportada.
- La perplejidad en WikiText-2 (128,413) es un dato aislado sin comparativa publicada frente al modelo base en FP32/BF16.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-1.0
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Release previo del autor: https://huggingface.co/ahrazzle/Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-v1-mlabs
- Colección Moissanite Quant Flagships: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio GitHub: https://github.com/Moissanite-Labs/gemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
