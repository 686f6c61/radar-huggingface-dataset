# akamotaco/Ternary-Bonsai-2.5-27B-ventunoq-npu

## Resumen

Ternary Bonsai 2.5 27B (Ventuno Q NPU) es un paquete de despliegue para hardware Qualcomm Hexagon HTP v75 (SoC QCS8275) del modelo Ternary Bonsai 2.5 27B de Prism ML, un transformer híbrido de 27.360 millones de parámetros cuantizado a pesos ternarios (Q2_0, ~2,13 bits por peso) sobre una base Qwen/Qwen3.8-27B. Lo publica el usuario akamotaco y su valor no está en los pesos (que son idénticos a los oficiales de Prism ML) sino en el trabajo de ingeniería que los hace ejecutarse íntegramente en la NPU Hexagon de una placa Arduino Ventuno Q de ~12 W, con parches de kernel HVX/HMX, cabecera MTP de decodificación especulativa y torre de visión.

El modelo base resuelve el problema de ejecutar un LLM de 27B en un dispositivo de borde con 14 GiB de LPDDR5 y sin acelerador dedicado convencional: la cuantización ternaria reduce los pesos a 7,91 GB y permite que las 65 capas residan en memoria y se ejecuten en la NPU. La arquitectura híbrida combina atención lineal Gated DeltaNet con capas de atención completa, lo que abarata el coste de contexto largo.

Es relevante ahora porque demuestra que un modelo agéntico con tool calling, modo de razonamiento y visión puede correr en una placa de bajo consumo con métricas verificadas en hardware real (prefill de 145 tok/s, decodificación de 4,5 a 9 tok/s según carga). La ficha describe el paquete tal como lo publica su autor; no se dispone de información sobre el modelo base más allá de lo que referencia esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Full Attention, 65 capas, con cabecera MTP de decodificación especulativa y torre de visión opcional |
| Parametros totales | 27.360 M (modelo base); 460.730.096 en safetensors del repo (subconjunto de cabeceras/adaptadores) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 4K y 8K verificados en hardware (8K probado con 6.681 tokens) |
| Tipos de cuantizacion | Ternaria Q2_0 (~2,13 bpw, 7,91 GB) y PTQ1_0 (1,76 bpw, 5,93 GB, sin kernel HTP); torre de visión en mmproj-Q8_0 |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados; el autor reporta decodificación y resumen en coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más parche de kernel y scripts de despliegue |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 65 capas que alterna capas de atención lineal Gated DeltaNet con capas de atención completa, lo que reduce el coste computacional y de memoria en contextos largos. Los pesos se almacenan en formato ternario estricto en {-1, 0, +1} (log2(3) ≈ 1,585 bits por peso) con escalas FP16 por grupo de 128 y una base rotada mediante Hadamard por bloques. Sobre esa base, el paquete añade una cabecera MTP (Multi-Token Prediction) en el bloque 64 que actúa como borrador para decodificación especulativa, y una torre de visión de 0,47B parámetros en mmproj-Q8_0.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable del paquete es de ingeniería: un parche de 8 ficheros (+285/-57 líneas) sobre ggml-org/llama.cpp@230c2d5 que añade kernels HVX/HMX para HTP v75 y un parche de seguridad FastRPC, permitiendo ejecutar las 65 capas en la NPU Hexagon con reparto automático de tensores y un lanzador seguro frente a fugas de memoria ION.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking mode) verificado a 6,57 tok/s con MTP.
- Generación de código, con decodificación específica para coding a 4,87 tok/s.
- Tool calling y function calling: produce JSON válido de `tool_calls` en paralelo con precisión del 92,2 % y 9,09 tok/s.
- Razonamiento multi-paso y flujos agénticos, con decodificación especulativa MTP (n_max=7) que acelera las cargas más dependientes de secuencia.
- Capacidades multimodales de visión: procesa diagramas matemáticos y OCR (probado con un diagrama de matmul y una página del NYT de 1969), con codificación ViT en CPU de 25 a 43 s.
- Contexto largo: supera Needle-in-a-Haystack a 8K con recuperación literal exacta.
- Multilingüe limitado a inglés y coreano según la model card.
- Despliegue en borde en NPU Hexagon con telemetría de potencia y térmica verificada.

## Casos de uso

- Asistente agéntico en dispositivo de borde: el modelo ejecuta tool calling con JSON válido al 92,2 % de precisión y 9,09 tok/s, lo que permite encadenar llamadas a herramientas locales en una placa de 12 W sin depender de la nube.
- Automatización de atención al cliente multilingüe (inglés/coreano): con contexto de 4K a 8K y decodificación estable de 4,5 tok/s, puede gestionar conversaciones multi-turno en un terminal físico o kiosco empotrado.
- Procesamiento de documentos con OCR y comprensión de diagramas: la torre de visión integrada permite extraer texto de imágenes y resumirlo en coreano, útil en digitalización de archivos en campo.
- Generación de código en entornos con restricciones de red: la decodificación para coding a 4,87 tok/s y el soporte de tool calling permiten integrarlo en asistentes de desarrollo offline o en placas de robótica.
- Razonamiento con modo de pensamiento para tareas de análisis: el modo thinking con MTP alcanza 6,57 tok/s y salida byte a byte idéntica, adecuado para diagnóstico técnico local sin conexión.
- Recuperación sobre corpus largos en el dispositivo: la ventana de 8K con Needle-in-a-Haystack al 100 % sirve para consultar manuales técnicos o normativa almacenada localmente.
- Prototipado de IA de borde e investigación en NPUs: el paquete incluye devlog, presets y parches reproducibles, lo que lo convierte en base para experimentar con kernels Hexagon y decodificación especulativa.

## Benchmarks y rendimiento

Resultados medidos en hardware Arduino Ventuno Q (QCS8275, 14 GiB LPDDR5, ~12 W) según la model card:

| Carga | Upstream llama.cpp / CPU | Este paquete (HTP v75) | Aceleración |
|---|---:|---:|---|
| Prefill pp512 | 123,90 tok/s (CPU 0,74) | 145,40 tok/s | +17,4 % (196× CPU) |
| Prefill pp2 / pp4 / pp8 | 4,01 / 4,67 / 10,39 tok/s | 5,60 / 6,47 / 12,62 tok/s | +40 % / +38,5 % / +21 % |
| Decode general/coreano (sin MTP, 4K) | CPU 0,66 tok/s | 4,51-4,63 tok/s | 7,0× CPU |
| Decode coding (MTP n_max=7, 4K) | 4,52 tok/s sin MTP | 4,87 tok/s (media 3,88) | +7,7 % |
| Thinking mode (MTP n_max=7, 4K) | 4,49 tok/s sin MTP | 6,57 tok/s (media 5,30) | 1,45× real (10,0× CPU) |
| Tool calling JSON (MTP n_max=7, 4K) | 4,51 tok/s sin MTP | 9,09 tok/s (acc 92,2 %) | 2,01× real (13,8× CPU) |
| Contexto largo 8K (6.681 tok) | — | 133,43 tok/s prefill / 3,93 tok/s decode | 100 % PASS NIAH |
| Visión + MTP | — | 25-43 s encode + 4,41-4,45 tok/s decode | OCR y diagramas exactos |

Telemetría: consumo de 11,96-12,44 W, temperatura NSP de 38,6-40,8 °C, fuga ION de 0 MB y cero segfaults. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: los pesos Q2_0 ocupan 7,91 GB y la torre de visión 629 MB; la placa de referencia dispone de 14 GiB LPDDR5 compartidos.
- Hardware objetivo: SoC Qualcomm QCS8275 con NPU Hexagon HTP v75 (placa Arduino Ventuno Q, Ubuntu 24.04 ARM64, kernel 6.8.0-1093-qcom).
- GPU de escritorio: no disponible; el paquete está orientado a NPU Hexagon y no se documenta despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para este paquete; los pesos ternarios Q2_0 son compatibles con llama.cpp en CPU, pero las métricas publicadas son de NPU.
- Despliegue: llama.cpp con el parche HTP v75 incluido, lanzador run_bonsai_ventunoq.sh y presets JSON; requiere Qualcomm Hexagon SDK 6.7.0.0 propio (no se redistribuye).
- Latencia y throughput: prefill de 145,40 tok/s, decodificación de 4,51 a 9,09 tok/s según carga, con 35,7-36,6 GB/s de ancho de banda sostenido y microbenchmark de 19,16 TFLOPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (este paquete) | 27.360 M | 4K/8K | Ternaria Q2_0, PTQ1_0 | Apache-2.0 | Hugging Face, NPU Hexagon |
| Ternary-Bonsai-2.5-27B-GGUF (Prism ML) | 27.360 M | no disponible | Ternaria Q2_0, PTQ1_0 | Apache-2.0 | Hugging Face, llama.cpp genérico |
| gemma-4-E2B-it-qat-ventunoq-npu (akamotaco) | no disponible | no disponible | QNN W4A16 | no disponible | Hugging Face, misma placa |
| gemma-4-E4B-it-qat-ventunoq-npu (akamotaco) | no disponible | no disponible | QNN W4A16 | no disponible | Hugging Face, misma placa |

## Limitaciones y advertencias

- Idiomas limitados a inglés y coreano; no se declara soporte de castellano ni de otros idiomas.
- El paquete está atado a un SoC concreto (QCS8275, HTP v75) y a una placa Arduino Ventuno Q; no es un despliegue portable a otras NPUs o GPUs.
- Requiere compilar con Qualcomm Hexagon SDK 6.7.0.0 propio; no se redistribuyen binarios ni cabeceras del SDK.
- El throughput de decodificación es bajo en términos absolutos (4,5-9 tok/s), adecuado para borde pero no para aplicaciones interactivas de alta demanda.
- La codificación de visión es lenta (25-43 s) y se ejecuta en CPU, no en la NPU.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni información sobre sesgos o tasa de alucinación del modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-05) sin validación comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B y de los pesos de Prism ML por separado.
- El parche de kernel es específico de una versión concreta de llama.cpp (@230c2d5) y puede romper con actualizaciones upstream.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/akamotaco/Ternary-Bonsai-2.5-27B-ventunoq-npu
- Pesos oficiales del modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Modelo hermano gemma-4-E2B en la misma placa: https://huggingface.co/akamotaco/gemma-4-E2B-it-qat-ventunoq-npu
- Modelo hermano gemma-4-E4B en la misma placa: https://huggingface.co/akamotaco/gemma-4-E4B-it-qat-ventunoq-npu
- README en coreano: https://huggingface.co/akamotaco/Ternary-Bonsai-2.5-27B-ventunoq-npu/blob/main/README_ko.md
