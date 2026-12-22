# ahrazzle/SiliGemma-4-E2B-FormB-Native

## Resumen

SiliGemma-4-E2B-FormB-Native es un archivo de pesos en formato binario propietario (`.slgb`) acompañado de un motor de inferencia bare-metal escrito en C++20 y CUDA, publicado por el usuario ahrazzle bajo la marca Moissanite Labs / Foundation-0. Se construye a partir de google/gemma-4-E2B-it, del que hereda la arquitectura y la licencia Apache 2.0, pero solo empaqueta el decodificador de texto: no incluye visión ni audio. Su propósito no es ofrecer un modelo nuevo, sino una ruta de despliegue alternativa que elimina Python, PyTorch, transformers y cuBLAS en tiempo de decodificación.

La propuesta técnica se centra en la predictibilidad de memoria y la ausencia de dependencias: todo el modelo de texto cabe en una arena estática de 2,68 GiB que cubre 128K de contexto sin asignaciones dinámicas, con 20 kernels compilados para `sm_86` (Ampere) sin spills a memoria local. El checkpoint contiene 4.647.449.891 parámetros de texto y el archivo pesa 2.094.062.080 bytes.

Es relevante para quienes despliegan en GPUs Ampere de consumo con requisitos estrictos de determinismo de memoria y mínimo stack de software. El propio autor documenta un compromiso honesto: la decodificación con `B=1` alcanza 89,50 tok/s frente a un objetivo de 190 tok/s, mientras que con `B=16` llega a 225,81 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de google/gemma-4-E2B-it empaquetado en formato propio `Form B`; 276 lineales `A_16 Block-H4` (g=32, 4,5 bpw) y bucle recurrente sin KV extra en capas 25..33 |
| Parametros totales | 4.647.449.891 (checkpoint de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (arena estática de 2,68 GiB) |
| Tipos de cuantizacion | 4,5 bits por peso (bpw) en lineales `A_16 Block-H4`; `BF16` en `embed_tokens`; `lm_head` en sombra a 4,5 bpw; normas y escalas en `FP32` |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | `.slgb` (archivo binario propio, 2.094.062.080 B, cabecera con CRC-32 IEEE, `flags=3`) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-E2B-it, un modelo de texto conversacional de la familia Gemma 4. Sobre esa base, esta release no reentrena pesos: los repaqueta en el formato `Form B` con cuantización `A_16 Block-H4` (bloques de 32 con 4,5 bits por peso) y los acompaña de un motor de inferencia propio. El detalle de datos de entrenamiento, número de tokens y proceso de alineación (RLHF/DPO) del modelo base no se documenta en la información disponible.

Las innovaciones técnicas destacadas son de sistema, no de entrenamiento. El binario `gemma_bench_sm86` enlaza solo contra bibliotecas del sistema (`libstdc++`, `libm`, `libgcc_s`, `libc`, `linux-vdso`) y compila los 20 kernels con `nvcc -arch=sm_86 -O3 --Werror all-warnings`, con un máximo de 48 registros, 0 B de pila y 0 instrucciones `LDL`/`STL`. La reducción `tree_reduce_128_sm86` ofrece paridad de 0 ULP. El plano de paridad LSB de `A_16` está protegido con un código SECDED `[16, 11, 4]`, con canarios de inyección de fallos que detectan errores deliberados. Las capas 25..33 ejecutan un segundo paso recurrente sin caché KV adicional ni pesos extra. La tabla de embeddings por capa (4,375 GiB) permanece en memoria de CPU y se transmite de forma asíncrona a la GPU, solapando la transferencia con el cálculo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de google/gemma-4-E2B-it.
- Contexto de hasta 128K tokens dentro de una arena estática de 2,68 GiB.
- Ejecución determinista en memoria: sin asignaciones dinámicas ni fragmentación durante la generación.
- Corrección de errores en pesos mediante código SECDED con canarios de inyección de fallos.
- Bucle recurrente de profundidad ampliada en las capas 25..33 sin coste adicional de caché KV.
- Inferencia bare-metal sin Python, PyTorch, transformers ni cuBLAS en decodificación.
- Capacidades de visión y audio: no disponibles (solo se empaqueta el decodificador de texto).
- Soporte de tool calling, function calling y agentes multi-paso: no documentado en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Despliegue en entornos con dependencias mínimas: el binario enlaza solo contra bibliotecas del sistema, por lo que puede instalarse en imágenes de contenedor sin Python ni PyTorch, reduciendo la superficie de ataque y el tamaño de la imagen.
- Servicio de chat en GPU Ampere de consumo: con 2,68 GiB de arena estática cabe en una RTX 3080 Laptop, lo que permite ofrecer un asistente conversacional en inglés en hardware de portátil con memoria predecible.
- Procesamiento por lotes de documentos largos: la ventana de 128K tokens permite resumir o extraer información de documentos extensos en una sola pasada sin troceado.
- Inferencia de alto rendimiento por lotes: con `B=16` el motor alcanza 225,81 tok/s, adecuado para pipelines de generación masiva donde la latencia individual importa menos que el throughput agregado.
- Evaluación de modelos en entornos aislados: el formato `.slgb` con CRC-32 y códigos SECDED permite verificar la integridad de los pesos al cargar, útil en auditorías de reproducibilidad.
- Investigación sobre decodificación especulativa y recurrencia: el bucle sin KV extra en las capas 25..33 sirve como banco de pruebas para estudiar profundidad recurrente en modelos de texto.
- Integración en sistemas embebidos o appliances: al no requerir asignación dinámica, el motor encaja en dispositivos con memoria fija y requisitos de tiempo real blando.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad `B=1` | 89,50 tok/s (objetivo: 190 tok/s) |
| Velocidad `B=16` | 225,81 tok/s |
| WikiText-2 NLL (`K=2`) | 5,202459 |
| WikiText-2 NLL (`K=1`) | 5,410329 |
| Countdown NLL (`K=2`) | 1,195397 |
| Countdown NLL (`K=1`) | 1,376065 (p=9,999e-05) |
| Paridad numérica frente a Torch Form B | `max_abs=0,8598` (objetivo: 1e-3, no alcanzado) |
| Deriva de norma en steering Cayley-Woodbury | 3,672e-9 |
| Overhead AB/BA del steering | +13,11% (65,13 a 73,67 us a D=1536) |
| Reparaciones SEC LSB | 3/3 (err=0,0) |
| Trampas DED LSB | 3/3 |
| Canarios de inyección de fallos | 1/1 trampa, 0 DED no inyectados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: arena estática de 2,68 GiB (2.744,94 MiB) que cubre 128K de contexto; la tabla de embeddings por capa (4,375 GiB) permanece en memoria de CPU y se transmite por DMA asíncrono.
- GPU recomendadas: NVIDIA Ampere con `sm_86`; el autor valida en una RTX 3080 Laptop.
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop y, por extensión, en GPUs Ampere con al menos 3 GiB de VRAM libre más memoria de sistema para los embeddings.
- Opciones de despliegue: motor bare-metal `gemma_bench_sm86` (C++20/CUDA, sin Python ni PyTorch); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan safetensors o GGUF. Existe un hermano estándar cargable con `transformers` `from_pretrained`: ahrazzle/Gemma-4-E2B-it-A16-BlockH4-ZeroBackpropES-mlabs.
- Latencia y throughput: 89,50 tok/s a `B=1` y 225,81 tok/s a `B=16`; el cuello de botella a `B=1` son las cargas escalares de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Formato |
|---|---|---|---|---|---|
| SiliGemma-4-E2B-FormB-Native | 4,65B (texto) | 128K | 89,5 tok/s (`B=1`), 225,8 tok/s (`B=16`) | Apache 2.0 | `.slgb` (motor bare-metal) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | Apache 2.0 | safetensors (transformers) |
| ahrazzle/Gemma-4-E2B-it-A16-BlockH4-ZeroBackpropES-mlabs | no disponible | no disponible | no disponible | Apache 2.0 | safetensors (transformers) |
| Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-Native-mlabs | no disponible | no disponible | no disponible | Apache 2.0 | `.slgb` (motor bare-metal) |

La comparativa se limita a variantes del mismo modelo base y a su versión estándar en transformers, ya que no se dispone de datos de rendimiento de alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en castellano no está garantizado ni documentado.
- Solo texto: no incluye visión ni audio, pese a que el modelo base Gemma 4 podría soportarlos.
- Paridad numérica insuficiente: `max_abs=0,8598` frente al objetivo de 1e-3, lo que indica una brecha de precisión en la etapa 1 que puede afectar a tareas sensibles a la exactitud numérica.
- Rendimiento a `B=1` por debajo del objetivo: 89,50 tok/s frente a 190 tok/s, causado por cargas escalares de memoria; no es adecuado para aplicaciones interactivas de baja latencia con un solo usuario.
- Dependencia de hardware específico: los kernels están compilados para `sm_86` (Ampere); no funcionan en GPUs de otras arquitecturas sin recompilación.
- Dependencia de memoria de CPU: la tabla de embeddings de 4,375 GiB debe residir en RAM del sistema, lo que exige al menos 6 GiB de memoria de host.
- Alucinaciones: al ser un modelo de 4,65B, el riesgo de alucinación es inherente; no se documentan evaluaciones de fidelidad.
- Licencia: Apache 2.0 heredada de google/gemma-4-E2B-it, con las condiciones de uso del modelo base que deben consultarse en su enlace de licencia.
- Formato propietario: el archivo `.slgb` no es interoperable con el ecosistema estándar de inferencia; requiere las herramientas de Moissanite-Labs.
- Riesgo de mantenimiento: el proyecto depende de un único autor y una librería `custom-cuda` sin soporte de la comunidad amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia del modelo base: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Repositorio del motor bare-metal: https://github.com/Moissanite-Labs/gemma
- Colección de modelos del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Hermano estándar en transformers: https://huggingface.co/ahrazzle/Gemma-4-E2B-it-A16-BlockH4-ZeroBackpropES-mlabs
- Variante relacionada: https://huggingface.co/ahrazzle/Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-Native-mlabs
