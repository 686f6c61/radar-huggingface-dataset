# kingjones777/ZAYA1-8B-ROCmFP4-GGUF

## Resumen

ZAYA1-8B-ROCmFP4-GGUF es una cuantización a 4 bits en formato GGUF del modelo Zyphra/ZAYA1-8B, publicada por el usuario kingjones777 y orientada específicamente a GPU AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El modelo subyacente es un transformer híbrido con arquitectura `zaya` que combina atención convolucional comprimida (CCA) y componentes tipo SSM, con 8.840.233.464 parámetros totales en los pesos. El archivo principal ocupa 4,86 GiB (4,71 bits por peso) frente a los 16,52 GiB del BF16 de origen.

Su relevancia práctica es limitada pero muy específica: los tipos de tensor ROCmFP4 solo los entiende el fork ROCmFPX de llama.cpp y la arquitectura `zaya` aún no está fusionada en upstream (draft PR #23112), por lo que ni el llama.cpp estándar ni la mayoría de runners pueden cargarlo. Además, el propio autor documenta con medidas que la cuantización no aporta velocidad: el cuello de botella es de cómputo (la convolución agrupada de CCA supone ~55% del tiempo de decodificación) y no de ancho de banda de pesos, de modo que el beneficio real es únicamente el ahorro de 0,32 GiB frente a Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con arquitectura `zaya` (Compressed Convolutional Attention, `cca_conv_grp`, y componentes SSM; etiquetado como MoE en los tags del repo) |
| Parametros totales | 8.840.233.464 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 4 bits (4,5 bits por peso, dos escalas por cada 32 pesos) con embedding de entrada en Q6_K (6,56 bits); también hay builds Q8_0_ROCMFPX y Q8_0_ROCMFPX_AGENT en el repo |
| Idiomas soportados | inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

Datos adicionales del archivo principal: `ZAYA1-8B-Q4_0_ROCMFP4_COHERENT.gguf`, 4,8629 GiB (5.221.551.424 bytes), ftype `Q4_0_ROCMFP4_COHERENT` (tier 102), sha256 `e663e10d86bd63b1d4cccb5cd3bde5eb0d7d7442f9cd0f5e3857d0fe2739357c`, derivado de un GGUF BF16 de 16,52 GiB. El repo completo ocupa 23,8 GB e incluye tres builds.

## Arquitectura y entrenamiento

El modelo base Zyphra/ZAYA1-8B emplea una arquitectura híbrida que combina atención convolucional comprimida (CCA) con una ruta de convolución agrupada (`cca_conv_grp`, con 10 grupos por capa par) y módulos tipo SSM (`ssm_conv1d`). En la cuantización, 1283 tensores quedan auditados: el embedding de tokens en Q6_K, la convolución `cca_conv_grp.weight` en BF16 (nunca cuantizada), bias y escalas en F32, los 80 routers `ffn_gate_inp` en F32, las 121 normalizaciones en F32 y los expertos enrutados junto con `cca_val_proj1/2` en 4 bits. `tie_word_embeddings` está activado, por lo que no existe `output.weight` separado y `--output-tensor-type` no tiene efecto.

No se dispone en la información proporcionada de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). El autor documenta que ZAYA1 razona con extensión y recomienda un presupuesto de al menos 2500 tokens para evaluarlo, leyendo tanto el campo `reasoning_content` como `content`.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento extenso, expuesto en el campo `reasoning_content` de la salida.
- Razonamiento aritmético y de conocimiento básico verificado por el autor: 17 × 23 → 391, capital de Japón → Tokio, días de 2024 → 366.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia local en Ryzen AI MAX+ 395: el archivo de 4,86 GiB cabe holgadamente en la memoria unificada de un Strix Halo, permitiendo ejecutar el modelo junto a otros modelos en la misma máquina, que es el único beneficio medido de esta cuantización.
- Evaluación de la arquitectura `zaya` en hardware AMD: útil para investigadores que quieran probar el modelo base con el fork ROCmFPX antes de que la arquitectura se fusione en llama.cpp upstream.
- Prototipado de asistentes conversacionales con razonamiento visible: el modelo expone su cadena de razonamiento en `reasoning_content`, aprovechable en aplicaciones que muestren o registren el proceso de razonamiento.
- Experimentación con cuantizaciones de precisión mixta en ROCm: el repo sirve como referencia auditable de asignación de tipos por tensor (expertos en 4 bits, embedding en Q6_K, routers, normas y convoluciones en FP32/BF16).
- Tareas de matemáticas elementales y preguntas factuales en un entorno offline: los checks publicados (multiplicación, capitales, cálculo de días) muestran un comportamiento coherente para consultas sencillas con presupuesto de razonamiento amplio.
- Integración como `llama-server` con la API compatible de endpoints: los tags indican `endpoints_compatible`, de modo que puede servirse mediante el servidor del fork ROCmFPX para consumo desde aplicaciones cliente.
- Banco de pruebas para kernels de CCA: el análisis del autor identifica la convolución agrupada como el ~55% del tiempo de decodificación, lo que convierte este modelo en un caso de estudio para optimizar kernels en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de velocidad de decodificación propias en gfx1151, mediana de 3 ejecuciones con warm-up descartado:

| Build | Tamano | Decodificacion mediana | Rango |
|---|---|---|---|
| ROCmFP4 (este) | 4,86 GiB | 15,8 tok/s | 14,1 – 20,49 |
| Q4_K_M | 5,19 GiB | 19,26 tok/s | 15,26 – 19,88 |
| BF16 | 16,52 GiB | 17,0 tok/s | 16,38 – 17,41 |

Los rangos se solapan, por lo que el autor no reclama ventaja ni desventaja de velocidad. El desglose estructural muestra que, saltando la convolución agrupada de CCA, la velocidad sube de 25,0 a 56,7 tok/s en ROCmFP4 y de 24,9 a 55,5 tok/s en Q4_K_M: la convolución supone ~54-56% del tiempo de decodificación y es idéntica entre cuantizaciones porque sus pesos están en BF16. El ajuste indica ~37 ms de ~42 ms por token son coste fijo independiente del formato (~88%).

## Requisitos de hardware

- VRAM estimada: 4,86 GiB para el archivo principal ROCmFP4; 9,21 GB para Q8_0_ROCMFPX; 9,35 GB para Q8_0_ROCMFPX_AGENT (más overhead de contexto y caché KV no cuantificado en la información).
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo); el fork se compila con `-DGPU_TARGETS=gfx1151`.
- GPU recomendadas alternativas: no disponible; el formato ROCmFP4 está pensado para GPU AMD.
- Cabe en GPU de consumo: sí en APU con memoria unificada como Strix Halo; compatibilidad con RTX 4090 u otras GPU consumer no está documentada.
- Opciones de despliegue: únicamente el fork `kingjones30/ROCmFPX` de llama.cpp, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON`, objetivos `llama-server` y `llama-quantize`. El llama.cpp estándar (incluido `charlie12345/ROCmFPX`) no carga este archivo porque le falta la arquitectura `zaya`.
- Latencia y throughput estimados: 15,8 tok/s medianos en decodificación con ROCmFP4 en gfx1151 (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos en la información proporcionada. Sí se compara la propia cuantización con otras variantes del mismo modelo:

| Variante | Tamano | Decodificacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| ROCmFP4 (este repo) | 4,86 GiB | 15,8 tok/s | Apache 2.0 | Solo con fork ROCmFPX |
| Q4_K_M | 5,19 GiB | 19,26 tok/s | Apache 2.0 | llama.cpp estándar (si soporta `zaya`) |
| BF16 | 16,52 GiB | 17,0 tok/s | Apache 2.0 | llama.cpp estándar (si soporta `zaya`) |

## Limitaciones y advertencias

- Stock llama.cpp no carga el modelo: la arquitectura `zaya` no está fusionada upstream (draft PR #23112) y los tipos ROCmFP4 solo existen en forks de ROCmFPX. Ignora los comandos "Use this model" autogenerados en el Hub.
- Solo inglés: el tag de idioma es `en` y no hay evidencia de capacidades multilingües.
- Razonamiento largo: con un límite de tokens pequeño el modelo puede parecer roto; el autor recomienda presupuesto de 2500 tokens y leer ambos campos de salida.
- Riesgo de alucinación: no disponible en la información proporcionada; como modelo de 8B con razonamiento extenso, se aplican las cautelas habituales.
- Sesgos conocidos: no disponible en la información proporcionada.
- `tie_word_embeddings` activado: no hay `output.weight` y `--output-tensor-type` es un no-op silencioso, lo que puede confundir en pipelines de cuantización.
- Alcance de hardware: el formato ROCmFP4 está diseñado para AMD; no hay datos de uso en GPU NVIDIA.
- Licencia Apache 2.0: permite uso comercial, que se rige además por la licencia del modelo base Zyphra/ZAYA1-8B.
- La cuantización no mejora la velocidad: el objetivo es ahorrar ~0,32 GiB frente a Q4_K_M, no ganar throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/ZAYA1-8B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1-8B
- Fork ROCmFPX con soporte `zaya` y ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Fork upstream ROCmFPX de charlie12345: https://github.com/charlie12345/ROCmFPX
- Draft PR de la arquitectura `zaya` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23112
