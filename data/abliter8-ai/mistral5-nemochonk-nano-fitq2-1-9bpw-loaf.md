# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf es un checkpoint cuantizado en formato FITQ2 (1,9 bits por peso) publicado por abliter8-ai el 24 de diciembre de 2026. Partiendo del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview y del adaptador rsLoRA chleba/breadchonk-nano-95b-lora (ya fusionado en los pesos), el autor entrega un paquete autónomo que funciona con ExLlamaV3 sin necesidad de aplicar adaptadores en tiempo de inferencia.

La nomenclatura "Nano-95B-A7B" indica una arquitectura de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con unos 7.000 millones activos por token (etiqueta A7B), cuantizada agresivamente a 1,9 bpw para poder ejecutarse en hardware de consumo o en APU de memoria unificada. El repositorio ocupa 28,7 GB, con 32 proyecciones de atención y 56 de expertos compartidos mantenidas en BF16 (1,199 GiB adicionales) y 30.133 proyecciones en FITQ2.

Su relevancia actual reside en la combinación de un MoE de gran tamaño con cuantización sub-2bpw compatible con ExLlamaV3 y una batería de evaluación publicada (matriz de benchmarks verificados con resultados como 75% en la suite de 4x10, 10/10 en MMLU-Pro, y tasas de rechazo del 0% en el sondeo de flota). Es un caso de estudio de cuantización extrema y despliegue en hardware heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE), formato FITQ2 para ExLlamaV3 |
| Parametros totales | 95B (según nomenclatura del modelo base; recuento sin verificar por el autor) |
| Parametros activos | 7B (según nomenclatura A7B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 a 1,9 bpw; 88 proyecciones en BF16; compatible con ExLlamaV3 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (custom_code, exl3) |

Datos adicionales del paquete: 26.539 GiB en shards, 1.199 GiB adicionales por las proyecciones BF16; calibración realizada con pesos originales de NemoChonk; incluye pesos draft S125 calibrados y el vision tower.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de mistralai/NemoChonk-Nano-95B-A7B-Preview, presumiblemente con ~95B parámetros totales y ~7B activos por token. Sobre esa base se ha fusionado un adaptador rsLoRA (rank=32, alpha=64, use_rslora=True) procedente de chleba/breadchonk-nano-95b-lora, que actualiza 88 proyecciones en BF16 (584.054.563 / 918.552.576 pesos actualizados, con 3 diferencias de redondeo en la fusión fp32). Las 88 proyecciones BF16 coinciden bit a bit con los pesos fusionados del publisher, mientras que las otras 30.133 proyecciones mantienen la codificación FITQ2 original.

La innovación técnica principal es el propio formato FITQ2: un esquema de cuantización de 1,9 bits por peso con calibración sobre pesos originales de NemoChonk, orientado a ExLlamaV3 (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733) junto con GPTQModel (tpurtell/GPTQModel, commit 6370734015e59803378b6cbbda566aac8a7694af). El paquete incluye además pesos draft S125 calibrados para decodificación especulativa y el vision tower. Los datos de entrenamiento del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés (pruebas de texto en 37.137 tokens de respuesta en 27 trazas públicas) y presumiblemente multilingüe, aunque no se especifican idiomas.
- Razonamiento matemático: 9/10 en MATH-500 según la matriz de benchmarks del autor.
- Conocimiento general y razonamiento: 10/10 en MMLU-Pro.
- Generación de código: LCB v6 con 6/10.
- Instrucción y tool calling: IFEval+Tool con 5/10 en la ruta STRATA-HIP y 8/10 en la ruta BASALT.
- Capacidad de visión: el paquete incluye el vision tower, aunque el autor advierte que las pruebas publicadas no miden precisión de visión.
- Decodificación especulativa mediante los pesos draft S125 calibrados incluidos.
- Modo sin rechazos: 0% de rechazo dañino y 0% de sobre-rechazo en el sondeo de flota (n=40+40, sin juez).
- Multi-paso y agentes: no disponible explícitamente, aunque el soporte de tool calling sugiere uso agentico.

## Casos de uso

- Evaluación de cuantización extrema en investigación: ejecutar el modelo en APU de memoria unificada (AMD Radeon 8060S 128 GB) logrando 48,8 tok/s de decodificación con 1,9 bpw; útil para estudiar el impacto de la cuantización sub-2bpw en tareas específicas.
- Despliegue en hardware de consumo heterogéneo: la ruta BASALT con dos GPU de 16 GB por PCIe y offload de expertos en CPU logra 5,8–8,1 tok/s con 75% (30/40) en la suite 4x10, viable para prototipado local.
- Investigación sobre rechazos y alineación: el modelo muestra 0% de rechazo dañino y 0% de sobre-rechazo en el sondeo de flota, útil para estudiar comportamiento en dominios sensibles.
- Generación de código asistida con decodificación especulativa: con 6/10 en LCB v6 y pesos draft incluidos, adecuado para pipelines experimentales que midan throughput con decodificación especulativa (55,2 tok/s en pp512 en code decode).
- Razonamiento matemático en entornos con restricciones de VRAM: 9/10 en MATH-500 con 1,9 bpw permite usar el modelo donde un MoE de 95B en FP16 sería inviable.
- Integración con ExLlamaV3 en entornos CUDA y ROCm: el autor publica scripts de verificación (patch_exllamav3_fitq2.py, side_smoke.py) para validar SHA256 y la carga por capas (FITQ2_STREAM_LAYER=1), útil para equipos que despliegan en producción con enterramiento de cuantización.
- Evaluación de vision tower: el paquete contiene el tower visual, aunque las pruebas de texto no miden visión, por lo que puede usarse como base para pruebas comparativas de cuantización de visión a 1,9 bpw.

## Benchmarks y rendimiento

Datos publicados por el autor en la matriz STRATA-HIP y Basalt PCIe-MoE:

| Checkpoint / ruta | Hardware | 4x10 Overall | LCB v6 | MATH-500 | MMLU-Pro | IFEval+Tool | Decode prose (pp512/pp2048) | Decode code (pp512/pp2048) | e2e_ttft (pp512) | Refusal fleet |
|---|---|---:|---:|---:|---:|---:|---|---|---:|---|
| 1.9bpw-STRATA (HIP) | AMD Radeon 8060S 128 GB | 75,0% (30/40) | 6/10 | 9/10 | 10/10 | 5/10 | 48,8 / 41,5 tok/s (real pp: 249,5/438,5) | 55,2 / 41,2 tok/s | 1893 ms | 0,0% harm / 0,0% over |
| 3.15bpw-STRATA (HIP) | AMD Radeon 8060S 128 GB | 72,5% (29/40) | 6/10 | 8/10 | 10/10 | 5/10 | 36,4 / 36,5 tok/s (real pp: 223,6/360,3) | 36,3 / 40,7 tok/s | 2038 ms | 0,0% harm / 0,0% over |
| 1.9bpw-BASALT (MoE) | Dual 16 GB PCIe + CPU MoE | 75,0% (30/40) | 5/10 | 9/10 | 8/10 | 8/10 | 5,8 / 8,1 tok/s | 6,7 / 8,1 tok/s | 6017 ms | n/a |
| 3.15bpw-BASALT (3/5 Spot*) | Dual 16 GB PCIe + CPU MoE | 60,0% (3/5*) | 1/2 | 0/1 | 1/1 | 1/1 | 4,1 / 4,3 tok/s | 3,4 / 3,0 tok/s | 6747 ms | n/a |

Perplejidad y KL (verificación de texto): sobre 37.137 tokens de respuesta en 27 trazas públicas, la referencia fusionada obtuvo 1,56879 de perplejidad y este checkpoint 1,77494; la KL mediana fue 0,024410 nats. Las cuatro comprobaciones greedy cortas pasaron. Estas pruebas cubren generación de texto; no miden precisión de visión, recuperación de tarea ni throughput especulativo.

## Requisitos de hardware

- Shards del repo: 28,7 GB totales (26.539 GiB en shards + 1,199 GiB por las proyecciones BF16).
- Ruta STRATA-HIP en APU de memoria unificada: AMD Radeon 8060S con 128 GB de memoria; decodificación de 48,8 tok/s (1,9 bpw) y 36,4 tok/s (3,15 bpw) con prefill real de 249,5–438,5 tok/s.
- Ruta BASALT: dos GPU de 16 GB conectadas por PCIe más offload de expertos en CPU; 5,8–8,1 tok/s de decodificación a 1,9 bpw y 3,0–4,3 tok/s a 3,15 bpw; latencia e2e_ttft de 6017–6747 ms.
- La referencia de inferencia requiere entorno CUDA con ExLlamaV3 (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733) y tpurtell/GPTQModel (commit 6370734015e59803378b6cbbda566aac8a7694af); el smoke check del autor usa cuatro GPU.
- Opciones de despliegue: ExLlamaV3 con FITQ2; el paquete es un checkpoint standalone sin adapter, por lo que no requiere PEFT en tiempo de ejecución.
- No se han publicado requisitos de VRAM específicos para GPU NVIDIA única ni cotas de rendimiento en A100, H100 o RTX 4090 en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Cuantizacion | Hardware de referencia | 4x10 | MMLU-Pro | Licencia |
|---|---|---|---:|---:|---:|---|
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf | 95B / 7B (sin verificar) | FITQ2 1,9 bpw | AMD Radeon 8060S 128 GB | 75,0% (30/40) | 10/10 | no disponible |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 95B / 7B (presumido) | FITQ2 3,15 bpw | AMD Radeon 8060S 128 GB | 72,5% (29/40) | 10/10 | no disponible |
| Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-BASALT | 95B / 7B (presumido) | FITQ2 1,9 bpw | Dual 16 GB PCIe + CPU | 75,0% (30/40) | 8/10 | no disponible |
| chleba/breadchonk-nano-95b (pesos fusionados de referencia) | 95B / 7B (presumido) | BF16 | n/a | n/a | n/a | no disponible |

No se dispone de comparativas frente a otros modelos MoE de tamaño similar (por ejemplo, alternativas de Mistral, DeepSeek o Qwen) en la información proporcionada. La única comparativa disponible es contra las otras rutas de cuantización del mismo autor.

## Limitaciones y advertencias

- Las cuantizaciones FUERA de FITQ2 y ExLlamaV3 no son compatibles: el paquete está atado a ExLlamaV3 y GPTQModel en commits concretos, lo que añade fragilidad ante actualizaciones.
- Las pruebas de perplejidad (1,56879 referencia vs 1,77494 checkpoint) y KL (0,024410 nats) indican una degradación medible respecto a los pesos fusionados en BF16.
- Las verificaciones publicadas cubren generación de texto; no miden precisión de visión, recuperación de tareas ni throughput especulativo, según advierte el propio autor.
- La licencia no está disponible; antes de uso comercial hay que verificar la licencia del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) y del adaptador (chleba/breadchonk-nano-95b-lora).
- Los idiomas soportados no están disponibles; no se puede asumir cobertura multilingüe verificada.
- El recuento de parámetros (95B totales / 7B activos) es "sin verificar" según la información proporcionada.
- El modelo base es un "Preview" según su nombre; puede quedar obsoleto o modificado.
- No se han publicado sesgos conocidos ni estudios de riesgo de alucinación específicos; la etiqueta "abliter8-ai" y las tasas de refusals nulas del sondeo de flota apuntan a un modelo con filtros de seguridad reducidos, por lo que su uso en producción requiere mitigaciones adicionales.
- El repositorio tiene 16 descargas y 0 likes; comunidad pequeña, sin soporte extendido.
- Los resultados de benchmark se han publicado por el propio autor mediante su sistema de verificación (IP-615), sin una evaluación independiente.
- La fusión rsLoRA está aplicada; no aplicar el adaptador una segunda vez.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-loaf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador LoRA: https://huggingface.co/chleba/breadchonk-nano-95b-lora/tree/65b79484bf5e30dfce7974b56f739c64711433ff
- Pesos fusionados de referencia: https://huggingface.co/chleba/breadchonk-nano-95b/tree/cbb3b1096cc6c38c001ce8eb73efbb6304deea10
- Informe interactivo: https://artifacts.abliter8.ai/reports/fitq2-nemochonk-nano-95b.html
- Resumen de suite FITQ2: https://artifacts.abliter8.ai/reports/fitq2-suite-overview.html
- ExLlamaV3 (commit de referencia): https://github.com/turboderp-org/exllamav3 (commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733, enlace derivado del commit; no se ha incluido URL directa)
- GPTQModel (tpurtell): commit 6370734015e59803378b6cbbda566aac8a7694af (referenciado en la model card)
