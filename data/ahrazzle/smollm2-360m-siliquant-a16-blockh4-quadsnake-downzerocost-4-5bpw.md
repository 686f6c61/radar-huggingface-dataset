# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw es una copia cuantizada del modelo base HuggingFaceTB/SmolLM2-360M, desarrollada por ahrazzle (Moissanite Labs / Foundation-0). Se trata de un checkpoint de generacion de texto en ingles almacenado a una media de 5,4448 bits por peso (bpw) en lugar de los 16 bits habituales de precisión completa, lo que reduce el tamano del repositorio a 294,5 MiB (308.775.161 bytes) frente al modelo original.

La cuantizacion se realiza mediante la tecnica SiliQuant, que proyecta 224 capas lineales sobre una retícula entera A_16 de 16 dimensiones, aplica una rotacion Hadamard Block-H4 por cada bloque de 4 pesos y pliega la permutacion de entrada de `down_proj` en las matrices vecinas (`gate_proj` y `up_proj`) de forma offline, de modo que no hay reordenaciones en tiempo de ejecucion (`perm_in=None` en las 224 capas, 0,00 % de sobrecoste por gather).

El modelo esta pensado para evaluacion en investigacion y para inferencia cuantizada mediante Hugging Face transformers, no para servir en produccion. La calibracion empleo 6.144 tokens disjuntos de validacion de WikiText-2 con grupo g=32, y el compromiso de calidad es explicito: perplejidad de 16,926345 en WikiText-2 frente a 16,394834 en BF16, con un 90,4110 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (`llama`, `tie_word_embeddings=True`), base SmolLM2-360M |
| Parametros totales | 247.237.974 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SiliQuant A_16 (lattice quantization), Block-H4 (rotacion Hadamard por bloque de 4), Extended Hamming [16,11,4] (qham11), cuantizacion de cocientes qquot con k_bits=4, escalas en fp16/fp32 como patrones de bits enteros; 5,4448 bpw efectivos en 224 capas lineales |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | safetensors (con codigo personalizado, `custom_code`) |
| Tamano del checkpoint | 294,5 MiB (308.775.161 bytes) |
| Compresion | 2,9386x en pesos cuantizados, 2,3436x total |
| Calibracion | 6.144 tokens de validacion WikiText-2, g=32 |
| Overhead de runtime | 0,00 % de gather (`perm_in=None` en las 224 capas) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M, un transformer de tipo LLaMA con embeddings atados (`tie_word_embeddings=True`). No se ha reentrenado: se trata exclusivamente de una transformacion de cuantizacion post-entrenamiento sobre los pesos del modelo base. Los embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en bfloat16 sin tocar.

La innovacion tecnica reside en el esquema SiliQuant. Cada vector de pesos cuantizado se codifica algebraicamente en la retícula A_16 = 2Z^16 + C_[16,11,4]: cada 16 pesos se ajustan a la retícula y solo se almacenan 11 bits por grupo, reconstruyendose las 5 coordenadas de paridad mediante el codigo Extended Hamming [16,11,4] (qham11, 0,6875 bpw). Los cocientes se empaquetan en el minimo numero de bytes (qquot, k_bits en {2,3,4}), los desbordamientos se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`) y las escalas se almacenan como patrones de bits enteros IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncacion de mantisa de BF16. Ademas, cada bloque de 4 pesos se mezcla con una rotacion Hadamard Block-H4 antes del redondeo, y las columnas se asignan a subbloques con orden serpentino QuadSnake. El plegado offline de `down_proj` elimina por completo el coste de reordenacion en inferencia. El checkpoint se verifico con 19.660.800 bloques A_16 y 0 errores de sindrome (SECDED).

## Capacidades

- Generacion de texto en ingles, heredada integramente de SmolLM2-360M.
- Razonamiento basico y respuesta a preguntas de dominio general, limitado por el tamano de 360M parametros.
- Generacion de codigo y tareas de programacion sencillas (el autor reporta PPL 5,124338 en CPython frente a 5,044993 en BF16).
- Capacidades multilingues: solo ingles.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso mas alla de lo que ofrezca el modelo base.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).
- Inferencia en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: el modelo sirve como banco de pruebas para medir el impacto de SiliQuant A_16 + Block-H4 frente a BF16 en perplejidad y acuerdo top-1 sobre WikiText-2 y CPython.
- Inferencia en dispositivos con recursos muy limitados: con 294,5 MiB de checkpoint, cabe en CPU, Raspberry Pi o GPUs de gama baja para prototipos de generacion de texto en ingles.
- Experimentos de decodificacion y comparacion de formatos: util para validar pipelines de carga con `custom_code` y comparar el overhead real de cuantizacion frente a otros esquemas (GPTQ, AWQ, GGUF).
- Generacion de texto offline en entornos sin GPU: al no requerir compilacion CUDA, puede ejecutarse en portatiles o contenedores sin aceleracion.
- Educacion y divulgacion: ejemplo practico de codificacion en retículas con codigos correctores de errores (Extended Hamming) aplicada a pesos de un LLM.
- Benchmarking de kernels de referencia: los kernels PTX y AVX-512 incluidos permiten medir latencia de referencia en CPU y CUDA antes de optimizar.
- Prototipado de asistentes de texto muy acotados (autocompletado, resumen de frases cortas) siempre que no se exija calidad de produccion.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4.5 bpw | BF16 (base) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 16,926345 | 16,394834 | +3,24 % |
| WikiText-2 top-1 agreement | 90,4110 % | 100 % (referencia) | -9,59 pp |
| WikiText-2 KL | 0,027934 | — | -21,65 % vs Block-H2 (0,035651) |
| CPython PPL | 5,124338 | 5,044993 | +1,57 % |
| CPython top-1 agreement | 92,2945 % | 100 % (referencia) | -7,71 pp |
| CPython KL | 0,025417 | — | -22,88 % vs Block-H2 (0,032959) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB para los pesos cuantizados; con activaciones y cache KV, menos de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Hugging Face transformers con `from_pretrained` y `trust_remote_code=True` (requiere `custom_code`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-Siliquant (este) | 247,2 M | No disponible | Apache 2.0 | safetensors (custom_code) | 5,4448 bpw, 294,5 MiB, PPL WikiText-2 16,93 |
| HuggingFaceTB/SmolLM2-360M (BF16) | 362 M (nominal) | No disponible | Apache 2.0 | safetensors | Referencia BF16, PPL WikiText-2 16,39 |
| SmolLM2-360M-Siliquant Block-H2 | 247,2 M | No disponible | Apache 2.0 | safetensors | Variante previa, KL 0,035651 en WikiText-2 y 0,032959 en CPython |
| Otros modelos de ~360M (p. ej. Qwen2.5-0.5B) | ~500 M | No disponible | Apache 2.0 | safetensors/GGUF | No comparable directamente por tamano y datos no disponibles |

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es para evaluacion en investigacion y no para servir en produccion.
- Perdida de calidad medible: 90,4110 % de acuerdo top-1 en WikiText-2 y 92,2945 % en CPython frente a BF16, con incremento de perplejidad del 3,24 % y 1,57 % respectivamente.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 360M parametros, agravado por la cuantizacion.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que anade superficie de confianza al cargar el checkpoint.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion.
- La licencia Apache 2.0 se hereda de SmolLM2-360M; se debe verificar el cumplimiento de la licencia original al redistribuir.
- No se especifica la longitud de contexto soportada en la informacion disponible.
- El modelo no anade capacidades sobre su base: tool calling, agentes, vision o audio no estan soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
