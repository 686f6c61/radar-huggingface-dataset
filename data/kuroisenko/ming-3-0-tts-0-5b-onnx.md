# KuroiSenko/ming-3.0-tts-0.5b-onnx

## Resumen

Ming-3.0-tts-0.5B ONNX es una exportación autocontenida a ONNX Runtime del modelo de síntesis de voz `inclusionAI/Ming-3.0-tts-0.5B`, publicada por el usuario KuroiSenko. Se trata de un modelo TTS denso de 0,5 mil millones de parámetros con backbone basado en Qwen2 (24 capas, dimensión oculta 896, 2 cabezas KV de 64 dimensiones cada una), salida nativa a 44,1 kHz y una trama latente cada 80 ms.

La relevancia de esta variante radica en que elimina la dependencia de PyTorch para inferencia: todos los grafos están exportados a ONNX con cuantización mixta (4 y 8 bits mediante `MatMulNBits`), lo que permite desplegar TTS multilingüe en entornos ligeros, CPU o dispositivos sin GPU. El repositorio ocupa 1,8 GB e incluye codificador de hablante CAM++, codificador de audio, cabeza de flujo (flow matching), agregador y vocoder.

Soporta siete idiomas (chino, inglés, alemán, español, francés, coreano y japonés) y clonación de voz mediante prompts acústicos de referencia. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen2 (24 capas, hidden 896, 2 cabezas KV x 64) con flow head CFM/Euler y vocoder |
| Parámetros totales | 0,5B (modelo base); tamaño del repo ONNX 1,8 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32 (embeddings de hablante y proyección), fp16 (token embedding), 8-bit MatMulNBits (grafos LLM), 4-bit MatMulNBits (audio encoder, flow head, aggregator, vocoder) |
| Idiomas soportados | zh, en, de, es, fr, ko, ja |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, IR 8; speaker_embedding en opset 14) con pesos externos `llm_weights.bin` |

## Arquitectura y entrenamiento

El modelo combina un LLM denso tipo Qwen2 que genera latentes acústicos con una cabeza de flow matching (EPSS Euler CFM con muestreo CFG a 10 pasos) y un vocoder que convierte los latentes en forma de onda mono a 44,1 kHz. El pipeline completo incluye un codificador de hablante CAM++ (entrada: fbank Kaldi de 80 bins a 16 kHz; salida: embedding de 192 dimensiones proyectado a 896), un codificador de audio que transforma un WAV de referencia en latentes acústicos de 64 dimensiones, y un agregador que devuelve los latentes al espacio de embeddings del LM.

La exportación a ONNX no implica reentrenamiento: se han convertido los grafos, cuantizado los pesos y añadido entradas LoRA opcionales al LM (193 tensores LoRA: `lora_scale` más pares `lora_A`/`lora_B` de rango 16 para `q_proj`, `k_proj`, `v_proj` y `o_proj` en las 24 capas). Los cuatro grafos del LLM (prefill/decode, con y sin LoRA) comparten el archivo externo `llm_weights.bin` de 402,55 MB. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en siete idiomas: chino, inglés, alemán, español, francés, coreano y japonés.
- Clonación de voz mediante prompt acústico de referencia (codificador CAM++ y codificador de audio).
- Control de idioma objetivo mediante el prompt (`Target language: {Name}` para ja/ko).
- Generación de audio a 44,1 kHz mono con resolución temporal de 80 ms por trama latente.
- Soporte de ajuste fino ligero mediante LoRA en las proyecciones de atención del LM (grafos `llm_prefill_lora` y `llm_decode_lora`).
- Inferencia autocontenida en ONNX Runtime, sin dependencia de PyTorch.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá del prompt acústico de referencia.

## Casos de uso

- Atención al cliente automatizada: generación de respuestas habladas en varios idiomas con voz consistente mediante clonación a partir de un WAV de referencia, desplegable en servidores sin GPU gracias a la cuantización 4/8 bits.
- Audiolibros y narración: síntesis de texto largo a 44,1 kHz con una voz fija obtenida del codificador de hablante, ejecutable en CPU con ONNX Runtime.
- Accesibilidad: lectura en voz alta de contenido en siete idiomas para aplicaciones de asistencia, integrando los grafos ONNX en apps de escritorio o móviles.
- Doblaje y localización: generación de pistas de voz en español, francés, alemán, japonés o coreano manteniendo el timbre del hablante original mediante el prompt acústico.
- Asistentes de voz embebidos: despliegue en dispositivos de borde con presupuesto de memoria reducido, usando solo el modo LoRA o el modo plano según los grafos necesarios.
- Personalización por dominio: ajuste fino con LoRA (rango 16 sobre q/k/v/o) para adaptar el estilo de locución a un dominio concreto sin reentrenar el modelo completo.
- Generación de avisos y locuciones dinámicas: integración en pipelines que convierten texto variable (notificaciones, alertas) en audio en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 1,8 GB; en inferencia, el conjunto de pesos cuantizados (8-bit para el LLM, 4-bit para el resto) permite ejecución en CPU con varios GB de RAM. No se proporcionan cifras exactas de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; al ser ONNX Runtime con `MatMulNBits`, es compatible con ejecución en CPU y en GPU con soporte de operadores `com.microsoft`.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 4-8 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime (única librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conoce la resolución temporal (80 ms por trama latente) y que la cabeza de flujo usa 10 pasos Euler con CFG, pero no hay mediciones publicadas.
- Modos de carga: el modo plano omite `llm_*_lora.onnx`; el modo LoRA omite `llm_prefill.onnx`, `llm_decode.onnx`, `speaker_embedding.onnx`, `speaker_projection.onnx` y `audio_encoder.onnx`, reduciendo el espacio en disco.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Ming-3.0-tts-0.5B ONNX (este) | 0,5B | no disponible | 7 | MIT | ONNX |
| inclusionAI/Ming-3.0-tts-0.5B | 0,5B | no disponible | 7 | MIT | pesos originales (no disponible el formato exacto) |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad (MOS, WER) en la información disponible; el rendimiento real es desconocido.
- El modelo es una exportación cuantizada (4 y 8 bits) sin reentrenamiento: la cuantización puede degradar la fidelidad de la voz respecto al modelo base en fp16/fp32.
- Riesgo de alucinación y artefactos acústicos propio de modelos TTS generativos; no hay datos publicados sobre tasas de error.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); la licencia MIT no impone restricciones de uso ético, por lo que la responsabilidad recae en el integrador.
- La longitud de contexto del LM no está documentada, lo que limita planificar la síntesis de textos muy largos sin troceado.
- El prompt exige un formato específico con tokens especiales fijados (`<|im_start|>`, `<|im_end|>`, `<audioPatch>`, `<audio>`); errores en el layout degradan la salida.
- Los grafos LoRA requieren pasar 193 tensores adicionales en cada llamada, lo que complica la integración si no se usa el modo plano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente sin validación comunitaria.

## Enlaces

- Repositorio ONNX: https://huggingface.co/KuroiSenko/ming-3.0-tts-0.5b-onnx
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-0.5B
