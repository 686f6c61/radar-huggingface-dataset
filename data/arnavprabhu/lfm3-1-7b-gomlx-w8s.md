# arnavprabhu/LFM3-1.7B-GoMLX-W8S

## Resumen

LFM3-1.7B-GoMLX-W8S es una cuantización de 8 bits del modelo LiquidAI/LFM3-1.7B, desarrollada por arnavprabhu mediante su motor GoMLX. El modelo base es un transformer de la familia Liquid Foundation Models (LFM3) de Liquid AI, orientado a despliegue en el borde (edge) y conversación, con soporte para 16 idiomas. Esta versión concreta aplica cuantización simétrica por bloques de enteros (W8S, GS=128) con rotación Fast Walsh-Hadamard fusionada (FWHT-128), pensada específicamente para las unidades matriciales NAX de los chips Apple M5 con Metal 4.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de cuantización alternativa a FP8 en hardware Apple Silicon, donde las unidades NAX no disponen de operación tensorial nativa FP8×FP8. Por otro, ofrece un checkpoint listo para servir con oMLX en Macs con Apple Silicon (M1 a M5), con métricas medidas de perplejidad, divergencia KL y velocidad de prefill y decodificación.

El repositorio tiene un tamaño de 2,0 GB y, según el recuento real de safetensors, 640.822.016 parámetros, un dato que no coincide con la denominación "1.7B" del modelo base y que conviene tratar con cautela. La licencia es LFM Open License v1.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI); cuantización simétrica por bloques de enteros con FWHT-128 fusionada |
| Parámetros totales | 640.822.016 (según safetensors; el nombre comercial indica 1.7B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | W8S (8 bits simétrico, GS=128), con metadata FP16/BF16 por bloque; familia GoMLX también en W6S y Hybrid W6/W4 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (librería mlx, custom_code, quant_method `gomlx_sym_block_int`) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B es un transformer de Liquid AI diseñado para despliegue en el borde y uso conversacional. Esta versión no entrena el modelo: aplica una cuantización post-entrenamiento de pesos a 8 bits simétricos por bloques de 128 elementos (GS=128), sin zero-point y con una única escala FP16/BF16 por bloque. La rotación ortonormal Fast Walsh-Hadamard de 128 puntos se ejecuta fusionada en registros dentro de la etapa A, sin pasadas extra a DRAM, redistribuyendo los canales atípicos (outliers) de forma uniforme dentro de cada bloque. En decodificación de un solo token, la GEMV (`sym_qmv`) no cuantiza las activaciones: los pesos simétricos se desquantizan en registros con una FMA por peso.

El objetivo técnico declarado es evitar FP8 en Apple M5, cuyas unidades NAX no tienen operación tensorial FP8×FP8 nativa y deben desquantizar a BF16 (techo de 30,5 TFLOPS en M5 Pro). Con W8S, NAX acumula enteros INT32 exactos a lo largo de los 128 elementos (8 pasos NAX) antes de una epílogo FP32 con escala, alcanzando 51,0 TOPS en W8S, 45,7 TOPS en W4S y 42,2 TOPS en W6S. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Soporte multilingüe en 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Cuantización de pesos W8S con preservación casi sin pérdida respecto a BF16 (99,3% de coincidencia Top-1 y KL de 0,00102).
- Inferencia acelerada en Apple Silicon: prefill con kernels Metal 4 NAX en M5 y decodificación GEMV clásica en M1 a M5.
- Compatibilidad con el motor oMLX para servir el modelo y con `omlx quantize` para reproducir la cuantización desde BF16.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Servicio local de conversación en Mac: desplegar el modelo con `omlx serve` en un Mac con Apple Silicon para un asistente conversacional privado, aprovechando que el checkpoint ocupa 2,01 GB y cabe en memoria unificada de equipos de gama alta.
- Prototipado de aplicaciones de texto en el borde: usar el modelo como backend de generación en una app de escritorio macOS sin depender de la nube, gracias a la integración con el motor oMLX y el formato MLX.
- Evaluación de técnicas de cuantización: emplear este checkpoint como referencia W8S para comparar perplejidad, KL y velocidad frente a MXFP8, Q4 afín y otras variantes GoMLX (W6S, Hybrid W6/W4) en el mismo hardware.
- Investigación en kernels Metal: reproducir la cuantización con `omlx quantize --preset w8s` y medir el efecto de la rotación FWHT-128 y de la GEMV simétrica en prefill y decodificación.
- Asistentes multilingües ligeros: atender consultas en español, inglés, francés, alemán y otros idiomas soportados en un entorno local, con un modelo de tamaño reducido.
- Docencia y demostraciones de cuantización: ilustrar en un curso o taller cómo una cuantización de enteros por bloques con rotación Hadamard puede acercarse a BF16 en calidad mientras reduce el tamaño de pesos un 42%.

## Benchmarks y rendimiento

Mediciones del autor en un Apple M5 Pro de 64 GB (GPU de 20 núcleos, alimentación de red, `powermode=2`):

| Formato | PPL ↓ | KL vs BF16 ↓ | Top-1 match ↑ | Prefill 4K ↑ | Decode c1 ↑ | Tamaño de pesos ↓ |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 2,154 | 0,00000 | 100,0% | 7.455 tok/s | 74,7 tok/s | 3,46 GB |
| MLX MXFP8 (E4M3, GS=32) | 2,170 | 0,00842 | 97,3% | 6.992 tok/s | 112,7 tok/s | 2,04 GB |
| GoMLX W8S (este modelo) | 2,148 | 0,00102 | 99,3% | 9.570 tok/s | 112,1 tok/s | 2,01 GB |
| GoMLX W6S | 2,173 | 0,00530 | 98,1% | 8.727 tok/s | 129,3 tok/s | 1,65 GB |
| GoMLX Hybrid W6/W4 | 2,203 | 0,03553 | 96,0% | 9.079 tok/s | 146,2 tok/s | 1,39 GB |
| MLX Affine Q4 (GS=64) | 2,200 | 0,06885 | 94,0% | 7.409 tok/s | 161,3 tok/s | 1,35 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint ocupa 2,01 GB de pesos; en memoria unificada de Apple Silicon se necesita además espacio para el estado de inferencia y el contexto.
- GPU recomendadas: Apple M5 Pro y M5 Max para aprovechar los kernels Metal 4 NAX en prefill; M1 a M5 funcionan con la GEMV clásica de decodificación.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPU NVIDIA ni AMD.
- Opciones de despliegue: motor GoMLX (compilado con `make install` y Xcode Metal Toolchain) y oMLX (`omlx serve`); requiere macOS 26.2 o superior para la aceleración NAX en M5.
- Latencia y throughput medidos: prefill 4K de 9.570 tok/s y decodificación de 112,1 tok/s en M5 Pro de 64 GB; el autor reporta 0,305 ms para la rotación FWHT sobre [8192, 2048] y 6,0 µs en decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-GoMLX-W8S (este) | 640.822.016 (safetensors) | No disponible | PPL 2,148; KL 0,00102; Top-1 99,3% | LFM 1.0 | Hugging Face, motor GoMLX/oMLX |
| LFM3-1.7B-GoMLX-W6S | No disponible | No disponible | PPL 2,173; KL 0,00530; Top-1 98,1% | LFM 1.0 | Hugging Face |
| LFM3-1.7B-GoMLX-Hybrid-W6-W4 | No disponible | No disponible | PPL 2,203; KL 0,03553; Top-1 96,0% | LFM 1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B (BF16) | No disponible | No disponible | Referencia (PPL 2,154) | LFM 1.0 | Hugging Face |

## Limitaciones y advertencias

- El recuento real de parámetros en safetensors (640.822.016) no coincide con la denominación "1.7B" del modelo base; conviene verificar el checkpoint antes de usarlo en producción.
- La aceleración de prefill con Metal 4 NAX solo está disponible en Apple M5 con macOS 26.2 o superior; en M1 a M4 se usa la ruta de decodificación clásica.
- El modelo está atado al ecosistema GoMLX/oMLX y a Apple Silicon; no es portable a vLLM, llama.cpp, TGI ni GPU NVIDIA sin conversión adicional.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- Riesgo de alucinación inherente a un modelo de lenguaje de tamaño reducido; no se han publicado evaluaciones de sesgo en la información disponible.
- La licencia LFM Open License v1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificación técnica de cuantización: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Motor upstream oMLX: https://github.com/jundot/omlx
- Variante W6S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Variante Hybrid W6/W4: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Licencia: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S/blob/main/LICENSE
