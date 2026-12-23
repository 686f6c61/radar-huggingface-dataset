# Aitherium/AitherBits-4B-v3-Omni

## Resumen

AitherBits-4B-v3-Omni es un checkpoint multimodal cuantizado de 4.205.751.296 parámetros derivado de Qwen/Qwen3.5-4B, publicado por Aitherium el 17 de diciembre de 2026. Combina un modelo base denso de 4B cuantizado con PTQ2_A32 (rotación Hadamard de bloque 128, ternario) junto con proyectores de visión y audio injertados (Whisper Base como encoder de audio y un proyector multimodal Q8_0), formando un paquete "omni" de 1,91 GiB que cubre texto, visión y audio de forma nativa.

El modelo está diseñado para inferencia en dispositivo (on-device), orientado a teléfonos y GPUs de consumo de 4-6 GB de VRAM. La propuesta de valor es ejecutar un modelo multimodal de 4B con comprensión de audio y visión sin depender de servicios en la nube ni de rondas externas de STT/TTS. Su relevancia radica en el empaquetado extremadamente compacto (1,85 GiB de pesos residentes en VRAM) y en una arquitectura de cuantización propia que exige un runtime específico.

La licencia es ORRL-1.0 (etiquetada como "other" en el Hub), con el modelo base Qwen/Qwen3.5-4B bajo Apache-2.0. El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-4B) con cuantización PTQ2_A32 Hadamard-128 y proyectores de visión/audio injertados |
| Parametros totales | 4.205.751.296 (metadatos del Hub); el paquete completo ocupa 2.040.740.192 bytes en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (configurado en los benchmarks del autor) |
| Tipos de cuantizacion | PTQ2_A32 (ternario, tipo GGUF 145), Q8_0 (proyectores y encoder de audio), LoRA en fp16/bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | ORRL-1.0 (etiqueta "other"); modelo base Apache-2.0 |
| Formato de pesos | GGUF (base, mmproj, audioproj, encoder de audio y LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros, y aplica una cuantización post-entrenamiento (PTQ) denominada PTQ2_A32 con rotación Hadamard de bloque 128 y pesos ternarios, que reduce el peso base a 1,40 GiB. Sobre ese base se injertan varios componentes: un proyector de audio WhisperBase (26,0 MiB), un encoder Whisper Base en Q8_0 (79,2 MiB), un proyector de visión Q8_0 (349,9 MiB) y un adaptador LoRA conjunto de audio y visión (58,2 MiB, escala 1,0). El paquete completo suma 1,91 GiB.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica destacable es la cuantización PTQ2_A32 con rotación Hadamard, que permite comprimir el base a pesos ternarios manteniendo un formato GGUF propio (tipo 145) no soportado por llama.cpp estándar, junto con el injerto nativo de audio (.audioproj.gguf) que evita rondas externas de transcripción. La inferencia requiere el runtime propietario awzeal-core (awzeal-d).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Comprensión de audio nativa mediante el encoder Whisper Base injertado (entrada de audio tipo `input_audio`).
- Comprensión de imágenes mediante el proyector de visión Q8_0 (entrada `data:image/...;base64,...`).
- Razonamiento y matemáticas heredados del base Qwen3.5-4B (no se detallan capacidades específicas en la información disponible).
- API compatible con OpenAI (`/v1/chat/completions`) para texto, visión y audio.
- Ejecución local en dispositivo sin dependencias de nube.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- Capacidades multilingües limitadas al inglés declarado.

## Casos de uso

- Asistentes de voz en dispositivo: el modelo integra un encoder Whisper Base y un proyector de audio, por lo que puede recibir audio directamente y responder en texto sin un servicio STT externo, adecuado para aplicaciones móviles con presupuesto de VRAM de 4-6 GB.
- Descripción y análisis de imágenes en el borde: el proyector de visión Q8_0 (349,9 MiB) permite clasificar, describir o responder preguntas sobre imágenes capturadas por la cámara de un teléfono, manteniendo los datos en el dispositivo.
- Chat multimodal en portátiles con GPU de consumo: con 1,85 GiB de pesos residentes, cabe en GPUs de 4-6 GB y permite conversaciones que alternan texto, imagen y audio en una sola sesión.
- Transcripción y resumen de notas de voz: el modelo puede recibir `input_audio` y generar resúmenes o respuestas textuales, útil en aplicaciones de productividad offline.
- Prototipado de agentes multimodales locales: la API compatible con OpenAI facilita integrar el modelo en pipelines existentes que envían texto, imagen o audio a un endpoint local.
- Evaluación de cuantización ternaria en investigación: el formato PTQ2_A32 con rotación Hadamard y el runtime awzeal-core sirven para estudiar el impacto de la cuantización ternaria en tareas multimodales.
- Demostraciones de privacidad y coste cero: al ejecutarse íntegramente en silicio local (coste 0,00 USD según el autor), es adecuado para escenarios con requisitos de soberanía de datos.

## Benchmarks y rendimiento

El autor publica métricas de inferencia en hardware real (NVIDIA GeForce RTX 5070 Laptop GPU de 12 GiB, runtime awzeal-d, contexto 8.192, KV en fp16), no benchmarks de calidad de tareas:

| Metrica | Valor medido |
|---|---|
| Decodificación single-stream (batch=1, greedy, temp=0.0) | 84,38 tok/s (pico 93,62 tok/s) |
| Time-To-First-Token (sin caché) | 180,7 ms |
| Media de producción en 13 horas (212 peticiones / 392.429 tokens) | 47,01 tok/s decodificación · 469,97 tok/s prefill |
| VRAM de pesos base | 1,399 GiB |
| VRAM del proyector de visión (mmproj) | 345,4 MiB |
| VRAM del injerto de audio (AudioProj + Whisper Base) | 116,3 MiB |
| VRAM total de pesos Omni residentes | 1,85 GiB |
| Coste de plataforma/API | 0,00 USD (autohospedado) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,85 GiB de pesos residentes (1,399 GiB base + 345,4 MiB visión + 116,3 MiB audio) más overhead de KV cache para 8.192 tokens en fp16.
- GPU recomendadas: NVIDIA GeForce RTX 5070 Laptop (12 GiB) como referencia medida; el autor indica que cabe en GPUs de teléfono o portátil de 4-6 GB.
- Cabe en GPU de consumo: sí, en GPUs de 4-6 GB o superiores.
- Opciones de despliegue: únicamente awzeal-core (awzeal-d, Rust) según el autor; llama.cpp estándar no decodifica PTQ2_A32 (tipo GGUF 145) ni .audioproj.gguf.
- Latencia y throughput: TTFT de 180,7 ms sin caché y 84,38 tok/s de decodificación single-stream en RTX 5070 Laptop; 47,01 tok/s de decodificación y 469,97 tok/s de prefill en media de producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherBits-4B-v3-Omni | 4.205.751.296 (paquete 1,91 GiB) | 8.192 | Texto, visión, audio | ORRL-1.0 | GGUF + awzeal-core |
| AitherBits-4B-v2-PTQ1_0 | 4B (cuantización PTQ1_0) | No disponible | Texto (CPU/WebGPU/WASM) | No disponible | GGUF |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B (MoE) | No disponible | Texto/agentes | No disponible | GGUF |
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B | No disponible | Texto | No disponible | GGUF |

La comparativa se limita a modelos de la propia familia Aitherium, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto limitado a 8.192 tokens, insuficiente para tareas de contexto largo.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de calidad ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia ORRL-1.0 (etiqueta "other"): las restricciones para uso comercial no están detalladas en la información disponible; el modelo base Qwen/Qwen3.5-4B es Apache-2.0, pero la licencia derivada puede imponer condiciones adicionales.
- Dependencia de runtime propietario: requiere awzeal-core; llama.cpp estándar no soporta el formato PTQ2_A32 ni el injerto de audio, lo que limita la portabilidad.
- La cuantización ternaria (PTQ2_A32) puede degradar la calidad respecto al base Qwen3.5-4B original; no se aportan métricas de calidad que lo cuantifiquen.
- Las métricas de rendimiento proceden de un único hardware (RTX 5070 Laptop) y de un runtime concreto; la reproducibilidad en otras plataformas no está verificada.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Familia Aitherium en Hugging Face: https://huggingface.co/Aitherium
- Pool de dispositivos: https://aitherium.com/pool
- Checkpoint PTQ1_0 alternativo: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Modelo MoE 35B: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo denso 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
