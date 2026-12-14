# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt

## Resumen

`geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt` es un paquete cuantizado en MXFP8 de 8 bits del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v1.4), un fine-tune de `Qwen/Qwen4-35B-A3B`. Lo publica el usuario geoffsym y está empaquetado para el motor de inferencia Basalt, con el mismo recetario de cuantización que `jesdga/Qwen4-35B-A3B-Basalt`. El modelo es un MoE multimodal (pipeline `image-text-to-text`) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

El paquete pesa 57,62 GiB (61.871.688.936 bytes) y está pensado para ejecutarse en una única GPU NVIDIA Blackwell (`sm_120`), con Basalt 0.7.2 o superior. Incluye torre de visión en BF16, drafter DFlash 2 y pesos MTP actualizados, lo que permite decodificación especulativa y contextos de hasta 1.048.576 tokens. Su relevancia actual radica en que demuestra que un MoE de 35B con visión y contexto de 1M puede servirse en tarjetas de 16 GB con streaming de expertos desde RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con capas GDN, hyper-connections y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración de ejemplo) |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, tipo 46), Q8_0 (atención, GDN, expertos compartidos, tabla n-gram), int8 (hyper-connections y cabeza de salida), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B parámetros totales y ~3B activos, con capas de atención estándar combinadas con GDN (gated deltanet u operador lineal similar), hyper-connections y una torre de visión para entrada image-text-to-text. El paquete MXFP8 redondea los expertos enrutados una sola vez desde BF16 sin calibración, cuantiza a Q8_0 las proyecciones de atención, GDN y expertos compartidos, usa int8 en hyper-connections (con escala fp16 cada 32 valores) y en la cabeza de salida, y mantiene la torre de visión en BF16. Incluye además la capa MTP del checkpoint (actualizada el 2026-12-07) y el drafter DFlash 2, habilitando decodificación especulativa con tasas de aceptación del 63-66%.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si el fine-tune Unbound empleó RLHF o DPO. El modelo base Qwen4-35B-A3B es de Qwen; el fine-tune v1.4 "Unbound" lo publica nokeepai. La cuantización se realizó con Basalt 0.7.3.175.g000b22f0e mediante `tools/convert/convert.py`.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión en BF16, modo `--vision dynamic`).
- Decodificación especulativa mediante drafter DFlash 2 y pesos MTP, con aceptación del ~63-66%.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4 (no detalladas en la model card).
- Soporte multilingüe: no disponible (idiomas no especificados).
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking y etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en una sola GPU Blackwell de 16 GB: el modelo cabe con streaming de expertos desde RAM del sistema (64 GB de host) sin spill a SSD, según las pruebas del autor; útil para prototipos de visión-lenguaje en estaciones de trabajo modestas.
- Procesamiento de documentos largos con contexto de 1M tokens: la configuración de ejemplo con `--max-context 1048576` y KV int8 permite analizar libros, contratos o repositorios completos en una pasada, con prefill medido de 790 t/s.
- Asistentes conversacionales multi-turno con imágenes: el pipeline image-text-to-text y el modo `--vision dynamic` habilitan diálogos que alternan texto e imágenes sin recargar la torre de visión.
- Generación de código asistida con decodificación especulativa: el drafter DFlash 2 eleva el decode a ~92,7 t/s, adecuado para autocompletado interactivo en entornos de desarrollo.
- Evaluación de fine-tunes en formato Basalt: el paquete sirve como referencia reproducible (SHA-256 publicado) para comparar cuantizaciones MXFP8 frente a NVFP4 del mismo modelo base.
- Investigación en cuantización de MoE: el recetario (MXFP8 sin calibración en expertos, Q8_0 en proyecciones densas, int8 en hyper-connections) es un caso de estudio concreto para medir impacto de cuantización en modelos de 35B activando solo 3B.
- Despliegue de agentes con contexto largo: la ventana de 1M tokens y el KV int8 permiten mantener historiales extensos de herramientas y observaciones sin truncar.

## Benchmarks y rendimiento

Medido por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.175.g000b22f0e:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación draft | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | fp16 | 2.048 | 730,6 | 88,5 | 65,8% | 13,92 | 33,67 | `--vision dynamic` |
| 1.048.576 | int8 | 2.048 | 790,0 | 92,7 | 63,3% | 13,92 | 34,13 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 13,92 GiB medidos en RTX 5060 Ti 16 GB con `--vram-reserve-mib 1024`; el pack completo ocupa 57,62 GiB, por lo que en tarjetas de 16 GB los expertos se transmiten desde RAM del sistema (34,13 GiB de RAM en el caso de 1M de contexto).
- GPU recomendadas: exclusivamente NVIDIA Blackwell (`sm_120`), como RTX 5060 Ti, RTX 5080, RTX 5090 o GPUs de datacenter Blackwell; Basalt rechaza modos multi-GPU peer y layer-split para packs MXFP8.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB y superiores de la generación Blackwell, con al menos 64 GB de RAM de host para evitar spill a SSD.
- Opciones de despliegue: Basalt (`basalt-inference serve`, versión 0.7.2+); no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato `.basalt`.
- Latencia y throughput: prefill de 730-790 t/s y decode de 88,5-92,7 t/s en RTX 5060 Ti 16 GB con prompt de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/...Unbound-MXFP8-basalt (este) | 35B totales / ~3B activos | hasta 1M | `.basalt` MXFP8 | Apache 2.0 | HF, solo Basalt en Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B / ~3B activos | no disponible | safetensors (BF16) | Apache 2.0 | HF |
| jesdga/Qwen4-35B-A3B-Basalt | 35B / ~3B activos | hasta 1M | `.basalt` MXFP8 | Apache 2.0 | HF, solo Basalt en Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B / ~3B activos | no disponible | `.basalt` NVFP4 | Apache 2.0 | HF, solo Basalt en Blackwell |
| Qwen/Qwen4-35B-A3B | 35B / ~3B activos | no disponible | safetensors (BF16) | Apache 2.0 | HF |

La diferencia clave frente a los packs NVFP4 es el formato de cuantización (8 bits MXFP8 frente a 4 bits NVFP4); frente a los safetensors BF16, la reducción de tamaño y el soporte de decodificación especulativa con drafter incluido.

## Limitaciones y advertencias

- El formato `.basalt` solo funciona con el motor Basalt 0.7.2+ y GPUs NVIDIA Blackwell (`sm_120`); no es portable a otros runtimes ni a GPUs Hopper o Ampere.
- Basalt rechaza explícitamente los modos multi-GPU peer y layer-split para packs MXFP8: la inferencia queda limitada a una sola GPU.
- En tarjetas de 16 GB depende del streaming de expertos desde RAM del sistema; con menos de 64 GB de RAM de host puede haber spill a SSD y caída de rendimiento.
- La cuantización MXFP8 de expertos se hizo sin calibración (redondeo único desde BF16), lo que puede degradar la calidad frente al modelo BF16 original; no hay benchmarks de calidad publicados que lo cuantifiquen.
- El fine-tune "Unbound" y la receta de cuantización son de terceros (nokeepai, geoffsym, jesdga), no oficiales de Qwen; el soporte y las garantías de calidad son limitados.
- No se especifican los idiomas soportados ni capacidades de tool calling o modo thinking en la información disponible.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el NOTICE upstream retenido en el repositorio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt
- Modelo base del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Pack NVFP4 oficial del autor: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
