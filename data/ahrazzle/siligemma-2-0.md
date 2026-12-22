# ahrazzle/SiliGemma-2.0

## Resumen

SiliGemma-2.0 (publicado como `ahrazzle/SiliGemma-2.0`, y también referenciado en la model card como Gemma-4-E2B-it-A16-BlockH4-CUDA-sm86-v2-mlabs) es un export de inferencia en texto del modelo instructivo `google/gemma-4-E2B-it`, empaquetado por Moissanite Labs / Foundation-0 con un motor propio de inferencia en C++20 y CUDA para GPUs Ampere (`sm_86`). No es un modelo entrenado desde cero: es un fine-tune/export del modelo base de Google, con pesos reempaquetados en un archivo `.slgb` (`gemma4_formb_g32.slgb`) de 2.094.062.080 bytes (1,95 GiB) en un formato cuantizado de 4,5 bits por peso.

Su relevancia práctica es de sistemas más que de modelado: elimina Python, PyTorch, `transformers` y `cuBLAS` en la fase de decodificación, fija un presupuesto de memoria estático (2,10 GiB de VRAM asignada para contexto de 128K) y reporta 151,39 tok/s en decodificación `B=1` y 941,61 tok/s en `B=16` sobre una RTX 3080 Laptop. Está pensado para despliegues en una sola GPU de consumo con numérica exacta y sin asignación dinámica de memoria.

La licencia declarada en el repositorio es Apache 2.0, aunque el enlace de licencia apunta a los términos de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de `google/gemma-4-E2B-it`), con motor de inferencia bare-metal C++20/CUDA `sm_86` |
| Parametros totales | No disponible de forma explícita; el archivo de pesos empaquetado ocupa 2.094.062.080 B (1,95 GiB) a 4,5 bpw |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (verificado en `pos = 131071`, KV-cache en BF16) |
| Tipos de cuantizacion | Formato propietario `A_16 Block-H4` (`[16, 11, 4]` Extended Hamming, 4,5 bpw, `g=32`); no se documentan GGUF, AWQ ni GPTQ |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `gemma-4-E2B-it`); el `license_link` apunta a la licencia de Gemma 4 de Google |
| Formato de pesos | Archivo `.slgb` (`gemma4_formb_g32.slgb`) con motor propietario; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4 en su variante instructiva. Sobre ese base, Moissanite Labs aplica un reempaquetado de pesos en un formato de cuantización propio denominado `A_16 Block-H4`: bloques de 16 elementos con un código Hamming extendido `[16, 11, 4]` y tamaño de grupo 32, con una tasa efectiva de 4,5 bits por peso. La model card no detalla el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO; esa información corresponde al modelo base de Google y no se reproduce en este repositorio.

Las innovaciones destacadas son de inferencia y numérica, no de entrenamiento: GEMVs exactos en `int32_t` con tres limbios en base 128 (`dp4a22`), atención escalada por ocupación con `SPLIT_T = 16`, fusión de RMSNorm y redondeo de retícula en una sola pasada con error de 0 ULP, GEMMs en Tensor Core con pares FP16 (`mma.sync.m16n8k16`), un código corrector de errores `Hamming(72, 64)` SECDED con canario IRIS para detectar entradas corruptas, y un guardia de valores atípicos con amortiguación de bucle. El motor consta de 47 kernels CUDA con `<= 48` registros, 0 B de pila y 0 spills (`LDL`/`STL`) verificados en SASS. La paridad numérica reportada frente a una referencia FP32 es de `3.042e-4` de error máximo en logits con 6/6 de acierto top-1 en `B=1 K=1`.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de modo instructivo heredado del modelo base.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de 128K tokens.
- Decodificación con presupuesto de cómputo adaptativo (`K=1`, `K=2`, `K=3` y modo adaptativo con `mean K=1.601`), lo que permite intercambiar velocidad por fidelidad numérica.
- Ejecución por lotes (`B=16`) con ruta de Tensor Cores en FP16 para mayor throughput.
- Detección y corrección de errores en memoria mediante `Hamming(72, 64)` SECDED y canario IRIS.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue en portátil o estación con GPU Ampere de gama media: el motor cabe en 2,10 GiB de VRAM con contexto de 128K, por lo que un único equipo con RTX 3080 Laptop puede servir un asistente conversacional completo sin depender de Python ni de frameworks pesados.
- Servicio de chat de baja latencia en una sola GPU: con 151,39 tok/s en `B=1` y 0,5323 J/tok a 79,82 W, es adecuado para asistentes interactivos donde importa el consumo energético y la previsibilidad de la memoria.
- Procesamiento por lotes de documentos largos: la ventana de 128K permite resumir, extraer información o reescribir documentos extensos en una sola pasada, y el modo `B=16` a 941,61 tok/s reduce el coste por documento en cargas offline.
- Entornos con requisitos estrictos de reproducibilidad numérica: la paridad de `3.042e-4` frente a FP32 y la ausencia de asignación dinámica de memoria lo hacen apto para pipelines donde se exige un presupuesto de memoria fijo y resultados deterministas.
- Integración en sistemas embebidos o contenedores mínimos: al no requerir Python, PyTorch, `transformers` ni `cuBLAS` en decodificación, se puede empaquetar como binario C++20 con CUDA y reducir la superficie de dependencias en producción.
- Evaluación y verificación de cuantización: el código corrector de errores y el canario IRIS permiten auditar la integridad de los pesos en memoria, útil en laboratorios que comparan esquemas de cuantización de 4,5 bpw frente a referencias en punto flotante.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del motor, no benchmarks de calidad de tarea (no hay MMLU, HumanEval ni GSM8K en la información proporcionada).

| Metrica | Resultado |
|---|---|
| Decodificación `B=1 K=1` | 151,39 tok/s (+11,14 % frente a Moissanite Gemma 1.0) |
| Decodificación `B=1` avanzando posición | 152,28 tok/s |
| Decodificación `B=1 K=2` | 118,75 tok/s |
| Decodificación `B=1` adaptativo (`mean K=1.601`) | 129,34 tok/s |
| Decodificación `B=16 K=1` | 941,61 tok/s (+6,58 % frente a 1.0) |
| Decodificación `B=16 K=2` | 740,94 tok/s |
| Consumo `B=1` | 79,82 W, 0,5323 J/tok (1,879 tok/J) |
| Consumo `B=16` | 79,83 W, 0,0852 J/tok (11,735 tok/J) |
| Error máximo en logits vs. FP32 | 3,042e-4 (`B=1 K=1`, 6/6 top-1); 4,873e-4 (`K=3`, 6/6); 3,196e-4 (`B=16`, 48/48) |
| VRAM asignada con 128K | 2.154,83 MiB (2.158,80 MiB con layout ECC72), 0 B dinámicos en 1.000 pasos |

Advertencia del autor: las mediciones son de un único portátil y están marcadas como `UNCONTROLLED_LAPTOP_NOT_CLAIMED`.

## Requisitos de hardware

- VRAM: 2,10 GiB asignados de forma estática para contexto de 128K en BF16; el archivo de pesos ocupa 1,95 GiB.
- GPU objetivo: NVIDIA Ampere `sm_86` (el autor reporta una RTX 3080 Laptop). No se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo Ampere; no hay datos sobre Ada, Turing ni GPUs de datacenter (A100, H100).
- Despliegue: exclusivamente mediante el motor propietario C++20/CUDA de Moissanite Labs (`Moissanite-Labs/gemma`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 151,39 tok/s en `B=1` y 941,61 tok/s en `B=16` según las mediciones del autor en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| SiliGemma-2.0 (este) | No disponible (pesos de 1,95 GiB a 4,5 bpw) | 128K | 151,39 tok/s `B=1`; 941,61 tok/s `B=16` (RTX 3080 Laptop) | Apache 2.0 (con enlace a licencia Gemma 4) | `.slgb` propietario |
| `google/gemma-4-E2B-it` | No disponible | No disponible | No disponible | Licencia Gemma 4 | Safetensors (formato estándar de Google) |
| Moissanite Gemma 1.0 | No disponible | No disponible | Inferior en 11,14 % (`B=1`) y 6,58 % (`B=16`) | Apache 2.0 | `.slgb` propietario |

No se dispone de datos de benchmarks de calidad ni de especificaciones de parámetros para establecer una comparativa de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara únicamente `en`; no hay evaluación multilingüe.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual ni de benchmarks de razonamiento, por lo que el comportamiento en tareas abiertas es desconocido.
- Licencia ambigua: el repositorio declara Apache 2.0, pero el enlace de licencia apunta a los términos de Gemma 4 de Google; conviene revisar las condiciones reales antes de uso comercial.
- Dependencia de hardware: el motor está compilado para `sm_86` (Ampere) y no se documenta portabilidad a otras arquitecturas de GPU ni a CPU.
- Formato propietario: los pesos en `.slgb` no son compatibles con el ecosistema estándar (`transformers`, vLLM, llama.cpp), lo que limita la integración y el tooling disponible.
- Medidas no controladas: los datos de rendimiento proceden de un único portátil y el propio autor los marca como no reclamables.
- Sin datos de entrenamiento: no se documenta el dataset, el número de tokens ni el proceso de alineación del modelo base, lo que dificulta evaluar sesgos conocidos.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria independiente del export.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-2.0
- Repositorio del motor (GitHub): https://github.com/Moissanite-Labs/gemma
- Colección Moissanite Quant Flagships: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor: https://huggingface.co/ahrazzle
