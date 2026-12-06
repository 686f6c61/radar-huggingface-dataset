# narrivy/store

## Resumen

Narrivy Store es un repositorio agregador publicado por el desarrollador narrivy que no constituye un modelo único, sino un catálogo de paquetes de inferencia para la aplicación de dictado Narrivy. El repositorio empaqueta modelos de reconocimiento automático del habla (ASR) y modelos de lenguaje de limpieza y asistencia, junto con el propio runtime de OpenVINO, todo distribuido bajo una licencia denominada "per-pack", lo que significa que cada carpeta tiene su licencia específica.

El contenido principal son variantes de Whisper large-v3 y large-v3 turbo (en GGUF Q5_K_M, Q8_0 y OpenVINO IR INT8), el modelo Parakeet Unified EN 0.6B en GGUF Q8_0 para streaming, y modelos de lenguaje como Qwen3.5 4B (INT4) y S1-mini de Superwhisper (INT8). La aplicación instala cada pack en una revisión fijada del repositorio y verifica cada archivo contra el manifiesto del pack antes de usarlo, lo que aporta integridad y reproducibilidad en la distribución.

El dato de parámetros totales reportado por safetensors (618.309.121) corresponde a un componente concreto del repositorio, no al conjunto, que ocupa 15,3 GB. La relevancia actual reside en la orientación a despliegue local en hardware Intel (NPU, GPU, CPU) mediante OpenVINO y en CPU o GPU Vulkan mediante transcribe.cpp, un enfoque poco habitual frente a los catálogos de modelos monolíticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio agrupa modelos ASR tipo Whisper/Parakeet y LLM tipo Qwen/S1-mini) |
| Parámetros totales | 618.309.121 (dato de safetensors para un componente; no representa el conjunto del repositorio) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q5_K_M (5 bits), GGUF Q8_0 (8 bits), OpenVINO IR INT8, OpenVINO IR INT4 |
| Idiomas soportados | No disponible (los packs incluyen modelos EN y multilingües como Whisper large-v3, pero no se detalla la cobertura agregada) |
| Licencia | Otra: "per-pack" (cada carpeta con su propia licencia: CC-BY-4.0, Apache-2.0, MIT, Apache-2.0 con término de nombrado S1-mini) |
| Formato de pesos | GGUF, OpenVINO IR, ONNX (tag del repositorio) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos ya entrenados por terceros en formatos optimizados para inferencia local. Los packs de ASR incluyen Whisper large-v3 y large-v3 turbo (arquitectura transformer encoder-decoder con atención, en GGUF Q5_K_M y Q8_0 para el motor transcribe.cpp sobre CPU o GPU Vulkan, y en OpenVINO IR INT8 para el add-on de OpenVINO sobre NPU, GPU o CPU de Intel). También incluye Parakeet Unified EN 0.6B en GGUF Q8_0 con soporte de streaming, orientado a transcripción en tiempo real.

Los packs de lenguaje son Qwen3.5 4B en OpenVINO IR INT4 (para el asistente de IA) y S1-mini de Superwhisper en OpenVINO IR INT8 con técnica de cuantización "cw" (probablemente channel-wise), destinado a la limpieza de texto. El runtime OpenVINO 2026.4.0 para linux-x86_64 se distribuye como paquete propio junto con el driver NPU de Intel. No se detallan en la información disponible los volúmenes de tokens de entrenamiento, la composición de los datasets ni si hubo etapas de RLHF o DPO, ya que el autor no entrena estos modelos.

## Capacidades

- Reconocimiento automático del habla (ASR) con Whisper large-v3 y large-v3 turbo, tanto en formato GGUF como OpenVINO IR.
- Transcripción en streaming con Parakeet Unified EN 0.6B (GGUF Q8_0).
- Limpieza y corrección de texto dictado mediante S1-mini (INT8) para el flujo de posprocesado.
- Asistencia conversacional y generación de texto con Qwen3.5 4B (INT4) como motor del asistente de IA.
- Ejecución en CPU, GPU Vulkan, GPU Intel y NPU Intel mediante OpenVINO y transcribe.cpp.
- Verificación de integridad de cada archivo contra el manifiesto del pack antes de su uso.
- Instalación fijada a una revisión concreta del repositorio (reproducibilidad).
- Soporte de módulos adicionales como supresión de ruido y asistente de escritura.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por voz en local: la aplicación Narrivy usa los packs Whisper large-v3 (Q5_K_M, Q8_0 o INT8) para transcribir audio del usuario sin enviar datos a la nube, aprovechando la ventana de contexto del modelo y su calidad multilingüe.
- Transcripción en tiempo real: Parakeet Unified EN 0.6B en GGUF Q8_0 con streaming permite alimentar el texto a medida que se habla, adecuado para notas de reunión o subtitulado en vivo en inglés.
- Posprocesado de texto dictado: S1-mini INT8 corrige puntuación, mayúsculas y errores de la transcripción bruta antes de insertarla en el editor, reduciendo la carga manual del usuario.
- Asistente de escritura integrado: Qwen3.5 4B INT4 puede reescribir, resumir o reformular el texto dictado dentro de la propia aplicación, ejecutándose en NPU Intel para minimizar consumo.
- Despliegue en equipos Intel sin GPU dedicada: los packs OpenVINO IR INT8/INT4 aprovechan la NPU o iGPU de portátiles Intel, permitiendo dictado y asistencia en hardware de consumo.
- Distribución de software con integridad verificada: el esquema de packs con manifiesto y revisión fijada sirve de referencia para empaquetar modelos en aplicaciones de escritorio con garantías de reproducibilidad.
- Evaluación de motores ASR en distintos backends: un desarrollador puede comparar Whisper large-v3 en GGUF Q5_K_M (transcribe.cpp) frente a INT8 (OpenVINO) sobre el mismo audio para medir latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Whisper large-v3 Q5_K_M ~1,16 GB en disco; Q8_0 turbo ~886 MB; Whisper large-v3 INT8 ~1,57 GB; Parakeet 0.6B Q8_0 ~731 MB; Qwen3.5 4B INT4 ~3,58 GB; S1-mini INT8 ~623 MB. El consumo en ejecución depende del backend y del tamaño de lote.
- GPU recomendadas: GPU Intel (iGPU o Arc) para los packs OpenVINO; GPU compatible con Vulkan para transcribe.cpp; no se especifican modelos NVIDIA o AMD.
- Cabe en GPU de consumo: sí, los packs ASR y los LLM cuantizados están dimensionados para hardware de consumo; se requiere NPU o GPU Intel para la ruta OpenVINO.
- Opciones de despliegue: transcribe.cpp (GGUF, CPU/Vulkan), OpenVINO GenAI (IR, NPU/GPU/CPU), runtime OpenVINO 2026.4.0 linux-x86_64 incluido en el repositorio. No se mencionan vLLM, llama.cpp genérico, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Narrivy Store (conjunto) | 618.309.121 (componente safetensors) | No disponible | GGUF, OpenVINO IR, ONNX | per-pack | Hugging Face, 95 descargas |
| Whisper large-v3 (original OpenAI) | ~1.550 M | 30 s de audio por ventana | safetensors, PyTorch | Apache-2.0 | Hugging Face, ampliamente disponible |
| Whisper large-v3 turbo (original OpenAI) | ~809 M | 30 s de audio por ventana | safetensors, PyTorch | MIT | Hugging Face, ampliamente disponible |
| Parakeet Unified EN 0.6B (NVIDIA) | ~600 M | No disponible | NeMo, GGUF (vía terceros) | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los modelos origen que el repositorio redistribuye; no se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo único: los parámetros reportados por safetensors corresponden a un componente, no al conjunto, y no deben citarse como tamaño del modelo.
- La licencia "per-pack" implica que el uso comercial depende de la licencia de cada carpeta (CC-BY-4.0, Apache-2.0, MIT o Apache-2.0 con término de nombrado S1-mini); es necesario revisar cada pack por separado.
- No se documentan idiomas soportados a nivel agregado; Parakeet Unified EN 0.6B es específico de inglés y Whisper large-v3 es multilingüe, pero la cobertura efectiva no está detallada.
- No hay datos de benchmarks, latencia ni throughput publicados; cualquier estimación de rendimiento en producción requerirá medición propia.
- Riesgo de alucinación inherente a los modelos ASR (texto inventado en audio ruidoso o silencioso) y a los LLM de limpieza y asistencia (Qwen3.5 4B, S1-mini).
- La instalación está fijada a revisiones concretas y verificada por manifiesto: actualizar packs requiere cambios en la aplicación, no solo descargar el repositorio.
- La ruta OpenVINO está limitada a hardware Intel (NPU, GPU, CPU) y a linux-x86_64 según el runtime incluido; otras plataformas no están cubiertas en la información disponible.
- Sesgos conocidos: no documentados por el autor; los modelos subyacentes heredan los sesgos de sus datasets originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/narrivy/store
- Pack Parakeet Unified EN 0.6B (GGUF Q8_0): https://huggingface.co/narrivy/store/tree/main/models/gguf/parakeet-unified-en-0.6b-q8-0
- Pack Whisper large-v3 (GGUF Q5_K_M): https://huggingface.co/narrivy/store/tree/main/models/gguf/whisper-large-v3-q5-k-m
- Pack Whisper large-v3 turbo (GGUF Q8_0): https://huggingface.co/narrivy/store/tree/main/models/gguf/whisper-large-v3-turbo-q8-0
- Pack Whisper large-v3 (OpenVINO INT8): https://huggingface.co/narrivy/store/tree/main/models/openvino/whisper-large-v3-int8
- Pack Whisper large-v3 turbo (OpenVINO INT8): https://huggingface.co/narrivy/store/tree/main/models/openvino/whisper-large-v3-turbo-int8
- Pack Qwen3.5 4B (OpenVINO INT4): https://huggingface.co/narrivy/store/tree/main/models/llm/qwen3.5-4b-int4-ov
- Pack S1-mini (OpenVINO INT8): https://huggingface.co/narrivy/store/tree/main/models/llm/s1-mini-int8-cw-ov
- Runtime OpenVINO 2026.4.0 (linux-x86_64): https://huggingface.co/narrivy/store/tree/main/runtimes/openvino/2026.4-linux-x86_64
