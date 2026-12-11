# chenwainuo/Qwen4-35B-A3B-qwen4_fast

## Resumen

`qwen4_fast` es un paquete de pesos pre-empaquetados y un motor de inferencia nativo (C++17 + CUDA/Metal) para el modelo `Qwen4-35B-A3B` de Alibaba Qwen. Lo desarrolla el usuario `chenwainuo` y se distribuye bajo licencia Apache-2.0. El objetivo no es un modelo nuevo, sino una via de despliegue local optimizada: pesos ya cuantizados en formatos NVFP4, MXFP6 e IQ3_XXS, junto con un runtime propio que incorpora decodificacion especulativa mediante `DFlash2`.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token. El repositorio declara un total real de 20.480.458.752 parametros en los pesos safetensors empaquetados, lo que sugiere que la cifra de 35B corresponde a la denominacion comercial del modelo base y no al recuento efectivo de pesos desplegados. Soporta hasta 1M de tokens de contexto segun la model card.

La relevancia practica esta en el rendimiento medido: entre 4x y 6,5x mas rapido que `llama.cpp` estandar en GPUs de 16-48 GB, y hasta 30x o mas en tarjetas de 12 GB, con paridad especulativa declarada del 100% (0-diff). Incluye UI de chat en navegador y API compatible con OpenAI en `/v1`, lo que facilita su integracion en herramientas tipo OpenCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base `Qwen4-35B-A3B` |
| Parametros totales | 20.480.458.752 (pesos safetensors reales); denominacion comercial 35B-A3B |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (declarado en la model card) |
| Tipos de cuantizacion | NVFP4, MXFP6, IQ3_XXS, IQ4_NL, Q8_0 (maximo GGUF), FP8 para shards PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en `.q4b` / `.q4iq`, GGUF (`Qwen4-35B-A3B-ngram-IQ4_NL.gguf`), shards FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 35B parametros nominales con ~3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card de `Qwen/Qwen4-35B-A3B`, que no se ha proporcionado.

La innovacion del paquete `qwen4_fast` no esta en el entrenamiento sino en la inferencia. Incluye decodificacion especulativa con `DFlash2` (modelo borrador de 1,05 GB en NVFP4 o 0,42 GB en Q4), un motor C++17 nativo con kernels CUDA y Metal 3.1, y pesos pre-empaquetados con `lm_head` en BF16 exacto para NVFP4/MXFP6. Tambien incorpora un perfil de expertos (`expert_profile_q4ep.bin`) y vectores de cache (`cvec.q4iq`) para gestionar el enrutamiento MoE de forma eficiente.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo: la model card reporta resultados de HumanEval superiores a Haiku 4.5 (entre 89,0% y 92,7% HE segun GPU y cuantizacion).
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa integrada con paridad 0-diff respecto a la generacion greedy determinista.
- API compatible con OpenAI en `/v1` y UI de chat en navegador en `http://127.0.0.1:8080`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo en local: el motor expone una API compatible con OpenAI, por lo que puede conectarse a OpenCode u otros clientes en Linux, Windows y macOS sin depender de la nube. Los 89-92% en HumanEval lo hacen viable para autocompletado y refactorizacion.
- Analisis de repositorios completos: con hasta 1M tokens de contexto puede ingerir bases de codigo extensas o documentacion tecnica completa en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: en una RTX 4090 (24 GB) alcanza 780 tok/s de media con IQ3_XXS, suficiente para servir a un usuario de forma interactiva.
- Procesamiento por lotes en servidores con L40S o A6000: 655 y 528 tok/s respectivamente permiten pipelines de generacion masiva de texto o resumenes.
- Uso en portatiles Apple Silicon: en un M2 Pro de 16 GB logra 56,6 tok/s con Metal 3.1, lo que habilita asistentes locales sin GPU dedicada.
- Investigacion sobre decodificacion especulativa: el repositorio incluye logs de benchmarks por GPU y el modelo borrador `DFlash2`, util para reproducir y comparar tecnicas de aceleracion.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en local con pesos Apache-2.0, permite procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido por el autor (greedy determinista, un solo stream, `temp=0`):

| GPU | VRAM | Cuantizacion | Avg out (tok/s) | Prefill (tok/s) | vs llama.cpp |
|---|---|---:|---:|---:|---|
| RTX 5090 (`--fp4`) | 32 GB | NVFP4 | 1.480 | 18.321 | 6,5x |
| RTX 5090 (`--fp6`) | 32 GB | MXFP6 | 1.371 | 16.901 | 6,0x |
| RTX 4090 | 24 GB | IQ3_XXS | 780 | 12.069 | 5,2x |
| RTX 5080 | 16 GB | IQ3_XXS | 653 | 7.403 | 4,0x |
| RTX 3090 | 24 GB | IQ3_XXS | 564 | 5.444 | 4,3x |
| RTX 3080 Ti | 12 GB | IQ3_XXS | 307 | 1.421 | 30,7x |
| RTX 3060 | 12 GB | IQ3_XXS | 178 | 811 | 155x |
| RTX PRO 4500 (`--fp4`) | 32 GB | NVFP4 | 906 | 9.022 | 5,8x |
| L40S | 48 GB | IQ3_XXS | 655 | 11.646 | 4,5x |
| A6000 | 48 GB | IQ3_XXS | 528 | 5.360 | 4,4x |
| Apple M2 Pro | 16 GB | IQ3_XXS | 56,6 | 209,9 | 4,3x (6,8x Metal) |

Calidad: la model card afirma HumanEval entre 89,0% y 92,7% segun configuracion, por encima de Haiku 4.5. No se aportan resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~45 GB para el paquete NVFP4 completo (32 GB+ en Blackwell); ~27 GB para IQ3_XXS, que cabe en GPUs de 12 GB con carga parcial.
- GPUs recomendadas: RTX 5090 o RTX PRO 4500 Blackwell para NVFP4/MXFP6; RTX 4090, 3090 o L40S para IQ3_XXS a maxima velocidad; RTX 3060/3080 Ti/4070 Ti/5070 para 12 GB.
- Cabe en GPU de consumo: si, desde una RTX 3060 de 12 GB (178 tok/s) hasta una RTX 5090 (1.480 tok/s).
- Apple Silicon: M2 Pro de 16 GB con Metal 3.1, 56,6 tok/s; requiere binario `qwen4_fast_metal`.
- Opciones de despliegue: motor propio `qwen4_fast` (C++17 + CUDA/Metal), con API OpenAI en `/v1` y UI web; los GGUF tambien son compatibles con llama.cpp, aunque el rendimiento declarado es del motor propio.
- Latencia y throughput: prefill de 18.321 tok/s en RTX 5090 con NVFP4 y 811 tok/s en RTX 3060; la decodificacion varia de 178 a 1.480 tok/s segun hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue local | Notas |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B` (base) | 35B MoE (~3B activos) | Hasta 1M | Apache-2.0 (segun este repo) | Si, via llama.cpp u otros | Referencia de calidad; `qwen4_fast` lo acelera |
| `qwen4_fast` (este repo) | 20,48B en pesos | Hasta 1M | Apache-2.0 | Motor propio CUDA/Metal | 4-6,5x mas rapido que llama.cpp en 16-48 GB |
| `llama.cpp` + GGUF IQ3_XXS | Segun modelo | Segun modelo | MIT (runtime) | Si | Linea base de comparacion; mismo quant, menor throughput |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria (por ejemplo, alternativas MoE de 30-40B) en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de rendimiento y calidad provienen del propio autor; no se han verificado de forma independiente.
- La cifra de 35B del nombre no coincide con los 20,48B de parametros reales en safetensors; conviene verificar la configuracion exacta antes de dimensionar hardware.
- El maximo de cuantizacion GGUF es Q8_0; no se ofrece FP16/BF16 completo, lo que limita la fidelidad maxima respecto al modelo base.
- La paridad 0-diff se declara solo para generacion greedy determinista; con muestreo aleatorio o temperatura mayor puede no mantenerse.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este paquete; aplícanse los del modelo base Qwen4-35B-A3B.
- El rendimiento en Apple Silicon depende de la version de Metal y del binario; la model card advierte de fallos OOM con configuraciones por defecto de llama.cpp en 16 GB.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar tambien las condiciones del modelo base y de los modelos derivados utilizados (NVFP4, Dflash2, GSQ-RCO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chenwainuo/Qwen4-35B-A3B-qwen4_fast
- Motor en GitHub: https://github.com/chenwainuo/qwen4_fast
- Benchmarks interactivos: https://qwen4-fast.vercel.app
- Especificacion Metal para Apple Silicon: https://github.com/chenwainuo/qwen4_fast/blob/main/MAC_METAL_SPEC.md
- Logs de benchmarks multi-GPU: https://github.com/chenwainuo/qwen4_fast/tree/main/benchmarks/multi_gpu
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Derivado Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Derivado GGUF sin censura: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
