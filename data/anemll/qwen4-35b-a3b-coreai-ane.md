# anemll/Qwen4-35B-A3B-CoreAI-ANE

## Resumen

`anemll/Qwen4-35B-A3B-CoreAI-ANE` es un paquete de pesos híbridos preparado por Anemll para ejecutar el modelo Qwen4-35B-A3B (Qwen Team, Alibaba Cloud) de forma local en hardware Apple: Apple A20 Pro (`h19p`, iPhone 18 Pro / Pro Max) y Apple M6 (`h18g`). El modelo base es un transformer híbrido de 56,4B parámetros totales que combina Gated DeltaNet, QSA Sparse Attention, MoE, Engram PLE (20,5B parámetros de tabla n-gram) y Multi-Token Prediction (MTP), con 35,9B parámetros en la parte MoE.

El paquete no contiene un checkpoint monolítico, sino un conjunto de artefactos: chunks CoreAI ANE `.aimodelc` en INT8 (modo "bonded" Mode-2), pesos pequeños en `small_weights.bin`/`.json` (mHC, router, PLE y metadatos MTP), y varios GGUF cuantizados de terceros (ISTA-DASLab GSQ-RCO `IQ2_S` a 2,75 bpw para el MoE enrutado, Unsloth `IQ4_NL` para la tabla Engram y un drafter MTP `Q4_K`). El runtime combina ejecución en Apple Neural Engine con Metal 4 y streaming desde NVMe SSD, de modo que el modelo completo no necesita caber en RAM.

Su relevancia radica en que demuestra inferencia de un modelo MoE de más de 56B parámetros en un dispositivo móvil mediante cuantización agresiva sub-3-bit, descarga dinámica de expertos desde SSD y decodificación especulativa con MTP. La licencia del paquete es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + QSA Sparse Attention + MoE + Engram PLE + Multi-Token Prediction (MTP) |
| Parametros totales | 56,4B (35,9B MoE + 20,5B Engram PLE) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base (valor exacto de activos no disponible en la informacion) |
| Longitud de contexto | 96K en el bundle para Mac M6 (`h18g`); no disponible para el bundle de iPhone |
| Tipos de cuantizacion | INT8 (CoreAI ANE Mode-2), `IQ2_S` GSQ-RCO a 2,75 bpw, `IQ4_NL`, `Q4_K`, `Q5_K`, `Q4_0` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.aimodelc` (CoreAI ANE), `.bin` + manifiesto JSON, GGUF |
| Tamano del repositorio | 34,4 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Hardware objetivo | Apple A20 Pro (`h19p`), Apple M6 (`h18g`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que sustituye la atención completa por una combinación de Gated DeltaNet (atención lineal con estado recurrente) y QSA Sparse Attention, con una ventana de 96K en el bundle de Mac. Sobre esa columna vertebral se añade una capa MoE con 40 capas y 256 expertos por capa en la parte enrutada, más un componente Engram PLE de 20,5B parámetros que funciona como tabla de n-gramas y se descarga bajo demanda. El modelo incorpora además Multi-Token Prediction (`blk.40`, drafter MTP5) para decodificación especulativa.

El paquete de Anemll no reentrena el modelo: redistribuye pesos ya cuantizados por ISTA-DASLab (GSQ-RCO `IQ2_S`, 5ad37d06) y Unsloth (`IQ4_NL` para Engram, `Q4_K` para el drafter MTP, 252c8a4e) y añade exportaciones propias a CoreAI ANE en INT8 con compilación "bonded" Mode-2. La innovación destacable es el motor híbrido: los chunks GDN, el shared expert (40/40 capas) y el `lm_head` se ejecutan en el Neural Engine en paralelo con el MoE enrutado en GPU (Metal 4 NAX), con streaming de expertos desde NVMe SSD y una caché SLRU de 216 MiB para el pool del drafter. No se dispone de datos sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Qwen4-35B-A3B.
- Razonamiento multi-paso y modo "thinking" (etiquetas think), según el modelo base; no confirmado explícitamente en esta ficha.
- Capacidad de código y matemáticas preservada según el autor mediante la cuantización GSQ-RCO a 2,75 bpw.
- Decodificación especulativa nativa con el drafter MTP `blk.40` (`Q4_K`).
- Ejecución local en dispositivo con contexto de 96K en Mac M6.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento en iPhone 18 Pro: la app Anemll Forge (TestFlight, iOS 27.0+) ejecuta el modelo completo con streaming SSD, permitiendo conversaciones largas sin conexión con contexto extenso.
- Generación de código en Mac Apple Silicon: el bundle M6 con 96K de contexto permite asistencia de programación local en macOS 27.0+ sin enviar código a la nube.
- Agente autónomo en dispositivo con decodificación especulativa: el drafter MTP acelera la generación de pasos intermedios en tareas multi-paso.
- Procesamiento de documentos largos (hasta 96K tokens) en portátil: análisis y resumen de contratos o informes sin salida a red.
- Investigación sobre inferencia MoE en móvil: el paquete sirve como referencia reproducible para estudiar cuantización sub-3-bit, partición ANE/GPU y streaming NVMe.
- Prototipado de aplicaciones iOS/macOS con IA local: integración mediante el repositorio `anemll-forge` (rama `qwen4-35B`) y compilación desde fuente.
- Evaluación de cuantización GSQ-RCO: comparación de fidelidad de código y razonamiento entre `IQ2_S` a 2,75 bpw y referencias BF16/Q4_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el bundle completo suma 34,4 GB en disco; los chunks ANE de iPhone ocupan 1,04 GB (`p128`), 0,21 GB (`t6`) y 0,13 GB (shared expert); el bundle de Mac M6 ocupa 2,69 GB. Los GGUF compartidos suman 13,39 GB (MoE `IQ2_S`), 11,52 GB (Engram `IQ4_NL`) y 1,58 GB (drafter MTP). El diseño de streaming NVMe evita cargar todo en memoria.
- GPU/hardware recomendado: Apple A20 Pro (`h19p`, iPhone 18 Pro / Pro Max) y Apple M6 (`h18g`). No es compatible con GPUs NVIDIA ni AMD.
- GPU de consumo: no aplica; el paquete está orientado exclusivamente a hardware Apple con Neural Engine y Metal 4.
- Opciones de despliegue: app Anemll Forge (TestFlight para iOS y macOS) o compilación desde fuente (`Anemll/anemll-forge`, rama `qwen4-35B`). No se indica soporte para vLLM, llama.cpp estándar, Ollama o TGI con este bundle.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anemll/Qwen4-35B-A3B-CoreAI-ANE | 56,4B totales (35,9B MoE + 20,5B Engram) | 96K (Mac M6) | INT8 ANE, IQ2_S, IQ4_NL, Q4_K | Apache-2.0 | Hugging Face, TestFlight iOS/macOS |
| Qwen/Qwen4-35B-A3B | 56,4B totales | no disponible | BF16 y otras | Apache-2.0 | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales | no disponible | GSQ-RCO 2,75 bpw IQ2_S | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales | no disponible | IQ4_NL, Q4_K | Apache-2.0 | Hugging Face |

Los tres primeros son el mismo modelo base en distintos formatos; el paquete de Anemll es el único con exportaciones CoreAI ANE y runtime híbrido para Apple Silicon. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Cuantización agresiva: el MoE enrutado usa `IQ2_S` a 2,75 bpw; aunque el autor afirma preservar fidelidad, es esperable degradación en tareas sensibles a precisión.
- Dependencia de hardware: requiere Apple A20 Pro o M6 con iOS/macOS 27.0+; no funciona en equipos Apple Silicon anteriores ni en GPUs de otros fabricantes.
- Versión alpha: el código y la guía de compilación se etiquetan como "v0.1.x-alpha Research Preview", sin garantías de estabilidad para producción.
- Streaming SSD: el rendimiento depende de la velocidad de NVMe; discos lentos o con poca memoria libre pueden degradar la latencia.
- Idiomas soportados no documentados en esta ficha; conviene verificar cobertura multilingüe en el modelo base.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay evaluación publicada en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero los pesos de terceros (ISTA-DASLab, Unsloth, antirez) deben verificarse por separado.
- No se especifican sesgos conocidos ni restricciones de contenido en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/anemll/Qwen4-35B-A3B-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Anemll Forge (rama qwen4-35B): https://github.com/Anemll/anemll-forge/tree/qwen4-35B
- Anemll Flash llama.cpp: https://github.com/Anemll/anemll-flash-llama.cpp
- Anemll: https://github.com/Anemll/anemll
- TestFlight (iOS y macOS): https://testflight.apple.com/join/ThyEupev
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia antirez ds4: https://github.com/antirez/ds4
- Checkpoint de referencia antirez: https://huggingface.co/antirez/qwen4-35b-a3b-gguf
