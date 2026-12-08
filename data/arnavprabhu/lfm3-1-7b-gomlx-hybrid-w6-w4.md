# arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4

## Resumen

LFM3-1.7B-GoMLX-Hybrid-W6-W4 es una cuantización del modelo LiquidAI/LFM3-1.7B realizada por el desarrollador arnavprabhu mediante la herramienta GoMLX, orientada a la ejecución eficiente en Apple Silicon (en particular la generación M5 con unidades matriciales NAX y Metal 4). No es un modelo nuevo entrenado desde cero, sino un checkpoint cuantizado que combina precisión mixta: capas de atención, convolución y "edge" en W6S (enteros simétricos de 6 bits) y el cuerpo MLP en W4S (4 bits), con bloques de 128 elementos y una rotación Hadamard (FWHT-128) fusionada en registros para redistribuir canales atípicos.

El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI, una arquitectura híbrida orientada a edge y conversación. El checkpoint ocupa 1,39 GB en disco, frente a los 3,46 GB del BF16 de referencia, y declara una divergencia KL de 0,03553 respecto a BF16, aproximadamente la mitad que la cuantización afín Q4 de MLX (0,06885), junto con un aumento declarado de velocidad del 30 % frente a MXFP8 en prefill y decodificación.

Su relevancia actual radica en que propone una alternativa a FP8 para hardware Apple que carece de operación tensorial nativa FP8×FP8: en lugar de dequantizar a BF16, acumula enteros exactos en INT32 sobre bloques simétricos y aplica una única escala FP32 al final, lo que reduce el ancho de banda de memoria y acelera la inferencia en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (base LiquidAI/LFM3-1.7B); pesos cuantizados con esquema simétrico block-integer de GoMLX |
| Parametros totales | 484.322.048 (según safetensors del checkpoint); el modelo base se denomina 1.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Híbrida W6S (atención, convolución y capas edge) + W4S (cuerpo MLP), bloques simétricos de 128 elementos (GS=128), escala FP16/BF16 por bloque, rotación FWHT-128; familia también con W8S y W6S |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (librería mlx), con configuración de cuantización `gomlx_sym_block_int` y código personalizado |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: parte de los pesos BF16 de LiquidAI/LFM3-1.7B y los cuantiza con el motor GoMLX. El esquema `gomlx_sym_block_int` divide los pesos en bloques de 128 elementos con enteros con signo sin punto cero y una única escala FP16/BF16 por bloque. En las capas de atención, convolución y edge se emplea W6S (enteros de 6 bits divididos en 4+2) y en el cuerpo MLP W4S (4 bits). Sobre cada bloque se aplica una rotación ortonormal Fast Walsh-Hadamard de 128 puntos (FWHT-128) fusionada en registros, que reparte los canales atípicos de forma uniforme y, según el autor, reduce la divergencia KL de W4S en un factor de 6,7.

La innovación técnica descansa en el hardware: las unidades NAX del Apple M5 no tienen operación tensorial FP8×FP8 nativa, por lo que FP8/MXFP8 debe dequantizar a BF16 y consume ancho de banda de 8 bits durante la decodificación. GoMLX acumula enteros exactos en INT32 sobre los 128 elementos del bloque (8 pasos NAX) y aplica una epíloga FP32 con la escala, alcanzando según el autor 51,0 TOPS en W8S, 45,7 TOPS en W4S y 42,2 TOPS en W6S. La decodificación de un solo token (`sym_qmv`) no cuantiza activaciones: dequantiza los pesos simétricos en registros con una FMA por peso. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en 17 idiomas, incluidos español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Razonamiento y respuesta multi-turno heredados del modelo base LFM3-1.7B.
- Ejecución optimizada en Apple Silicon mediante kernels Metal 4 NAX para prefill y GEMV clásico para decodificación en M1–M5.
- Decodificación de un solo token sin cuantización de activaciones (dequantización en registros), orientada a baja latencia en edge.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada (aunque el tag `mlx-vlm` aparece en los metadatos).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede servir chat multi-turno en un portátil con Apple Silicon M5 mediante `omlx serve`, aprovechando su tamaño de 1,39 GB para mantener el modelo residente en memoria unificada y su decodificación de 146,2 tok/s para respuestas fluidas.
- Prototipado y evaluación de cuantizaciones: investigadores que comparan esquemas de cuantización (BF16, MXFP8, Q4 afín, W8S, W6S, híbrido) pueden reproducir el checkpoint con `omlx quantize --preset hybrid_w6_w4` y medir PPL, KL y Top-1 Match sobre su propio corpus.
- Aplicaciones de escritorio con requisitos de memoria estrictos: con 1,39 GB de pesos, encaja en equipos con 16 GB de memoria unificada, dejando margen para el sistema y otras aplicaciones, algo inviable con el BF16 de 3,46 GB.
- Procesamiento por lotes en local para clasificación o resumen de documentos: el prefill de 9.079 tok/s en M5 Pro permite ingerir prompts largos con rapidez en flujos offline sin depender de la nube.
- Desarrollo de kernels y motores de inferencia: el esquema `gomlx_sym_block_int` y las rutinas FWHT-128 sirven como referencia para implementar cuantización entera simétrica en Metal, con documentación técnica en `docs/SYM_BLOCK_INT.md`.
- Despliegue multilingüe de bajo coste: al cubrir 17 idiomas, puede emplearse en herramientas de traducción o atención al cliente en mercados con idiomas menos habituales (tailandés, vietnamita, indonesio) sobre hardware de consumo.
- Evaluación de alternativas a FP8 en edge: equipos que necesitan cuantización de 4-6 bits con calidad cercana a BF16 pueden usar este checkpoint como banco de pruebas antes de adoptar GoMLX en producción.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M5 Pro de 64 GB (GPU de 20 núcleos, alimentación AC, `powermode=2`):

| Formato | PPL | KL vs BF16 | Top-1 Match | Prefill 4K | Decode c1 | Tamano pesos |
|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 2,154 | 0,00000 | 100,0 % | 7.455 tok/s | 74,7 tok/s | 3,46 GB |
| MLX MXFP8 (E4M3, GS=32) | 2,170 | 0,00842 | 97,3 % | 6.992 tok/s | 112,7 tok/s | 2,04 GB |
| GoMLX W8S | 2,148 | 0,00102 | 99,3 % | 9.570 tok/s | 112,1 tok/s | 2,01 GB |
| GoMLX W6S | 2,173 | 0,00530 | 98,1 % | 8.727 tok/s | 129,3 tok/s | 1,65 GB |
| GoMLX Hybrid W6/W4 (este modelo) | 2,203 | 0,03553 | 96,0 % | 9.079 tok/s | 146,2 tok/s | 1,39 GB |
| MLX Affine Q4 (GS=64) | 2,200 | 0,06885 | 94,0 % | 7.409 tok/s | 161,3 tok/s | 1,35 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 1,39 GB de pesos en el checkpoint; en Apple Silicon se usa memoria unificada, por lo que el consumo real incluye el contexto y los buffers de activación (no cuantificados).
- GPU recomendadas: Apple M5 Pro (20 núcleos GPU) es la plataforma de referencia y la única con aceleración Metal 4 NAX para prefill; la decodificación GEMV clásica funciona en M1–M5.
- Compatibilidad con GPU de consumo: no está pensado para GPU NVIDIA o AMD; requiere Apple Silicon. Cabe en Mac con 16 GB o más de memoria unificada.
- Software: GoMLX (`make install` con Xcode Metal Toolchain), macOS 26.2 o superior para la aceleración NAX en prefill, y el servidor `omlx` para servir el modelo.
- Opciones de despliegue: `omlx serve --model-dir` detecta automáticamente `quantization_config.quant_method == "gomlx_sym_block_int"`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 9.079 tok/s a 4K y decodificación de 146,2 tok/s en M5 Pro; la rotación FWHT-128 consume 0,305 ms en una matriz [8192, 2048] y 6,0 µs en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Decode c1 (M5 Pro) | Tamano | Licencia |
|---|---|---:|---:|---:|---:|---|
| LFM3-1.7B-GoMLX-Hybrid-W6-W4 | 484 M (checkpoint) | no disponible | 0,03553 | 146,2 tok/s | 1,39 GB | LFM 1.0 |
| LFM3-1.7B-GoMLX-W6S | no disponible | no disponible | 0,00530 | 129,3 tok/s | 1,65 GB | LFM 1.0 |
| LFM3-1.7B-GoMLX-W8S | no disponible | no disponible | 0,00102 | 112,1 tok/s | 2,01 GB | LFM 1.0 |
| MLX Affine Q4 (GS=64) | no disponible | no disponible | 0,06885 | 161,3 tok/s | 1,35 GB | según modelo base |
| MLX MXFP8 (E4M3, GS=32) | no disponible | no disponible | 0,00842 | 112,7 tok/s | 2,04 GB | según modelo base |

Las alternativas comparables son otras cuantizaciones del mismo LFM3-1.7B y los formatos nativos de MLX; no se dispone de datos sobre modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el checkpoint está diseñado para Apple Silicon y el motor GoMLX; no se ha validado en GPU NVIDIA, AMD ni en CPU, y no se indica compatibilidad con vLLM, llama.cpp u Ollama.
- Requisito de sistema: la aceleración NAX en prefill exige macOS 26.2 o superior y Apple M5; en M1–M4 solo funciona la ruta de decodificación clásica.
- Pérdida de calidad: la divergencia KL de 0,03553 y el Top-1 Match del 96,0 % implican degradación respecto a BF16, mayor que en W6S (0,00530) y W8S (0,00102); para tareas sensibles a la fidelidad puede ser preferible W6S.
- Licencia LFM 1.0: es una licencia "other" que puede imponer restricciones al uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos para este checkpoint ni para el modelo base en la documentación disponible.
- Idiomas: aunque se listan 17 idiomas, no se aportan métricas por idioma; el rendimiento en lenguas distintas del inglés no está verificado.
- Contexto: la longitud de contexto del modelo base no se especifica en la información proporcionada, lo que impide planificar cargas de trabajo con prompts largos.
- Autoría: el checkpoint lo publica un desarrollador individual (arnavprabhu) con 0 descargas y 0 likes en el momento de la consulta; no es una publicación oficial de Liquid AI.
- Reproducibilidad: los benchmarks proceden del propio autor y se midieron en un único equipo M5 Pro, sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificación técnica del esquema: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor oMLX (upstream): https://github.com/jundot/omlx
- Variante W8S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W8S
- Variante W6S: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-W6S
- Licencia: https://huggingface.co/arnavprabhu/LFM3-1.7B-GoMLX-Hybrid-W6-W4/blob/main/LICENSE
