# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw es una cuantización de un modelo Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos por token, derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y publicada por el usuario `karwin7664`. El checkpoint aplica FITQ 1.0 (Fewest-Instruction Trellis Quantization), una técnica de cuantización en rejilla (trellis) que reduce el peso efectivo a 2,01 bits por peso (bpw) y el tamaño total a 27,13 GB, con el objetivo de ejecutar un MoE de 95B en una única GPU de 24 GiB de VRAM.

El formato `.fitq` destaca por ser hardware-neutral: el mismo fichero se ejecuta en runtimes CUDA desde `sm_70` (Volta) hasta `sm_120a` (Blackwell) y en Apple Metal, sin reconversión por arquitectura. La inferencia se delega en la familia de motores CUDAXceed y sus forks (AmpereXceed, HopperXceed, AdaXceed, etc.).

Es relevante ahora porque demuestra que un modelo de 95B MoE con contexto de 128k puede caber en GPUs consumer o de gama media-alta (24 GiB) mediante cuantización por debajo de 2,5 bpw, con verificación de integridad SHA-256 y presupuesto de VRAM fijado por convertidor. La model card no incluye datos de calidad (benchmarks, pérdida, perplexidad) que permitan evaluar la degradación frente al modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (MoE, según el nombre y el tamaño 95B-A7B) |
| Parametros totales | 95B (deducido del nombre del modelo; no confirmado en la model card) |
| Parametros activos | 7B (deducido del sufijo A7B; no confirmado en la model card) |
| Longitud de contexto | 128k (objetivo de conversión; no confirmado para el modelo base) |
| Tipos de cuantizacion | FITQ 1.0 (trellis, 2,01 bpw efectivos); KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | FITQ 1.0 (`.fitq`), hardware-neutral; sin safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95B parámetros con 7B activos por token, según la nomenclatura del identificador. Ni la model card ni la información proporcionada describen número de capas, tamaño de las expertas, routing, número de tokens de entrenamiento ni si hubo RLHF, DPO o entrenamiento con razonamiento. Tampoco se confirma la arquitectura exacta (transformer denso con MoE ni variantes híbridas).

La contribución de este checkpoint es únicamente de cuantización: se convirtió el modelo base con FITQ 1.0 en modo `--quality fast` o similar, fijando un presupuesto de 24 GiB de VRAM, contexto de 128k y KV cache en q8. El resultado son 2,01 bpw efectivos y 27,13 GB en disco. La verificación de integridad (`fitq verify PASS`) y un SHA-256 parcial están documentados. El formato `.fitq` es determinista y portable entre architectures CUDA (`sm_70`, `sm_80+`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Metal, y su ejecución depende de los motores CUDAXceed y forks. No se detalla el algoritmo de cuantización trellis (parámetros de rejilla, calibración, grupo de cuantización ni uso de actores) ni si hay ajuste posterior a la cuantización.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Razonamiento y conversación multi-turno (inferido del tipo de modelo; no se detalla en la model card).
- Capacidad MoE: 7B activos por token con 95B totales, si se confirma la arquitectura del nombre.
- Soporte de un contexto objetivo de 128k tokens con KV cache en q8, según la configuración de conversión.
- Capacidad de ejecución portable entre GPUs CUDA de distintas generaciones y Apple Metal mediante el formato `.fitq`.
- Tool calling, function calling, agentes, capacidades multilingües, visión, audio y modo thinking: no disponible en la información proporcionada.
- Ejecución en GPU de 24 GiB de VRAM según el presupuesto declarado.

## Casos de uso

- Asistente de texto de largo contexto en una RTX 4090 o RTX 3090: el modelo cabe en 24 GiB con 128k de contexto, lo que permite resumir documentación extensa o mantener conversaciones muy largas en una sola GPU consumer.
- Razonamiento con documentación corporativa: carga de informes, contratos o manuales de hasta 128k tokens para preguntas y respuestas. El ratio de compresión a 2,01 bpw permite un modelo de 95B MoE en hardware de un solo usuario.
- Prototipado de agentes en estaciones de trabajo con A100 24/40GB, L40S o RTX 6000 Ada: el formato `.fitq` se ejecuta en los motores CUDAXceed (AmpereXceed, AdaXceed, HopperXceed) sin reconversión.
- Evaluación comparativa de cuantizaciones: dado que el checkpoint tiene verificación de integridad (SHA-256, `fitq verify PASS`) y una configuración declarada, sirve como referencia reproducible para medir el impacto de 2,01 bpw frente a otras cuantizaciones del mismo modelo base.
- Despliegue en entornos con GPU de gama Turing (2080 Ti, T4 con ajuste de memoria) o Volta (V100) usando TuringXceed o VoltaXceed, útil cuando no hay GPUs recientes disponibles.
- Experimentación en Apple Silicon vía Metal: el formato `.fitq` es portable a Metal, lo que abre la ejecución en equipos macOS locales con memoria unificada amplia (no se detalla el soporte concreto ni la memoria necesaria).
- Generación de texto por lotes pequeños en una única GPU: el checkpoint de 27,13 GB deja margen en GPUs de 40-48 GB para KV cache y batching, aunque el throughput exacto no está publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, perplexidad ni comparaciones de calidad frente al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la model card.

## Requisitos de hardware

- VRAM objetivo declarada: 24 GiB con KV cache `q8` y contexto de 128k.
- Tamaño del checkpoint: 27,13 GB en disco; no es un GGUF y no se carga con llama.cpp ni Ollama.
- Motores de ejecución: familia CUDAXceed y forks específicos por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). La model card indica soporte CUDA `sm_70+` / `sm_80+` y Metal.
- GPUs recomendadas según la matriz de motores: A100 / RTX 30 (Ampere), V100 / Titan V (Volta), T4 / 2080 Ti (Turing), H100 / H200 / GH200 (Hopper), RTX 40 / L40S / RTX 6000 Ada (Ada), B200 / B300 / RTX 50 / DGX Spark (Blackwell).
- Cabe en consumer GPU de 24 GiB (RTX 4090, RTX 3090, RTX 3090 Ti) según el presupuesto de 24 GiB; en GPUs de 16 GiB o menos no está indicado y probablemente requiera reducir contexto o KV dtype.
- Herramientas de cuantización: `fitq-Volta` (cuantizador y verificador FITQ 1.0 / FITQ-128).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw | 95B totales / 7B activos (según nombre) | 128k (objetivo de conversión) | FITQ 1.0 (2,01 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face, motores CUDAXceed/Metal |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B (según nombre) | no disponible | no disponible (probablemente safetensors) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras cuantizaciones del mismo base | iguales | depende de la conversión | no disponible | licencia del base | no disponible |

No se dispone de datos de benchmarks ni de otras cuantizaciones publicadas del mismo modelo para una comparación de calidad. La comparativa se limita al modelo base y a las características del propio formato.

## Limitaciones y advertencias

- Modelo cuantizado a 2,01 bpw con el perfil `--quality fast`: se espera degradación de calidad frente al modelo base, pero no se publican métricas que la cuantifiquen. No usar en producción sin una evaluación propia.
- No es un GGUF ni safetensors estándar: requiere motores CUDAXceed o compatibles; no funciona con llama.cpp, Ollama ni vLLM sin soporte específico.
- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con términos propios. Hay que revisar `LICENSE.md` antes de uso comercial; no se puede asumir permisividad tipo Apache 2.0.
- El model base lleva el sufijo `-Preview`, lo que sugiere un artefacto previo a la versión final; su estabilidad y soporte no están garantizados.
- El repositorio pertenece a un usuario individual (`karwin7664`) y no a Mistral AI, aunque el modelo base sea de Mistral. Conviene revisar la procedencia antes de usarlo en entornos críticos.
- No se indican idiomas soportados; no se puede asumir buen rendimiento en castellano sin pruebas.
- El presupuesto de 24 GiB se fija para KV `q8` y 128k de contexto; ampliar contexto o usar KV en fp16 puede exceder ese presupuesto.
- Riesgo de alucinación y sesgos: no hay datos ni evaluación en la model card.
- El README incluye banners, enlaces a patrocinadores y múltiples idiomas (coreano, chino, japonés); parte de la información no está en castellano ni tiene datos técnicos verificables.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Licencia (LICENSE.md): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw/blob/main/LICENSE.md
- Verificación SHA-256 (SHA256SUMS.txt): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw/blob/main/SHA256SUMS.txt
