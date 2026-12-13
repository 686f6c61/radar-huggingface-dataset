# ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit

## Resumen

Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit es una cuantizacion post-entrenamiento en 4 bits del modelo Nanbeige4.3-3B, publicada por ahrazzle (Moissanite Labs / Foundation-0). El modelo base es un transformer recurrente con pesos compartidos ("looped transformer") que ejecuta 22 capas fisicas dos veces por pasada (44 capas efectivas). La aportacion principal de esta ficha no es el modelo en si, sino la tecnica de cuantizacion: un esquema que aborda el problema especifico de calibrar pesos en arquitecturas con reutilizacion de parametros, donde la covarianza de entrada cambia entre la primera y la segunda pasada del bucle.

La tecnica combina dos componentes. Por un lado, "Joint Dual-Loop Wishart-Damped PC-WSC", que acumula segundas momentos de calibracion de forma separada en cada iteracion del bucle y los promedia con amortiguamiento de Wishart antes de aplicar correccion de error mediante Cholesky por complemento de Schur. Por otro, "Distributionally Robust Refinement (DRQ)", un refinamiento espectral que optimiza flips de coordenadas y pares enteros para reducir el error de cuantizacion. El resultado es un checkpoint int4 simetrico de 3,67 GB que, segun el autor, alcanza 31,82 de perplejidad en WikiText-2 frente a 31,73 del BF16 original.

El interes practico es doble: demuestra que la cuantizacion post-entrenamiento puede funcionar en transformers recurrentes sin entrenamiento consciente de cuantizacion ni capas de respaldo en 8 bits, y ofrece un kernel Triton W4A16 fusionado para decodificacion. No obstante, se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, y sus resultados solo estan verificados por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder recurrente (looped transformer, pesos compartidos, 22 capas fisicas x 2 loops = 44 efectivas) |
| Parametros totales | 2.619.964.416 (segun safetensors); el autor cita 4,17B parametros unicos en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 simetrico (formato `dualloop-sym-int4-v1`), 4,125 bits por peso, grupo de 128, empaquetado uint8 offset-binary |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (3.6655 GB / 3,4138 GiB), con codigo personalizado (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer decoder con pesos ligados entre capas: 22 capas fisicas que se ejecutan dos veces por forward pass, dando 44 capas efectivas con parametros compartidos. Esta recurrencia es precisamente lo que rompe las tecnicas de cuantizacion estandar, que asumen una unica covarianza de entrada estacionaria por matriz de pesos. El autor documenta que la covarianza de calibracion del segundo loop se desplaza respecto al primero en 2,27x en distancia de Frobenius y 7,44x en ratio de condicion generalizado, con 87 de 88 sitios por encima del nulo de control.

La cuantizacion se aplica sobre 154 matrices lineales del decoder (3.148.873.728 pesos unicos). El proceso de calibracion usa 32 x 512 = 16.384 tokens disjuntos de `wikitext-2-raw-v1`, acumulando segundas momentos por separado en cada loop y combinándolos como media ponderada con amortiguamiento ridge (0,15 del trazo medio por dimension de entrada). Posteriormente se aplica correccion de error por bloques de 128 mediante Cholesky con complemento de Schur. La fase DRQ ejecuta tres rondas de flips de coordenadas y pares enteros con funcion objetivo que pondera error de calibracion y maximo valor propio (alpha = 0,30, beta = 0,10), con guarda de MSE de calibracion. No hay entrenamiento consciente de cuantizacion, ni destilacion, ni capas en 8 bits.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Nanbeige4.3-3B.
- Inferencia en 4 bits con kernel Triton W4A16 fusionado para decodificacion en CUDA (M <= 4).
- Fallback en PyTorch puro para entornos sin Triton o sin GPU.
- Carga nativa mediante `transformers` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`.
- Proteccion de dtype en `SymInt4Linear._apply` para evitar desempaquetado accidental al convertir a bfloat16.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades multimodales: no disponibles.

## Casos de uso

- Despliegue en GPU de gama media para generacion de texto: el checkpoint ocupa 3,442 GiB de VRAM residente en una NVIDIA L4, lo que permite servirlo en tarjetas con 8-16 GB sin recurrir a offloading.
- Experimentacion con arquitecturas recurrentes cuantizadas: util para investigadores que estudien el efecto de la cuantizacion en transformers con pesos compartidos y quieran reproducir el esquema dual-loop.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene el comportamiento conversacional del base con una perdida de perplejidad del 0,258% respecto a BF16.
- Evaluacion de tecnicas de cuantizacion post-entrenamiento: sirve como referencia para comparar PC-WSC, DRQ y RTN sobre el mismo modelo base.
- Inferencia de baja latencia en entornos con restricciones de memoria: el kernel Triton W4A16 alcanza 13,64 tok/s en L4, un 83% del rendimiento de cuBLAS BF16 denso (16,44 tok/s).
- Docencia y demostraciones de cuantizacion: el formato empaquetado y el codigo de descompresion estan documentados y son inspeccionables.

## Benchmarks y rendimiento

| Metrica | BF16 (base) | RTN 4-bit | PC-WSC solo loop 1 | Este modelo (dual-loop + DRQ) |
|---|---|---|---|---|
| Perplejidad WikiText-2 (val) | 31,7334 | 35,2420 | 33,0871 | 31,8153 |
| Delta vs BF16 | - | +11,06% | +4,27% | +0,258% |
| Divergencia KL vs BF16 | - | no disponible | 0,2800 | 0,1931 |
| Coincidencia top-1 con BF16 | - | no disponible | no disponible | 81,81% |
| Suite de prompts exactos | 9/16 | no disponible | no disponible | 9/16 (56,25%) |
| Throughput decodificacion (L4) | 16,44 tok/s (cuBLAS) | no disponible | no disponible | 13,64 tok/s (Triton W4A16) |

Datos adicionales: el refinamiento DRQ reduce el maximo valor propio medio un 14,93% y el MSE de calibracion un 2,74% sobre 2.219.504 actualizaciones de fila y 2.218.177 de pares. El error maximo de descompresion es 0,001953 (1 ULP de BF16). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3,442 GiB residentes en decodificacion CUDA con el kernel Triton (medido en NVIDIA L4).
- GPU recomendadas: NVIDIA L4 (verificada por el autor); cualquier GPU CUDA con al menos 6-8 GB de VRAM deberia poder cargar el checkpoint.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070 y superiores), aunque no hay mediciones publicadas en estas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; kernel Triton W4A16 para CUDA; fallback en PyTorch puro. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13,64 tok/s en L4 con Triton (11,66x sobre descompresion eager en PyTorch, que rinde 1,17 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DualLoop-PCWSC-DRQ-4bit) | 2,62B (safetensors) | int4 simetrico, 4,125 bpw | 31,8153 | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B-INT4 (upstream) | no disponible | Mixta QAD + RL-QAT | no disponible | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (BF16) | 4,17B unicos | BF16 | 31,7334 | Apache 2.0 | Hugging Face |
| RTN 4-bit (referencia) | no disponible | int4 round-to-nearest | 35,2420 | no aplica | no aplica |

El checkpoint es 2,275x mas pequeno que el BF16 upstream (8,34 GB) y 0,32 GiB mas pequeno que el INT4 mixto del autor original (3,73 GiB), con perplejidad ligeramente superior a la de este ultimo segun los datos del propio autor.

## Limitaciones y advertencias

- Artefacto experimental: cero descargas y cero likes en el momento de la consulta; los resultados solo estan verificados por el autor.
- Solo ingles documentado; el rendimiento en otros idiomas no esta evaluado.
- La longitud de contexto no se especifica en la model card.
- La cuantizacion int4 introduce degradacion: 0,258% de perplejidad adicional y 18,19% de tokens top-1 distintos respecto a BF16.
- Requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo antes de usarlo en produccion.
- El soporte de despliegue esta limitado a `transformers` con kernel Triton; no hay integracion documentada con vLLM, llama.cpp u otros servidores.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B.
- Las cifras de rendimiento estan medidas unicamente en NVIDIA L4; no hay datos para otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Repositorio Aletheia: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Nanbeige4.3-3B-DualLoop-PCWSC-DRQ-4bit/blob/main/LICENSE
- Paper DMO: arXiv:2612.14712
- Paper DRQ: arXiv:2610.11226
