# Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5

## Resumen

Qwen3-Omni-30B-A3B-WarpBit-T1.5 es una cuantización extrema del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Alibaba Qwen, publicada por el usuario Jugan1996 sobre la infraestructura WarpBit de Lishu-Technologies. El objetivo es comprimir el checkpoint oficial en BF16 (65,69 GiB) hasta 9,194 GiB, un factor de reducción de 7,14x, para ejecutar la pila óptica completa (AudioTower ASR, Thinker MoE de 48 capas, Talker MoE de 20 capas, CodePredictor y vocoder Code2Wav a 24 kHz) en una única GPU consumer de 12 GB, concretamente una RTX 3060, sin offload a CPU.

El modelo base es un transformer híbrido con arquitectura MoE: el Thinker emplea 48 capas con 128 expertos enrutados (~28,99B parámetros) y el Talker otras 20 capas con 128 expertos (~3,02B). La cuantización utiliza un esquema heterogéneo de cuatro niveles denominado WarpBit, con códecs Trellis de 1024 estados y precisión de payload de 1,5 y 2,0 bits por peso, complementado con capas en BF16 nativo para preservar la alineación acústica.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo ómnimo de 35,26B parámetros totales en hardware de gama media mediante cuantización agresiva, manteniendo métricas de calidad notables en ASR (0,00% CER en una prueba de 72 caracteres en chino) y síntesis de voz (RTF de 1,21). No obstante, es un artefacto experimental con muy poca adopción (12 descargas, 0 likes) y dependiente de un runtime propietario con licencia AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Thinker 48L + Talker 20L, 128 expertos enrutados cada uno) con AudioTower, CodePredictor y vocoder Code2Wav |
| Parámetros totales | 35,26B (28,99B Thinker + 3,02B Talker + 2,57B atención/embeddings/AudioTower/visual + 0,68B vocoder y routers) |
| Parámetros activos | No disponible (arquitectura MoE con 128 expertos enrutados; el número de expertos activos por token no se especifica en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | WarpBit heterogéneo de 4 niveles: T1.5-1024S (1,500 b/w payload + 0,25 b/w meta, Trellis 1024 estados), T2.0-1024S (2,000 b/w + 0,25 b/w meta), H4-G128 (4,125 b/w INT4 simétrico con Hadamard-128) y BF16 nativo sin pérdida |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | Shards propios del runtime WarpBit (5 shards, 9,194 GiB), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3-Omni-30B-A3B-Instruct es un sistema ómnimo end-to-end con entrada y salida de voz, texto e imagen. La pila se compone de un AudioTower para ASR, un Thinker de 48 capas MoE con 128 expertos enrutados que actúa como núcleo de razonamiento multimodal, un Talker de 20 capas MoE con 128 expertos que genera tokens de códec de voz, un CodePredictor y un vocoder Code2Wav que sintetiza audio a 24 kHz. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

La innovación de esta publicación no reside en el entrenamiento sino en la política de cuantización WarpBit de cuatro niveles. El Thinker se cuantiza a 1,500 b/w con códecs Trellis de 1024 estados y 0-LUT (98,3% de eficiencia Shannon), el Talker a 2,000 b/w con el mismo esquema, las capas de atención, embeddings, lm_head, AudioTower y módulo visual a INT4 simétrico con transformada de Hadamard de 128 (H4-G128), y el vocoder, CodePredictor, proyecciones de sincronización del Talker y routers/norms se mantienen en BF16 nativo. Según el autor, las 144 capas no-expertas de alineación del Talker contienen outliers de hasta 23σ (shared_expert.down_proj max/std = 23,0) que gobiernan el phase locking fonema-códec a 12,5 Hz; preservarlas en BF16 cuesta solo 218 MiB adicionales y reduce el error de alineación a 0,00% CER.

## Capacidades

- Generación de texto y razonamiento multimodal a través del Thinker MoE de 48 capas.
- Reconocimiento automático de voz (ASR) mediante AudioTower, con entrada de audio y salida de texto.
- Síntesis de voz (TTS) y speech-to-speech completo mediante Talker y Code2Wav a 24 kHz, con locutores predefinidos (Chelsie, Ethan, Aiden).
- Procesamiento de imagen a través del módulo visual incluido en el tier H4-G128.
- Conversación multi-turno texto-a-voz y voz-a-voz verificada end-to-end.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en tiempo real en hardware de gama media: el modelo puede recibir audio del usuario y responder con voz sintetizada en una RTX 3060 de 12 GB sin offload, lo que lo hace adecuado para prototipos de asistentes conversacionales locales con RTF de 1,21.
- Transcripción y dictado local en chino e inglés: AudioTower logra 0,00% CER en la prueba de 72 caracteres reportada, por lo que puede emplearse para dictado de notas o subtitulado en entornos sin conexión.
- Síntesis de voz para accesibilidad: la pila Talker + Code2Wav genera audio a 24 kHz con terminación EOS limpia, útil para lectores de pantalla o interfaces por voz en aplicaciones de escritorio.
- Investigación en cuantización extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 1,5 b/w en modelos MoE multimodales, comparando los tiers T1.5, T2.0, H4-G128 y BF16.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en 9,24 GiB residentes, permite ejecutar un modelo ómnimo en equipos con RTX 3060, RTX 4060 Ti o superiores sin necesidad de A100/H100.
- Evaluación de pipelines speech-to-speech en investigación académica: la conversión Ethan -> Chelsie verificada permite experimentar con cambio de locutor y round-trip ASR/TTS en un solo modelo.
- Pruebas de concepto de agentes de voz con contexto multimodal: combinando AudioTower y el módulo visual, se pueden construir demos que reciban audio e imagen y respondan hablando.

## Benchmarks y rendimiento

| Métrica / prueba | Resultado (RTX 3060 12 GB, sin offload) |
|---|---|
| Tamaño del checkpoint en disco | 9,194 GiB (5 shards, desde 65,69 GiB BF16, 7,14x de reducción) |
| VRAM residente cargada | 9,241 GiB (carga en 8,73 s) |
| VRAM pico (4 pruebas) | 9,861 – 9,951 GiB (más de 2 GiB de margen en 12 GB) |
| Velocidad del Thinker (48L T1.5-1024S, eager) | 18,94 tok/s (antes de CUDA Graph) |
| Síntesis de voz Talker + Code2Wav | RTF = 1,21 (audio a 24 kHz, terminación EOS limpia) |
| Auditoría ASR round-trip en chino (72 caracteres, Chelsie) | 0,00% CER (72/72 caracteres transcritos literalmente) |
| Salida de voz en inglés (Ethan) y speech-to-speech (Ethan -> Chelsie) | 100% verificado (entrada de audio sin texto -> respuesta hablada natural) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones del autor sobre la propia pila cuantizada, no comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,24 GiB residentes, 9,86–9,95 GiB en pico, con margen de más de 2 GiB en una GPU de 12 GB.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor), RTX 4060 Ti 16 GB, RTX 4070/4080/4090, A100, H100. Se requiere arquitectura sm_80, sm_86, sm_89 o sm_90.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB y superiores con al menos 12 GB de VRAM.
- Sistema operativo y software: Linux o WSL2, CUDA Toolkit con nvcc, PyTorch >= 2.3, transformers >= 5.0 y el runtime WarpBit con sus kernels CUDA propios.
- Opciones de despliegue: exclusivamente el runtime WarpBit (repositorio Lishu-Technologies/WarpBit). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propietario.
- Latencia y throughput: 18,94 tok/s en el Thinker (eager, sin CUDA Graph) y RTF de 1,21 en síntesis de voz, medidos en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | VRAM mínima | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-WarpBit-T1.5 | 35,26B (MoE) | No disponible | WarpBit 1,5–4,125 b/w + BF16 | 12 GB | Apache-2.0 (pesos) + AGPL-3.0/comercial (runtime) | Hugging Face, ModelScope |
| Qwen3-Omni-30B-A3B-Instruct (BF16) | 35,26B (MoE) | No disponible | BF16 | ~66 GB | Apache-2.0 | Hugging Face |
| Qwen2.5-Omni-7B | 7B (denso) | No disponible | BF16, GPTQ, AWQ | ~16 GB en BF16 | Apache-2.0 | Hugging Face |
| Whisper large-v3 (solo ASR) | ~1,55B | 30 s de audio | BF16, INT8 | ~4 GB | MIT | Hugging Face, OpenAI |

La comparativa con Qwen2.5-Omni-7B y Whisper large-v3 se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativos publicados en la información proporcionada. La ventaja principal de esta cuantización es la reducción de VRAM frente al BF16 original, a costa de depender de un runtime no estándar.

## Limitaciones y advertencias

- Artefacto experimental con adopción muy baja (12 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de validación independiente.
- Requiere el runtime WarpBit con kernels CUDA propios; no es compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El runtime está licenciado bajo AGPL-3.0 o licencia comercial; el uso en productos propietarios o servicios API requiere adquirir la licencia comercial a Lishu-Technologies.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- La cuantización a 1,5 b/w en el Thinker puede degradar el razonamiento y la generación de texto respecto al BF16 original; el autor solo reporta métricas de ASR y TTS, no de MMLU, HumanEval o GSM8K.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de robustez para esta cuantización.
- La longitud de contexto no está documentada en esta ficha; conviene consultar la model card de Qwen3-Omni-30B-A3B-Instruct para planificar conversaciones largas.
- Dependencia de CUDA Toolkit, nvcc y PyTorch >= 2.3, transformers >= 5.0; no funciona en macOS ni en GPUs sin soporte sm_80+.
- El rendimiento medido (18,94 tok/s y RTF 1,21) corresponde a una RTX 3060; en GPUs inferiores o con menos VRAM no hay garantía de ejecución sin offload.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- ModelScope: https://modelscope.cn/models/jugan96/Qwen3-Omni-30B-A3B-WarpBit-T1.5
- Repositorio del runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Contacto comercial WarpBit: founder@lishudijun.com
