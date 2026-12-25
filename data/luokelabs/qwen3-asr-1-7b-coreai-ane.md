# luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE

## Resumen

Qwen3-ASR-1.7B-CoreAI-ANE es una portación experimental del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B (desarrollado originalmente por Qwen, el equipo de Alibaba) al Apple Neural Engine (ANE) mediante el framework Core AI. La publica luokelabs como lanzamiento de investigación, con el objetivo de ejecutar el pipeline completo de audio a texto de forma íntegra en la NPU de los chips Apple, tanto en macOS 27 como en iOS 27, sin depender de la GPU.

El modelo base tiene 1.700 millones de parámetros y cubre el pipeline completo: un codificador de audio con ventana de 8 segundos (24 capas, 104 tokens, enmascarado) y un decodificador de texto con caché KV gestionada por el host. La versión v2 (diciembre de 2026) reduce el codificador de 606 MB a 219 MB, cambia `k_proj` a INT8, amplía la calibración a chino, inglés y mezcla de ambos, y rebaja el consumo de memoria en iPhone 17 Pro Max de 1.816 MB a 1.384 MB.

Su relevancia radica en que demuestra que un modelo ASR de 1,7B puede ejecutarse en el ANE con latencias de 70–79 ms (p50) en un Mac mini M6, aproximadamente 1,8 veces más rápido que MLX sobre GPU, con un 63% menos de energía por dictado y sin throttling térmico apreciable en carga sostenida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (codificador de audio de 24 capas + decodificador de texto con KV cache) |
| Parámetros totales | 1.7B (modelo base Qwen3-ASR-1.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 8 s (104 tokens); KV cache fija de 512 tokens (≈25–30 s de habla) |
| Tipos de cuantización | Codificador: LUT mixta 4/6/8-bit; decodificador: GPTQ 4-bit LUT por 8 filas + `k_proj` y `down_proj` en INT8 por canal; embeddings en FP16 |
| Idiomas soportados | Chino (zh) e inglés (en), con calibración en mezcla zh/en; benchmarks también en coreano y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`*.aimodel`), Core ML (`e17m.mlmodelc` en v1), `embed.f16` (FP16 raw), tokenizer y configs JSON |

## Arquitectura y entrenamiento

El modelo es una cuantización y portación del Qwen3-ASR-1.7B original de Qwen, adaptada específicamente para el Apple Neural Engine mediante Core AI. El pipeline consta de dos partes diferenciadas. El codificador de audio (`e17m.aimodel`) procesa ventanas de 8 segundos con 24 capas y produce 104 tokens enmascarados; sus pesos usan una LUT mixta de 4, 6 y 8 bits, y la función GELU se reescribe como aproximación sigmoidea para evitar el error de GELU que presenta el ANE. El decodificador (`cai_q4m/`) se divide en cuatro chunks de 7 capas cada uno, con una cabeza LM en cuatro partes (`head.aimodel`), cuantización GPTQ 4-bit LUT por cada 8 filas, `k_proj` y `down_proj` en INT8 por canal, y escalado estático `/128`–`*128` para acomodar las activaciones masivas características de Qwen3.

La innovación técnica más destacable es la decodificación especulativa con verificación en el ANE y reutilización entre borradores (*cross-draft reuse*), que permite alcanzar 32 tok/s en iPhone 17 Pro Max y reducir el tiempo hasta el primer token a 75 ms. El embeddings se sirve desde una tabla FP16 cruda (`151936 × 2048`) diseñada para lookup con `mmap` sin consumo de RAM. La calibración de cuantización se hizo con datos de habla en chino, inglés y mezcla de ambos. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en la portación.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino e inglés, con soporte de audio mixto zh/en.
- Pipeline completo de audio a texto dentro del ANE, sin uso de GPU.
- Decodificación especulativa con borrador y reutilización entre borradores para reducir latencia.
- Lista de palabras clave (*hot-word list*) y detección automática de idioma; en v2 se eliminan los 30 clips que devolvían idioma "None" sobre 78.
- Ejecución en segundo plano con pantalla bloqueada en iOS (21/21 clips exactos en modo silencioso).
- Recarga en caliente del decodificador en 0,36 s (frente a 26 s de compilación inicial).
- No se ha documentado soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado en streaming en macOS: el modelo procesa ventanas de 8 s con KV cache de 512 tokens y alcanza 79 ms p50 en AISHELL, adecuado para dictado continuo con baja latencia percibida.
- Transcripción en segundo plano en iOS: al mantenerse activo con la pantalla bloqueada (21/21 clips exactos), sirve para notas de voz, grabaciones de reuniones o captura continua sin que el sistema termine el proceso.
- Reconocimiento de voz bilingüe zh/en en dispositivos Apple: la calibración mixta y la detección automática de idioma permiten transcribir conversaciones con cambio de idioma sin configuración previa.
- Asistentes de voz en el dispositivo con requisitos de privacidad: al ejecutarse íntegramente en el ANE sin enviar audio a la nube, encaja en escenarios regulados o sensibles.
- Aplicaciones de accesibilidad en iPhone y Mac: la latencia de 75 ms hasta el primer token y el consumo de ~3 J por grabación permiten subtitulado en tiempo real con impacto mínimo en batería.
- Investigación en eficiencia energética de ASR: el modelo sirve como referencia reproducible para comparar ANE frente a GPU (MLX) en latencia, energía y throttling térmico.
- Integración en pipelines de transcripción en macOS 27: la API de Core AI y el runtime Swift compartido (roundtable-demo) facilitan incrustar el modelo en apps nativas.

## Benchmarks y rendimiento

Resultados medidos con v1 en Mac mini M6 (32 GB, macOS 27.0.1), 300 ítems de habla real:

| Configuración | Memoria residente | Precisión 300 ítems | AISHELL / CV / ASCEND | p50 / p90 final |
|---|---:|---:|---|---:|
| GPU MLX 8-bit (+ draft) | 3.0–3.5 GB | 95.57% | 98.86 / 92.64 / 92.20% | 146 / 193 ms |
| ANE Core AI INT8 (+ draft + reuse) | ≈2.7 GB | 95.46% | 98.77 / 92.45 / 92.20% | 79 / 107 ms |
| ANE Core AI 4-bit + `down_proj` INT8 (v1) | ≈2.1 GB | 95.35% | 98.82 / 92.38 / 91.56% | 70 / 131 ms |

En iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.2.1), 21 clips de habla real sin borrador:

| Métrica (mediana, anchos de bit equivalentes) | ANE (Core AI, v1) | GPU (MLX Swift) | GPU (Core AI / MPSGraph) |
|---|---:|---:|---:|
| Codificador (8 s) / Prefill | 20 ms / 54 ms | 30 ms / 134 ms | 57 ms / 435 ms |
| TTFT | 75 ms | ≈165 ms | 490 ms |
| Velocidad de decodificación | 32 tok/s | 36 tok/s | 3.7 tok/s |
| Total por grabación (sin draft) | 378 ms | ≈530 ms | 3.2 s |
| Throttling en carga sostenida | 33 → 36 ms (+9–10%, 3 min) | 27 → 35 ms (+28%, 1,5 min) | Throttling térmico severo en 1,5 min |
| Memoria app / CPU | 1.8 GB / 0.05 cores | 1.6 GB / 0.40 cores | 2.8 GB / 0.45 cores |
| Energía neta por grabación | ≈3.0 J (6.7 W) | ≈5.1 J (9.0 W) | ≈26 J (5.8 W) |
| Recarga en caliente del decodificador | 0.36 s (26 s primera compilación) | 0.96 s | 15 s |

Precisión por idioma en iPhone (300 clips en chino): 95,37% en v2 frente a 95,46% en v1; coreano 94,95% y japonés 90,71% en v2 (frente a 93,83% y 91,53% en v1, con solo 75 clips en japonés). En M6, v2 obtiene 95,40% sobre los mismos 300 ítems. La latencia, energía y comparación con GPU no se han vuelto a medir para v2.

## Requisitos de hardware

- Requiere macOS 27 (Apple Silicon) o iOS 27 (A17 Pro o superior) con el framework Core AI de Apple.
- Primera carga: compilación en dispositivo de unos 60 s para los seis ficheros en iPhone 17 Pro Max; cargas posteriores en menos de 1 s.
- Memoria de aplicación en iPhone 17 Pro Max: 1.384 MB en v2 (1.816 MB en v1) solo para reconocimiento de voz.
- Memoria residente en Mac mini M6: ≈2,1 GB con decodificador 4-bit + `down_proj` INT8; ≈2,7 GB con INT8.
- No cabe en GPU consumer x86 convencional: el formato `*.aimodel` es específico de Core AI y no es portable a CUDA, ROCm ni llama.cpp.
- Opciones de despliegue: Core AI en macOS/iOS; la versión v1 usa Core ML (`e17m.mlmodelc`) y se descarga con `--revision v1`. No hay soporte documentado para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 70–79 ms p50 (Mac mini M6, AISHELL), 75 ms TTFT y 32 tok/s en iPhone 17 Pro Max; 378 ms totales por grabación sin borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-CoreAI-ANE (este) | 1.7B (cuantizado 4/6/8-bit + INT8) | Ventana 8 s, KV 512 tokens | 95,4% en 300 ítems (M6); 95,37% en iPhone | Apache 2.0 | Hugging Face, requiere macOS/iOS 27 + Core AI |
| Qwen3-ASR-1.7B (base) | 1.7B | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |
| GPU MLX 8-bit (+ draft) sobre el mismo modelo | 1.7B | KV 512 tokens | 95,57% en 300 ítems (M6) | Apache 2.0 | Runtime MLX en Apple Silicon |
| GPU Core AI / MPSGraph | 1.7B | KV 512 tokens | No disponible | Apache 2.0 | Core AI sobre GPU |

No se dispone de datos comparativos con otros modelos ASR de tamaño similar (por ejemplo, Whisper o Parakeet) en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento de investigación de Luoke Labs: no está integrado en productos en producción y no hay garantías de soporte ni actualizaciones.
- Capacidad KV fija de 512 tokens en `cai_q4m`, suficiente solo para unos 25–30 s de habla; no apto para transcripciones largas sin segmentación.
- Incompatible con el código de v1: el codificador cambió de nombre y formato (`e17m.mlmodelc` → `e17m.aimodel`); hay que descargar `--revision v1` para el código antiguo.
- Solo soporta chino e inglés de forma oficial; el rendimiento en japonés (90,71%) y coreano (94,95%) se midió con muestras pequeñas (75 clips en japonés) y no es concluyente.
- Requiere macOS 27 o iOS 27 con Core AI, lo que excluye dispositivos anteriores a A17 Pro y versiones anteriores del sistema.
- La cuantización 4-bit del decodificador y la aproximación sigmoidea de GELU pueden introducir degradaciones menores frente al modelo base en dominios acústicos no representados en la calibración.
- Riesgo de alucinación en segmentos de audio con ruido o silencio; la lista de palabras clave ayuda pero no elimina el problema.
- La licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de garantías desaconsejan su uso en producción sin validación propia.
- En iOS, el sistema puede terminar procesos en segundo plano si no se gestiona correctamente; el modo de pantalla bloqueada funciona en las pruebas (21/21) pero no está garantizado por Apple.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Write-up y benchmarks completos (LN-0008): https://github.com/luokelabs/luoke-research
- Runtime Swift compartido macOS/iOS: https://github.com/luokelabs/roundtable-demo
- Licencia: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE/blob/main/LICENSE
