# geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt

## Resumen

`geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt` es un empaquetado cuantizado en formato MXFP8 del modelo `nokeepai/Qwen4-35B-A3B-Unbound` (v2.0), un fine-tune del Qwen4-35B-A3B de Qwen. El paquete lo publica el usuario geoffsym y está pensado para ejecutarse exclusivamente con el motor de inferencia Basalt (versión 0.7.2 o superior) sobre GPU NVIDIA Blackwell (`sm_120`). Se trata de un modelo MoE multimodal (image-text-to-text) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B.

La relevancia de este paquete radica en su receta de cuantización agresiva pero sin calibración: los expertos enrutados se redondean una sola vez de BF16 a MXFP8, mientras que las proyecciones densas (atención, GDN, expertos compartidos), las hiperconexiones, la cabeza de salida y la tabla de n-gramas se almacenan en 8 bits. El resultado ocupa 57,50 GiB y permite manejar contextos de hasta 1.048.576 tokens con una GPU Blackwell de 16 GB, haciendo streaming de expertos desde RAM del sistema. Incluye además un drafter (RadixArk/Qwen4-35B-A3B-Dflash2) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) con capas GDN, hiperconexiones y torre de visión; base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuración de ejemplo con `--max-context 1048576`) |
| Tipos de cuantizacion | MXFP8 (expertos enrutados, tipo 46), Q8_0 (atención, GDN, expertos compartidos, tabla n-gramas), int8 (hiperc. `hc8`, cabeza de salida `head_i8`), BF16 (torre de visión) |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt); tamaño 61.741.666.870 bytes (57,50 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con 35B totales y ~3B activos, que incorpora capas GDN (atención lineal/gated delta net, según la nomenclatura del empaquetado), hiperconexiones entre capas, expertos compartidos y una torre de visión para entrada image-text-to-text. El fine-tune "Unbound" de nokeepai modifica el Qwen4-35B-A3B original; la model card no detalla el dataset ni el proceso de entrenamiento (RLHF, DPO, etc.) de ese fine-tune, por lo que esa información no está disponible.

La innovación técnica del paquete es la receta de cuantización MXFP8: los expertos enrutados se redondean una sola vez desde BF16 sin calibración, mientras que las proyecciones densas usan bloques Q8_0, las hiperconexiones usan códigos int8 con una escala fp16 cada 32 valores, y la cabeza de salida usa filas int8. El paquete incluye los pesos MTP actualizados de Qwen (publicados el 2026-12-07) y un drafter DFlash 2 para decodificación especulativa, lo que explica las tasas de aceptación de borrador del 56-58% reportadas.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE multimodal de gran contexto (hasta 1M tokens).
- Procesamiento de imágenes y texto combinados (pipeline `image-text-to-text`, torre de visión en BF16).
- Decodificación especulativa con drafter DFlash 2 y capa MTP propia, con tasas de aceptación del 56,6-58,5%.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4-35B-A3B (no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo admite hasta 1.048.576 tokens de contexto y entrada multimodal, por lo que puede ingerir informes largos con figuras, capturas o diagramas y responder preguntas sobre ellos en una sola pasada.
- Procesamiento de código en repositorios grandes: con contexto de 1M tokens cabe un repositorio mediano completo; la cuantización MXFP8 mantiene el modelo en 57,5 GiB, permitiendo ejecutarlo en una única GPU Blackwell.
- Asistente multimodal en estación de trabajo: la torre de visión en BF16 y el pipeline image-text-to-text permiten consultas sobre capturas de pantalla o imágenes técnicas en local con 16 GB de VRAM (streaming de expertos desde 64 GB de RAM).
- Generación aumentada por recuperación (RAG) de gran escala: la ventana de 1M tokens y la decodificación especulativa (~95-97 t/s en RTX 5060 Ti 16 GB) permiten inyectar muchos documentos recuperados sin truncar.
- Evaluación de modelos de investigación: el paquete sirve como referencia reproducible de cuantización MXFP8 sin calibración para estudiar la degradación de calidad frente al BF16 original.
- Despliegue de bajo coste en hardware consumer Blackwell: con una RTX 5060 Ti 16 GB y 64 GB de RAM se obtienen 661-717 t/s de prefill y ~95-97 t/s de decode, adecuado para prototipos y demos.
- Fine-tuning ligero o destilación sobre el modelo cuantizado: el paquete conserva los pesos MTP y la cabeza int8, útil como punto de partida para experimentos de adaptación.

## Benchmarks y rendimiento

Rendimiento medido en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.10.0.253.ge77f16cd9`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 661,5 | 95,5 | 58,5% | 13,94 | 33,58 | `--vision dynamic` |
| 1.048.576 | `int8` | 2.048 | 717,5 | 97,5 | 56,6% | 13,94 | 35,60 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack ocupa 57,50 GiB en disco; en GPU Blackwell de 16 GB los expertos se transmiten desde RAM del sistema (35,6 GiB de RAM con contexto de 1M y KV int8; 33,58 GiB con 262k y KV fp16).
- GPU recomendadas: NVIDIA Blackwell (`sm_120`) exclusivamente; el motor Basalt rechaza modos multi-GPU (peer y layer-split) al arrancar.
- Cabe en consumer GPU: sí, en tarjetas Blackwell de 16 GB como la RTX 5060 Ti 16 GB, siempre que se disponga de al menos 64 GB de RAM de sistema para el streaming de expertos sin spill a SSD.
- Opciones de despliegue: Basalt 0.7.2+ (motor propietario del pack); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: prefill de 661,5-717,5 t/s y decode de 95,5-97,5 t/s en RTX 5060 Ti 16 GB con los flags anteriores.
- Configuración de servicio de ejemplo: `basalt-inference serve nokeepai_Qwen4-35B-A3B-Unbound-MXFP8.basalt --alias qwen4-35b-a3b-unbound-mxfp8-1024k --max-context 1048576 --kv int8 --vision dynamic --vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt (este) | 35B totales / ~3B activos | Hasta 1.048.576 tokens | MXFP8 + Q8_0 + int8 | Apache 2.0 | Basalt 0.7.2+ en Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound-Basalt | 35B totales / ~3B activos | No disponible | NVFP4 | Apache 2.0 | Basalt (pack oficial NVFP4 del autor) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | No disponible | MXFP8 (misma receta 8-bit) | Apache 2.0 | Basalt |
| Qwen/Qwen4-35B-A3B (base sin fine-tune) | 35B totales / ~3B activos | No disponible | BF16 original | Apache 2.0 | Hugging Face |

La diferencia principal frente al pack NVFP4 oficial de nokeepai es el formato de cuantización (MXFP8 frente a NVFP4), lo que afecta al tamaño en disco y a la compatibilidad con el motor. Frente al pack `jesdga/Qwen4-35B-A3B-Basalt` la receta es idéntica, pero este parte del fine-tune "Unbound" en lugar del modelo base. No hay datos de calidad comparativa entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Restricción de hardware dura: solo funciona en GPU NVIDIA Blackwell (`sm_120`) con Basalt 0.7.2+; no hay soporte multi-GPU y los modos peer y layer-split se rechazan al arrancar.
- Requiere al menos 64 GB de RAM de sistema en tarjetas de 16 GB para el streaming de expertos sin spill a SSD; por debajo de ese umbral el rendimiento se degrada.
- La cuantización MXFP8 sin calibración puede introducir degradación de calidad frente al BF16 original; no se han publicado benchmarks de calidad para cuantificar la pérdida.
- El fine-tune "Unbound" no documenta su dataset ni su proceso de alineación (RLHF/DPO) en la información disponible, lo que dificulta evaluar sesgos.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo modelo generativo, debe validarse en producción.
- Los pesos no llevan la revisión en el nombre de fichero: hay que verificar el SHA-256 (`493f5c07944d5d0d2c1c23f85cdf62715862740d05342fcd7e712223ff5bf449`) y el changelog upstream para identificar la versión.
- El repositorio solo aloja el pack MXFP8; para NVFP4 debe acudirse al repositorio oficial de nokeepai.
- Licencia Apache 2.0: uso comercial permitido, pero se debe conservar el NOTICE upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/geoffsym/nokeepai_Qwen4-35B-A3B-Unbound-MXFP8-basalt
- Modelo base (fine-tune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Changelog del fine-tune: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/main/docs/CHANGELOG.md
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 oficial: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack MXFP8 de referencia (modelo base): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
