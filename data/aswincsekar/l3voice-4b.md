# aswincsekar/L3Voice-4B

## Resumen
L3Voice-4B es un puente de voz a LLM (speech-to-LLM bridge) de 46 MB desarrollado por aswincsekar que inyecta características del codificador de Whisper large-v3-turbo directamente en la capa 3 (L=3) de un Qwen3.5-4B totalmente congelado, incluida la variante MLX de 4 bits. El modelo convierte audio en representaciones que el LLM consume, sin mantener en memoria el decodificador de texto de Whisper, y funciona como modelo audio-text-to-text con soporte de tool calling y orientación a agentes de voz full-duplex. La propuesta relevante es el "mid-layer alignment": proyectar la entrada de audio en una capa intermedia (L=3) en lugar de la capa de embeddings de entrada (L=0) delega en el propio backbone de Qwen la percepción semántica y reduce drásticamente los parámetros entrenables: 17,68 M en el puente y 6,56 M en la matriz Ridge congelada. El entrenamiento se completó con unas 35 horas de audio en inglés y 2,5 horas en una NVIDIA L4 24 GB (coste declarado de 2 USD), calentado con una matriz Ridge cerrada de 2,42 segundos y afinado mediante destilación KL desde un profesor de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente speech-to-LLM sobre Qwen3.5-4B (hybrid Qwen) con inyeccion en capa L=3; codificador Whisper large-v3-turbo (encoder-only, INT8) |
| Parametros totales | 4,6 mil millones (4B backbone + 17,68M del puente + 6,56M de skip Ridge) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX FP16 en el puente; backbone evaluado en MLX 4-bit (mlx-community/Qwen3.5-4B-MLX-4bit); checkpoint PyTorch en FP16. Otras cuantizaciones: no disponible |
| Idiomas soportados | Ingles (en); el modelo base Qwen3.5-4B multilingue pero el puente se entreno solo con voz en ingles |
| Licencia | MIT |
| Formato de pesos | MLX (.npz, 46 MB) y PyTorch (.pt, 92 MB); scripts auxiliares mlx_audio_frontend.py e inference_example.py |

## Arquitectura y entrenamiento
El modelo combina dos piezas: un codificador de Whisper large-v3-turbo en modo encoder-only (cuantizado a INT8, sin decodificador de texto en memoria) y un puente MLXStage2Bridge, compuesto por un módulo entrenable de 17,68 M de parámetros y un skip de Ridge congelado de 6,56 M. Las características de audio se alinean e inyectan en la capa L=3 — primera capa de atención completa del híbrido Qwen3.5 —, manteniendo el backbone completamente congelado. En el ablation realizado por el autor, L=3 obtiene KL final de 0,57 frente a 3,24 de L=0, similitud coseno de 0,892 en h_31 frente a 0,762, y mejoras de +50,0 puntos porcentuales en Pass@1 de Spoken BFCL. La formación se hizo con 35 horas de voz en inglés en una L4 de 24 GB, con inicialización cerrada por Ridge (2,42 s) y destilación KL desde un profesor de texto. Se documenta también una variante "self-echo" en la que el mismo Qwen3.5-4B refina su percepción L=3 antes de responder. No se detalla la composición del corpus de entrenamiento más allá del idioma y el cómputo.

## Capacidades
- Comprensión y respuesta de audio hacia texto (pipeline audio-text-to-text): acepta audio y produce texto en inglés.
- Tool calling y function calling sobre entrada hablada (Spoken BFCL-v3: Simple, Multiple, Parallel, Irrelevance).
- Orientación a agentes de voz full-duplex y razonamiento multi-paso orientado a herramientas.
- Función de "self-echo" (refinamenti de la percepción L=3) como estrategia opcional de inferencia.
- Capacidades heredadas del backbone Qwen3.5-4B (texto; se desactivan en la parte de audio las habilidades que dependan de cuantización más alta).
- Multilingüismo: limitado al inglés en el canal de voz; el backbone es multilingüe pero no se entrenó el puente para otras lenguas.

## Casos de uso
- Atención al cliente por voz local: el modelo se ejecuta en Apple Silicon con 3,15 GB de memoria unificada activa y puede gestionar el pipeline speech-to-LLM sin decodificador Whisper, lo que facilita el despliegue en portátiles y equipos sin GPU dedicada.
- Agentes de voz para tool calling en aplicaciones de productividad: el soporte de Spoken BFCL-v3 (98,33% de acierto en funciones simples) lo hace adecuado para comandos hablados tipo "envía un correo", "agenda una reunión" o "ejecuta una tool" con argumentos.
- Asistentes de voz en entornos sin conexión: al ser un modelo pequeño (4,6B) con un puente de 46 MB y licencia MIT, encaja en aplicaciones de borde con requisitos de privacidad y despliegue local.
- Investigación en alineamiento mid-layer: la arquitectura L=3, la matriz Ridge y los scripts mlx_audio_frontend.py permiten reproducir ablations L=0 vs L=3 y estudiar la influencia de la capa de inyección.
- Prototipos de interfaces full-duplex: el modelo documenta uso en agentes full-duplex, útil para tutoriales y demos con latencia medida en L4 (597 ms en modo directo).
- Educación e investigación de modelos speech-LLM: paper y repositorio (arXiv:2612.14970, github.com/aswincsekar/l3-voice) permiten entrenar variantes con 2,5 horas de cómputo en L4.

## Benchmarks y rendimiento

| Modelo | Pass@1 Spoken BFCL-v3 | Func acc. | Arg acc. | VoiceBench 6-Sub |
|---|---|---|---|---|
| Oracle Text (Qwen3.5-4B) | 62,5 | 76,7 | 72,1 | 62,8 |
| Cascaded Whisper-turbo -> Qwen3.5-4B | 55,8 | 75,8 | 68,9 | 60,6 |
| NVIDIA NemotronLabs-VoiceChat-11B (10-sub VoiceBench) | 33,0 | no disponible | 44,2 | 55,1 |
| L=0 KL Ablation (1,500 pasos) | 2,5 | 34,6 | 17,2 | 13,3 |
| L=3 Hard CE (Run 1) | 36,3 | 65,8 | 58,7 | 28,7 |
| L3Voice-4B Direct L=3 | **52,5** (Simple 70,0) | **77,1** (Simple 98,3) | **70,2** (Simple 86,1) | 28,5 |
| L3Voice-4B Self-Echo L=3 | no disponible | no disponible | no disponible | **51,3** (AdvBench 100, OpenBookQA 60, IFEval 52) |

Notas: el autor declara VoiceBench con seis subconjuntos (openbookqa, mmsu, bbh, sd-qa, ifeval, advbench) y 240 ítems de Spoken BFCL-v3. El resultado 51,26 corresponde al modo Self-Echo sin decodificador Whisper. El resultado de VoiceChat-11B es de una publicación y no comparable directamente (10 subconjuntos, salida de voz nativa en H100).

## Requisitos de hardware
- Memoria: 3,15 GB de RAM unificada en Apple Silicon en configuración MLX 4-bit para el backbone (según la model card).
- GPU recomendadas: Apple Silicon (M-series) para la ruta MLX; NVIDIA L4 24 GB documentada para entrenamiento y evaluaciones; 8 GB para el backbone en FP16 en modo texto; más memoria para el codificador Whisper.
- GPU de consumo: sí cabe en Apple Silicon con 4-bit MLX (3,15 GB); en tarjetas NVIDIA consumer con 8-12 GB es viable con cuantización adicional del backbone (no documentado).
- Opciones de despliegue: MLX (mlx-audio) e inferencia mediante hf_hub_download; ruta PyTorch para CUDA/Linux/CPU; scripts de inferencia incluidos (inference_example.py). No se documentan integraciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 597 ms en L4 para Direct L=3 y 591 ms para Hard CE. No se proporcionan métricas de throughput.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Pass@1 BFCL-v3 | VoiceBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| L3Voice-4B | 4,6B (puente 46 MB) | no disponible | 52,5 | 51,3 (Self-Echo) | MIT | MLX/PyTorch (HF) |
| Cascaded Whisper-turbo -> Qwen3.5-4B | 4,8B | no disponible | 55,8 | 60,6 | MIT (componentes) | Requiere pipeline de dos modelos |
| NVIDIA NemotronLabs-VoiceChat-11B | 11B | no disponible | 33,0 | 55,1 (10-sub) | no disponible | Publicado por NVIDIA |
| Qwen3.5-4B (texto) | 4B | no disponible | 62,5 (oráculo texto) | 62,8 (oráculo) | MIT | HF |

## Limitaciones y advertencias
- Sólo se ha entrenado y evaluado en inglés; el canal de audio en otros idiomas no está cubierto.
- Riesgo de alucinación y errores de transcripción/percepción heredado del backbone y del codificador Whisper; el modelo no incluye verificación puntuación por fragmento.
- El 28,51 en VoiceBench Direct indica una caída notable sin la estrategia self-echo respecto al oráculo texto (62,8); en producción puede requerir el modo self-echo o una etapa de refinamiento.
- La capa de inyección (L=3) depende del backbone específico Qwen3.5-4B; no es directamente portable a otros modelos sin reentrenar el puente.
- El tamaño del repo (0,1 GB) incluye checkpoint PyTorch y scripts; el uso en CUDA no está tan optimizado como la ruta MLX.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el cumplimiento de licencias de los modelos base (Qwen, Whisper) recae en el usuario.
- Resultados auto-declarados por el autor en el model-index (verified: false) y no revisados por pares más allá del preprint.

## Enlaces
- Hugging Face: https://huggingface.co/aswincsekar/L3Voice-4B
- Repositorio GitHub: https://github.com/aswincsekar/l3-voice
- Paper: https://arxiv.org/abs/2612.14970
- Seguimiento del autor: https://huggingface.co/aswincsekar/gemma4-e4b-voice-lora y https://github.com/aswincsekar/gemma4-duplex-voice
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 4-bit: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Encoder: https://huggingface.co/openai/whisper-large-v3-turbo
