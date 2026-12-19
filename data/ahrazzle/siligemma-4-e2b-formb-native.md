# ahrazzle/SiliGemma-4-E2B-FormB-Native

## Resumen

SiliGemma-4-E2B-FormB-Native es un motor de inferencia bare-metal (C++20 y CUDA) junto con un archivo de pesos cuantizados para el modelo de texto `google/gemma-4-E2B-it`, desarrollado por Moissanite Labs / Foundation-0 (autor `ahrazzle`). No es un modelo entrenado desde cero, sino un derivado del checkpoint de Google al que se le aplica una cuantizacion propia denominada Siliquant (formato `A_16 Block-H4`, `g=32`, `4.5 bpw`) y se le empaqueta en un archivo binario `.slgb` con cabecera CRC-32.

El objetivo es ejecutar el decodificador de texto completo sin Python, PyTorch, `transformers` ni `cuBLAS` en tiempo de decodificacion, unicamente con bibliotecas del sistema, dentro de una arena estatica de GPU de `2.68 GiB` que cubre 128K de contexto sin asignaciones dinamicas. Esto lo hace relevante para despliegues con dependencias minimas, memoria predecible y GPU Ampere de consumo (probado en una RTX 3080 Laptop). El checkpoint empaquetado contiene `4,647,449,891` parametros de texto y el archivo `.slgb` pesa `2,094,062,080 B`, con un repo de 4.2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma-4-E2B-it, con bucle recurrente sin KV extra en capas 25..33; motor C++20/CUDA `sm_86` |
| Parametros totales | 4,647,449,891 (checkpoint de texto empaquetado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (arena estatica de 2.68 GiB) |
| Tipos de cuantizacion | Siliquant `A_16 Block-H4`, `g=32`, `4.5 bpw`; `embed_tokens` en BF16; `lm_head` shadow a `4.5 bpw`; norm/scalars en FP32 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de `google/gemma-4-E2B-it`) |
| Formato de pesos | Archivo binario `.slgb` (`gemma4_formb_g32.slgb`), cabecera IEEE CRC-32; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 en su variante E2B. Sobre ese checkpoint, SiliGemma aplica una cuantizacion estratificada en lattice (Siliquant) con bloques `A_16 Block-H4` de grupo 32 a `4.5 bpw` para 276 lineales vivas (`1,055,711,232 B`), omitiendo 60 tensores KV muertos de las capas L15..34. La tabla de embeddings (`805,306,368 B` en BF16) y el `lm_head` shadow (`226,492,416 B`) se almacenan aparte, junto con 262 tensores de norm y escalares en FP32 (`285,987` parametros). No se documenta el entrenamiento original de Gemma-4-E2B-it en la informacion disponible, ni datos de RLHF o DPO.

La innovacion tecnica esta en el runtime y el formato de pesos: 20 kernels `sm_86` compilados con `nvcc -arch=sm_86 -O3`, con `max_registers = 48`, `0 B` de stack y `0 B` de spill loads/stores (sin instrucciones `LDL`/`STL`). El codigo de pesos incorpora un codigo SECDED `[16, 11, 4]` sobre el plano de paridad LSB de `A_16`, con canarios de inyeccion de fallos (`HoloSphereRazorCanary64`) que pasan 3/3 reparaciones SEC y 3/3 trampas DED. Las capas 25..33 se ejecutan dos veces mediante un bucle recurrente sin KV cache adicional ni pesos extra. La tabla de embeddings por capa (`4.375 GiB`) permanece en memoria de CPU y se transfiere a GPU de forma asincrona durante la ejecucion. Las reducciones `tree_reduce_128_sm86` logran paridad de `0` ULP y el steering Cayley-Woodbury `8x8` en memoria constante de 256 B consigue una deriva de norma de `3.672e-9`.

## Capacidades

- Generacion de texto y modo conversacional (pipeline `text-generation`), heredados de Gemma-4-E2B-it.
- Razonamiento y matematicas: el autor reporta evaluacion en tarea Countdown con NLL de `1.195397` (frente a `1.376065` con `K=1`, `p=9.999e-05`).
- Codigo: no se documenta capacidad especifica de generacion de codigo en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible; el bucle recurrente de capas 25..33 es una tecnica de profundidad, no una capacidad de agente.
- Multilingue: solo ingles (`en`).
- Vision y audio: no soportados; solo se empaqueta el decodificador de texto.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia en produccion con dependencias minimas: el binario enlaza solo bibliotecas del sistema (`libstdc++`, `libm`, `libc`, `linux-vdso`), sin Python ni PyTorch en decodificacion, lo que simplifica el empaquetado en contenedores y reduce la superficie de ataque.
- Despliegue en GPU de consumo con memoria acotada: la arena estatica de `2.68 GiB` cubre 128K de contexto sin fragmentacion, adecuada para una RTX 3080 Laptop u otras GPU Ampere de 8-12 GB donde no cabe el checkpoint completo en precision nativa.
- Servicio batch con throughput alto: a `B=16` alcanza `225.81 tok/s` en la RTX 3080 Laptop, util para procesamiento por lotes de resumenes o clasificacion de documentos largos de hasta 128K tokens.
- Sistemas embebidos o appliances de inferencia: al ser un unico binario con asignacion fija, encaja en entornos con requisitos estrictos de reproducibilidad de memoria y sin gestor de paquetes Python.
- Verificacion de integridad de pesos en entornos criticos: el codigo SECDED con canarios permite detectar y reparar errores de bit en pesos durante la carga, relevante en despliegues de larga duracion o hardware con ECC limitada.
- Evaluacion de tecnicas de cuantizacion: el formato `A_16 Block-H4` a `4.5 bpw` con NLL de WikiText-2 de `5.202459` (bucle `K=2`) frente a `5.410329` (`K=1`) sirve como referencia para investigacion en compresion de LLM.
- Prototipado de inferencia con contexto largo: el bucle recurrente sin KV extra en capas 25..33 permite ampliar profundidad efectiva sin incrementar la cache, util en tareas de razonamiento iterativo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| WikiText-2 NLL | `5.202459` | `5.410329` con `K=1` |
| Countdown NLL | `1.195397` | `1.376065` (`K=1`, `p=9.999e-05`) |
| Throughput `B=1` | `89.50 tok/s` | objetivo `190 tok/s` (no alcanzado) |
| Throughput `B=16` | `225.81 tok/s` | no disponible |
| Paridad numerica | `max_abs=0.8598` | objetivo `1e-3` (brecha Stage-1) |
| Deriva de norma (steering) | `3.672e-9` | overhead AB/BA `+13.11%` (`65.13 -> 73.67 us` a `D=1536`) |
| Reducciones `tree_reduce_128_sm86` | `0` ULP | no disponible |

Hardware de medida: NVIDIA RTX 3080 Laptop, `sm_86`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: `2.68 GiB` (`2,744.94 MiB`) de arena estatica en GPU para 128K de contexto; el archivo `.slgb` ocupa `2,094,062,080 B` en disco.
- Memoria de CPU adicional: `4.375 GiB` para la tabla de embeddings por capa, que se transmite a la GPU de forma asincrona.
- GPU recomendadas: NVIDIA Ampere `sm_86` (probado en RTX 3080 Laptop); los kernels estan compilados especificamente para `sm_86`, por lo que otras arquitecturas no estan soportadas en esta release.
- Cabe en GPU de consumo: si, en RTX 3080 Laptop y previsiblemente en RTX 3060/3070/3080/3090 y A-series Ampere con al menos 3 GB de VRAM libre.
- Opciones de despliegue: binario propio `siligemma_bench_sm86` del repositorio Moissanite-Labs/siligemma; no usa vLLM, llama.cpp, Ollama ni TGI. Existe un hermano con stack PyTorch (`ahrazzle/SiliGemma-4-E2B-FormA`) cargable con `transformers` `from_pretrained`.
- Latencia y throughput: `89.50 tok/s` a `B=1` (por debajo del objetivo de `190 tok/s`, atribuido a cargas escalares de memoria) y `225.81 tok/s` a `B=16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-E2B-FormB-Native | 4,647,449,891 (texto empaquetado) | 128K | `89.50 tok/s` B=1, `225.81 tok/s` B=16; WikiText-2 NLL `5.202459` | Apache 2.0 | Hugging Face, formato `.slgb` |
| `google/gemma-4-E2B-it` (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors |
| `ahrazzle/SiliGemma-4-E2B-FormA` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, cargable con `transformers` |
| Otros modelos de ~2B-4B (p. ej. Gemma 3 2B) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los derivados documentados del mismo autor; no hay datos publicados de modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Solo texto: vision y audio no estan empaquetados; cualquier uso multimodal fallara.
- Solo ingles: el modelo esta etiquetado como `en`; no hay soporte multilingue documentado.
- Rendimiento `B=1` por debajo del objetivo: `89.50 tok/s` frente a `190 tok/s`, con cargas escalares de memoria como causa identificada; no es adecuado para chat interactivo de baja latencia sin aceptar esa penalizacion.
- Brecha de paridad numerica: `max_abs=0.8598` frente al objetivo `1e-3` (brecha Stage-1), por lo que las salidas pueden diferir de la referencia en Torch.
- Dependencia de hardware: kernels compilados solo para `sm_86`; no funcionan en GPU no Ampere ni en CPU.
- Dependencia de memoria de CPU: requiere `4.375 GiB` de RAM para la tabla de embeddings por capa, lo que limita el despliegue en equipos con poca RAM aunque la GPU tenga VRAM suficiente.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un derivado cuantizado de Gemma-4-E2B-it, hereda los riesgos del modelo base, no evaluados en la model card.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 heredada de `google/gemma-4-E2B-it`; el uso comercial esta permitido segun esa licencia, pero conviene revisar los terminos del modelo base.
- Madurez: 873 descargas y 0 likes en Hugging Face; proyecto de un unico autor con fecha de creacion en noviembre de 2026, sin ecosistema de terceros ni soporte comunitario documentado.
- Restriccion de cuantizacion: el formato `.slgb` no es compatible con herramientas estandar (`transformers`, llama.cpp); requiere el binario propio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- Coleccion Siliquant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siligemma
- Licencia (modelo base): https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Hermano con stack PyTorch (FormA): https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
- Perfil del autor: https://huggingface.co/ahrazzle
