# jabbatheduck/DeepSeek-v4-Vision

## Resumen

DeepSeek-v4-Vision es una conversión no oficial al formato `.basalt` v2 del modelo `deepseek-ai/DeepSeek-V4-Flash-Vision-Exp`, publicada por el usuario comunitario jabbatheduck. No se trata de un modelo entrenado desde cero, sino de un empaquetado autocontenido pensado para el motor de inferencia local Basalt, optimizado para GPUs NVIDIA Blackwell (arquitectura `sm_120`). El pack integra pesos del modelo base, cuantización MXFP4 nativa de los expertos, un drafter especulativo DSpark y el codificador visual en un único archivo de 171,2 GB.

El modelo subyacente es un transformer disperso de tipo MoE con 43 capas, 256 expertos enrutados (6 activos por token más 1 compartido) y una dimensión oculta de 4096. Incorpora atención con ventana deslizante de 128 tokens combinada con atención dispersa comprimida mediante indexer top-k 512, y soporta hasta 1.048.576 tokens de contexto gracias a YaRN nativo (16× sobre los 65.536 originales). Es multimodal: acepta imagen y texto como entrada y genera texto.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue local de un MoE multimodal de gran tamaño en hardware de consumo de gama alta (RTX 5090 con 32 GiB), usando caché de expertos en RAM del sistema y decodificación especulativa. Es un caso práctico de cómo llevar modelos de centenares de miles de millones de parámetros a una sola GPU mediante cuantización agresiva y offloading selectivo, con métricas de calidad (KLD) publicadas frente a una referencia en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek4` (transformer MoE disperso, multimodal image-text-to-text) |
| Parametros totales | no disponible (repo de 171,2 GB; el tamaño exacto en parámetros no se declara) |
| Parametros activos | 6 expertos enrutados de 256 + 1 compartido por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | hasta 1.048.576 tokens (YaRN nativo, 16× sobre 65.536) |
| Tipos de cuantizacion | MXFP4 nativo en expertos (`type 39`), Q8_0 en proyecciones lineales densas, embeddings y normas en precisión de origen; KV cache en FP8 (por defecto) o FP16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (pack autocontenido); el modelo base está en safetensors |
| Capas | 43 |
| Dimension oculta | 4096 |
| Cabezas de atencion | 64 |
| Atencion | ventana deslizante de 128 tokens + atención dispersa comprimida (indexer top-k 512) |
| Vision | codificador y proyector `deepseek4v` (0,87 GiB) |
| Decodificacion especulativa | DSpark, drafter MXFP4 de 3 etapas (10,12 GiB), ventanas de hasta 6 tokens por defecto |
| Tokenizer | BPE JoyAI-LLM, con plantilla de chat, etiquetas think y metadatos DSML de tool-calling |
| Tamano del repo | 171,2 GB (159,43 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso identificado como `deepseek4`, con 43 capas y 256 expertos enrutados por capa, de los cuales se activan 6 por token más un experto compartido. La dimensión oculta es 4096 y hay 64 cabezas de atención. El mecanismo de atención combina una ventana deslizante de 128 tokens con atención dispersa comprimida mediante un indexer que selecciona el top-k 512, lo que reduce el coste de atención en contextos muy largos. El contexto se extiende hasta 1.048.576 tokens mediante YaRN nativo, un factor de 16× sobre la ventana original de 65.536.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base `DeepSeek-V4-Flash-Vision-Exp` y no se detallan en la información proporcionada. La innovación destacable de este pack es la integración de un drafter especulativo DSpark de 3 etapas en MXFP4, que permite decodificación especulativa con ventanas de hasta 6 tokens y se puede desactivar con `--spec 0`. Además, el pack incluye el codificador visual `deepseek4v` y su proyector, de modo que la codificación de imágenes ocurre dentro del propio motor.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento con modo de pensamiento (etiquetas think) integrado en la plantilla de chat.
- Comprensión de imágenes (image-text-to-text) mediante el codificador `deepseek4v` y el proyector incluidos.
- Tool calling / function calling a través de los metadatos DSML incluidos en el pack.
- Soporte de conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens).
- Decodificación especulativa integrada (DSpark) para acelerar la generación.
- Capacidad de ejecución local en una sola GPU Blackwell con offloading de expertos a RAM.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar contratos, informes o manuales de cientos de miles de tokens junto con sus figuras, gracias al contexto de 1M tokens y al codificador visual.
- Asistencia técnica multimodal: un operador sube una captura de pantalla de un error y el modelo la interpreta y responde con pasos de resolución, aprovechando la entrada image-text-to-text.
- Atención al cliente multi-turno: conversaciones largas en inglés o chino con historial extenso que caben en la ventana de contexto sin truncar.
- Agentes con tool calling: integración en flujos que requieren invocar funciones o APIs, usando los metadatos DSML y el modo de razonamiento para planificar varios pasos.
- Procesamiento por lotes en local: despliegue con Basalt en una estación de trabajo con RTX 5090 para tareas de generación y análisis sin depender de la nube, con throughput medido de 36-44 tok/s en modo lossless.
- Investigación y evaluación de cuantización: el pack sirve como banco de pruebas para estudiar el impacto de MXFP4, Q8_0 y la decodificación especulativa en la calidad (KLD) frente a una referencia en `llama.cpp`.
- Generación de código y texto estructurado: el preset `--route-tail-skip 3` eleva el throughput a 70-76 tok/s en modo estructurado, útil para pipelines que toleran una pérdida de calidad controlada.

## Benchmarks y rendimiento

Medidos en una RTX 5090 (32 GiB VRAM, límite de 475 W) con RAM DDR5, `--resident-budget-gib 145`, `--kv fp8`, DSpark por defecto y caché automática de expertos (~27/256 por capa):

| Benchmark | Tasa (tok/s) | Notas |
|---|---:|---|
| `pp16384` | 2.290–2.300 | Motor |
| `tg conv` (lossless por defecto) | 36–38 | 70% VRAM, 11% PCIe, 19% CPU |
| `tg struct` (lossless por defecto) | 42–44 | 70% VRAM, 11% PCIe, 19% CPU |
| `tg prose` (lossless por defecto) | 38 | 70% VRAM, 11% PCIe, 19% CPU |
| `tg conv` (`--route-tail-skip 3`) | 55–60 | Preset con pérdida opcional |
| `tg struct` (`--route-tail-skip 3`) | 70–76 | Preset con pérdida opcional |
| `tg prose` (`--route-tail-skip 3`) | 57 | Preset con pérdida opcional |

Puerta de calidad Wikitext-2 (100 chunks, 25.500 filas, `--kv fp8`, frente a referencia `llama.cpp` en precisión de origen MXFP4/Q8_0 con PPL base 4,3379):

| Modo | PPL | KLD media | KLD mediana | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| Lossless por defecto | 3,9807 ± 0,0595 | 0,15465 | 0,03152 | 88,04% |
| `--route-tail-skip 3` (con pérdida) | 4,6074 ± 0,0719 | 0,29460 | no disponible | 82,11% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA Blackwell `sm_120` (el pack requiere un build de Basalt con soporte `deepseek4`). El benchmark se realizó en una RTX 5090 de 32 GiB.
- VRAM: el pack completo ocupa 171,2 GB, por lo que no cabe íntegro en VRAM de consumo; requiere offloading de expertos a RAM del sistema. El benchmark usó `--resident-budget-gib 145`.
- RAM del sistema: el preset de referencia reserva 145 GiB; la caché automática de expertos mantiene ~27 de 256 por capa en VRAM.
- Caché KV: `0,13 GiB` a 64K y `1,88 GiB` a 1M con `--kv fp8`; `0,44 GiB` y `6,74 GiB` con `--kv fp16`.
- Despliegue: motor Basalt (MIT), con `bin/basalt serve ... --vision dynamic`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Throughput: 36-44 tok/s en modo lossless y 55-76 tok/s con `--route-tail-skip 3`; prefill de 2.290-2.300 tok/s en `pp16384`.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| DeepSeek-v4-Vision (este pack) | MoE 43 capas, 256 expertos (6 activos + 1 compartido) | 1.048.576 tokens | MIT | `.basalt` v2, 171,2 GB, motor Basalt |
| `deepseek-ai/DeepSeek-V4-Flash-Vision-Exp` (base) | mismo modelo subyacente | 1.048.576 tokens (vía YaRN) | MIT | safetensors; disponible en Hugging Face |
| Referencia `llama.cpp` MXFP4/Q8_0 | no disponible | no disponible | no disponible | usada como base de comparación de PPL (4,3379) |

No se dispone de datos de benchmarks estándar para comparar rendimiento con alternativas de la misma categoría; la única comparación publicada es la de calidad (KLD/PPL) frente a la referencia en `llama.cpp`.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad; no está avalada por DeepSeek y puede contener desviaciones respecto al modelo base.
- Solo soporta inglés y chino; el rendimiento en castellano no está evaluado.
- El modo `--route-tail-skip 3` es con pérdida: reduce la calidad (PPL 4,6074 frente a 3,9807 y acuerdo top-1 del 82,11% frente al 88,04%).
- Requiere hardware Blackwell (`sm_120`) y un build específico de Basalt con soporte `deepseek4`; no es portable a otros motores sin conversión.
- El tamaño de 171,2 GB y la necesidad de ~145 GiB de RAM para el presupuesto residente limitan el despliegue a estaciones de trabajo con mucha memoria.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo en la información disponible.
- La licencia MIT del pack y del modelo base permite uso comercial, pero conviene verificar la licencia del modelo base y del motor Basalt por separado.
- El número de descargas (8) y likes (0) indica una adopción muy temprana; no hay validación comunitaria extensa.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/jabbatheduck/DeepSeek-v4-Vision
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Vision-Exp
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Licencia del pack: https://huggingface.co/jabbatheduck/DeepSeek-v4-Vision/blob/main/LICENSE
