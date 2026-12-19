# ahrazzle/SiliGemma-2.0

## Resumen
SiliGemma-2.0 es un motor de inferencia bare-metal escrito en C++20 y CUDA (sm_86) para `google/gemma-4-E2B-it`, el modelo de instrucciones de Gemma 4 en su variante de decodificador de texto. Lo desarrolla Moissanite Labs / Foundation-0 (usuario `ahrazzle`) y se distribuye como un archivo de pesos empaquetado (`gemma4_formb_g32.slgb`) junto con un runtime propio que prescinde de Python, PyTorch, `transformers` y `cuBLAS` durante la decodificación. No es un modelo entrenado desde cero, sino un export cuantizado y un motor de ejecución optimizado para GPUs Ampere de consumo.

Su relevancia reside en el enfoque de ingeniería: cuantización `A_16 Block-H4` de 4,5 bits por peso con código corrector de errores Hamming(72,64) SECDED, GEMVs exactos en `int32` con tres limbs en base 128 (`dp4a22`), atención escalada por ocupación con `SPLIT_T = 16` y un presupuesto de memoria estático que permite alojar un contexto de 128K en unos 2,10 GiB de VRAM en una RTX 3080 Laptop. El autor reporta paridad numérica con una referencia FP32 (error máximo de logits de `3.042e-4`) y velocidades de 151,39 tok/s en `B=1` y 941,61 tok/s en `B=16`.

El proyecto está orientado a despliegue en producción con presupuesto de memoria fijo y numérica verificable, no a entrenamiento ni a experimentación con frameworks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base `google/gemma-4-E2B-it`), inferencia en C++20/CUDA sm_86 |
| Parametros totales | no disponible (archivo de pesos de 2.094.062.080 B, 1,95 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (verificado en `pos = 131071`) |
| Tipos de cuantizacion | `A_16 Block-H4` Extended Hamming, 4,5 bpw, grupo g=32; formato `.slgb` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de gemma-4-E2B-it) |
| Formato de pesos | `.slgb` (archivo `gemma4_formb_g32.slgb`), no safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base es `google/gemma-4-E2B-it`, un transformer decoder de la familia Gemma 4 en su variante de 2B parámetros orientada a instrucciones. SiliGemma-2.0 no realiza entrenamiento adicional: es un export de texto del modelo base, empaquetado con una cuantización propia denominada `A_16 Block-H4` que combina transformada de Hadamard por bloques (`block-hadamard`), retícula `a16-lattice` y un código Extended Hamming de 64 bits (`Hamming(72, 64)`) con capacidad SECDED, es decir, corrección de errores de un bit y detección de dos bits, con un canario IRIS que detecta entradas envenenadas.

El motor de inferencia consta de 47 kernels CUDA compilados para `sm_86`, todos con un límite de 48 registros, 0 B de stack frame y 0 spills de registros (sin instrucciones SASS `LDL`/`STL`). Entre las técnicas destacadas están los productos escalares enteros exactos con tres limbs en base 128 (`dp4a22`), la atención escalada por ocupación con `SPLIT_T = 16` (`attention_kv_split_sm86<16>`), la normalización RMSNorm fusionada con el redondeo de retícula con error de 0 ULP, GEMMs en Tensor Cores con pares FP16 (`mma.sync.m16n8k16`) para el modo batched, y un guard de outliers que enmascara cuatro canales extremos junto con amortiguación de bucle ortogonalizada. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional en inglés, con pipeline `text-generation`.
- Razonamiento multi-turno y seguimiento de instrucciones heredados de Gemma 4 E2B-it.
- Contexto largo de hasta 128K tokens con caché KV en BF16.
- Decodificación en modo single-stream (`B=1`) y batched (`B=16`) con Tensor Cores.
- Ejecución con presupuesto de memoria estático y sin asignación dinámica durante la decodificación.
- Verificación numérica de paridad FP32 integrada en el runtime (canario IRIS y comprobación de logits).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Despliegue en portátiles con GPU Ampere: el motor cabe en 2,10 GiB de VRAM con contexto de 128K, lo que permite ejecutar el modelo en una RTX 3080 Laptop sin memoria dinámica adicional y con presupuesto de memoria predecible.
- Servicio de chat con contexto largo: la ventana de 128K tokens permite mantener conversaciones extensas o procesar documentos largos sin truncamiento agresivo, con una caché KV en BF16 de tamaño fijo.
- Inferencia de baja latencia en single-stream: los 151,39 tok/s en `B=1` y 0,5323 J/tok a 79,82 W lo hacen adecuado para asistentes interactivos en un único usuario.
- Procesamiento por lotes en producción: el modo batched alcanza 941,61 tok/s en `B=16` con 0,0852 J/tok, útil para tareas de generación masiva donde el coste energético por token importa.
- Verificación numérica reproducible: la paridad FP32 (`3.042e-4` de error máximo de logits) y el código Hamming SECDED permiten auditar la salida del modelo en entornos donde se exige trazabilidad numérica.
- Integración en pipelines C++ sin dependencias Python: al no requerir Python, PyTorch ni `transformers` en decodificación, se puede incrustar en servicios nativos o sistemas embebidos con CUDA.
- Evaluación de cuantización de 4,5 bpw: sirve como referencia para comparar el impacto de la cuantización `A_16 Block-H4` frente a otras técnicas en modelos Gemma 4.

## Benchmarks y rendimiento
Los datos disponibles son mediciones de rendimiento del motor, no benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Throughput `B=1 K=1` | 151,39 tok/s (+11,14% frente a SiliGemma 1.0) |
| Throughput `B=1 K=2` | 118,75 tok/s |
| Throughput `B=1` Adaptive (mean K=1,601) | 129,34 tok/s |
| Throughput `B=16 K=1` | 941,61 tok/s (+6,58% frente a SiliGemma 1.0) |
| Throughput `B=16 K=2` | 740,94 tok/s |
| Consumo `B=1` | 79,82 W, 0,5323 J/tok (1,879 tok/J) |
| Consumo `B=16` | 79,83 W, 0,0852 J/tok (11,735 tok/J) |
| Error maximo de logits `B=1 K=1` | 3,042e-4 (6/6 top-1) |
| Error maximo de logits `B=16` | 3,196e-4 (48/48) |
| Error maximo de logits `K=3` | 4,873e-4 (6/6) |
| VRAM asignada con 128K | 2.154,83 MiB (2.158,80 MiB con layout ECC72) |
| Contraccion del bucle `K=3` | 0,4844 (umbral 0,618) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de velocidad y consumo proceden de mediciones en un único portátil y están marcadas por el autor como `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Requisitos de hardware
- VRAM estimada: 2,10 GiB asignados de forma estática para contexto de 128K (2.158,80 MiB incluyendo el layout ECC72); el archivo de pesos ocupa 1,95 GiB en disco.
- GPU recomendadas: NVIDIA Ampere con `sm_86`; el autor valida en una RTX 3080 Laptop.
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop y previsiblemente en otras Ampere con al menos 2,5 GiB de VRAM libre.
- Opciones de despliegue: runtime propio C++20/CUDA (`libsiligemma_kernels.so` y binario standalone); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 151,39 tok/s en `B=1` y 941,61 tok/s en `B=16`, con 0 B de asignación dinámica durante 1.000 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SiliGemma-2.0 | no disponible (pesos 1,95 GiB) | 128K | Apache 2.0 | `.slgb` | Motor C++20/CUDA sm_86, 151,39 tok/s `B=1` |
| SiliGemma 1.0 | no disponible | no disponible | Apache 2.0 | `.slgb` | Generación anterior; SiliGemma-2.0 mejora +11,14% en `B=1` |
| `google/gemma-4-E2B-it` | 2B (E2B) | no disponible | Gemma 4 License | safetensors | Modelo base original en formato estándar |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- Solo soporta inglés (`language: en`); no se documenta multilingüismo.
- Las mediciones de rendimiento proceden de un único portátil y el autor las marca explícitamente como no controladas (`UNCONTROLLED_LAPTOP_NOT_CLAIMED`), por lo que no deben tratarse como cifras de producción garantizadas.
- El runtime es específico para `sm_86` (Ampere); no se documenta compatibilidad con otras arquitecturas de GPU.
- El formato de pesos `.slgb` no es estándar: no se puede cargar con `transformers`, llama.cpp ni otras herramientas convencionales.
- La licencia Apache 2.0 es heredada de Gemma 4, pero el enlace de licencia apunta a la Gemma 4 License de Google; conviene verificar las condiciones reales de uso comercial del modelo base.
- Riesgo de alucinación inherente al modelo base Gemma 4 E2B-it; no se documentan evaluaciones de fiabilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El código de corrección de errores Hamming SECDED y el canario IRIS mitigan errores de cuantización, pero no sustituyen una validación de calidad de salida en producción.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-2.0
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Repositorio GitHub (motor, packer y verificador): https://github.com/Moissanite-Labs/siligemma
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor: https://huggingface.co/ahrazzle
