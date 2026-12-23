# kapitoshkina-ai/LingSante-3.1-air-VL-WHT128-HLUT4

## Resumen

LingSante-3.1-air-VL-WHT128-HLUT4 es una cuantización de 4 bits del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario kapitoshkina-ai. Se trata de un modelo de arquitectura MoE (bailing_moe_v3_vl) con 124,85B parámetros totales y 5,5B parámetros activos, orientado a tareas de imagen-texto-a-texto con especial énfasis declarado en el dominio médico. La cuantización emplea rotación incoherente WHT128 (transformada de Walsh-Hadamard de 7 etapas) combinada con compensación de Hessian LDLQ en FP64 y un codebook Lloyd-Max gaussiano de 16 niveles, lo que reduce el checkpoint a 65,5602 GiB frente a los 232,57 GiB del modelo base en BF16.

El repositorio está marcado por el autor como una línea base histórica archivada y congelada: la variante WHT128-HLUT fue retirada en la "Wave 12" y sustituida por un esquema nativo E8-RANS4. El despliegue está pensado para hardware no convencional (AMD gfx906 MI50, Tenstorrent Blackhole P150A y TPU v6e) mediante motores en C++17 sin dependencias de Python ni `trust_remote_code`. Su relevancia actual es principalmente documental y de referencia para técnicas de cuantización extrema de modelos MoE multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal bailing_moe_v3_vl (KDA, MLA, qwen3_moe_vit) |
| Parametros totales | 124,85B |
| Parametros activos | 5,5B |
| Longitud de contexto | 131.072 tokens (KV nativo sin pérdida) |
| Tipos de cuantizacion | WHT128-HLUT4 (4 bits, ~4,125 bpw en expertos enrutados; espina dorsal en BF16/FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Planar SoA, 360 tensores apilados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con atención multi-cabeza latente (MLA) y mecanismos KDA, acompañado de un codificador visual qwen3_moe_vit para entrada de imagen. La cuantización actúa sobre las 61.440 matrices de expertos enrutados (943.718.400 bloques de 1×128), aplicando una rotación Rademacher WHT128 de 7 etapas para reducir la incoherencia, seguida de compensación de error de segundo orden mediante LDLQ con Cholesky inverso en FP64 y cuantización escalar con codebook Lloyd-Max gaussiano de 16 niveles. El SQNR medio medido en el dominio de pesos es de 15,097 dB (mínimo 12,749 dB, máximo 19,073 dB).

La espina dorsal (atención, embeddings, capas no expertas) permanece en BF16/FP32 sin cuantizar, con 7,5487 GiB. El empaquetado usa formato Planar SoA con 360 tensores apilados, lo que reduce el número de cabeceras de tensor frente a los 184.320 tensores fragmentados de un esquema por experto. El autor declara paridad bit a bit de kernels (MOE, KDA, MLA, TOPK) con el oráculo BF16 ejecutado en 8× TPU v6 lite (coseno = 1,000000). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto e inferencia multimodal imagen-texto-a-texto.
- Razonamiento multimodal con contexto largo de hasta 131.072 tokens.
- Capacidades médicas y biomédicas declaradas (evaluación sobre datos de células humanas de humor acuoso GSE178833 e imágenes de lámpara de hendidura).
- Procesamiento de imagen mediante codificador visual qwen3_moe_vit.
- Soporte de conversación multi-turno (pipeline conversational).
- Intercambio en caliente de KV cache con verificación CRC32C (LSKVBLK1).
- No se documenta explícitamente soporte de tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Análisis de imágenes clínicas: el modelo puede procesar fotografías de lámpara de hendidura y texto asociado para tareas de apoyo diagnóstico en oftalmología, aprovechando su codificador visual y su contexto de 131.072 tokens para incluir historiales extensos.
- Investigación biomédica sobre datos de expresión génica: el autor reporta evaluación sobre 12.304 células humanas de humor acuoso (GSE178833), lo que permite usar el modelo para clasificación y análisis de perfiles celulares junto con anotaciones textuales.
- Despliegue en hardware no CUDA: gracias a los motores C++17 para AMD gfx906 MI50 y Tenstorrent Blackhole P150A, es adecuado para entornos con GPUs AMD de generación antigua o aceleradores propietarios donde no hay soporte CUDA.
- Servicio de inferencia multimodal de bajo coste: con 5,5B parámetros activos y 4 bits por peso, permite servir un modelo de 124,85B en 3×32 GB de VRAM a 42,61 tok/s sostenidos, útil para prototipos con presupuesto de memoria reducido.
- Archivado y reproducción de experimentos de cuantización: al ser una línea base congelada con verificación de paridad de kernels y SQNR medido, sirve para reproducir resultados de investigación sobre cuantización WHT128-HLUT4.
- Integración en pipelines de análisis de documentos con imágenes: el contexto de 131.072 tokens permite procesar informes extensos con figuras e imágenes asociadas en una sola pasada.
- Evaluación comparativa de cuantizaciones: útil como referencia frente a esquemas W4A16 estándar (Marlin) para medir impacto en calidad y tamaño de checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas de cuantización y paridad:

| Metrica | Valor |
|---|---|
| SQNR medio (expertos enrutados) | 15,097 dB |
| SQNR mínimo / máximo | 12,749 dB / 19,073 dB |
| Paridad de kernels (coseno) | 1,000000 |
| Throughput pico (3× MI50, TP=3, 10K contexto) | 45,82 tok/s |
| Throughput sostenido (20 pasos, 30K contexto) | 42,61 tok/s |
| Throughput a 60K contexto | 38,33 tok/s |
| Throughput a 106K contexto | 35,63 tok/s |
| Memoria por GPU (3× MI50 32 GB) | ~26,18 GiB |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 65,5602 GiB; el autor reporta ~78,5 GiB totales y ~26,18 GiB por GPU en configuración TP=3 con KV de contexto largo.
- GPU recomendadas: 3× AMD Instinct MI50 32 GB (gfx906) con TP=3; también verificado en 2× Tenstorrent Blackhole P150A y en 8× Cloud TPU v6e (28,982 GiB por chip para la referencia BF16).
- No cabe en GPU de consumo convencionales: el tamaño total del repositorio (70,4 GB) y el requisito de ~78,5 GiB lo descartan para tarjetas de 24 GB o menos.
- Opciones de despliegue: motor C++17 propio para gfx906 (bespokeontology/lingsante-air-vl-mi50-p150a) y runtime para TPU v6e (bespokeontology/lingsante-air-vl-tpu). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,82 tok/s pico y 42,61 tok/s sostenidos en 3× MI50 con contexto de 30K; 35,63 tok/s a 106K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL-WHT128-HLUT4 | 124,85B totales / 5,5B activos | 131.072 | WHT128-HLUT4 (4 bits) | Apache-2.0 | AMD gfx906, Blackhole P150A, TPU v6e |
| inclusionAI/LingSante-3.1-air-VL (base) | 124,85B totales / 5,5B activos | no disponible | BF16 (232,57 GiB) | MIT | no disponible |
| W4A16 estándar (g=32, Marlin) | 124,85B totales / 5,5B activos | 131.072 | INT4 uniforme (70,85 GiB) | Apache-2.0 | CUDA |

## Limitaciones y advertencias

- Repositorio archivado y congelado: el autor indica que WHT128-HLUT está retirado y sustituido por E8-RANS4 en la Wave 12; no recibirá mantenimiento.
- Despliegue restringido: requiere motores C++17 específicos para gfx906, Blackhole P150A o TPU v6e; no hay soporte documentado para stacks CUDA habituales.
- Riesgo de alucinación: no se han publicado evaluaciones de calidad del modelo base ni de la versión cuantizada, por lo que la degradación introducida por la cuantización de 4 bits no está cuantificada en tareas de generación.
- Idiomas soportados no disponibles: no se puede verificar el rendimiento multilingüe ni en castellano.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Uso médico: aunque el autor declara capacidades en el dominio médico, no se documentan validaciones clínicas regulatorias; no debe usarse como dispositivo médico.
- Licencia: Apache-2.0 en la cuantización, pero el modelo base se declara con licencia MIT; conviene revisar ambas antes de uso comercial.
- El modelo base no expone datos de entrenamiento, lo que impide evaluar riesgos de datos o sesgos.
