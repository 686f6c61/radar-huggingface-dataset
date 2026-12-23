# Aitherium/AitherCore-3B-Hadamard-PTQ2_A32

## Resumen

AitherCore-3B-Hadamard-PTQ2_A32 es una cuantizacion agresiva de 2,5 bits por peso (2,50 bpw) del modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16, desarrollada por Aitherium. El modelo aplica una transformada de Hadamard sobre las matrices lineales antes de la cuantizacion PTQ2_A32, lo que permite reducir un checkpoint de 3,4B parametros a ficheros GGUF de 1,20 GiB (Hadamard puro) o 1,77 GiB (precision mixta con atencion en Q8_0) manteniendo un formato compatible con el runtime propio awzeal-core. La propuesta es habilitar inferencia de un transformer denso de 3B en GPUs de consumo con menos de 3 GiB de VRAM, con velocidades de prefill superiores a 1.800 tok/s y decode de hasta 117 tok/s en una RTX 5070 Laptop.

El modelo se distribuye en dos variantes GGUF verificadas: una de 2,5 bits pura orientada a borradores especulativos o como base para LoRA FP16 pre-Hadamard, y otra de precision mixta que mantiene las proyecciones de atencion en Q8_0 sin rotar y pliega las capas FFN con Hadamard. El autor advierte explicitamente de que, a 3B con FFN estrecha (hidden=3072, ff=9216), la cuantizacion zero-QAT a 2,50 bpw alcanza el suelo de densidad factual: la gramatica es fluida pero aparecen errores aritmeticos y factuales sin QAT o LoRA. La licencia es orrl-1.0, un termino propio de Aitherium, y el modelo esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Mistral 3 (base: Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.429.006.336 (3,4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks usan ctx=4096) |
| Tipos de cuantizacion | PTQ2_A32 2,50 bpw (Hadamard puro) y mixta Q8_0 atencion + PTQ2_A32 FFN |
| Idiomas soportados | ingles (en) |
| Licencia | orrl-1.0 (license: other) |
| Formato de pesos | GGUF (dos ficheros: 1,20 GiB y 1,77 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint BF16 limpio de mistralai/Ministral-3-3B-Instruct-2512-BF16, sin re-cuantizar desde FP8. La innovacion tecnica central es la aplicacion de una transformada de Hadamard (H_128 en las capas FFN) antes de la cuantizacion a 2,5 bits, una tecnica de rotacion ortogonal que reduce los valores atipicos y mejora la fidelidad de la cuantizacion de baja precision. La variante mixta mantiene las proyecciones Q/K/V/O en Q8_0 sin rotar y solo pliega gate/up/down con Hadamard, de modo que el runtime no requiere cambios en kernels C/CUDA.

El proceso de forja se realizo localmente en una RTX 5070 Laptop de 12 GiB con el runtime awzeal-core, que implementa FlashAttention-2 y TensorCore LoRA prefill sin PyTorch. Los pesos de salida se dejan ligados (tied output embeddings, 236 tensores, omitiendo output.weight) para ahorrar aproximadamente 330 MiB. No se ha aplicado QAT (quantization-aware training) ni LoRA en los ficheros publicados; el autor indica que para precision de dominio en produccion a 1,20 GiB se combine PTQ2_A32 con una LoRA FP16 pre-Hadamard entrenada en BF16 mediante aithercore_forge.py.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Ministral-3-3B-Instruct.
- Capacidad de actuar como borrador especulativo (speculative drafting) para modelos mayores de la familia AitherCore (8B, 14B).
- Base para especializacion mediante LoRA FP16 pre-Hadamard.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Borrador especulativo en pipelines de decodificacion especulativa: con 1.874 tok/s de prefill y 117 tok/s de decode, el modelo de 1,20 GiB puede generar candidatos que un modelo de 8B o 14B verifica, acelerando la generacion en GPUs de 12 GiB.
- Agentes edge en GPUs de menos de 3 GiB: el modelo cabe en 2,00 GiB de VRAM a ctx=4096, lo que permite desplegar un asistente conversacional en tarjetas integradas o portatiles antiguas.
- Clasificacion y enrutamiento rapido de consultas: el throughput de prefill (1.690 tok/s a pp512) lo hace adecuado para tareas de routing o etiquetado de alta frecuencia donde la precision factual no es critica.
- Base para LoRA de dominio: el fichero de 1,20 GiB sirve como punto de partida para entrenar adaptadores FP16 pre-Hadamard en tareas especificas (soporte, extraccion de datos) sin partir del checkpoint BF16 completo.
- Prototipado de aplicaciones LLM en local: permite iterar sobre prompts y flujos conversacionales en un portatil con GPU de 4-8 GiB sin depender de la nube.
- Servicio OpenAI-compatible de bajo coste: el runtime awzeal expone un servidor compatible con la API de OpenAI, util para entornos de desarrollo o demos internas con requisitos minimos de hardware.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en RTX 5070 Laptop 12 GiB, batch=1:

| Metrica | PTQ2_A32 (1,20 GiB) | Mixed Q8_0 attn (1,77 GiB) |
|---|---|---|
| VRAM (ctx=4096) | 2,00 GiB | 2,57 GiB |
| TTFT | 54,11 ms | 52,17 ms |
| Prefill pp256 | 1.874,07 tok/s | 1.794,73 tok/s |
| Prefill pp512 | 1.690,85 tok/s | 1.645,12 tok/s |
| Prefill pp2048 | 1.191,15 tok/s | 1.214,57 tok/s |
| Decode batch=1 (bench / tg128) | 117,40 / 96,60 tok/s | 87,47 / 82,69 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta cualitativamente que la variante PTQ2_A32 pura presenta errores aritmeticos y factuales sin QAT, mientras que la mixta restaura el enrutamiento de atencion y elimina bucles de repeticion.

## Requisitos de hardware

- VRAM estimada: 2,00 GiB para PTQ2_A32 y 2,57 GiB para Mixed a ctx=4096.
- GPU recomendadas: RTX 5070 Laptop 12 GiB (entorno de medida del autor); cualquier GPU con 3 GiB o mas de VRAM libre.
- Cabe en GPU de consumo: si, en tarjetas con 3-4 GiB o superiores, incluidas GTX 1650, RTX 3050 y portatiles con graficos integrados de gama alta.
- Opciones de despliegue: runtime awzeal-core (servidor C/CUDA compatible con OpenAI, sin PyTorch). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: TTFT de 52-54 ms, prefill de 1.645-1.874 tok/s y decode de 82-117 tok/s segun variante, en RTX 5070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano GGUF | VRAM (ctx=4096) | Prefill pp256 | Decode batch=1 | Licencia |
|---|---|---|---|---|---|---|
| AitherCore-3B PTQ2_A32 | 3,4B | 1,20 GiB | 2,00 GiB | 1.874,1 tok/s | 117,4 tok/s | orrl-1.0 |
| AitherCore-3B Mixed | 3,4B | 1,77 GiB | 2,57 GiB | 1.794,7 tok/s | 87,5 tok/s | orrl-1.0 |
| AitherCore-8B PTQ2_A32 | ~8B | 2,99 GiB | 3,63 GiB | 764,5 tok/s | 51,9 tok/s | orrl-1.0 |
| AitherCore-14B PTQ2_A32 | ~14B | 4,57 GiB | 5,40 GiB | 490,0 tok/s | 30,8 tok/s | orrl-1.0 |

La comparativa con cuantizaciones GGUF convencionales (Q4_K_M, Q2_K) de Ministral-3-3B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Suelo de densidad factual: a 3B con FFN estrecha, la cuantizacion zero-QAT a 2,50 bpw produce errores aritmeticos y factuales; se recomienda la variante Mixed o LoRA FP16 pre-Hadamard para uso en produccion.
- Solo ingles: el modelo esta etiquetado exclusivamente para en; el rendimiento en castellano no esta documentado.
- Licencia orrl-1.0: es un termino propio de Aitherium; las condiciones de uso comercial deben revisarse en el fichero LICENSE del repositorio.
- Dependencia del runtime awzeal-core: el autor solo documenta despliegue con su propio runtime C/CUDA; la compatibilidad con llama.cpp u otros motores GGUF no esta verificada.
- Riesgo de alucinacion: inherente a un modelo de 3,4B cuantizado a 2,5 bits sin QAT, agravado por la perdida de precision en capas lineales.
- Longitud de contexto: no se especifica en la informacion disponible; los benchmarks se midieron a ctx=4096.
- Modelo derivado: hereda los sesgos y limitaciones del checkpoint base Ministral-3-3B-Instruct-2512.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Repositorio awzeal-core: https://github.com/Aitherium/awzeal-core
- Blog del autor: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Modelo hermano 8B: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- Modelo hermano 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Modelo omni 4B: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
