# karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4

## Resumen

BX-NemoChonk-Flash-422B-Pruned-MXFP4 es una conversión a GGUF v3 de la arquitectura NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por el usuario karwin7664 bajo el ecosistema CUDAXceed/BlackwellXceed. Se trata de un modelo MoE grande, con backbone denso y torre de visión de tipo Pixtral, cuantizado a MXFP4 en los expertos enrutados y a Q8_0 en las capas densas, y podado por neurona muerta expert por experto.

El formato está orientado de forma explícita a GPU NVIDIA Blackwell (sm_120a/sm_121a, es decir RTX 50, B200, RTX PRO 6000 y DGX Spark), con kernels nativos para tensor cores de 5.ª generación en FP4/MXFP8 y soporte de descarga híbrida a CPU con AVX2/FMA. El conjunto ocupa 184,20 GiB en 11 shards, más un sidecar MTP de 5,85 GiB y otro de visión BF16 de 3,16 GiB.

Su relevancia actual es acotada pero específica: es una referencia práctica de cómo comprimir un MoE de gran tamaño eliminando neuronas muertas de ReLU² y reempaquetando cada experto a un múltiplo de 64, manteniendo el resto del modelo en precisiones más altas (BF16/F32) para tensores sensibles. La licencia mistral-5-ecosystem-open-weight-license condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido con backbone denso, capas SSM y torre de visión Pixtral (30 capas); "Per-Expert Ragged pad64" en los expertos enrutados |
| Parámetros totales | No disponible en la model card (la poda elimina 67,15B de parámetros por neuronas muertas) |
| Parámetros activos | No disponible; el nombre del modelo base indica A24B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MXFP4 en expertos enrutados, Q8_0 en capas densas, BF16 y F32 en tensores sensibles |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con fichero LICENSE.md) |
| Formato de pesos | GGUF v3 (11 shards), GGUF para MTP y visión |

## Arquitectura y entrenamiento

El repositorio publica una conversión cuantizada del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, no una nueva fase de entrenamiento. La arquitectura combina un bloque MoE con expertos enrutados y capas de atención/SSM con tensores especiales (`ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias`), además de un indexador DSA y una torre de visión Pixtral de 30 capas.

La innovación principal es la poda de neuronas muertas por experto sobre ReLU²: se detectan filas completamente nulas en `ffn_up_exps.weight` (`w1`) o columnas nulas en `ffn_down_exps.weight` (`w2`), comprobando tanto nibbles `+0.0` como `-0.0`, y se compacta cada experto superviviente a `ceil_64(n_alive)`, con el resultado almacenado en `ffn_exp_ff` como I32[512]. El autor reporta 67,15B de parámetros eliminados y un 16,31 % de neuronas muertas. `w1` se conserva bit-exacto (0,0000000) mediante reordenación de nibbles de intercalado a SplitHalf32; `w2` es bit-exacto en los 5.166 expertos no podados y presenta SQNR ≥ 26,97 dB (coseno ≥ 0,99925) en los expertos tempranos compactados. Los tensores sensibles se mantienen en BF16 (SSM alpha/beta y el indexador DSA) o F32 (normas, router `ffn_gate_inp`, `exp_probs_b.bias`, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias`, `wide_res_*`).

## Capacidades

- Generación de texto y conversación a partir de un modelo multimodal de entrada imagen-texto.
- Procesado de imágenes mediante la torre de visión Pixtral incluida como sidecar BF16.
- Razonamiento multi-paso sustentado en capas SSM y mixtas, con sesión de decodificación especulativa mediante el sidecar MTP.
- Ejecución de MoE con enrutado por experto y caché LRU dinámica de expertos calientes en VRAM sobre capas ragged.
- Descarga híbrida CPU-GPU con AVX2/FMA sin copia para configuraciones de una sola GPU de 32 GB.
- Punto de entrada a través de motores CUDAXceed/BlackwellXceed, con soporte declarado para B200, RTX PRO 6000, serie RTX 50 y DGX Spark.
- Capacidades de llamada a herramientas (tool calling) no documentadas en la información disponible.

## Casos de uso

- Servicio multimodal en datacenter Blackwell: uso del modelo para procesar imágenes y texto a través de la torre Pixtral, aprovechando los kernels FP4/MXFP8 nativos de B200 o RTX PRO 6000 para prefill.
- Despliegue en RTX 5090 (32 GB): el backbone denso en Q8_0 ocupa ~15,13 GiB y los embeddings se quedan en host (1,46 GiB), liberando VRAM para KV cache y expertos calientes MXFP4 mediante la caché LRU y la descarga AVX2/FMA, según el autor.
- Generación especulativa con MTP en GPU única: el sidecar MTP (5,85 GiB) se mantiene 100 % en VRAM según la model card, lo que permite decodificación especulativa sin salir del acelerador.
- Investigación sobre poda de MoE: el formato "Per-Expert Ragged pad64" y la doble comprobación de ceros `+0,0`/`-0,0` sirven de referencia para caracterizar neuronas muertas en modelos grandes.
- Evaluación comparativa de cuantización MXFP4 frente a BF16: el autor documenta la reducción de VRAM en el backbone denso frente a 28 GiB en BF16, un caso útil para estudios de trade-off calidad/memoria.
- Puesta a punto de motores CUDA concretos (CUDAXceed, BlackwellXceed, AdaXceed, AmpereXceed): el repositorio actúa como artefacto de prueba para validar kernels y capas MoE híbridas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor sí aporta cifras de fidelidad de la conversión y prestaciones declaradas del motor: SQNR ~45,3 dB para el backbone denso Q8_0, SQNR ≥ 26,97 dB en los expertos podados, y rendimientos teóricos de 1.677 TFLOPS para MXFP4 en tensor cores Blackwell y 838 TFLOPS para MXFP8 en prefill. No se ofrecen resultados de MMLU, HumanEval, GSM8K ni test de calidad del modelo respecto al original.

## Requisitos de hardware

- VRAM total del conjunto principal: 184,20 GiB (197,78 GB) en 11 shards, frente a ~231 GiB sin podar según el autor.
- Sidecars adicionales: MTP 5,85 GiB y visión BF16 3,16 GiB.
- Backbone denso Q8_0: ~15,13 GiB de VRAM más 1,46 GiB de embeddings en host.
- GPU objetivo principal: NVIDIA Blackwell en cualquiera de sus variantes: B200, RTX PRO 6000, RTX 5090 (32 GB), DGX Spark.
- GPU compatibles en modo portátil según el ecosistema: Ada Lovelace (RTX 40, L40S, RTX 6000 Ada), Ampere (A100, RTX 30), Turing (T4, 2080 Ti) y Volta (V100).
- Cabe en consumer GPU? No entera; en una RTX 5090 cabe el backbone Q8_0, la caché de expertos calientes y el MTP, con el resto descargado a CPU y RAM de host mediante AVX2/FMA.
- Motores de despliegue recomendados: CUDAXceed (hub principal), BlackwellXceed (build nativo Blackwell) y adaptaciones portables AdaXceed, AmpereXceed, TuringXceed y VoltaXceed. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor cita sólo cifras teóricas de TFLOPS de kernels.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-NemoChonk-Flash-422B-Pruned-MXFP4 (este) | No disponible; 67,15B podados | No disponible | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | Indicado A24B en el nombre, no verificado | No disponible | No disponible | Mistral (original) | Hugging Face, modelo base |
| Versión sin podar (~231 GiB) | No disponible | No disponible | No disponible | Igual que el original | No disponible |

Los tres modelos comparten arquitectura y licencia base; la diferencia es la cuantización MXFP4/Q8_0 y la poda por neuronas muertas. No se han encontrado otras alternativas documentadas en la información disponible.

## Limitaciones y advertencias

- La poda elimina el 16,31 % de neuronas por experto y 67,15B de parámetros; el autor no publica evaluación de calidad frente al modelo original, sólo SQNR de los pesos.
- Los expertos tempranos compactados presentan SQNR ≥ 26,97 dB en `w2`, por debajo de las cotas bit-exactas de los no podados, lo que implica una posible degradación local no medida.
- El repositorio advierte que el recuento de parámetros no está verificado: no conviene inferir tamaño de pesos ni VRAM a partir de él.
- Requiere GPUs Blackwell para las rutas nativas FP4/MXFP8; en arquitecturas anteriores la compatibilidad depende de builds portátiles y de cuantizaciones alternativas declaradas en el ecosistema Xceed.
- No se documentan idiomas soportados ni longitud de contexto: cualquier uso multilingüe o de contexto largo requiere validación específica.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license) con condiciones contractuales adicionales; revisar el fichero LICENSE.md antes de uso comercial.
- Riesgo de alucinación no evaluado en la información disponible.
- Ausencia de evidencia sobre tool calling, comportamiento en producción y sesgos: no hay benchmarks ni informes que lo respalden.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/karwin7664/BX-NemoChonk-Flash-422B-Pruned-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Forks compatibles: https://github.com/wjsghk7664/AdaXceed , https://github.com/wjsghk7664/AmpereXceed , https://github.com/wjsghk7664/TuringXceed , https://github.com/wjsghk7664/VoltaXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del autor: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
