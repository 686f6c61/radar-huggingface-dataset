# AvrovaDonz/CAT-YOKO

## Resumen

CAT-YOKO-12B es un modelo experimental de lenguaje causal de tipo encoder-decoder con mezcla de expertos (MoE), desarrollado por el usuario AvrovaDonz y publicado en Hugging Face. Se construye mediante "upcycling" a partir de `openbmb/MiniCPM5-2B-Base` (arquitectura Llama con GQA y pesos no atados), ampliando el grafo hasta 12,25 mil millones de parámetros almacenados distribuidos en 42 capas: 16 de encoder y 26 de decoder.

El modelo adopta un diseño YOCO (You Only Cache Once), orientado a reducir el coste de caché KV en inferencia de contexto largo al separar el procesamiento entre un encoder causal y un decoder. La implementación del grafo no es un `AutoModelForCausalLM` estándar de Hugging Face, sino una implementación PyTorch propia en el repositorio `cat_yoko`, por lo que el soporte de herramientas de terceros es limitado.

El estado publicado corresponde a un snapshot intermedio de la fase B0 (paso 81864), con el encoder congelado y solo módulos nuevos entrenables. No existe todavía un checkpoint completo de 12B entrenado en las fases B1 o B2, lo que lo convierte en un artefacto de investigación más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOCO-style causal encoder-decoder MoE (base Llama GQA, untied) |
| Parametros totales | 12.250.381.312 (≈12,25B almacenados) |
| Parametros activos | ≈2,03B por token de entrada (encoder) / ≈4,33B por token de salida (decoder) |
| Longitud de contexto | no disponible (entrenamiento empaquetado a 4096 tokens) |
| Tipos de cuantizacion | NVFP4 (E2M1/16, TE `NVFP4BlockScaling`), FP8, BF16; emulación NVFP4 en sm_120 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (overlays `trainable.pt` / `weights-only.pt`); no se publica el grafo completo de 12B |
| Dimension del modelo (d) | 2048 |
| Vocabulario (V) | 130560 |
| Capas (L) | 42 (16 encoder + 26 decoder) |
| Atencion | 16 Q / 2 KV, head_dim=128 |
| FFN | SwiGLU, intermedio 6144 |
| MoE | 1 experto compartido + 20 enrutados; top-k encoder 7 / decoder 10 |
| Modelo base | openbmb/MiniCPM5-2B-Base |
| Tamano del repo | 18,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con separación encoder-decoder al estilo YOCO: el encoder procesa la secuencia de entrada y el decoder genera los tokens de salida, compartiendo una caché KV reducida (16 cabezas de consulta frente a 2 de clave/valor, con `head_dim=128`). La FFN es SwiGLU con dimensión intermedia 6144 y la capa MoE combina 1 experto compartido con 20 enrutados, activando top-7 en el encoder y top-10 en el decoder. El modelo base MiniCPM5-2B se "recicla" (upcycling) añadiendo módulos nuevos en lugar de entrenar desde cero.

El currículo de entrenamiento C1 se divide en tres fases: B0 (8B tokens, encoder congelado, solo módulos nuevos entrenables), B1 (27B tokens, encoder congelado, decoder + `lm_head` + RMSNorm final entrenables) y B2 (15B tokens, todo entrenable). La mezcla de datos publicada es Ultra-FineWeb en 55% / zh 30% + UltraData-Math 10% + StarCoder 5%; el piloto real-text actual usa Ultra-FineWeb en 60% / zh 30% + UltraData-Math L2 10%, sin porción de código, con 79.998.976 tokens de entrenamiento únicos y 999.424 de validación empaquetados a 4096. El tokenizador es el de MiniCPM5-2B-Base.

Como innovación técnica destacable, el autor documenta un "ledger" de horas de reloj teóricas sobre un sobre de 50B tokens (no una ejecución medida): 571 H100-h con receta C1+NVFP4, 729 H100-h con C1+FP8 y 1325 H100-h con BF16 conjunto. En B200/SM100 se usan GEMMs lineales admitidos con `TeNvfp4Linear` (TE `NVFP4BlockScaling`); sin TE o en sm_120 se recurre a emulación E2M1/16. Las softmax de atención y SDPA se mantienen en fp32.

## Capacidades

- Generación de texto causal en inglés y chino.
- Razonamiento y matemáticas: el currículo incluye UltraData-Math (10% de la mezcla publicada, 10% en el piloto actual).
- Generación de código: el plan publicado contempla un 5% de StarCoder, aunque el piloto real-text actual no incluye porción de código.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a en y zh según los tags del modelo.
- Capacidades especiales: no se documentan modo "thinking", visión ni audio.
- Estado de entrenamiento: solo hay snapshot B0 con encoder congelado; no hay checkpoints B1/B2 entrenados publicados.

## Casos de uso

- Investigación sobre arquitecturas YOCO y MoE: el modelo sirve como banco de pruebas para estudiar el upcycling de un transformer denso (MiniCPM5-2B) a un encoder-decoder MoE de 12B con caché KV reducida, comparando el coste de atención frente a un decoder-only equivalente.
- Experimentación con cuantización NVFP4/FP8: el repositorio documenta recetas de entrenamiento e inferencia con `TeNvfp4Linear` y emulación E2M1/16, útil para validar pipelines de cuantización de baja precisión en B200/SM100 y sm_120.
- Estudio de currículos de entrenamiento por fases: el currículo C1 (B0/B1/B2) con encoder congelado y luego descongelado permite analizar el efecto del congelado de capas en modelos MoE de nueva creación.
- Reproducción de mezclas de datos en en/zh: la mezcla Ultra-FineWeb + UltraData-Math permite reproducir experimentos de preentrenamiento bilingüe con proporciones documentadas (55/30/10/5 o 60/30/10).
- Evaluación de pérdida (NLL) en conjuntos fijos: el autor publica NLL en filas fijas de validación (7,2911 en filas 0-31; 7,3880 en filas 32-63), útil como referencia para comparar variantes de entrenamiento.
- Desarrollo de kernels y operadores: el repositorio `CAT-YOKO-KERNEL` y los informes ROCm (RX 7900 XTX) documentan implementaciones de operadores, lo que permite usar el modelo como caso de prueba para kernels personalizados en PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento publicada es la pérdida (NLL) en validación: en el paso 81864, las filas fijas 0-31 tienen NLL 7,29112438273621 (32 batches, 130.877,0 tokens válidos) y las filas 32-63 tienen NLL 7,387959246989646 (32 batches). No hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12,25B parámetros almacenados, en BF16 el grafo completo rondaría los 24,5 GB, en FP8 unos 12,25 GB y en NVFP4 unos 6,1 GB, pero el autor no publica el grafo completo de 12B (el repo contiene overlays parciales).
- GPU recomendadas: B200/SM100 para NVFP4 con TE; Hopper/Ada para FP8; el autor documenta entrenamiento en RTX 6000D, RTX 3090 (BF16) y ROCm RX 7900 XTX.
- Cabe en consumer GPU: sí, en el caso de las fases B0 con overlays parciales; el snapshot B0 se entrenó en RTX 3090 en BF16 y en RX 7900 XTX con ROCm. Para el grafo completo de 12B no hay datos de consumo.
- Opciones de despliegue: no hay soporte estándar de vLLM, llama.cpp, Ollama o TGI documentado; el grafo es una implementación PyTorch propia (`cat_yoko`) y los pesos se publican como `.pt` con overlays que requieren upcycling desde MiniCPM5-2B-Base.
- Latencia y throughput estimados: no disponible. El autor publica horas de reloj teóricas de entrenamiento (571 H100-h con C1+NVFP4, 729 H100-h con C1+FP8, 1325 H100-h en BF16), no medidas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CAT-YOKO-12B | 12,25B (≈2,03B/4,33B activos) | no disponible (entrenado a 4096) | Apache-2.0 | Solo overlay B0, sin grafo completo | Encoder-decoder MoE YOCO, en/zh |
| openbmb/MiniCPM5-2B-Base | ≈2B | no disponible | Apache-2.0 | Completo en Hugging Face | Modelo base denso del que deriva |
| MiniCPM5-2B fine-tunes | ≈2B | no disponible | Apache-2.0 | Múltiples en Hub | Alternativas densas de menor tamaño |
| Otros MoE upcycled de investigación | no disponible | no disponible | variable | variable | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo no está completamente entrenado: solo existe el snapshot B0 (paso 81864) con encoder congelado; no hay checkpoints B1 ni B2, por lo que su calidad de generación es propia de una fase temprana.
- No se publica el grafo completo de 12B (el repo tiene 18,4 GB y el autor indica que el grafo completo de 23 GiB no está incluido); los pesos son overlays que requieren MiniCPM5-2B-Base y el código `cat_yoko` para reconstruir el modelo.
- El modelo no es compatible con `AutoModelForCausalLM` de Hugging Face; `library_name: transformers` solo indica la convención de tokenizador y shards.
- Idiomas limitados a inglés y chino; no hay soporte documentado de otros idiomas.
- El piloto real-text actual no incluye porción de código, aunque el plan publicado sí contempla StarCoder al 5%; el rendimiento en código no está verificado.
- La pérdida de validación (NLL ≈7,29-7,39) es alta en términos absolutos, coherente con un entrenamiento parcial.
- Riesgo de alucinación y sesgos: no hay evaluación de sesgos ni de seguridad publicada.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de un modelo entrenado completo y de benchmarks limita su uso en producción.
- Las horas de reloj del "ledger" son teóricas sobre un sobre de 50B tokens, no ejecuciones medidas; no deben interpretarse como rendimiento real.
- No hay soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/AvrovaDonz/CAT-YOKO
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B-Base
- Código de entrenamiento: https://github.com/AvrovaDonz2026/CAT-YOKO
- Kernels y evidencia: https://huggingface.co/AvrovaDonz/CAT-YOKO-KERNEL
- Snapshot B0 (instrucciones): https://huggingface.co/AvrovaDonz/CAT-YOKO/blob/main/checkpoints/b0-rocm-realtext/step-81864/README.md
- Manifiesto del snapshot: https://huggingface.co/AvrovaDonz/CAT-YOKO/blob/main/checkpoints/b0-rocm-realtext/step-81864/release.json
- Pesos del snapshot (trainable): https://huggingface.co/AvrovaDonz/CAT-YOKO/blob/main/checkpoints/b0-rocm-realtext/step-81864/trainable.pt
- Pesos del snapshot (weights-only): https://huggingface.co/AvrovaDonz/CAT-YOKO/blob/main/checkpoints/b0-rocm-realtext/step-81864/weights-only.pt
- Logs B200: https://github.com/AvrovaDonz2026/CAT-YOKO/tree/main/artifacts/vast-b200
- Logs RTX 6000D: https://github.com/AvrovaDonz2026/CAT-YOKO/tree/main/artifacts/autodl-rtx6000d
- Logs RTX 3090: https://github.com/AvrovaDonz2026/CAT-YOKO/tree/main/artifacts/autodl-rtx3090
- Informes ROCm (entrenamiento real-text): https://github.com/AvrovaDonz2026/CAT-YOKO/tree/main/artifacts/rocm-rx7900xtx
- Comprobaciones de operadores ROCm: https://github.com/AvrovaDonz2026/CAT-YOKO/tree/main/operators/rocm
