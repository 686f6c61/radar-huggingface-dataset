# jinhwan000/qwen3-tts-0.6b-base-ov

## Resumen

`jinhwan000/qwen3-tts-0.6b-base-ov` es una exportación a OpenVINO IR del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, realizada por el usuario jinhwan000. El objetivo de esta conversión no es otro que habilitar inferencia eficiente sobre hardware Intel (GPU Arc y CPU) mediante el runtime OpenVINO, con un diseño específico para *continuous batching* por rondas: múltiples peticiones de síntesis comparten una misma GPU avanzando un frame de 80 ms por ronda.

El modelo subyacente es un sistema TTS de Qwen con 0,6 mil millones de parámetros, orientado a clonación de voz (voice cloning) y soporte multilingüe en diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano). La exportación divide el modelo en componentes (`talker.xml`, `frame_head.xml`, `dec_transformer.xml`, `dec_back.xml`, entre otros) para permitir batching dinámico con PagedAttention y ventanas deslizantes.

Es relevante ahora porque demuestra que es posible servir TTS de calidad con clonación de voz a decenas de peticiones concurrentes sobre una GPU de consumo Intel Arc B580, con un RTF de 0,81 a 48 peticiones simultáneas, lo que abre la puerta a despliegues de bajo coste fuera del ecosistema NVIDIA. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (talker de 28 capas, hidden 1024, atención 16×128 = 2048, 8 cabezas KV) + decoder de habla; exportado a OpenVINO IR |
| Parametros totales | 0,6 B (aproximadamente, según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (GPU Arc B580), f32 (CPU); KV cache en f16; `ACTIVATIONS_SCALE_FACTOR=8` en frame head |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (XML + bin) para los componentes del modelo; safetensors para `model.safetensors` y `speech_tokenizer/model.safetensors` del repositorio original |

## Arquitectura y entrenamiento

La exportación mantiene la arquitectura del modelo base Qwen3-TTS-12Hz-0.6B-Base: un *talker* (transformer de 28 capas con dimensión oculta 1024, atención de 2048 de ancho con 16 cabezas de 128 y 8 cabezas KV) que genera códigos de habla a 12 Hz, junto con un *code predictor* y un decoder de habla compuesto por `dec_transformer` y `dec_back`. El encoder de hablante incluido en `model.safetensors` produce un x-vector de 1024 dimensiones para la clonación de voz. Los componentes del decoder de habla son idénticos a los de la exportación de 1,7 B.

La conversión a OpenVINO IR está optimizada para *continuous batching* por rondas: cada petición avanza un frame de 80 ms por ronda. Se aplica conversión PagedAttention en `talker.xml` y `dec_transformer.xml` con `sliding_window = 72`, y *buckets* estáticos para `frame_head.xml` y `dec_back.xml`. Un detalle crítico documentado por el autor es que `dec_back` debe compilarse sin la caché de compilación de OpenVINO, ya que cargado desde caché produce audio incorrecto para buckets ≥ 16 en la Arc B580. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) a 12 Hz de tasa de frames (80 ms por frame).
- Clonación de voz mediante dos modos: *x-vector-only* (prompt con vector de hablante) e ICL (in-context learning, usando códigos de referencia del speech tokenizer).
- Soporte multilingüe en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- *Continuous batching* por rondas: hasta 48 peticiones ICL concurrentes en tiempo real sobre Arc B580 (64 con prompts x-vector-only).
- Inferencia sobre GPU Intel Arc y CPU mediante OpenVINO.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada (es un modelo TTS puro).

## Casos de uso

- **Servicio de TTS multiusuario en hardware Intel**: el diseño de batching por rondas permite atender hasta 48 peticiones ICL concurrentes en una Arc B580 con RTF de 0,81, adecuado para plataformas de lectura de contenido o asistentes de voz con múltiples usuarios simultáneos.
- **Clonación de voz para doblaje y locución**: el modo ICL permite clonar una voz a partir de una referencia de 7–9 segundos, útil para generar locuciones personalizadas en diez idiomas sin grabar de nuevo.
- **Generación de audiolibros y contenido largo**: la tasa de 12 Hz y el batching estable permiten sintetizar texto extenso con latencia de primer frame de 54–127 ms según carga.
- **Integración en pipelines de accesibilidad**: conversión de texto a voz en aplicaciones de lectura para personas con discapacidad visual, desplegable sobre CPU o GPU Intel sin depender de CUDA.
- **Prototipado de asistentes conversacionales**: el soporte multilingüe y la baja latencia de primer frame (54 ms con una petición) lo hacen apto para respuestas de voz en tiempo casi real.
- **Evaluación de despliegues edge**: al ejecutarse en OpenVINO sobre CPU y Arc, sirve para validar arquitecturas de servicio TTS en entornos sin GPUs NVIDIA.
- **Generación de voces para videojuegos o contenido interactivo**: la clonación ICL y el batching permiten generar múltiples líneas de diálogo con distintas voces en una sola pasada.

## Benchmarks y rendimiento

Paridad con la referencia oficial fp32 (4 casos en coreano, 54–108 frames, greedy):

| Dispositivo | Talker hidden (RMS relativo) | Códigos greedy vs referencia (c0 · code predictor) | SNR de decode vs decoder oficial |
|---|---|---|---|
| CPU f32 | 1,2e-6 | 100 % · 100 % | 110,5–112,8 dB |
| Arc B580 f16 | 1,7–2,2e-3 | 99,1–100 % · 98,0–99,1 % | 51,7–53,2 dB |

Síntesis con batching por rondas en Arc B580, clonación ICL (referencia ~7–9 s), 48 slots, 10 s por punto:

| Peticiones activas | Mediana · p95 por ronda | Rondas > 80 ms | RTF mediano por utterance | Primer frame de audio (mediana) |
|---|---|---|---|---|
| 1 | 24,6 · 27,6 ms | 0 % | 0,34 | 54 ms |
| 32 | 49,5 · 64,1 ms | 0,5 % | 0,66 | 105 ms |
| 48 | 62,2 · 75,7 ms | 2,5 % | 0,81 | 127 ms |

Desglose por ronda a 48 peticiones: talker 24,9 ms · frame head 20,6 ms · decoder 17,1 ms. El límite en tiempo real sobre Arc B580 es de 48 peticiones ICL concurrentes (56 produce un 9,7 % de rondas por encima de 80 ms); con prompts x-vector-only sostiene 64.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 2,9 GB; en f16 sobre GPU el modelo completo más KV cache cabe holgadamente en 8 GB de VRAM.
- **GPU recomendadas**: Intel Arc B580 (validada con OpenVINO 2026.4.1); cualquier GPU Intel Arc con soporte OpenVINO; CPU x86 mediante OpenVINO en f32.
- **Consumer GPU**: sí, cabe en Intel Arc B580 y en GPUs de gama media con 8 GB o más; no se documenta soporte para GPUs NVIDIA en esta exportación (es específica de OpenVINO).
- **Opciones de despliegue**: runtime OpenVINO (Python/C++); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al ser un formato IR específico de OpenVINO.
- **Latencia y throughput**: primer frame de 54 ms con 1 petición y 127 ms con 48; RTF de 0,34 (1 petición) a 0,81 (48 peticiones); throughput sostenido de 48 peticiones ICL concurrentes en tiempo real en Arc B580.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| qwen3-tts-0.6b-base-ov (este) | 0,6 B | no disponible | 10 | Apache-2.0 | OpenVINO IR |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | no disponible | 10 | Apache-2.0 | safetensors (original) |
| jinhwan000/qwen3-tts-1.7b-base-ov | 1,7 B | no disponible | 10 | Apache-2.0 | OpenVINO IR |
| jinhwan000/qwen3-tts-0.6b-customvoice-ov | 0,6 B | no disponible | 10 | Apache-2.0 | OpenVINO IR |

El modelo de 1,7 B ofrece mayor calidad y mejor manejo de finales de frase, pero consume más recursos; la variante CustomVoice de 0,6 B no presenta el problema de cortes prematuros documentado en esta exportación.

## Limitaciones y advertencias

- **Cortes de final de frase**: con prompts x-vector-only el modelo termina la locución a mitad de la última sílaba en 5–6 de cada 8 utterances en coreano, y en un 22 % de las salidas de referencia fp32 oficiales; es comportamiento del modelo base, no de la exportación.
- **Manejo de finales con ICL**: la estrategia de re-muestreo usada en el modelo de 1,7 B no encaja aquí; el sufijo dummy `" ^."` provoca que el modelo continúe con silencio hasta el límite de frames (18 de 48 casos en una prueba). El autor no usa este modelo en su servicio.
- **Caché de compilación**: `dec_back` debe compilarse sin caché de OpenVINO en Arc B580; cargado desde caché produce audio incorrecto para buckets ≥ 16.
- **Validación limitada**: solo se validó en coreano; los componentes son independientes del idioma, pero no hay validación publicada en los otros nueve idiomas.
- **Dependencias externas**: el IR solo cubre partes del modelo; requiere `model.safetensors`, `config.json`, `generation_config.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json`, `speech_tokenizer/config.json` y, para ICL, `speech_tokenizer/model.safetensors` del repositorio original.
- **Riesgo de alucinación y sesgos**: no se documentan análisis de sesgos ni evaluaciones de fidelidad textual en la información disponible.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS original.
- **Hardware**: no hay soporte documentado para GPUs NVIDIA ni para runtimes distintos de OpenVINO.

## Enlaces

- Hugging Face: https://huggingface.co/jinhwan000/qwen3-tts-0.6b-base-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Exportación hermana 1,7 B: https://huggingface.co/jinhwan000/qwen3-tts-1.7b-base-ov
- Exportación CustomVoice 0,6 B: https://huggingface.co/jinhwan000/qwen3-tts-0.6b-customvoice-ov
