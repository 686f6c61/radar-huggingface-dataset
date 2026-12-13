# geoffsym/google_gemma-4-12B-it-basalt

## Resumen

Gemma 4 12B NVFP4-MLP for Basalt es un empaquetado cuantizado del modelo google/gemma-4-12B-it, publicado por el usuario geoffsym en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint oficial de Google a un formato propietario del motor de inferencia Basalt, con capas MLP en NVFP4 (W4A4 sobre tensor cores FP4) y atención/cabeza en FP8. El paquete incluye además el drafter google/gemma-4-12B-it-assistant para decodificación especulativa.

La relevancia de este artefacto es fundamentalmente de despliegue: permite ejecutar un modelo de 12B parámetros con contexto de hasta 262.144 tokens en una GPU consumer Blackwell de 16 GB (RTX 5060 Ti), con un consumo de VRAM medido de en torno a 10 GiB. Frente al pack oficial F8, que ocupa 13,38 GiB y no puede alojar 128k de contexto en 16 GB, esta variante reduce huella y mejora el throughput de decodificación.

Es importante subrayar que este pack es text-only: no incluye el embedder unificado de visión y audio del modelo original, por lo que debe servirse sin flags de visión. Requiere Basalt 0.6.0 o superior sobre NVIDIA Blackwell (sm_120), lo que limita su uso a hardware muy reciente y a un motor de inferencia específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), empaquetado para el motor Basalt |
| Parametros totales | 12B (modelo base google/gemma-4-12B-it) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | MLP en NVFP4 (W4A4, tensor cores FP4); atención y cabeza en FP8; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack propietario del motor Basalt) |
| Tamano del pack | 10.669.981.512 bytes (9,94 GiB) |
| SHA-256 | `1ea4bcbfd1c4182d475e8d48125893cf8257ab7c0353c649ae530c39748d5c25` |
| Modelo base | google/gemma-4-12B-it |
| Drafter incluido | google/gemma-4-12B-it-assistant |
| Version minima del motor | Basalt 0.6.0+ (benchmarks con 0.7.1.327) |
| Hardware requerido | NVIDIA Blackwell (sm_120) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer de 12B parámetros ajustado con instrucciones. Este pack no aporta entrenamiento nuevo: es una conversión del checkpoint oficial mediante la herramienta `tools/convert/convert.py` de Basalt, con la bandera `--mlp-nvfp4` que aplica cuantización NVFP4 a las capas MLP (pesos y activaciones en 4 bits sobre tensor cores FP4) y mantiene atención y cabeza en FP8. El KV cache también se almacena en FP8.

La innovación técnica principal es la combinación de cuantización agresiva en MLP con decodificación especulativa mediante el drafter gemma-4-12B-it-assistant, que alcanza una tasa de aceptación de borradores (draft accuracy) de entre el 54,8% y el 56,6% según la profundidad de contexto. Esto permite mantener velocidades de decodificación de unos 85-86 t/s con prefills de aproximadamente 4.900 t/s en una RTX 5060 Ti de 16 GB. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni procesos de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en modalidad text-only (el pack no incluye el embedder de visión ni audio del modelo original).
- Razonamiento y conversación multi-turno con instrucciones, heredados de gemma-4-12B-it.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificación especulativa integrada mediante el drafter assistant, con aceleración medida en decodificación.
- Inferencia eficiente en VRAM reducida gracias a MLP en NVFP4 y KV cache en FP8.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo thinking, visión o audio: no disponible en este pack (text-only declarado).

## Casos de uso

- Despliegue de un LLM de 12B en GPU consumer Blackwell de 16 GB: el pack ocupa en torno a 10 GiB de VRAM con contexto de 262k, lo que permite ejecutar el modelo en una RTX 5060 Ti sin recurrir a múltiples GPU.
- Procesamiento de documentos largos: con 262.144 tokens de contexto se pueden ingerir contratos, informes o bases de código completas en una sola pasada, manteniendo el KV cache en FP8 para no desbordar la VRAM.
- Asistentes conversacionales de contexto extendido: la ventana de 256k permite mantener historiales de conversación muy largos sin truncamiento, útil en atención al cliente o tutoría.
- Prototipado e investigación en hardware de gama media: investigadores con una sola GPU Blackwell pueden evaluar el comportamiento de Gemma 4 12B con cuantización NVFP4 y comparar frente al pack F8 oficial.
- Generación de texto a alta velocidad en entornos con restricciones de memoria: los 85-86 t/s de decodificación medidos permiten servir respuestas interactivas en una única GPU consumer.
- Evaluación de motores de inferencia: sirve como referencia para medir el rendimiento de Basalt frente a otras soluciones (vLLM, llama.cpp) en términos de prefill, decode y aceptación del drafter.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado: la reserva de VRAM configurable (`--vram-reserve-mib 1024`) facilita convivir con otros procesos en la misma GPU.

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.327.g516d7ade4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Draft acc. | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 65.536 | fp8 | 2.048 | 4.942,6 | 85,6 | 55,3% | 9,63 | 4,08 |
| 131.072 | fp8 | 2.048 | 4.934,5 | 85,5 | 54,8% | 9,76 | 4,08 |
| 262.144 | fp8 | 2.048 | 4.903,0 | 86,5 | 56,6% | 10,01 | 4,08 |

Comparación con el pack oficial F8 a 64k de contexto: 4.213,6 t/s de prefill y 67,9 t/s de decode, con 13,38 GiB de VRAM. El pack F8 no puede alojar 128k con KV FP8 en 16 GB de VRAM.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 9,63 GiB (contexto 64k) y 10,01 GiB (contexto 262k) con KV FP8, más una reserva configurable de 1 GiB.
- RAM del sistema: aproximadamente 4,08 GiB adicionales en los benchmarks.
- GPU requerida: NVIDIA Blackwell con compute capability sm_120 (por ejemplo, RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, o GPUs de datacenter Blackwell). No funciona en arquitecturas anteriores por el uso de tensor cores FP4.
- Cabe en GPU consumer: sí, verificado en RTX 5060 Ti de 16 GB.
- Motor de despliegue: exclusivamente Basalt (versión 0.6.0 o superior; benchmarks con 0.7.1.327). No es compatible con vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.basalt`.
- Comando de servicio de referencia:
  ```bash
  basalt-inference serve Gemma-4-12B-it-NVFP4-F8.basalt \
    --alias gemma-4-12b-nvfp4-256k \
    --max-context 262144 \
    --kv fp8 \
    --vram-reserve-mib 1024
  ```
- Throughput medido: prefill en torno a 4.900 t/s y decode en torno a 85-86 t/s con profundidad de prompt de 2.048 tokens.
- Latencia: no disponible de forma explícita; puede estimarse a partir del throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | VRAM (64k) | Prefill (t/s) | Decode (t/s) | Licencia | Motor |
|---|---:|---:|---|---:|---:|---:|---|---|
| Este pack (NVFP4-MLP) | 12B | 262.144 | `.basalt` | 9,63 GiB | 4.942,6 | 85,6 | Apache 2.0 | Basalt 0.6.0+ |
| Pack oficial F8 de Gemma 4 12B | 12B | no disponible (no cabe 128k en 16 GB) | `.basalt` | 13,38 GiB | 4.213,6 | 67,9 | Apache 2.0 | Basalt |
| google/gemma-4-12B-it (original) | 12B | no disponible | safetensors | no disponible | no disponible | no disponible | Apache 2.0 | Múltiples |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría. No disponible para alternativas externas.

## Limitaciones y advertencias

- El pack es text-only: no incluye el embedder unificado de visión ni audio del modelo original; debe servirse sin flags de visión.
- Requiere hardware NVIDIA Blackwell (sm_120); no es ejecutable en GPUs Ampere, Ada ni anteriores.
- Depende exclusivamente del motor Basalt en versión 0.6.0 o superior; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- La cuantización NVFP4 en MLP y FP8 en atención puede degradar la calidad respecto al modelo original en FP16/BF16; no se han publicado métricas de calidad que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se dispone de evaluaciones específicas para este pack.
- Sesgos conocidos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados no especificados; conviene validar el rendimiento en castellano antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base google/gemma-4-12B-it y del motor Basalt.
- El rendimiento medido corresponde a una única configuración (RTX 5060 Ti, 64 GB DDR4, Basalt 0.7.1.327); puede variar con otra GPU, versión del motor o carga del sistema.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) para este pack.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/google_gemma-4-12B-it-basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Pack de referencia del autor del motor: https://huggingface.co/jesdga/Gemma-4-Basalt
