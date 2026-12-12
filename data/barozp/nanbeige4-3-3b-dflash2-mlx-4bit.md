# barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit

## Resumen

Nanbeige4.3-3B-Dflash2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo borrador (draft model) oficial DFlash 2 de Nanbeige, diseñado para decodificación especulativa sobre el modelo objetivo Nanbeige4.3-3B. No se trata de un modelo de lenguaje autónomo, sino de un componente auxiliar de 5 capas y 872 millones de parámetros que acelera la inferencia del modelo principal mediante decodificación especulativa con verificación en paralelo. La conversión la firma el usuario barozp y mantiene la licencia Apache 2.0 del modelo original.

El modelo emplea una arquitectura de difusión por bloques (block-diffusion) con un tamaño de bloque de 8 tokens, capturando estados ocultos de cinco capas concretas del modelo objetivo (capas 1, 10, 22, 32 y 40 sobre las 44 capas en bucle del modelo base) para proponer múltiples tokens candidatos por paso. Estos candidatos se verifican después contra el modelo objetivo, lo que reduce el número de pasos de decodificación necesarios.

Su relevancia es práctica: en pruebas sobre Apple M5 Pro con 24 GB de memoria unificada, emparejado con la versión MLX 4-bit del modelo objetivo, ofrece una aceleración agregada de 1,69× en decodificación (hasta 2,34× en razonamiento matemático), con un coste adicional de solo 0,669 GiB de memoria. Es, por tanto, una pieza de infraestructura para quien despliegue Nanbeige4.3-3B en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas con difusión por bloques (DFlash 2) para decodificación especulativa; `model_type: nanbeige` |
| Parametros totales | 872.445.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo Nanbeige4.3-3B) |
| Tipos de cuantizacion | MLX affine 4-bit, `group_size=64`; 35 proyecciones lineales cuantizadas y 46 tensores preservados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), checkpoint de 683,0 MiB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa basado en difusión por bloques. En lugar de generar tokens de uno en uno, propone bloques de hasta 8 tokens candidatos que el modelo objetivo verifica en paralelo. Para condicionar sus propuestas, captura los estados ocultos de cinco capas del modelo objetivo (`target_layer_ids=[1, 10, 22, 32, 40]` sobre las 44 capas en bucle de Nanbeige4.3-3B, que opera con `num_loops=2`). Incorpora además un proyector de fusión (`fc`), convoluciones causales dinámicas agrupadas y un selector de candidatos de bajo rango con `selector_rank=256` y `selector_top_k=16`, junto con un `mask_token_id=166143` para el enmascaramiento de difusión.

La cuantización realizada por barozp afecta a 35 proyecciones lineales (`q/k/v/o_proj` y `gate/up/down_proj` de las 5 capas) y preserva en BF16 los 46 tensores sensibles: normalizaciones, proyector de fusión, convoluciones y selector de bajo rango. Se conservan los metadatos DFlash2 originales (`block_size=8`, `mask_token_id`, `selector_rank`, `selector_top_k`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Nanbeige4.3-3B; no genera texto de forma autónoma.
- Aceleración de decodificación verificada en tres tipos de carga: razonamiento matemático (2,34×), código Python (1,70×) y prosa técnica (1,31×).
- Producción de una media de 2,91 tokens aceptados por paso en el agregado de las tres cargas (4,10 en matemáticas, 2,94 en código, 2,24 en prosa).
- Soporte de verificación en paralelo de bloques de 8 tokens con el modelo objetivo.
- Idiomas: inglés y chino, heredados del modelo base.
- Integración con oMLX 0.8.6rc1 o superior, que requiere soporte de captura de estados ocultos para `model_type: "nanbeige"` con `num_loops=2`.
- No soporta tool calling, agentes ni visión por sí mismo; esas capacidades, si existen, residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: emparejar este borrador con `barozp/Nanbeige4.3-3B-MLX-4bit` en oMLX permite pasar de unos 50 tok/s a 85 tok/s agregados en un M5 Pro de 24 GB, con un sobrecoste de memoria de 0,669 GiB.
- Asistentes de razonamiento matemático en local: la carga de matemáticas es la que más se beneficia (2,34×), por lo que es adecuada para aplicaciones de resolución paso a paso en dispositivos con memoria unificada.
- Generación de código en estaciones de trabajo Mac: con 1,70× de aceleración y 2,94 tokens aceptados por paso, mejora la latencia percibida en autocompletado y generación de funciones Python.
- Redacción técnica interactiva: para prosa técnica el incremento es más modesto (1,31×), pero sigue reduciendo el tiempo hasta el primer token (de 89,5 a 82,3 ms) y el tiempo total de generación.
- Despliegue de bajo consumo en portátiles: el par objetivo+borrador en 4 bits ocupa unos 3,989 GiB de memoria Metal en pico, lo que permite ejecutarlo en equipos con 16-24 GB de memoria unificada.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia reproducible para medir la tasa de aceptación y el speedup de DFlash 2 frente a decodificación autorregresiva estándar.
- Prototipado de aplicaciones bilingües inglés-chino: al heredar los idiomas del modelo base, el par puede usarse en herramientas de traducción o atención al cliente en esos dos idiomas con la aceleración indicada.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Pro, 24 GB de memoria unificada, macOS 27.2.1, oMLX 0.8.6rc1 y mlx 0.32.5, con `temperature=0.0`, `max_tokens=512` y caché de prefijo desactivada:

| Carga de trabajo | Decodificación base (tok/s) | Decodificación con DFlash2 (tok/s) | Aceleración | TTFT off → on (ms) | Tokens medios por paso |
|---|---:|---:|---:|---:|---:|
| Razonamiento matemático (512 tok) | 49,36 | 115,39 | 2,34× | 99,2 → 93,3 | 4,10 |
| Código Python (512 tok) | 50,55 | 86,05 | 1,70× | 75,0 → 69,2 | 2,94 |
| Prosa técnica (512 tok) | 50,96 | 66,63 | 1,31× | 89,5 → 82,3 | 2,24 |
| Agregado (1.536 tok) | 50,28 | 85,00 | 1,69× | 87,9 → 81,6 | 2,91 |

Memoria Metal en pico: 3,320 GiB con DFlash2 desactivado frente a 3,989 GiB activado (+0,669 GiB por el borrador en 4 bits). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este borrador en la información disponible, ya que su función es acelerar, no responder directamente.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 683,0 MiB; en ejecución el borrador añade 0,669 GiB de memoria Metal al par completo (3,989 GiB en pico con el objetivo 4-bit).
- Hardware medido: Apple M5 Pro con 24 GB de memoria unificada. No hay datos publicados para otras GPU.
- GPU consumer: al ser un formato MLX, está pensado para Apple Silicon (M1/M2/M3/M4/M5). No es directamente compatible con CUDA sin reconversión.
- Despliegue: requiere oMLX 0.8.6rc1 o superior con soporte de `model_type: "nanbeige"` y `num_loops=2`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: TTFT de 81,6 ms en agregado con DFlash2 activado (frente a 87,9 ms sin él); throughput agregado de 85,00 tok/s.
- Modelo objetivo emparejado: `barozp/Nanbeige4.3-3B-MLX-4bit` o `barozp/Nanbeige4.3-3B-MLX-8bit` (las velocidades en 8 bits no se midieron).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Dflash2-MLX-4bit (este) | 872 M | No disponible | Borrador especulativo MLX 4-bit | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-Dflash2 | No disponible | No disponible | Borrador especulativo oficial (formato original) | Apache 2.0 | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-4bit | No disponible | No disponible | Modelo objetivo cuantizado MLX 4-bit | Apache 2.0 | Hugging Face |
| barozp/Nanbeige4.3-3B-MLX-8bit | No disponible | No disponible | Modelo objetivo cuantizado MLX 8-bit | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros borradores de decodificación especulativa comparables (por ejemplo, EAGLE o Medusa) en los datos proporcionados, por lo que la comparación se limita a las variantes del mismo ecosistema Nanbeige.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: no puede generar respuestas por sí solo ni sustituir al modelo objetivo.
- Solo funciona con Nanbeige4.3-3B (y su variante Dflash2) como objetivo; los metadatos `target_layer_ids` están fijados a esa arquitectura concreta.
- Requiere oMLX 0.8.6rc1 o superior con soporte específico para `model_type: "nanbeige"`; otras herramientas no están validadas.
- Formato MLX: no es portable directamente a CUDA ni a otros runtimes sin conversión.
- La verificación en paralelo altera el orden de acumulación en coma flotante; los prefijos coinciden pero los hashes SHA de fin de secuencia difieren del decodificado token a token.
- Solo se han medido velocidades con el par 4-bit + 4-bit; el comportamiento con el objetivo en 8 bits no está documentado.
- Idiomas limitados a inglés y chino; no hay datos sobre otros idiomas.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no evaluados de forma independiente para este borrador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Nanbeige4.3-3B antes de desplegarlo en producción.
- Los benchmarks de velocidad provienen de un único equipo (M5 Pro, 24 GB); el rendimiento en otros chips Apple puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/barozp/Nanbeige4.3-3B-Dflash2-MLX-4bit
- Colección del autor: https://huggingface.co/collections/barozp/nanbeige43-3b
- Modelo base DFlash2: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Modelo objetivo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Objetivo MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-4bit
- Objetivo MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-MLX-8bit
