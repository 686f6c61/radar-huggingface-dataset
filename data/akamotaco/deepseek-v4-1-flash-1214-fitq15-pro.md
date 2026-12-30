# akamotaco/DeepSeek-V4.1-Flash-1214-FITQ15-Pro

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ15-Pro es un overlay de cuantización publicado por el usuario akamotaco sobre el modelo base DeepSeek-V4.1-Flash-1214, desarrollado originalmente por DeepSeek. No es un modelo entrenado desde cero, sino una capa de cuantización de aproximadamente 3,52 GB que actualiza un checkpoint previo cuantizado (AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw, 3,0 bpw) hacia un esquema híbrido denominado FITQ 1.5 Pro.

El objetivo declarado en la model card es optimizar el despliegue en dos nodos AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, 128 GB de memoria UMA, TP=2) mediante el motor StrixFold, manteniendo intactos los expertos MoE enrutados del modelo base y re-cuantizando únicamente las proyecciones densas y de atención de mayor impacto (241 tensores).

Su relevancia es práctica para el ecosistema de inferencia local en hardware AMD: documenta un compromiso entre calidad, tamaño y rendimiento que evita re-cuantizar los ~560B parámetros del modelo completo, con mejoras medidas de SQNR en capas críticas y ganancias declaradas de decodificación y prefill frente al checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos enrutados en 40 capas, segun model card) |
| Parametros totales | 879.307.296 (metadatos del Hub del repositorio de cuantizacion); ~560B en el modelo base segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona rendimiento de prefill a 64K tokens) |
| Tipos de cuantizacion | FITQ 1.0 (3.0 bpw, `t3`/`t4`), FITQ 2.0.1 (Block-128 A8 con `s_row` FP32, `fq6` en head), FP8 sin perdida para `wq_a`, `wkv` y `engram.wkv` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,2 GB (overlay de ~3,52 GB; 1,7 GiB por rank) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 y AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw |
| Hardware objetivo | 2x AMD Ryzen AI Max+ 395 / Strix Halo (gfx1151, 128 GB UMA, TP=2) con StrixFold |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura transformer con mezcla de expertos: 40 capas y 384 expertos MoE enrutados, con 6 expertos activos por token segun la model card, sobre un total de aproximadamente 560B parametros. La model card describe ademas capas de atencion con proyecciones `wq_a`, `wq_b`, `wkv`, `wo_a` y `wo_b`, expertos compartidos `ffn.shared_experts.{w1, w3, w2}` y componentes denominados `engram.wkv` en las capas L1 y L14. No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

Este repositorio no entrena el modelo, sino que aplica una re-cuantizacion selectiva. Segun la model card, los expertos MoE enrutados (alrededor del 90% del almacenamiento) se mantienen en el formato `t3` de 3,0 bpw del checkpoint base, mientras que 241 tensores densos y de atencion (menos del 10% del almacenamiento) se re-cuantizan a FITQ 2.0.1 directamente desde los pesos FP8 o BF16 originales, sin doble cuantizacion. El proceso utilizo 523 matrices Gram de entrada `H_in` en FP32 capturadas sobre 80 documentos de calibracion de 7 dominios (81.920 tokens), incluidos 320 Hessianos por grupo para `wo_a`. Para `wo_a` se emplea `rot_in = 1024`, lo que segun la model card mejora el SQNR entre +1,5 y +6,5 dB (por ejemplo, en L22 de 23,49 a 28,38 dB y en L38 de 24,02 a 28,64 dB). La head se cuantiza con `fq6` desde BF16 con `rot_out = 1`, con 44,99 dB / 0,563% de error relativo. Las proyecciones `wq_a`, `wkv` y `engram.wkv` permanecen en FP8 sin perdida.

## Capacidades

- Generacion de texto: pipeline `text-generation` declarado en el repositorio.
- Razonamiento y codigo: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1214, no detalladas en la informacion disponible.
- Decodificacion especulativa: la model card menciona soporte MTP (multi-token prediction) con ganancias de hasta +6,6% en decodificacion.
- Inferencia distribuida con tensor parallelism (TP=2) mediante StrixFold.
- Compatibilidad con kernel de atencion y calculo optimizados para AMD ROCm `gfx1151` (`sdot4`, `WMMA_I8`, `fp8.gemv_multi_wmma_ks8`).
- Multilingue: no disponible.
- Tool calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo AMD Strix Halo: el overlay se disena expresamente para 2x Ryzen AI Max+ 395 con 128 GB UMA y TP=2, permitiendo ejecutar un modelo de aproximadamente 560B parametros en hardware de escritorio sin cuantizar de nuevo todo el checkpoint.
- Experimentacion con tecnicas de cuantizacion hibrida: como ejemplo documentado de FITQ 1.5 (combinacion de FITQ 1.0 y FITQ 2.0.1) con calibracion basada en Hessianos por capa, sirve como referencia metodologica para otros modelos MoE.
- Servicio de generacion de texto de baja latencia en ROCm: la model card reporta un prefill de 2.408 tok/s a 64K tokens con el conjunto de optimizaciones Pack A-D, adecuado para cargas de prompt largo en entornos ROCm.
- Evaluacion de compromisos calidad-tamano: permite comparar directamente la decodificacion del checkpoint base FITQ 1.0 con la version 1.5 Pro mediante cambio instantaneo (`--fitq15` frente a `--stock`), util para analisis de calidad percibida y throughput.
- Despliegue con rollback controlado: la estructura de overlay de ~3,52 GB permite mantener un unico checkpoint base de mas de 200 GB y alternar configuraciones sin duplicar almacenamiento.
- Prototipado de pipelines que requieran contexto largo: el soporte documentado de prefill a 64K tokens es util para tareas de analisis de documentos extensos, aunque el contexto maximo exacto no esta indicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni cifras equivalentes). La model card solo aporta metricas internas de cuantizacion y rendimiento:

| Metrica | Valor reportado |
|---|---|
| SQNR `wo_a` L00 | 32,77 -> 35,65 dB (+2,9 dB frente a `t4`) |
| SQNR `wo_a` L22 | 23,49 -> 28,38 dB (+4,9 dB) |
| SQNR `wo_a` L38 | 24,02 -> 28,64 dB (+4,6 dB) |
| Precision `head.weight` (`fq6`) | 44,99 dB / 0,563% error relativo |
| Decodificacion autoregresiva | +5,5% frente a FITQ 1.0 |
| Decodificacion MTP | +6,6% frente a FITQ 1.0 |
| Prefill a 64K tokens | 2.408 tok/s (Pack A-D) |
| Tiempo de conversion | ~15 minutos en 1x RTX PRO 6000 96 GB |

## Requisitos de hardware

- VRAM: disenado para 2x AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada (UMA) y tensor parallelism TP=2. El repositorio de overlay ocupa 4,2 GB, pero se superpone a un checkpoint base FITQ 1.0 de mas de 200 GB.
- GPU recomendadas: para conversion, 1x NVIDIA RTX PRO 6000 con 96 GB; para inferencia, el objetivo es ROCm `gfx1151` (Strix Halo). No se documenta compatibilidad con A100, H100 u otras tarjetas.
- GPU de consumo: no hay datos sobre RTX 4090 u otras GPU de consumo; el modelo base de ~560B parametros excede la VRAM de cualquier GPU individual de consumo.
- Opciones de despliegue: motor StrixFold con scripts `~/llm.sh` (`start wide --fitq15`, `--fitq15-unbound`, `--stock`, `--unbound`). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: prefill de 2.408 tok/s a 64K; +5,5% en decodificacion autoregresiva y +6,6% con MTP frente a FITQ 1.0. La latencia por token no esta detallada.

## Comparativa con modelos similares

| Aspecto | FITQ15-Pro (este overlay) | FITQ 3.0bpw (base de AdrienBrault) | Full FITQ 2.0 (2,6-3,0 bpw) |
|---|---|---|---|
| Expertos MoE enrutados | FITQ 1.0 `t3`, 3,0 bpw | FITQ 1.0 `t3`, 3,0 bpw | FITQ 2.0.1 Block-128 A8 |
| Proyecciones densas y atencion | FITQ 2.0.1 (241 tensores) | FITQ 1.0 `t4` | FITQ 2.0.1 |
| `wq_a`, `wkv`, `engram.wkv` | FP8 sin perdida | FP8 sin perdida | 4 bits |
| Tamano adicional en disco | ~3,52 GB | referencia (~200 GB) | >200 GB de duplicado |
| Conversion | 1 GPU, ~15 min | no aplica | cluster multi-GPU |
| Licencia | MIT | no disponible | MIT (heredada) |

No hay modelos comparables adicionales descritos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el checkpoint base FITQ 1.0 y el motor StrixFold; no funciona como reemplazo directo del repositorio completo.
- Hardware muy especifico: la configuracion documentada depende de ROCm `gfx1151` y kernels de StrixFold; el rendimiento en CUDA u otros entornos no esta validado.
- Sin evaluaciones de calidad: no hay benchmarks estandar (MMLU, HumanEval, GSM8K) que confirmen que las mejoras de SQNR se traduzcan en calidad de generacion.
- Riesgo de alucinacion y sesgos: inherentes al modelo base DeepSeek-V4.1-Flash-1214; no se documentan analisis especificos.
- Idiomas y contexto: el repositorio no declara idiomas soportados ni longitud maxima de contexto verificada.
- Cero traccion observada: 0 descargas y 0 likes en el momento de la consulta; el repositorio es reciente (creado el 27 de diciembre de 2026).
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de desplegar en produccion.
- Las cifras de rendimiento y SQNR son declaraciones del autor en la model card y no han sido verificadas de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akamotaco/DeepSeek-V4.1-Flash-1214-FITQ15-Pro
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint base cuantizado FITQ 3.0 bpw: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw
