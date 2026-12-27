# akamotaco/DeepSeek-V4.1-Flash-1214-FITQ15-Pro

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ15-Pro es un overlay de cuantizacion de ~3,52 GB publicado por el usuario akamotaco que convierte el checkpoint base DeepSeek-V4.1-Flash-1214 FITQ 1.0 (3,0 bpw) de AdrienBrault en un despliegue hibrido FITQ 1.5 Pro compatible con FITQ 2.0.1. No es un modelo nuevo: es un conjunto de pesos re-cuantizados selectivamente que se aplica sobre el checkpoint base sin duplicarlo en disco.

El modelo subyacente, DeepSeek-V4.1-Flash-1214, es una arquitectura de mezcla de expertos (MoE) de aproximadamente 560.000 millones de parametros totales, con 384 expertos enrutados distribuidos en 40 capas y un head de salida de 129.280 entradas por 5.120 dimensiones. El overlay esta orientado especificamente a hardware AMD Strix Halo (gfx1151, RDNA 3.5 Wave32), concretamente a configuraciones de 2x AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada y tensor paralelismo 2 (TP=2), ejecutando el runtime StrixFold.

Su relevancia radica en una asimetria de Pareto: los expertos MoE enrutados (formato t3, 3,0 bpw) ocupan cerca del 90% del almacenamiento pero solo 6 de 384 expertos estan activos por token, mientras que las proyecciones densas de atencion, los expertos compartidos y el LM head ocupan menos del 10% del espacio pero dominan el ancho de banda por token decodificado y la sensibilidad a la cuantizacion. Re-cuantizar solo esas 241 proyecciones criticas con FITQ 2.0.1 permite mejorar calidad y velocidad sin re-descargar un checkpoint de mas de 200 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixed-expert) de 40 capas, con proyecciones de atencion, expertos compartidos y memoria tipo n-grama Engram |
| Parametros totales | ~560.000 millones (modelo base); 879.307.296 parametros en los ficheros de pesos del overlay segun metadatos del Hub |
| Parametros activos | 6 de 384 expertos enrutados activos por token (total activo no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.5 Pro (hibrido 1.0 + 2.0.1): t3 (3,0 bpw) para expertos MoE, fq3p5, fq4, fq5, fq6, y FP8 sin perdida retenido para attn.wq_a, attn.wkv y engram.wkv |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (overlay FITQ 2.0.1 con bloques de 128, alineacion de particiones de 256 bytes, padding de shard de 16 KiB, s_row en FP32 y sha256 de pesos verificados) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos con 384 expertos enrutados repartidos en 40 capas y ~560.000 millones de parametros totales, aunque solo 6 expertos se activan por token, lo que reduce drasticamente el coste de computo por inferencia. Incluye proyecciones de atencion con cabezas de 512 dimensiones (wo_a opera sobre 8 cabezas concatenadas), expertos compartidos `ffn.shared_experts.{w1, w3, w2}` sin compuerta de enrutamiento, y una memoria Engram (`engram.wkv` en las capas L1 y L14) disenada para preservar informacion factica de tipo n-grama. El LM head tiene dimensiones [129280, 5120], lo que indica un vocabulario amplio y es consistente con soporte multilingue, aunque el autor no detalla idiomas.

El overlay no reentrena el modelo ni anade parametros nuevos: redistribuye el budget de bits entre proyecciones segun su papel en el decode. Los expertos enrutados quedan intactos a 3,0 bpw en formato t3; las 241 proyecciones criticas se re-cuantizan desde los pesos originales FP8 o BF16 (sin doble cuantizacion) usando 523 matrices Hessian de entrada, `H_in = (1/T) sum X^T X`, capturadas en FP32 sobre 80 documentos de calibracion estratificados en 7 dominios (81.920 tokens) durante una pasada real por el modelo. Las recetas por proyeccion: wo_a a fq4 con `rot_in=1024` (cubre 2 cabezas de 512 dimensiones, ganando +1,5 a +6,5 dB de SQNR y +2,9 a +4,9 dB frente a t4 de FITQ 1.0), wo_b a fq3p5, wq_b a fq4, expertos compartidos w1/w3 a fq4 y w2 a fq5, y head.weight a fq6 desde BF16 original con `rot_out=1` (44,99 dB / 0,563% de error relativo). Se mantienen en FP8 sin perdida attn.wq_a, attn.wkv (para fusion WMMA de una sola lanzada y KV-cache sin ruido) y engram.wkv (para memoria factica exacta). La re-cuantizacion completa se ejecuto en una unica GPU RTX PRO 6000 Blackwell en unos 15 minutos. No se indica si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva para cargas de chat, codigo y agentes, con modos de decodificacion AR, DSpark MTP y Par4 soportados por los kernels FITQ.
- Razonamiento multi-turno y flujos agente (agentic workloads) segun las cargas de evaluacion mencionadas por el autor.
- Codigo y tareas estructuradas: la model card cita workloads de codigo y salidas estructuradas entre los dominios de calibracion.
- Fusion de operaciones cuantizadas en el runtime StrixFold: 62 kernels Wave32 FITQ 2.0 sin spill, 3 kernels puente fusionados y 8 adicionales parcialmente descritos.
- Inferencia con tensor paralelismo TP=2 sobre dos nodos Ryzen AI Max+ 395.
- Sin datos sobre tool calling, function calling, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Despliegue en equipos de escritorio con dos Ryzen AI Max+ 395: el overlay disena un sidecar de ~1,64 GiB por rango que se carga sobre los caches FITQ 1.0 existentes mediante la variable `TF_DS_WEIGHT_OVERRIDE`, reduciendo la VRAM activa en lugar de duplicar un checkpoint de mas de 200 GB en disco.
- Experimentacion local con modelos MoE de ~560B parametros en hardware AMD de consumo-profesional: al reducir el espacio de almacenamiento y el ancho de banda de lectura en decodificacion, permite iterar sobre el modelo sin un cluster multi-GPU.
- Prototipos de agentes conversacionales multi-turno: la mejora de SQNR en las proyecciones de atencion (wo_a +2,9 a +4,9 dB sobre FITQ 1.0) y la retencion de wkv en FP8 sin perdida reducen el ruido acumulado en KV-cache, lo cual importa en conversaciones largas.
- Evaluacion de codigo y tareas estructuradas en local: el LM head a fq6 con 0,563% de error relativo en logits y los expertos compartidos a fq4/fq5 preservan mejor la precision de salida que el head plain8 anterior.
- Integracion de una re-cuantizacion verificable en pipelines de investigacion: los ficheros incluyen `weights_sha256` y `signature` validados por `Morrowmake/fitq` con `verify_hashes=True`, lo que permite auditar reproducibilidad.
- Comparativa controlada de estrategias de cuantizacion: la disponibilidad simultanea de FITQ 1.0 base (lo que no se toca) y del overlay 2.0.1 hace posible medir el impacto aislado de cada proyeccion re-cuantizada con la misma carga de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de reconstruccion de pesos (SQNR y error relativo de cuantizacion), no evaluaciones de tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Hardware objetivo declarado: 2x AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151, RDNA 3.5 Wave32), 128 GB UMA, TP=2.
- Runtime: StrixFold, con kernels FITQ 2.0 especificos para gfx1151 (62 kernels Wave32 sin spill, 3 kernels puente fusionados y 8 no detallados).
- Almacenamiento adicional del overlay: ~3,5 GB en repo total; ~1,64 GiB por rango de sidecar.
- VRAM: el autor indica que el override reduce VRAM activa frente a la base, pero no publica cifras de consumo.
- GPU para re-cuantizacion (proceso offline, no inferencia): 1x RTX PRO 6000 Blackwell de 96 GB, ~15 minutos.
- Inferencia en GPU consumer NVIDIA, vLLM, llama.cpp, Ollama o TGI: no disponible. El artefacto esta orientado a StrixFold sobre AMD Strix Halo y usa un formato FITQ propio con chequeo de firmas, no un GGUF estandar.
- Latencia y throughput: no se publican cifras de tokens por segundo. Se menciona una latencia de kernel de 1.462 us para la fusion `fp8.gemv_multi_wmma_ks8` en atencion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | ~560.000 M totales, 6/384 expertos activos | No disponible | No disponible en la informacion | Checkpoint original Hugging Face | Pesos originales FP8/BF16, sin cuantizar |
| AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw | ~560.000 M con expertos a 3,0 bpw | No disponible | No disponible | Checkpoint FITQ 1.0 | Base del overlay; usa t4 en atencion y plain8 en el head |
| akamotaco/DeepSeek-V4.1-Flash-1214-FITQ15-Pro | Overlay de ~880 M parametros sobre el anterior | No disponible | MIT | Overlay FITQ 2.0.1 | Re-cuantiza 241 proyecciones criticas, expertos intactos |

## Limitaciones y advertencias

- El modelo es un overlay parcial: no funciona por si solo, requiere el checkpoint base AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw completo (mas de 200 GB) y el runtime StrixFold con soporte de `TF_DS_WEIGHT_OVERRIDE`.
- Dependencia fuerte de hardware: los kernels estan optimizados para AMD gfx1151 (Strix Halo); no hay confirmacion de funcionamiento en NVIDIA, Apple u otras GPU.
- Formato propietario FITQ con verificacion de firmas sha256; herramientas estandar como llama.cpp, Ollama, vLLM o TGI no lo consumen de serie.
- Riesgo de alucinacion presente como en cualquier modelo generativo de su clase: no se han publicado evaluaciones de robustez ni tasas de alucinacion.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no disponibles explicitamente, aunque el vocabulario de 129.280 entradas sugiere cobertura multilingue; no verificable con la informacion dada.
- Longitud de contexto no declarada; no se recomienda asumir ventanas largas sin verificacion.
- La licencia MIT cubre el overlay, pero la licencia de los pesos originales de DeepSeek-V4.1-Flash-1214 no aparece en la informacion proporcionada; antes de uso comercial conviene verificar la licencia del checkpoint base.
- Calibracion basada en 81.920 tokens y 7 dominios: el rendimiento fuera de esos dominios puede degradarse respecto a los numeros reportados.
- Sin benchmarks de tarea publicados ni valoraciones de terceros; las metricas son de reconstruccion de pesos (SQNR, rel_err), no de calidad perceptual.
- Repositorio sin descargas ni likes en el momento de la ficha (0/0) y creado el 2026-12-27: no hay validacion de la comunidad.
- La etiqueta de licencia MIT no implica ausencia de responsabilidad sobre el uso del modelo base; comprobar terminos de DeepSeek antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/akamotaco/DeepSeek-V4.1-Flash-1214-FITQ15-Pro
- Modelo base FITQ 1.0: https://huggingface.co/AdrienBrault/DeepSeek-V4.1-Flash-1214-FITQ-3.0bpw
- Modelo original DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Verificador FITQ citado en la model card: Morrowmake/fitq (`reader2/fitq_read.py`)
