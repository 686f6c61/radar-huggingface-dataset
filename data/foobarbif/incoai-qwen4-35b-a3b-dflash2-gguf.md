# foobarbif/incoai-Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

Este repositorio contiene la primera conversión a formato GGUF del modelo `incoai/Qwen4-35B-A3B-DFlash2`, un drafter de decodificación especulativa basado en difusión por bloques (block diffusion) y ajustado para contexto largo por Inco AI / z-lab. No se trata de un modelo generativo autónomo, sino de un modelo borrador (draft model) que se acopla a un modelo objetivo `Qwen/Qwen4-35B-A3B` para acelerar la inferencia mediante decodificación especulativa en `llama.cpp`. Su función es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia de decodificación sin alterar la distribución de salida.

El modelo base `Qwen4-35B-A3B` es un transformer de tipo Mixture of Experts (MoE) con 256 expertos enrutados, del cual este drafter hereda la arquitectura de atención y el vocabulario. El drafter tiene 81 tensores y un tamaño de bloque de 8 tokens, con una longitud de contexto declarada de 1.048.576 tokens. La conversión a GGUF permite ejecutarlo en cualquier backend de `llama.cpp` (CUDA, Metal, ROCm, Vulkan) junto a cualquier cuantización del modelo objetivo.

La relevancia de esta ficha radica en que documenta un componente de infraestructura de inferencia más que un modelo de propósito general: su valor está en el incremento de throughput medido (hasta +7,1 % en contexto largo y +5,1 % de media en tareas cortas) manteniendo paridad bit a bit con la salida greedy del modelo objetivo. Es, por tanto, una pieza para optimizar despliegues de `Qwen4-35B-A3B` en producción, no un modelo para usar de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion drafter (modelo borrador para decodificación especulativa), derivado de transformer MoE Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (dato real de safetensors del repo) |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B sí lo es) |
| Longitud de contexto | 1.048.576 tokens (metadata de conversión); contexto operativo recomendado hasta 262.144 en los benchmarks |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El drafter sigue un esquema de difusión por bloques (block diffusion) con un tamaño de bloque de 8 y un token de máscara con ID 248077, exportado con 81 tensores desde `incoai/Qwen4-35B-A3B-DFlash2`. Se acopla al modelo objetivo `Qwen/Qwen4-35B-A3B`, un MoE con 256 expertos enrutados, y propone secuencias de tokens candidatos que el modelo objetivo verifica. La innovación clave es la decodificación especulativa tipo DFlash-2, que permite generar varios tokens por paso de verificación con una tasa de aceptación que oscila entre el 26 % y el 72 % según la tarea.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el drafter. El ajuste declarado es de contexto largo (long-context fine-tuning) sobre el modelo base. La conversión a GGUF se realizó con `llama.cpp` mainline (commit `218c576`) aplicando un parche de dos líneas en `qwen4exp.py` para corregir `set_vocab()`, incluido en el directorio `patches/` del repo.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos para un modelo objetivo `Qwen4-35B-A3B` con verificación paralela y salida bit a bit idéntica a la greedy del objetivo.
- Soporte de contexto largo: mantiene tasas de aceptación útiles hasta 134.100 tokens (37,7 % de aceptación) y 31.500 tokens (44,7 %).
- Compatibilidad multi-backend: funciona en CUDA, Metal, ROCm y Vulkan a través de `llama.cpp`.
- Compatibilidad con cualquier cuantización del objetivo: `unsloth`, `ggml-org`, `bartowski`, `ISTA-DASLab` o `foobarbif/Qwen4-35B-A3B-B70-GGUF`.
- Sin capacidad de generación autónoma: no es un modelo conversacional por sí mismo; requiere el modelo objetivo.
- Rendimiento medido por dominio: code (35,2 % de aceptación), math (70,7-72,6 %), explain (32,6-33,3 %), agentic JSON (27,3-28,2 %).
- No se declaran capacidades de tool calling, visión, audio ni modo thinking propias del drafter.

## Casos de uso

- Aceleración de servidores de inferencia para `Qwen4-35B-A3B`: desplegar el drafter junto al modelo objetivo en `llama-server` con `--spec-type draft-dflash2` para reducir la latencia de decodificación en un 5-7 % de media, manteniendo la salida idéntica.
- Generación de código en producción: usar el drafter en pipelines de generación de código donde la tasa de aceptación es del 35,2 %, con paridad bit a bit verificada (hash `a01944a34743c0ae`) para garantizar que el código generado no cambia respecto a la inferencia sin drafter.
- Razonamiento matemático y resolución de problemas: aprovechar la tasa de aceptación del 70,7-72,6 % en tareas de matemáticas, el dominio donde el drafter aporta mayor velocidad (122,8 tok/s).
- Procesamiento de documentos largos: emplear el drafter en tareas de resumen o explicación sobre contextos de 31.500 a 134.100 tokens, donde mantiene aceptación del 37,7-44,7 % y acelera un 7,1 % a 31,5K.
- Despliegue en hardware de consumo: ejecutar en GPUs de 24 GB (RTX 3090, 4090, Arc Pro B60) con cuantización Q4_K_M (229 MiB) y `-ctk q8_0 -ctv q8_0` para evitar presión de KV en contextos de 256K.
- Evaluación comparativa de drafters: usar los benchmarks head-to-head incluidos para decidir entre el drafter de Inco AI y el de RadixArk según el dominio de la carga de trabajo.
- Investigación en decodificación especulativa: servir como referencia reproducible de conversión GGUF de un drafter block-diffusion con parches documentados.

## Benchmarks y rendimiento

Medidos en `llama.cpp b13077` con `--spec-type draft-dflash2 --spec-draft-n-max 3`, `-c 262144 -fa on -ctk f16 -ctv f16 -b 4096 -ub 2048`, greedy `temp=0`, sobre 1× Arc Pro B70 de 32 GB y modelo objetivo `Qwen4-35B-A3B-B70-Pro.gguf`.

| Carga de trabajo | RadixArk Q4_K_M (229 MiB) | Inco AI Q4_K_M (229 MiB) | Inco AI Q8_0 (411 MiB) | Paridad greedy |
|---|---:|---:|---:|---|
| Code (512 tok) | 77,2 tok/s (33,6 % acc) | 82,2 tok/s (+6,5 %) (35,2 %) | 80,8 tok/s (35,2 %) | 100 % bit-exact (`a01944a34743c0ae`) |
| Math (512 tok) | 119,3 tok/s (71,3 % acc) | 122,8 tok/s (+2,9 %) (70,7 %) | 122,8 tok/s (72,6 %) | 100 % bit-exact (`e2149cc529da207e`) |
| Explain (512 tok) | 73,5 tok/s (30,3 % acc) | 78,7 tok/s (+7,1 %) (32,6 %) | 79,3 tok/s (+7,9 %) (33,3 %) | 100 % bit-exact (`f91b0acf9fa8d5af`) |
| Agentic JSON (512 tok) | 69,1 tok/s (26,2 % acc) | 72,6 tok/s (+5,1 %) (27,3 %) | 72,8 tok/s (+5,4 %) (28,2 %) | 100 % bit-exact (`c7a8ee09bc5b8920`) |
| Media corta 4 dominios | 84,8 tok/s (40,4 % acc) | 89,1 tok/s (+5,1 %) (41,5 %) | 88,9 tok/s (+4,8 %) (42,3 %) | 4/4 SHA-256 idénticos |
| Contexto largo 31,5K (384 tok, 3/3 needles) | 77,4 tok/s (40,2 % acc) | 82,9 tok/s (+7,1 %) (44,7 % acc) | no medido (VRAM ajustada a 256K) | 100 % bit-exact (`eeb7148c4dbd1a54`) |
| Contexto largo 134,1K (384 tok, 3/3 needles) | 71,4 tok/s (39,8 % acc) | 70,4 tok/s (37,7 % acc) | no medido | 100 % bit-exact (`089e617bc1ed2565`) |

## Requisitos de hardware

- VRAM del drafter: 229 MiB (Q4_K_M), 320 MiB (Q6_K), 411 MiB (Q8_0), 764 MiB (BF16).
- VRAM adicional del modelo objetivo `Qwen4-35B-A3B`: no disponible en la información proporcionada; depende de la cuantización elegida.
- GPUs recomendadas: RTX 5090, 4090, 3090 (CUDA); Apple Silicon (Metal); AMD (ROCm); Intel Arc (Vulkan).
- GPU de consumo: sí cabe el drafter en cualquier GPU con al menos 1 GB libre; en GPUs de 24 GB se recomienda `-ctk q8_0 -ctv q8_0` y el objetivo `Qwen4-35B-A3B-B70-Compact.gguf` (28,5 GiB).
- Despliegue: `llama.cpp` b13077 o superior con `llama-server` y `--spec-type draft-dflash2`.
- Throughput observado: 89,1 tok/s de media en tareas cortas y 82,9 tok/s a 31,5K de contexto sobre Arc Pro B70 de 32 GB.
- Ajuste crítico: limitar `--spec-draft-n-max` a 3 o 4 en GPUs limitadas por ancho de banda; nunca usar `--spec-draft-p-min > 0`; desactivar DFlash-2 para servir a múltiples usuarios (`-np 4+`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|
| Inco AI Qwen4-35B-A3B-DFlash2 (este repo) | 395 M | 1.048.576 | Apache-2.0 | 89,1 tok/s media corta; +7,1 % a 31,5K | GGUF en HF |
| RadixArk Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | Apache-2.0 | 84,8 tok/s media corta; 77,4 tok/s a 31,5K | GGUF en HF (`foobarbif/Qwen4-35B-A3B-DFlash2-GGUF`, 12.000+ descargas) |
| Qwen4-35B-A3B (modelo objetivo, sin drafter) | 35B-A3B (MoE) | no disponible | Apache-2.0 | línea base sin decodificación especulativa | safetensors y GGUF |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere siempre un modelo objetivo `Qwen4-35B-A3B` compatible; no genera texto por sí solo.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.
- Los benchmarks provienen del propio autor y se midieron en una única GPU (Arc Pro B70 de 32 GB); el rendimiento en otras GPUs puede diferir.
- El rendimiento a 134,1K de contexto es ligeramente inferior al del drafter de RadixArk (70,4 frente a 71,4 tok/s), por lo que la ventaja no es universal.
- En GPUs limitadas por ancho de banda, usar `--spec-draft-n-max` mayor que 4 puede degradar el rendimiento al activar demasiados expertos enrutados por paso.
- No se debe usar `--spec-draft-p-min > 0` con DFlash-2; hacerlo rompe el comportamiento esperado.
- Desactivar el drafter en despliegues multi-usuario (`-np 4+`).
- Idiomas soportados no declarados en la model card.
- Riesgo de alucinación heredado del modelo objetivo; el drafter no lo corrige, solo acelera.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y de los modelos base encadenados.
- Tamaño real del repo (1,8 GB) superior a la suma de los archivos GGUF listados; revisar antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/incoai-Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base del drafter: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Drafter alternativo RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión GGUF compañera (RadixArk): https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- GGUF del modelo objetivo: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
