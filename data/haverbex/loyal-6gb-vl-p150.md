# Haverbex/Loyal-6GB-VL-P150

## Resumen
Loyal-6GB-VL-P150 es un port multimodal a Tenstorrent Blackhole P150 que combina un decodificador ternario Qwen3.8-27B de arquitectura híbrida Gated DeltaNet + GQA (26,9B parámetros) con una torre de visión ViT de 27 capas. El repositorio lo mantiene Haverbex sobre el modelo base de LoyalAI, e incluye además un kit de entrenamiento LoRA en dispositivo (adaptadores de 3,93 MB) orientado a la adaptación a interfaces de software desconocidas y a la gestión de excepciones poco frecuentes.

El valor del paquete es doble: por un lado es una implementación nativa en TT-NN, sin kernels C++ personalizados, que esquiva la ausencia de soporte de tipos MXINT2/MXINT4/MXFP4 por parte de `ttnn 0.85.0` en Blackhole mediante trucos de Hadamard y reordenamiento de cabezales; por otro, documenta todas las verificaciones. Es importante señalar que toda la validación es de simulación con `tenstorrent/ttsim` configurado como P150 y que el propio autor indica `real_silicon_verified = false`: no hay medición sobre silicio físico.

La relevancia ahora es experimental: es un ejemplo de portado y de flujo de entrenamiento en hardware alternativo a GPU, no un modelo listo para producción generalista según la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder híbrido Gated DeltaNet + GQA de 64 capas, más torre de visión ViT de 27 capas |
| Parametros totales | 26,9B (decodificador ternario); torre de visión 333 tensores BF16 `model.visual.*` (0,88 GiB de pesos) |
| Parametros activos | No disponible (no se declara que la arquitectura sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternario (trits `{-1, 0, +1}`); en P150: `bfp8_exact` (`BFLOAT8_B`) y `bfp4_fast` (`BFLOAT4_B` con escala media por fila); GGUF Q3_K para cabecera LM |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base empaquetado), safetensors para adaptadores LoRA; formato especifico de pesos para TT-NN no disponible |

Otros datos del repositorio: tamaño del repo 7,1 GB, pipeline `image-text-to-text`, modelos base `LoyalAI/loyal-6gb` y `Qwen/Qwen3.8-27B`.

## Arquitectura y entrenamiento
El decodificador sigue la arquitectura híbrida Gated DeltaNet + GQA de Qwen3.8-27B, con pesos ternarios y 64 capas. El portado en TT-NN utiliza cuatro técnicas principales: plegado offline de signos de Hadamard (`W_rot = W_f * D`) con transformada Walsh-Hadamard de bloque-1024 `H_32 ⊗ H_32` en Tensix; reordenamiento de cabezales `gdn_v_grouped` con permutación `(rep=3, n_k=16, 128) -> (n_k=16, rep=3, 128)` antes de `H_1024` y `ssm_out`; dos modos de precisión nativos (`bfp8_exact` por defecto y `bfp4_fast` opcional con sharding en 8 bancos GDDR6 y `MatmulMultiCoreReuseMultiCastDRAMShardedProgramConfig`); y precisió FP32 en LayerNorm, residuales y GELU tanh con HiFi4 para soportar activaciones outlier de hasta ~5.800.

La torre de visión proviene de Qwen3.8-27B (27 capas, `head_dim = 72`) y usa una matmul de bloque sesgado `72×72` (`R_72`) para `rotate_half` exacto con error máximo 0,0, relleno de ceros en el MLP (`4304 -> 4320`) y pesos en BF16. En cuanto a entrenamiento, no hay información sobre corpus, número de tokens, composición del dataset ni si se aplicó RLHF/DPO al modelo base. Lo que sí se documenta es un flujo de ajuste LoRA en dispositivo: 25 pasos de AdamW con `r=16` en FP32, con paridad de gradientes frente a PyTorch (`dA_pcc = 0,999871`, `dB_pcc = 0,999868`, `dX_pcc = 0,997285`), reducción de pérdida de 0,5644 a 0,0311 (-94,5 %) y precisión de enrutamiento de recuperación de 0/8 a 8/8. Todas estas cifras son de `ttsim`, no de silicio real.

## Capacidades
- Comprensión de imagen y texto (`image-text-to-text`) mediante la torre de visión ViT de 27 capas.
- Generación de texto conversacional; el repositorio declara compatibilidad con endpoints.
- Razonamiento multimodal de entrada imagen + texto como base para agentes.
- Adaptación en dispositivo mediante LoRA: el kit permite entrenar adaptadores hot-swappables de 3,93 MB para pantallas de aplicaciones no vistas y recuperación de excepciones raras.
- Ajuste fino de rutas de llamada a herramientas ("recovery routing tool calls") según el caso de verificación del kit.
- Multilingüe limitado: solo inglés.
- No se documentan capacidades de audio, ni modos de razonamiento explícito, ni function calling en la inferencia base más allá de lo descrito en el kit de entrenamiento.

## Casos de uso
- Automatización de interfaces heredadas: el kit LoRA está pensado para adaptar el modelo a pantallas de ERP heredados o modales PLC/SCADA no vistas durante el preentrenamiento, entrenando adaptadores de 3,93 MB que se recargan con `max_diff = 0.0`.
- Recuperación de errores excepcionales en agentes: el flujo verificado en simulación pasa la precisión de enrutamiento de 0/8 a 8/8 tras 25 pasos, lo que permite a un agente reagrupar llamadas a herramientas ante excepciones poco frecuentes.
- Investigación en hardware alternativo: sirve para evaluar el rendimiento relativo de TT-NN frente a GPU con un modelo ternario grande, usando las cotas de roofline analíticas (53,6–76,5 ms/tok en `bfp8_exact`; 30,3–43,3 ms/tok en `bfp4_fast`) como referencia de planificación.
- Prototipado de visión-lenguaje sobre Blackhole: la torre ViT con 0,88 GiB en BF16 y 0,908 GiB medidos por el allocator encaja en el presupuesto de DRAM del P150 (26,53/31,87 GiB en `bfp8_exact`, con 5,33 GiB libres).
- Experimentación con cuantización extrema: los modos `bfp8_exact` y `bfp4_fast` permiten comparar calidad (PCC mínimo 0,999335 y 0,967688 respectivamente) frente a consumo de memoria en la misma placa.
- Adaptación de agentes de operación de software: la receta de dataset y selección de objetivos incluida en `04_exception_dataset_recipe.png` permite reproducir un pipeline de entrenamiento en dispositivo sin GPU, útil para despliegues en entornos con hardware restringido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente verificaciones de paridad numérica frente a implementaciones de referencia y presupuestos analíticos de roofline:

| Componente | Modo / configuracion | PCC minimo | Rel RMSE | Resultado |
|---|---|---:|---:|---|
| ViT en host vs `transformers 5.27.1` | 27/27 capas FP32 | 0,9999996 | 2,2e-5 | PASS |
| Torre ViT (ttsim) | 27/27 capas, BF16 W + FP32 LN/HiFi4 | 0,999737 | 0,0229 | PASS |
| Decoder `blk.0..3` encadenado | `bfp8_exact` | 0,999754 | 0,010–0,035 | PASS |
| Decoder `blk.31, 62, 63` profundas | `bfp8_exact` | 0,999335 | 0,041–0,054 | PASS |
| Decoder `blk.0..3` encadenado | `bfp4_fast` (DRAM-sharded) | 0,983140 | 0,071–0,206 | Opt-in |
| Decoder `blk.31, 62, 63` profundas | `bfp4_fast` (DRAM-sharded) | 0,967688 | 0,147–0,255 | Opt-in |
| Cabecera LM `[0:4096]` | Q3_K -> `BFLOAT8_B` | 0,999967 | 0,00886 | PASS |
| Entrenador LoRA en dispositivo | AdamW 25 pasos, `r=16`, FP32 | dA 0,999871 | perdida -94,5 % | PASS |
| Smoke run empaquetado | `verify_lora_kit.py` en montaje de solo lectura | dA 0,999871 | perdida -94,5 % | PASS |

Mediciones del allocator P150 (en simulación): `vit_27_layers` usa 974.422.016 bytes (0,908 GiB); DRAM total en `bfp8_exact` 26,53/31,87 GiB con 5,33 GiB libres; en `bfp4_fast` 15,44/31,87 GiB con 16,43 GiB libres. La latencia declarada es una cota analítica de ancho de banda (bytes / 512 GB/s) y no una medición física.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole P150 (rejilla Tensix de 12×10, 8 bancos GDDR6, 31,87 GiB de DRAM).
- Presupuesto de DRAM: 26,53 GiB en `bfp8_exact` (5,33 GiB libres) y 15,44 GiB en `bfp4_fast` (16,43 GiB libres); la torre ViT consume 0,908 GiB.
- No procede hablar de VRAM de GPU: no se documenta despliegue en GPU ni en tarjetas de consumo. El único entorno de ejecución verificado es `tenstorrent/ttsim` con configuración P150.
- Opciones de despliegue: TT-NN nativo sobre `tt-metal`/`ttnn 0.85.0`, con hook de metal trace (`use_trace=True`) que se salta automáticamente con `TT_METAL_SLOW_DISPATCH_MODE=1`; `vllm`, `llama.cpp`, `Ollama` o `TGI` no se documentan.
- Latencia: cotas analíticas de 53,6–76,5 ms/tok (`bfp8_exact`) y 30,3–43,3 ms/tok (`bfp4_fast`); rendimiento real en silicio no disponible.
- Entrenamiento LoRA: flujo de 25 pasos AdamW verificado en el simulador con adaptadores de 3,93 MB; requisitos de tiempo real no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad / hardware |
|---|---|---|---|---|---|
| Loyal-6GB-VL-P150 (este) | 26,9B ternarios + ViT 27 capas | No disponible | Híbrida Gated DeltaNet + GQA, TT-NN | Apache-2.0 | Solo simulación ttsim (P150); 0 descargas, 0 likes |
| LoyalAI/loyal-6gb | No disponible | No disponible | Decoder ternario Qwen3.8-27B | Apache-2.0 | Modelo base; hardware no especificado |
| Qwen/Qwen3.8-27B | No disponible en la ficha | No disponible | Híbrida Gated DeltaNet + GQA, ViT 27 capas | Apache-2.0 | Modelo base del ViT y de la arquitectura |
| Otros modelos multimodales ajustables en dispositivo | No disponible | No disponible | No disponible | No disponible | No disponible en la información dada |

La comparativa fiable se reduce a los dos modelos base referenciados en el repositorio; no hay datos de rendimiento común que permitan equipararlos con alternativas de terceros.

## Limitaciones y advertencias
- Todo el rendimiento y la precisión están verificados solo en el simulador `tenstorrent/ttsim`. El autor declara explícitamente `real_silicon_verified = false`: no hay medición sobre P150 físico.
- Las cifras de `ms/tok` son cotas analíticas de ancho de banda, no latencias medidas; no deben usarse como prestaciones reales en producción.
- El modo `bfp4_fast` degrada la fidelidad numérica de forma notable (PCC mínimo 0,967688 en capas profundas y deriva de escala por fila reconocida); su uso continuado requiere validación propia.
- El modelo solo declara soporte de inglés; no hay evidencia de calidad multilingüe.
- No hay datos de sesgos, de tasa de alucinación ni de evaluaciones de seguridad publicados.
- La licencia Apache-2.0 permite uso comercial, pero el port es una contribución experimental con cero descargas y cero likes en el momento del análisis.
- La dependencia de `ttnn 0.85.0` y del conjunto `tt-metal` implica compatibilidad frágil con futuras versiones del stack.
- El kit de entrenamiento LoRA está verificado con tareas muy concretas (recuperación de excepciones y adaptación de pantallas); la généralización fuera de esos escenarios no está medida.
- El modelo no incluye información sobre longitud de contexto real ni sobre comportamiento en conversaciones largas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Haverbex/Loyal-6GB-VL-P150
- Modelo base decodificador: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo base de origen (arquitectura y torre de visión): https://huggingface.co/Qwen/Qwen3.8-27B
- Notebook del kit de entrenamiento LoRA (ruta en el repo): `notebooks/Loyal_6GB_VL_P150_LoRA_Training_Kit.ipynb`
- Verificaciones en el repo: `verification/lora_verify.json`, `verification/p150_compat.json`, script `verify_lora_kit.py`
- Recursos gráficos referenciados: `assets/tenstorrent-boot-light-60fps.webp`, `assets/training_kit/01_architecture_p150_map.png`, `assets/training_kit/02_unfamiliar_screen_adaptation.webp`, `assets/training_kit/03_tensix_lora_backprop_flow.webp`, `assets/training_kit/04_exception_dataset_recipe.png`
- No se han encontrado en la información disponible papers, blogs ni demos externos adicionales.
