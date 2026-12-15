# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicada por el usuario CreeJee. El modelo base es una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, derivada de la familia Qwen4 experimental. Sobre el modelo base original se han fusionado dos LoRA: una corrección de fuga de contexto (`langleak-fix`) de Baguvics y una corrección multilingüe (`Multilingual-Fix v3.2`) de LPFchan, orientada especialmente al coreano.

El repositorio ofrece una matriz completa de cuantizaciones de baja precisión (`IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) construidas con la metodología GSQ-RCO de ISTA-DASLab, que calibra la asignación de bits por experto para preservar la precisión en modelos MoE. La fusión de las LoRA se realizó en una sola pasada desde pesos BF16 puros, cuantizando directamente a `Q8_0` para evitar la deriva de doble cuantización. El modelo incluye capacidades de visión (pipeline `image-text-to-text`), soporte de Multi-Token Prediction (MTP) y está diseñado para ejecutarse en `llama.cpp`, LM Studio, Ollama, Unsloth y Strata.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B con capacidades multimodales y multilingües en hardware de consumo (GPUs de 8 a 24 GB de VRAM), gracias a las cuantizaciones de 2 a 3,5 bits por peso y a la separación del shard de embeddings por capa (PLE) en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas de atención y GDN (Gated Delta Network), basada en Qwen4 experimental |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (GSQ-RCO); IQ4_NL y Q8_0 para el shard PLE; BF16 para el proyector multimodal |
| Idiomas soportados | no disponibles (incluye corrección multilingüe con énfasis en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atención estándar combinadas con GDN (Gated Delta Network), una variante de atención lineal/SSM que reduce el coste computacional en secuencias largas. El modelo incluye un bloque de Multi-Token Prediction (MTP) en `blk.40`, que permite decodificación especulativa para acelerar la inferencia. La arquitectura se organiza en 40 bloques (blk.0 a blk.40), con proyecciones de atención y GDN en el tronco y una capa de salida (`output.weight`) de 248.320 x 2.048.

Sobre el modelo base se fusionaron dos adaptadores LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (escala 1.0, 190 módulos del tronco) para corregir fugas de contexto, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (rank 37, escala 0.80, aplicado en `lm_head`) para mejorar el rendimiento multilingüe. La fusión se realizó en FP32 desde pesos BF16 puros y se cuantizó directamente a `Q8_0` en una sola pasada, eliminando la deriva de doble cuantización. Los informes de fidelidad medidos muestran un coseno de peso medio de 0,999977 (mínimo 0,999943) en los 130 tensores del tronco y un coseno de proyección direccional medio de 1,000207.

La cuantización GSQ-RCO (Global Sensitivity Quantization - Rate-Constrained Optimization) de ISTA-DASLab asigna bits por experto de forma calibrada, con tasas de 2,75 bpw para `IQ2_S`, 3,00 bpw para `Q2_K_XL`, 3,25 bpw para `IQ3_XXS` y 3,50 bpw para `IQ3_S`. El shard PLE (Per-Layer Embedding / Engram) se almacena por separado en `IQ4_NL` (10,73 GiB) o `Q8_0` (20,27 GiB) para hosts con 64 GB o más de RAM.

## Capacidades

- Generación de texto conversacional con arquitectura MoE de 35B parámetros totales y ~3B activos.
- Razonamiento multi-paso y capacidades de agente (soporte de MTP para decodificación especulativa).
- Capacidades multimodales de imagen a texto (`image-text-to-text`) mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Soporte multilingüe mejorado mediante la LoRA Multilingual-Fix v3.2, con énfasis en coreano.
- Corrección de fuga de contexto mediante la LoRA langleak-fix.
- Compatibilidad con `llama.cpp`, Unsloth, LM Studio, Ollama, Strata (v0.2.29+) y Basalt.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: con cuantizaciones `IQ2_S` (23,91 GiB totales) o `Q2_K_XL` (24,85 GiB), el modelo puede ejecutarse en GPUs de 8-12 GB de VRAM manteniendo el shard PLE en RAM del host (32 GB), permitiendo inferencia local de un MoE de 35B en equipos de gama media.
- Estaciones de trabajo con 16 GB de VRAM: las variantes `IQ3_XXS` (25,81 GiB) e `IQ3_S` (26,75 GiB) ofrecen el mejor equilibrio entre velocidad y precisión para GPUs como RTX 4060 Ti, 4080 o 5070 Ti, adecuadas para tareas de codificación y razonamiento.
- Servidores con 20-24 GB de VRAM: GPUs como RTX 3090 o 4090 pueden ejecutar las variantes de mayor precisión (`IQ3_S`) con el shard PLE en RAM, habilitando aplicaciones de asistente conversacional con contexto largo.
- Aplicaciones multimodales: el proyector BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 0,84 GiB) permite tareas de imagen a texto, como descripción de imágenes, extracción de información de documentos escaneados o análisis visual en pipelines de automatización.
- Atención al cliente multilingüe: la fusión de la LoRA Multilingual-Fix v3.2, con énfasis en coreano, hace al modelo adecuado para servicios de atención al cliente en mercados asiáticos, gestionando conversaciones multi-turno.
- Integración en pipelines de CI/CD: la compatibilidad con `llama.cpp`, Ollama y LM Studio facilita el despliegue en entornos de desarrollo para generación de código y revisión automatizada, aprovechando la decodificación especulativa MTP para reducir latencia.
- Investigación en cuantización de MoE: el repositorio incluye informes de fidelidad y especificaciones de asignación de bits por experto (`tensor-allocation/`), útil para investigadores que estudian técnicas de cuantización calibrada en modelos de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye una imagen de benchmarks upstream (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) procedente de ISTA-DASLab, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,19 GiB (shard 1 de `IQ2_S`) y 16,02 GiB (shard 1 de `IQ3_S`), más el shard PLE de 10,73 GiB (`IQ4_NL`) o 20,27 GiB (`Q8_0`). El total excluyendo visión oscila entre 23,91 GiB (`IQ2_S`) y 26,75 GiB (`IQ3_S`).
- GPU recomendadas: RTX 4060 Ti, RTX 4080, RTX 5070 Ti (16 GB) para `IQ3_XXS`/`IQ3_S`; RTX 3090 o RTX 4090 (20-24 GB) para las variantes de mayor precisión.
- Cabe en consumer GPU: sí, en GPUs de 8-12 GB con `IQ2_S` o `Q2_K_XL` manteniendo el PLE en RAM del host (32 GB); en GPUs de 16 GB con `IQ3_XXS` o `IQ3_S`.
- Opciones de despliegue: `llama.cpp`, Unsloth, LM Studio, Ollama, Strata (v0.2.29+), Basalt.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Hosts con 64 GB o más de RAM: pueden usar el shard PLE `Q8_0` (20,27 GiB) como actualización directa del shard 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF | 56,38B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Hugging Face (CreeJee) |
| ukisai/Swift-Qwen4-35B-A3B | 35B (A3B) | no disponible | no disponible | safetensors | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B (A3B) | no disponible | no disponible | GGUF | Hugging Face |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B | no disponible | no disponible | LoRA | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B | no disponible | no disponible | LoRA | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se centra en coreano según la LoRA aplicada, pero no se especifican los idiomas cubiertos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias de los modelos base y LoRA subyacentes no están documentadas en la información proporcionada.
- Caveats para producción: las cuantizaciones de 2-3,5 bits pueden degradar la precisión respecto al modelo en BF16; el shard PLE debe gestionarse por separado (en RAM del host o en VRAM según el presupuesto); la fusión de LoRA se realizó con escalas específicas (1.0 y 0.80) que no son ajustables en tiempo de inferencia; el modelo base es experimental (Qwen4exp) y puede no tener soporte a largo plazo.
- El repositorio ocupa 96,9 GB, por lo que la descarga completa requiere espacio significativo en disco.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
