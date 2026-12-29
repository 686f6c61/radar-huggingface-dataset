# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE

## Resumen
Muse-Glimmer-1.5-30B-Cobalt-FLARE es un núcleo nativo NVIDIA Flare/Hyperflare precompilado y firmado criptográficamente por JMNI-Labs, derivado de los checkpoints original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD y meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant. Empaqueta un transformer multimodal de 30B con cuantización mixta (NVFP4, MXFP8, FP8), un codificador de visión de 50 capas y un núcleo de decodificación especulativa DFlash-2.

El modelo se orienta a servir inferencia de contexto muy largo (1.048.576 tokens máximos) en una única GPU Blackwell de consumo, la RTX 5090 de 32 GiB, con 21,0 GiB de pesos y 1.105.920 tokens de caché KV FP8 calibrada. Incluye un sidecar de control de runtime, Cobalt, con 'reading basis' oblicua de rango 2 y reducción LDA entrenada en las capas 14 a 42, activado por defecto con intensidad 1,15.

Su relevancia actual reside en mostrar un empaquetado completo, verificado en vivo y firmado, que combina cuantización de 4 y 8 bits, kernels fusionados SM120, ablación de rechazos y guiado de comportamiento en tiempo de ejecución sin penalización medible de rendimiento (variación inferior al 0,8% en prefill en frío y ±5% en lote agregado de 8 peticiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (52 bloques de texto + codificador de visión de 50 capas) |
| Parametros totales | 30B (tamaño nominal del modelo base) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 G16 (embeddings y MLPs W4A4), MXFP8 G32 (atención), FP8 con escalado tensorial (lm_head y caché KV), W4A16-NVFP4 (DFlash-2 draft) |
| Idiomas soportados | no disponible |
| Licencia | muse-glimmer-license (license: other) |
| Formato de pesos | safetensors (núcleo Flare/Hyperflare firmado) |

## Arquitectura y entrenamiento
La arquitectura base es un transformer multimodal con 52 bloques de texto y un codificador de visión de 50 capas cuantizado en MXFP8 con grupo de 32 elementos, capaz de procesar concurrency=4 para imágenes. La atención usa MXFP8 G32, los MLPs NVFP4 G16 con esquema W4A4, los embeddings NVFP4 G16 con recolección de filas Triton en vuelo y la cabeza de salida FP8 con escalado por tensor. La caché KV de 52 capas está calibrada en FP8 con escalas k_scale y v_scale, lo que permite almacenar 1.105.920 tokens en 7,33 GiB (8.640 páginas KV y 117 slots de snapshot compartidos). El vocabulario es de 202.048 tokens.

Sobre esta base se añade un núcleo de decodificación especulativa DFlash-2 de 15 tokens (W4A16-NVFP4) procedente del checkpoint asistente, y un pase de kernels fusionados para Blackwell SM120: RMSNorm centrada con guiado de esquema v2 inline, MLP SwiGLU-NVFP4 fusionado, QK-norm/RoPE fusionado, salida con compuerta fusionada y staging/commit de KV en FP8 calibrado. El conjunto suma 3.824 kernels distribuidos en 98 grafos con PDL. No se publican detalles del corpus de entrenamiento, número de tokens vistos, composición del dataset ni si hubo etapas de RLHF o DPO.

El componente Cobalt es un sidecar de guiado de runtime con esquema v2 de base de lectura oblicua de rango 2 y reducción LDA, aplicado en las capas 14 a 42 con strength=1,15 y steering_scale=1,0 por defecto, mientras que 0,0 restaura el comportamiento stock con deriva cero verificada (0,000000 de máxima diferencia en top-5 logprob de tok0). El modelo está marcado como abliterated, y la integridad se respalda con firma de publisher, huella SHA-256 pública (db3c7645...2d44d) y digest firmado del modelo.safetensors.

## Capacidades
- Generación de texto multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text).
- Comprensión visual: verificación con una imagen PNG de 64x32 en rojo/azul con respuesta correcta ("Left: red. Right: blue.").
- Razonamiento matemático básico verificado (37 * 43 = 1591 correcto con steering 0,0 y 1,0).
- Recuperación de información en contextos muy largos: NIAH con 9/9 aciertos exactos entre 16K y 256K a múltiples profundidades.
- Guiado de comportamiento en runtime (Cobalt) activable o desactivable por petición mediante core_parameters.steering_scale.
- Aislamiento de prefijos y mezcla de lotes C=8 con steering mixto 0,0/1,0 (verificado: cached=[0, 2398, 0, 2398, 2398]).
- Decodificación especulativa con draft de 15 tokens DFlash-2.
- Soporte de serving concurrente con hasta 8 peticiones simultáneas y chunks de prefill de 4.096.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no se declaran explícitamente.

## Casos de uso
- Atención al cliente de contexto largo: el modelo mantiene 1.048.576 tokens en caché KV FP8 calibrada, suficiente para arrastrar historiales de conversación extensos y documentación de producto sin recortes, con 8 conversaciones concurrentes por GPU.
- Búsqueda aumentada sobre corpus documentales: el resultado 9/9 en NIAH entre 16K y 256K permite usarlo como motor de recuperación y respuesta sobre manuales, expedientes o contratos en una sola pasada.
- Análisis de imágenes en flujo de atención al cliente: el pipeline image-text-to-text admite capturas, tickets o fotos de producto para clasificación y respuesta textual combinada.
- Asistente de código en estación de trabajo: los picos medidos de 253 a 285 tok/s en decodificación C=1 (0K) y 183 tok/s a 64K permiten autocompletado y refactorización interactivos sobre RTX 5090.
- Generación masiva por lotes: el lote agregado C=8 alcanza 974,8 tok/s de decodificación a 0K y 860,9 tok/s a 32K, adecuado para pipelines de extracción y resumen de documentos a escala media.
- Evaluación y control de comportamiento: el sidecar Cobalt permite activar o desactivar guiado por petición, útil para comparar salidas stock frente a guiadas en pipelines de evaluación A/B sin reentrenar.
- Despliegue on-premise con GPU de consumo: 23,00 GiB cargados por GPU y 3,6 s de arranque facilitan entornos con una única RTX 5090 de 32 GiB sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de referencia (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos medidos en la model card corresponden a throughput y verificaciones funcionales en RTX 5090 de 32 GiB con --memory-limit -512M --kv-cache-extend off:

| Carga | Stock QAD (0.0) | Cobalt (1.0, por defecto) |
|---|---:|---:|
| Prefill en frío 8K / 32K | 10.463,4 / 9.542,9 tok/s | 10.395,3 / 9.469,0 tok/s |
| Prefill en frío 64K / 128K | 7.961,7 / 6.134,1 tok/s | 7.944,2 / 6.096,3 tok/s |
| Coding Peak C=1 @ 0K (mediana / máx.) | 266,1 / 268,6 tok/s | 253,0 / 285,2 tok/s |
| Decode C=1 @ 32K / 64K / 128K | 159,6 / 175,3 / 166,9 tok/s | 186,3 / 183,0 / 156,1 tok/s |
| Decode C=8 @ 0K agregado (e2e / decode) | 872,5 / 903,8 tok/s | 913,1 / 974,8 tok/s |
| Decode C=8 @ 32K agregado (e2e / decode) | 867,1 / 878,4 tok/s | 850,4 / 860,9 tok/s |
| Decode C=8 @ 64K agregado (e2e / decode) | no disponible | 708,8 / 716,3 tok/s |

| Verificación en vivo | Resultado | Estado |
|---|---|---|
| Deriva cero (0.0 frente a omitido, tok0 top-5) | 0,000000 | Bit-exact |
| Aislamiento de prefijo (0 → 0 → 1 → 1 → 0) | cached=[0, 2398, 0, 2398, 2398] | Correcto |
| Matemáticas (37 * 43) | 1591 en 0.0 y 1.0 | Correcto |
| Visión multimodal (PNG 64x32 rojo/azul) | "Left: red. Right: blue." | Correcto |
| Ste 


_values steering por defecto | omitir core_parameters aplica steering; 0.0 explícito restaura stock | Correcto |
| Needle-in-a-Haystack (16K–256K, 1.0) | 9/9 passkeys exactos | Correcto |

El coste del steering medido es aproximadamente 0%: la diferencia entre 0.0 y 1.0 queda dentro de la varianza entre ejecuciones (prefill en frío <0,8%; C=8 agregado ±5%).

## Requisitos de hardware
- VRAM estimada: 23,00 GiB cargados por GPU, con 21,0 GiB de pesos (20,99 GiB en disco) y 7,33 GiB de presupuesto de caché KV FP8 para 1.105.920 tokens.
- GPU objetivo: 1x RTX 5090 de 32 GiB con kernels SM120/Blackwell (plataforma gb202-tp1); no se declara soporte para otras GPU.
- ¿Cabe en GPU de consumo? Sí, en RTX 5090 de 32 GiB; no cabe en unidades de 24 GiB según el presupuesto de 23 GiB más pesos y overhead.
- Opciones de despliegue: runtime Flare/Hyperflare con el comando flare run (por ejemplo, flare run JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE --memory-limit -512M --kv-cache-extend off). No se informa de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga de pesos en 1,9 s; arranque en 3,6 s; prefill en frío entre 6.096 y 10.463 tok/s según longitud; decodificación C=1 entre 156 y 186 tok/s en contexto largo y hasta 285,2 tok/s en pico a 8K; lote agregado C=8 entre 708,8 y 974,8 tok/s según contexto.
- Concurrencia: 8 peticiones simultáneas; chunks de prefill de 4.096 tokens; 117 slots de snapshot compartidos.
- Cohorte máximos de memoria: 8.640 páginas KV; ventana máxima de 1.048.576 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cobalt-FLARE (JMNI-Labs) | 30B | 1.048.576 | Prefill 6K-10,4K tok/s; decode C=1 156-285 tok/s; 9/9 NIAH hasta 256K | muse-glimmer-license (other) | Hugging Face, runtime Flare |
| original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD | 30B | no disponible | Base es stock QAD: 10.463 tok/s prefill 8K; 266,1 tok/s coding peak | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible (draft DFlash-2) | no disponible | Auxiliar de decodificación especulativa de 15 tokens | no disponible | Hugging Face |

No hay disponibles otros modelos comparables de referencia en la información proporcionada.

## Limitaciones y advertencias
- Licencia muse-glimmer-license (license: other): las condiciones de uso comercial y redistribución no se detallan en la información disponible y deben consultarse en el LICENSE.md del repositorio antes de producción.
- Modelo marcado como abliterated: se ha reducido la alineación de seguridad del modelo base, por lo que puede generar contenido que el checkpoint original rechazaría; conviene evaluar con filtros adicionales en aplicaciones de cara al usuario.
- Riesgo de alucinación: no se publican benchmarks de veracidad ni tasas de alucinación; la única evidencia de recuperación es NIAH 9/9, que no cubre razonamiento factual general.
- Se activa guiado Cobalt por defecto (steering_scale=1,0): quien necesite comportamiento stock bit-exacto debe fijar explícitamente 0,0 por petición o servidor.
- Compatibilidad restringida: requiere kernels SM120/Blackwell (gb202) y el runtime Flare; no se informa de soporte en otras GPU ni en backends habituales (vLLM, llama.cpp, TGI).
- Idiomas soportados no disponibles: no se garantiza calidad multilingüe ni cobertura de idiomas distintos del inglés.
- Memoria: 23,00 GiB cargados más caché KV FP8 de 7,33 GiB limitan el despliegue a GPU de 32 GiB; en configuraciones con menos VRAM o ventanas mayores puede ser necesario recortar la ventana o desactivar kv-cache-extend.
- Datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ausentes: no se puede validar este modelo frente a alternativas numéricamente.
- Repositorio de 83,9 GB en disco y verificación de firma dependiente de las claves del publisher JMNI-Labs: la integridad depende de la confianza en esa firma.

## Enlaces
- Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE
- Modelo base QAD: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE/blob/main/LICENSE.md
- Papers, blogs, repos adicionales y demos: no disponibles en la información proporcionada.
