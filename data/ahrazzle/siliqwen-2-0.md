# ahrazzle/SiliQwen-2.0

## Resumen

SiliQwen 2.0 es una redistribución cuantizada y de inferencia "bare-metal" de Qwen2.5-1.5B-Instruct, un modelo de chat de 1.500 millones de parámetros con arquitectura transformer de 28 capas, vocabulario de 151.936 tokens y embeddings atados. Lo publica ahrazzle (Moissanite Labs / Foundation-0) como segunda generación de la línea SiliQwen, y sustituye el esquema de rotación de la versión 1.0 por la base Hadamard Sloane `Had.16.3` junto con realimentación de error basada en la gramática de activaciones, mientras que las dos capas de borde (`L0` y `L27`) se almacenan en un formato de mayor precisión de 8,25 bits por peso.

El interés no está en el modelo base, sino en el formato de compresión y en el motor de ejecución: el archivo `.slqw` ocupa 912.714.688 bytes (870,43 MiB, 4,7304 bits por peso de archivo) y se ejecuta sobre un motor propio en C++20/CUDA para GPU NVIDIA `sm_86`, no sobre `transformers`. Incluye corrección de errores en línea Hamming(72, 64) SECDED con rollback de doble error y digests de integridad IRIS. Está orientado a investigadores que evalúan calidad de cuantización y ejecución Ampere de bajo nivel, no a un asistente alojado de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 capas, vocabulario de 151.936 tokens, embeddings atados) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); 255.950.400 palabras de peso de 64 bits verificadas por IRIS |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K en configuracion `B=1` (arena estatica de 4.584,44 MiB); 8K en `B=16` |
| Tipos de cuantizacion | `U-1` a 4,500 bpw en `L1..L26` y `lm_head`; `MXFP8` a 8,25 bpw en `L0`/`L27`; archivo completo a 4,7304 bpw |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen2.5-1.5B-Instruct) |
| Formato de pesos | Archivo propietario `.slqw` (`siliqwen_2.0_u1_mxfp8.slqw`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

No hay entrenamiento nuevo: SiliQwen 2.0 es una repackaging de inferencia de Qwen2.5-1.5B-Instruct. La innovación está en la cuantización. Cada bloque de 16 pesos se rota a una base equilibrada mediante la matriz Hadamard Sloane `Had.16.3` (16x16 con entradas racionales exactas, sin los índices de permutación en tiempo de ejecución del esquema `Block-H4` anterior) y se redondea; el error de redondeo se propaga al bloque siguiente ponderado por la intensidad real de cada canal de entrada (realimentación de error por gramática de activaciones, esquema `U-1`). Las capas extremas `L0` y `L27`, donde se concentran los valores atípicos, se guardan en `MXFP8` a 8,25 bits.

El motor de ejecución es un grafo CUDA de 49 kernels con cero derrames: cada kernel se limita a 48 registros, con 0 bytes de pila y 0 bytes de spill, verificado por ausencia de instrucciones SASS `LDL`/`STL` en el binario, el objeto y la librería compartida. La integridad se protege con Hamming(72, 64) SECDED en línea: un error de un bit se corrige y un error de dos bits descarta el paso y restaura la instantánea de caché KV guardada. Los digests `Murmur3-fmix32` IRIS cubren las 255.950.400 palabras de peso y, por paso, 251.456 palabras.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento de varios pasos y resolución de problemas matemáticos (el autor reporta métricas sobre GSM8K).
- Generación de código y matemáticas propias del modelo base.
- Soporte de tool calling y function calling según las capacidades del modelo base Qwen2.5-Instruct.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- No dispone de visión, audio ni modo de razonamiento explícito con etiquetas think.
- Integridad verificable en tiempo de ejecución (SECDED con rollback y digests IRIS), que es una capacidad de fiabilidad, no del modelo lingüístico.

## Casos de uso

- Evaluación de calidad de cuantización: comparar el esquema `U-1` a 4,500 bpw frente a BF16 denso y frente a SiliQwen 1.0 usando las métricas de NLL en GSM8K y WikiText-2 que publica el autor.
- Investigación de formatos de pesos de bajo nivel: estudiar la rotación Hadamard Sloane `Had.16.3` y la realimentación de error por gramática de activaciones como alternativa a GPTQ, AWQ o bitsandbytes.
- Despliegue en GPU consumer Ampere: ejecutar un modelo de 1,5B en una RTX 3080 Laptop de 8 GiB con una arena estática de 4.584,44 MiB a `B=1` y 128K de contexto.
- Inferencia de alto rendimiento en lote: servir hasta `B=16` con contexto de 8K a 1.430,17 tok/s en el hardware medido, para tareas de generación masiva en inglés.
- Sistemas con requisitos de integridad de memoria: el SECDED con rollback de doble error y los digests IRIS permiten detectar y recuperar corrupciones de pesos en entornos donde la fiabilidad del bit es crítica.
- Análisis de eficiencia energética: el autor reporta 0,3550 J/tok a 71,46 W, útil para comparar coste energético de esquemas de cuantización.
- Prototipado de motores CUDA propios: el código de 49 kernels con cero spill sirve como referencia para implementar grafos CUDA de decodificación.

## Benchmarks y rendimiento

| Metrica | SiliQwen 2.0 | BF16 denso | SiliQwen 1.0 |
|---|---|---|---|
| GSM8K NLL | 1,3276 | 1,3222 | 1,4623 |
| WikiText-2 NLL | 2,8495 | 2,8024 | no disponible |
| SQNR de salida medio (4,500 bpw) | 44,055 dB (+4,893 dB vs. 1.0) | no aplica | no disponible |
| Throughput `B=1` | 203,89 tok/s | no disponible | 79,84 tok/s |
| Throughput `B=16` | 1.430,17 tok/s | no disponible | no disponible |
| Consumo energetico | 0,3550 J/tok a 71,46 W | no disponible | no disponible |

El autor indica que el esquema elimina el 96,1 % de la degradación de NLL en GSM8K causada por la cuantización (de 1,4623 a 1,3276 frente a 1,3222 en BF16 denso), con 28 de 28 capas con SQNR positivo y p = 0,00025. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con compute capability `sm_86` (Ampere) obligatoria; las cifras publicadas se midieron en una RTX 3080 Laptop de 8 GiB.
- Arena de memoria estática de 4.584,44 MiB para `B=1` con 128K de contexto o `B=16` con 8K.
- Peso en disco de 912.714.688 bytes (870,43 MiB).
- Cabe en GPU consumer Ampere de 8 GiB; no hay datos para otras arquitecturas ni para GPUs de datacenter como A100 o H100.
- Despliegue mediante el motor propio Moissanite-Labs/siliqwen (C++20/CUDA, grafo CUDA de 49 kernels); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de 203,89 tok/s a `B=1` y 1.430,17 tok/s a `B=16`; latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SiliQwen 2.0 | 1,5B | 128K (`B=1`) | `.slqw` (4,73 bpw) | Apache 2.0 | Motor CUDA `sm_86` propio, SECDED e IRIS |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | safetensors BF16 | Apache 2.0 | Modelo original, ecosistema `transformers` |
| SiliQwen 1.0 | 1,5B | no disponible | `.slqw` | Apache 2.0 | Generación anterior, 79,84 tok/s a `B=1` |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | safetensors BF16 | Apache 2.0 | Alternativa de mayor tamaño del mismo fabricante |

La comparación de rendimiento frente a alternativas cuantizadas estándar (GPTQ, AWQ, GGUF Q4) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no hay evaluación multilingüe.
- Riesgo de alucinación propio de un modelo de 1,5B; el autor no publica evaluaciones de fidelidad.
- La cuantización a 4,500 bpw sigue ligeramente por detrás de BF16 denso (GSM8K NLL 1,3276 frente a 1,3222; WikiText-2 2,8495 frente a 2,8024).
- Requiere hardware NVIDIA `sm_86` y un motor propietario; no es portable a otras GPUs ni a `transformers` estándar.
- El formato `.slqw` no es compatible con safetensors ni GGUF, lo que limita la integración con herramientas habituales.
- La licencia Apache 2.0 se hereda de Qwen2.5-1.5B-Instruct; conviene revisar los términos del modelo base para uso comercial.
- El autor lo describe explícitamente como una release para investigación en cuantización y ejecución bare-metal, no como asistente de propósito general.
- No hay datos publicados de benchmarks estándar ni de latencia, y el repositorio tiene 171 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia heredada: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliqwen
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Perfil del autor: https://huggingface.co/ahrazzle
