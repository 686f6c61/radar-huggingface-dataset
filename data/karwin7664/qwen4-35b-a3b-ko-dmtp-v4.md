# karwin7664/Qwen4-35B-A3B-KO-DMTP-v4

## Resumen
Qwen4-35B-A3B-KO-DMTP-v4 es un borrador especulativo (drafter) de 5 capas y ruta paralela basado en DMTP (Diffusion-MTP) que acompaña al modelo objetivo Qwen4-35B-A3B. Lo publica el usuario karwin7664 en Hugging Face, que lo reentrena sobre los pesos del Qwen4-35B-A3B oficial del 7 de diciembre (commit e45bb95) y sobre una cuantización propia bilingüe coreano-inglés (VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw con LoRA coreana m=0.15). No es un modelo de chat autónomo: es una pieza auxiliar que predice tokens futuros para acelerar la decodificación especulativa del modelo grande.

La arquitectura se describe con H = 2048, anchura intermedia 6144, 16 cabezas de atención, ventana deslizante de 2048 tokens, tamaño de bloque 8 y toma de taps en las capas 20, 24, 28, 32 y 36 (tap_mode attn_mix). El checkpoint contiene 84 tensores en BF16 (model.safetensors) y ocupa unos 770 MiB (807 MB) en el repositorio; los metadatos del Hub indican 403.551.488 parámetros en los pesos completos.

Su relevancia es de nicho pero concreta: el autor afirma mejoras frente a DMTP-v3 de hasta +13,27 tok/s (+5,0 %) en el banco bench12 con la cuantización FITQ-5.1bpw y aceptación esperada creciente, además de estar entrenado específicamente para el dialecto coreano-inglés y para GPUs Volta (V100) mediante su propia pila de inferencia, VoltaXceed/CUDAXceed.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas; borrador paralelo DMTP (Diffusion-MTP) acondicionado a nivel T1, con taps de atención en las capas 20, 24, 28, 32 y 36 del modelo objetivo (tap_mode = attn_mix) |
| Parametros totales | 403.551.488 (según metadatos de pesos completos del Hub); 84 tensores BF16 |
| Parametros activos | No disponible (no es un modelo estándar de mezcla de expertos; el nombre A3B corresponde al modelo base Qwen4-35B-A3B) |
| Longitud de contexto | No disponible como ventana del drafter; el componente de atención usa sliding_window = 2048 |
| Tipos de cuantizacion | No disponible en el checkpoint (pesos publicados en BF16); el modelo base asociado se distribuye en FITQ-5.1bpw |
| Idiomas soportados | Coreano (ko) e inglés (en); el vocabulario borrador empaquetado qwen4_ko_vocab64k_ids.txt cubre hangul y núcleo de inglés, código y matemáticas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 84 tensores BF16) |

## Arquitectura y entrenamiento
Qwen4-35B-A3B-KO-DMTP-v4 es un drafter especulativo de tipo Diffusion-MTP que consume representaciones intermedias del modelo objetivo (taps de atención de cinco capas y la representación final mezclada) y genera continuaciones en bloque de hasta 8 tokens en paralelo. Internamente usa 5 capas con dimensión oculta 2048, anchura intermedia 6144, 16 cabezas y atención con ventana deslizante de 2048. El condicionamiento T1 enlaza la predicción con la distribución del nivel 1 del modelo objetivo, y el cabezal lm_head se reutiliza fusionado.

El entrenamiento se hizo por destilación estrictamente on-policy sobre 3.500 secuencias emparejadas coreano-inglés capturadas en modo greedy desde VoltaXceed (con --no-relax --lang-guard auto). Las trayectorias consisten en pares D2TAP02 (5 taps attn_mix más final_mixed) y MTPHID1 (representación post-norm del MTP embebido del commit e45bb95). El profesor fue la variante cuantizada VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw (T5/T5, SQNR 27,95 dB) con la LoRA coreana m=0.15 fusionada, y el cabezal de entrenamiento usa esa misma suma m=0.15 (best_ko_lora_m015.pt). En la validación de humo reportada se alcanza una coincidencia con el lm_head del profesor del 97,64 % y mtp_t1_acc del 78,12 %. No se documentan datos de RLHF ni DPO.

## Capacidades
- Generación de continuaciones de tokens como borrador especulativo para el modelo objetivo Qwen4-35B-A3B, con predicción paralela de bloques de 8 tokens.
- Decodificación especulativa bilingüe orientada a coreano e inglés, con vocabulario borrador empaquetado de 64K entradas que prioriza hangul y cubre inglés, código y matemáticas.
- Integración con el motor VoltaXceed/CUDAXceed y con los checkpoints cuantizados KO-FITQ-5.1bpw del mismo autor.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No es un modelo generativo autónomo: no debe usarse sin el modelo objetivo al que está condicionado.

## Casos de uso
- Aceleración de inferencia de Qwen4-35B-A3B en producción: el drafter predice bloques en cada paso y el modelo objetivo valida en paralelo; el autor reporta 279,45 tok/s frente a 266,18 tok/s con DMTP-v3 en el banco bench12 sobre V100.
- Despliegue en hardware Volta heredado: el drafter está diseñado junto con VoltaXceed para GPUs V100 (sm_70) y elimina la necesidad de una GPU Ampere o Hopper para aprovechar la decodificación especulativa.
- Ejecución con cuantizaciones de 5,1 bits: al entrenarse contra FITQ-5.1bpw, las tasas de aceptación se validan con el checkpoint de bajo presupuesto de memoria en lugar de un FP16 ideal.
- Asistencia en contexto bilingüe coreano-inglés: el vocabulario borrador y las trayectorias de destilación se centran en coreano (hangul completo) e inglés, lo que lo hace adecuado para servidores de traducción o atención al cliente en ambos idiomas.
- Investigación sobre decodificación especulativa: el repositorio incluye métricas de entrenamiento (metrics_dmtp.json) y datos emparejados D2TAP02/MTPHID1 que permiten reproducir y comparar variantes del método.
- Servicios con presupuesto de memoria muy ajustado: 807 MB de pesos BF16 y 5 capas permiten añadir el drafter de forma marginal junto a una cuantización de 5,1 bpw del modelo objetivo.

## Benchmarks y rendimiento
| Métrica | DMTP-v3 | DMTP-v4 | Delta |
|---|---|---|---|
| Soft-KL de validación (nats) | 3,3048 | 3,0838 | -0,221 |
| Coincidencia en posición 1 | 62,83 % | 66,47 % | +3,64 puntos porcentuales |
| Aceptación esperada DMTP | 1,158 | 1,261 | +8,9 % |
| Throughput bench12 Relax FITQ-5.1bpw (tok/s) | 266,18 | 279,45 | +13,27 (+5,0 %) |
| Factor de aceptación tau | 2,802 | 2,977 | +0,175 |

Condiciones reportadas de la comparativa: 4 x V100-SXM2-16GB NVLink (GPUs 2, 3 y 5 a 877,5 MHz de stock, GPU 4 a 1.053 MHz) más 1 x V100 auxiliar (GPU 1 a 1.026 MHz), VoltaXceed fe1dae9, --lang-guard auto, vocabulario borrador de 64K, 0 fallos y ECC DBE = 0. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas, ya que el checkpoint es un drafter y no un modelo evaluable de forma independiente.

## Requisitos de hardware
- VRAM estimada para el drafter: aproximadamente 0,8 GB en BF16; no se documenta cuantización del propio drafter.
- VRAM total necesaria incluyendo el objetivo: depende de la cuantización de Qwen4-35B-A3B (por ejemplo, FITQ-5.1bpw), no especificado en la información disponible.
- GPU validadas: V100-SXM2-16GB (Volta, sm_70), con soporte anunciado en los forks de CUDAXceed para Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- Encaje en GPU de consumo: no se documenta una prueba en RTX 30/40/50; el empaquetado por arquitectura sugiere compatibilidad nominal vía AdaXceed, AmpereXceed o BlackwellXceed, pero sin datos verificados.
- Opciones de despliegue: VoltaXceed y el hub CUDAXceed del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 279,45 tok/s con factor tau de 2,977 en bench12 con 4 x V100 y cuantización FITQ-5.1bpw; no se reportan latencias por petición ni datos en otras GPUs.

## Comparativa con modelos similares
| Modelo | Tipo | Parámetros | Ventana | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-DMTP-v4 | Drafter especulativo DMTP de 5 capas | 403.551.488 (84 tensores BF16) | Sliding window 2048 en atención | Apache-2.0 | Tau 2,977 y 279,45 tok/s en bench12 sobre V100 con FITQ-5.1bpw |
| Qwen4-35B-A3B-KO-DMTP-v3 | Versión anterior del mismo drafter | No disponible | No disponible | Apache-2.0 | Tau 2,802 y 266,18 tok/s en bench12 |
| MTP embebido oficial de Qwen4-35B-A3B (commit e45bb95, blk.40) | Cabezal MTP incluido en el modelo base | No disponible | No disponible | Apache-2.0 (según modelo base) | Se usa como profesor y referencia de paridad; valores numéricos no disponibles |
| Qwen/Qwen4-35B-A3B | Modelo base objetivo | 35B totales y A3B activos según nomenclatura del repositorio | No disponible | No disponible en la información proporcionada | No disponible |

No hay datos suficientes para comparar con drafters de otros ecosistemas (por ejemplo, EAGLE o Medusa).

## Limitaciones y advertencias
- El checkpoint es un drafter condicionado al modelo objetivo; no puede usarse como generador independiente y carece de sentido sin Qwen4-35B-A3B y los taps correspondientes.
- Solo cubre coreano e inglés: no hay soporte documentado para español ni otros idiomas, y el vocabulario borrador de 64K prioriza hangul.
- Las métricas publicadas las proporciona el autor y se han medido en una configuración concreta (4 x V100, VoltaXceed fe1dae9, vocabulario 64K); no se dispone de validación independiente.
- El drafter se entrenó contra una cuantización específica (FITQ-5.1bpw con LoRA m=0.15) y el MTP oficial del commit e45bb95; en otros checkpoints del modelo base las tasas de aceptación pueden degradarse.
- El repositorio de pesos (0,8 GB) es pequeño para un modelo de 35B; cualquier despliegue real debe completarse con el modelo base de Qwen4-35B-A3B y los scripts de VoltaXceed.
- Riesgo de incompatibilidad con los motores mayoritarios (vLLM, llama.cpp, Ollama, TGI): la información disponible solo describe compatibilidad con la pila CUDAXceed.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar que los términos del modelo base Qwen4-35B-A3B y de la cuantización derivada no impongan condiciones adicionales; la licencia del base no figura en la información proporcionada.
- Los valores de métricas citados (Soft-KL, tau, tok/s) corresponden al caso bench12 Relax; no hay datos de otras cargas de trabajo ni de casos con contexto largo.
- El card incluye instrucciones de marketing y enlaces al ecosistema del autor; deben tratarse como información del publicador, no como garantías de rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v4
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed (V100 / Titan V): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- X (Twitter) del proyecto: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
