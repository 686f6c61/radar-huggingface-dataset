# janghaneul/Qwen3.8-Flash-Next-3.82bpw-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). Esta ficha describe la cuantizacion GGUF de precision mixta publicada por el usuario janghaneul bajo el identificador `Qwen3.8-Flash-Next-3.82bpw-GGUF`, que reduce los pesos originales en BF16 a una media de 3,821 bits por peso manteniendo componentes criticos en alta precision. El modelo base cuenta con 176.943.899.520 parametros totales (aproximadamente 177.000 millones) y esta orientado a generacion de texto conversacional, razonamiento y codigo.

La relevancia de esta publicacion reside en su estrategia de asignacion de bits por capa y por rol, inspirada en las cuantizaciones EXL3 pero adaptada al ecosistema GGUF y a motores de inferencia de alta velocidad para MoE como Strata y llama.cpp. Frente a otras cuantizaciones compactas de ~52-56 GiB que degradan 36 o mas capas centrales a IQ2_S (2,50 bpw), esta version establece un suelo de IQ3_XXS (3,06 bpw) en las 40 capas intermedias, refuerza las capas de borde y conserva en BF16 exacto los 290 tensores de Hyper-Connection y las claves PLE.

El resultado es un paquete de tres shards que totaliza 106,60 GiB (variante 3.82bpw) o 111,19 GiB (variante 4.13bpw-IQ3_S_XL), con un encoder de vision F16 (`mmproj`) y una tabla PLE en Q8_0 incluidas, listo para ejecutarse sin pasos adicionales de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida: 36 capas GDN (Gated DeltaNet) + 12 capas QSA; Hyper-Connection (hc_*) y PLE (Per-Layer Embedding) |
| Parametros totales | 176.943.899.520 (~177.000 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,06 bpw), IQ3_S (3,44 bpw), IQ4_NL (4,50 bpw), Q8_0, Q6_K, BF16 (componentes lossless); media global 3,821 bpw y 4,135 bpw |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (3 shards) + mmproj F16 para vision |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura MoE con atencion hibrida: 36 capas de Gated DeltaNet (GDN) y 12 capas de QSA, complementadas con mecanismos de Hyper-Connection (residuales con compuerta, 290 tensores `hc_*`) y una tabla PLE (Per-Layer Embedding) de gran tamano. La cuantizacion preserva exactamente en BF16 los 290 tensores `hc_*` y los pesos `blk.1.ple_key` / `ple_value`, lo que reduce el error maximo de compatibilidad en Strata (`compat-bf16`) de 0,0267 a 0,00191, es decir, un factor de 14, sin penalizacion de VRAM ni de velocidad de decodificacion.

El proceso de cuantizacion parte de los pesos BF16 originales y utiliza una importance matrix (`imatrix`) de 4.000 chunks publicada por AtomicChat. La asignacion de bits es simetrica en los bordes: las primeras 4 capas (L00-L03, representacion inicial y enrutamiento) y las ultimas 4 (L44-L47, convergencia final del razonamiento y refinamiento de logits) se elevan a IQ3_S o IQ4_NL. Las 48 capas de atencion y de expertos compartidos se mantienen en Q8_0, las 48 proyecciones `ffn_down_exps` de expertos enrutados en IQ4_NL (4,50 bpw) y `token_embd.weight` en Q8_0 con `lm_head` en Q6_K. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre las fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas de codigo: la model card reporta un 85,6 % en la suite MultiPL-E (MBPP + HumanEval-C++).
- Generacion de codigo en C++ y Python con ventanas de hasta 32.768 tokens de salida.
- Capacidades de vision: incluye encoder `mmproj` F16, lo que sugiere soporte de entrada de imagenes (multimodal).
- Generacion de HTML/WebGL interactivo de un solo disparo (demo "Voxel Pagoda": 1.303.583 voxeles, 614.964 caras, 60 FPS).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene capas de atencion y expertos compartidos en Q8_0 y las proyecciones residuales en IQ4_NL, lo que permite integrarlo en pipelines de generacion asistida de codigo (autocompletado, refactorizacion, tests) conservando fidelidad en tareas de HumanEval-C++ y MBPP.
- Razonamiento de codigo de contexto largo: con ventanas de salida de hasta 32.768 tokens y una media de 7.400 tokens generados por problema en la suite MultiPL-E, es adecuado para tareas que requieren planes de solucion extensos.
- Prototipado de interfaces web interactivas: la demo Voxel Pagoda demuestra la capacidad de producir un unico archivo HTML/WebGL autonomo de 72 KB con escenas 3D complejas, util para generar demos y prototipos visuales.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante 3.82bpw (106,60 GiB en tres shards) puede ejecutarse en configuraciones multi-GPU de gama alta o en servidores con suficiente VRAM, gracias a su formato GGUF compatible con llama.cpp y Strata.
- Sustitucion de APIs en la nube para tareas de codigo: la model card reporta una ventaja de +12,0 pp [+6,1, +18,1] frente a Qwen Cloud Original (xhigh) en MultiPL-E, lo que lo hace candidato para entornos con requisitos de privacidad o coste.
- Evaluacion comparativa de cuantizaciones: al compartir los shards 1 y 3 entre las variantes 3.82bpw y 4.13bpw, resulta util para estudiar el impacto de subir el suelo de las capas intermedias de IQ3_XXS a IQ3_S en tareas de razonamiento y codigo.
- Analisis de documentos con componente visual: la inclusion del encoder `mmproj` F16 permite procesar entradas de imagen junto con texto en tareas de descripcion o extraccion de informacion.

## Benchmarks y rendimiento

Resultados de la suite MultiPL-E (85 problemas: 41 de MBPP + 44 de HumanEval-C++, 5 ejecuciones por problema, temperatura 1,0, `max_tokens` 32.768). Nota: las puntuaciones se midieron sobre la linea base `q376`, con los mismos expertos enrutados y backbone que 3.82bpw, antes de actualizar `hc_*` a BF16 lossless.

| Modelo | Max tokens | MBPP (%) | HE-C++ (%) | Global (%) | Tokens medios | Tiempo medio (mediana) |
|---|---:|---:|---:|---:|---:|---:|
| q376 baseline (pre-BF16 hc_*, 3,76 bpw) | 32.768 | 76,6 | 94,1 | 85,6 | 7.400 | 109,9 s (48,8 s) |
| Build previo (AD-404bpw / at530hc) | 32.768 | 69,8 | 84,5 | 77,4 | 7.392 | 120,2 s (62,7 s) |
| Qwen Cloud Original (xhigh) | 32.768 | 66,3 | 80,5 | 73,6 | 8.002 | 134,0 s (54,7 s) |

Bootstrap pareado por problema (10.000 remuestreos, IC 95 %): q376 frente a at530hc, +8,2 pp [+4,0, +12,5] (significativo); q376 frente a Qwen Cloud Original (xhigh), +12,0 pp [+6,1, +18,1] (significativo); at530hc frente a Qwen Cloud Original (xhigh), +3,8 pp [-0,9, +8,7] (empate estadistico).

## Requisitos de hardware

- VRAM estimada: 106,60 GiB para la variante 3.82bpw (tres shards) y 111,19 GiB para 4.13bpw-IQ3_S_XL. El shard 1 ocupa 26,64 GiB, el shard 3 (tabla PLE en Q8_0) 50,66 GiB y el shard 2 alrededor de 33,89 GiB en la variante 4.13bpw.
- GPU recomendadas: configuraciones multi-GPU de centro de datos (A100 80 GB, H100 80 GB) o estaciones con varias GPU de 24-48 GB. No cabe en una unica GPU de consumo.
- Cabe en GPU de consumo: no, por el tamano total del paquete (mas de 100 GiB). Requiere al menos dos o tres GPU de gama alta o descarga a RAM/almacenamiento con offloading.
- Opciones de despliegue: llama.cpp y Strata (motores de alta velocidad para MoE), con soporte de GGUF multi-shard y `mmproj` F16 para vision.
- Latencia y throughput: en la suite MultiPL-E, el baseline q376 registro 109,9 s de media (48,8 s de mediana) para 7.400 tokens generados por problema, con `max_tokens` 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next 3.82bpw (esta ficha) | ~177.000 M | no disponible | GGUF, 3,821 bpw medio | qwen-community-1.0 | Hugging Face (janghaneul) |
| Qwen3.8-Flash-Next 4.13bpw-IQ3_S_XL | ~177.000 M | no disponible | GGUF, 4,135 bpw medio | qwen-community-1.0 | Hugging Face (janghaneul) |
| Qwen3.8-Flash-Next-AD-gateup (AD-404bpw / at530hc) | ~177.000 M | no disponible | GGUF, ~4,04 bpw | qwen-community-1.0 | Hugging Face (janghaneul) |
| Qwen/Qwen3.8-Flash-Next (original) | ~177.000 M | no disponible | BF16 (safetensors) | qwen-community-1.0 | Hugging Face (Qwen) |

En la suite MultiPL-E, el baseline q376 de esta familia obtiene 85,6 % global frente a 77,4 % del build AD-404bpw y 73,6 % de Qwen Cloud Original (xhigh). La licencia es identica en todas las variantes (qwen-community-1.0).

## Limitaciones y advertencias

- La licencia qwen-community-1.0 impone condiciones especificas para uso comercial; conviene revisar el texto completo en el enlace de licencia del modelo base antes de desplegarlo en produccion.
- Las puntuaciones de benchmark publicadas corresponden al baseline q376 (3,76 bpw), no a las variantes 3.82bpw ni 4.13bpw; estas anaden BF16 lossless en `hc_*` pero no se han re-evaluado en la model card.
- El modelo puede alucinar en tareas de codigo o razonamiento, especialmente con cuantizaciones agresivas; la propia model card advierte que las cuantizaciones con IQ2_S en capas centrales degradan el razonamiento y la codificacion.
- El paquete supera los 100 GiB, lo que limita su despliegue a infraestructura multi-GPU o con offloading; no es apto para GPU de consumo individual.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados, longitud de contexto ni politicas de seguridad del modelo base en la informacion proporcionada.
- Los shards 1 y 3 son byte-identicos entre 3.82bpw y 4.13bpw; reutilizarlos requiere enlazar o renombrar correctamente para evitar cargas inconsistentes.
- La fecha de creacion del repositorio (2026-12-02) es posterior a la fecha actual; verificar la integridad y procedencia de los archivos antes de su uso.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-3.82bpw-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Importance matrix (AtomicChat): https://huggingface.co/AtomicChat/Qwen3.8-Flash-Next-GGUF
- Build previo (AD-404bpw / at530hc): https://huggingface.co/janghaneul/Qwen3.8-Flash-Next-AD-gateup-GGUF
- Demo Voxel Pagoda (HTML): demos/voxel-pagoda-q376.html (incluido en el repositorio)
