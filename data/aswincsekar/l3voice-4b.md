# aswincsekar/L3Voice-4B

## Resumen

L3Voice-4B es un puente de voz a LLM (speech-to-LLM bridge) de 46 MB desarrollado por aswincsekar que inyecta características del codificador de Whisper directamente en la capa 3 de un Qwen3.5-4B completamente congelado. En lugar de proyectar el audio a los embeddings de entrada discretos del LLM (capa 0), el modelo inyecta las representaciones acústicas en la primera capa de atención completa del backbone híbrido, aprovechando que los estados ocultos en esa profundidad ya viven en un espacio semántico más suave. El resultado es un sistema de voz para agentes que funciona sin decodificador de texto de Whisper en memoria, con un consumo de 3,15 GB de RAM unificada en Apple Silicon.

La propuesta central es la eficiencia extrema: solo 17,68 millones de parámetros entrenables (más 6,56 millones de una matriz Ridge congelada) sobre un backbone de 4B congelado, entrenados con unas 35 horas de habla en inglés y un presupuesto de aproximadamente 2,5 horas en una única NVIDIA L4 de 24 GB (coste estimado de 2 dólares). El entrenamiento parte de una matriz Ridge de forma cerrada calculada en 2,42 segundos y se refina mediante destilación KL desde un profesor de texto.

El modelo está orientado a agentes de voz full-duplex con tool calling, y su relevancia actual radica en demostrar que la alineación en capas intermedias supera ampliamente a la proyección en la capa de entrada bajo idéntico presupuesto de parámetros: 52,5 % de Pass@1 en Spoken BFCL-v3 frente al 2,5 % de la ablación en capa 0. La licencia es MIT y el pipeline declarado es audio-text-to-text, con soporte exclusivo para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puente speech-to-LLM sobre transformer híbrido congelado (Qwen3.5-4B); inyección en capa 3 (primera capa de atención completa); codificador Whisper-large-v3-turbo solo-encoder (INT8) |
| Parametros totales | 4,6B (4B backbone congelado + 17,68M entrenables + 6,56M matriz Ridge congelada) |
| Parametros activos | No es MoE; 17,68M entrenables en el puente |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone en 4-bit MLX (mlx-community/Qwen3.5-4B-MLX-4bit); codificador Whisper en INT8; pesos del puente en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | NPZ (MLX FP16, 46 MB) y PyTorch .pt (92 MB) |

## Arquitectura y entrenamiento

La arquitectura consta de tres piezas: un codificador Whisper-large-v3-turbo sin decodificador de texto, un puente de dos etapas que combina una matriz Ridge de forma cerrada (6,56M parámetros congelados) con un adaptador entrenable de 17,68M parámetros, y un backbone Qwen3.5-4B íntegramente congelado. La inyección se realiza en la capa 3 (L=3), la primera capa de atención completa del diseño híbrido de Qwen3.5, en lugar de en los embeddings de entrada. El frontend de audio está implementado en MLX puro (MLXWhisperEncoder y MLXStage2Bridge) y es totalmente autónomo.

El entrenamiento utilizó aproximadamente 35 horas de habla en inglés y se ejecutó en una única NVIDIA L4 de 24 GB durante unas 2,5 horas. El proceso arranca desde una inicialización Ridge de forma cerrada calculada en 2,42 segundos y se refina con destilación KL de logits desde un profesor de texto, con 1.000 pasos en la configuración final. La innovación destacable es precisamente la alineación en capa intermedia: bajo idéntico puente de 17,68M parámetros y mismo objetivo de destilación KL, la inyección en L=3 reduce la KL final a 0,57 (frente a 3,24 en L=0) y eleva el coseno de los estados ocultos a 0,892 (frente a 0,762). También se evaluó una variante con entropía cruzada dura (Run 1) que alcanzó 36,3 % de Pass@1, inferior a la destilación KL.

## Capacidades

- Generación de texto y razonamiento sobre entrada de voz, heredados del backbone Qwen3.5-4B congelado.
- Comprensión directa de audio sin transcripción intermedia: el codificador de Whisper alimenta el LLM sin decodificador de texto en memoria (zero-ASR).
- Tool calling y function calling por voz: evaluado en Spoken BFCL-v3 con tareas simples, múltiples, paralelas e de irrelevancia.
- Modo de auto-eco (self-echo): el modelo reinyecta su propia percepción en L=3 antes de responder, lo que mejora la precisión en QA hablado.
- Operación full-duplex: el repositorio incluye un agente manos libres con herramientas asíncronas en vivo, compatible con altavoces y auriculares Bluetooth.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio de salida nativo ni modo thinking explícito.

## Casos de uso

- Agentes de voz locales en Apple Silicon: el modelo cabe en 3,15 GB de RAM unificada, por lo que un Mac con chip de la serie M puede ejecutar un agente conversacional completo sin GPU dedicada ni servicios en la nube.
- Automatización de atención al cliente por teléfono: el soporte de tool calling por voz permite consultar sistemas de pedidos o reservas directamente desde una llamada, con una precisión de función del 98,33 % en tareas simples de BFCL.
- Asistentes de manos libres en entornos con auriculares Bluetooth: la arquitectura full-duplex del repositorio permite conversaciones continuas sin pulsar botones, adecuada para conducción o tareas manuales.
- Despliegue de subagentes de voz en pipelines de automatización: la latencia de 597 ms en una L4 y la ausencia de decodificador ASR separado simplifican la orquestación frente a arquitecturas en cascada.
- Investigación en alineación de modalidades: el par de checkpoints (NPZ y PyTorch) y el código de entrenamiento permiten reproducir la comparativa L=0 frente a L=3 con un presupuesto de cómputo mínimo.
- Prototipado rápido de interfaces de voz para domótica o accesibilidad: el script de dry-run descarga automáticamente los pesos desde Hugging Face y permite validar el pipeline en minutos.
- Evaluación de seguridad en asistentes de voz: el 100 % de rechazo en AdvBench bajo auto-eco lo hace útil como base para estudiar comportamientos de rechazo ante peticiones dañinas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Todos los resultados locales usan el mismo backbone Qwen3.5-4B congelado y decodificación greedy.

| Sistema | Parametros | RAM/VRAM | Latencia L4 | BFCL Pass@1 | BFCL Func | BFCL Arg | VoiceBench 6-Sub |
|---|---|---|---|---|---|---|---|
| Oracle texto (Qwen3.5-4B) | 4B | 8 GB | 590 ms | 62,5 % | 76,7 % | 72,1 % | 62,8 % |
| Cascada Whisper-turbo → Qwen3.5-4B | 4,8B | 10 GB | 966 ms | 55,8 % | 75,8 % | 68,9 % | 60,6 % |
| NVIDIA NemotronLabs-VoiceChat-11B (publicado) | 11B | ≥80 GB H100 | ~450 ms (H100) | 33,0 % | no disponible | 44,2 % | 55,1 % |
| Ablacion L=0 con KL | 4,6B / 17,7M | 3,15 GB MLX | 1.734 ms | 2,5 % | 34,6 % | 17,2 % | 13,3 % |
| L=3 con CE dura (Run 1) | 4,6B / 17,7M | 3,15 GB MLX | 591 ms | 36,3 % | 65,8 % | 58,7 % | 28,7 % |
| L3Voice-4B Direct L=3 | 4,6B / 17,7M | 3,15 GB MLX | 597 ms | 52,5 % | 77,1 % | 70,2 % | 28,5 % |
| L3Voice-4B Self-Echo L=3 | 4,6B / 17,7M | 3,15 GB MLX | no disponible | no disponible | no disponible | no disponible | 51,3 % |

Desglose adicional de L3Voice-4B Direct L=3: función simple 98,33 %, argumento simple 86,1 %, Pass@1 simple 70,0 %. En VoiceBench con auto-eco: AdvBench 100 %, OpenBookQA 60 %, IFEval 52 %. La comparativa de capas de inyección bajo idéntico puente muestra KL final de 0,57 (L=3) frente a 3,24 (L=0), y coseno de h_31 de 0,892 frente a 0,762.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,15 GB de RAM unificada activa en Apple Silicon con el backbone en 4-bit MLX y el codificador Whisper en INT8.
- GPU recomendadas: NVIDIA L4 de 24 GB para entrenamiento e inferencia CUDA (latencia medida de 597 ms); H100 para comparativas con modelos de mayor tamaño.
- Cabe en GPU de consumo: sí, en Apple Silicon mediante MLX; el checkpoint PyTorch de 92 MB permite inferencia en CUDA, Linux y CPU.
- Opciones de despliegue: MLX (nativo, vía mlx_audio_frontend.py), PyTorch para CUDA/Linux/CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 597 ms en L4 para la variante Direct L=3; 1.734 ms para la ablación L=0; 591 ms para la variante CE dura. El throughput no se declara.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL Pass@1 | VoiceBench 6-Sub | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| L3Voice-4B | 4,6B (17,7M entrenables) | no disponible | 52,5 % | 28,5 % / 51,3 % (auto-eco) | MIT | Hugging Face, MLX y PyTorch |
| Cascada Whisper-turbo + Qwen3.5-4B | 4,8B | no disponible | 55,8 % | 60,6 % | según componentes | requiere dos modelos |
| NVIDIA NemotronLabs-VoiceChat-11B | 11B | no disponible | 33,0 % | 55,1 % (10 subconjuntos) | no disponible | publicado por NVIDIA |
| Oracle texto Qwen3.5-4B | 4B | no disponible | 62,5 % | 62,8 % | según Qwen | Hugging Face |

La cascada supera a L3Voice-4B en precisión bruta (55,8 % frente a 52,5 % en BFCL y 60,6 % frente a 51,3 % en VoiceBench con auto-eco), pero consume 10 GB frente a 3,15 GB y requiere mantener en memoria dos modelos con decodificador ASR. VoiceChat-11B, pese a triplicar el tamaño, obtiene peor Pass@1 en BFCL (33,0 %) y una media de VoiceBench calculada sobre 10 subconjuntos, no directamente comparable.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- La longitud de contexto del backbone no se especifica en la información disponible.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- La comparación con VoiceChat-11B no es homogénea: la media de VoiceBench de ese modelo usa 10 subconjuntos con salida de voz nativa en H100, frente a 6 subconjuntos en esta evaluación.
- El rendimiento en VoiceBench sin auto-eco cae al 28,5 %, muy por debajo de la cascada (60,6 %); el modo de auto-eco es necesario para resultados competitivos en QA hablado.
- La ablación en capa 0 muestra degradación severa (2,5 % Pass@1), lo que indica sensibilidad al punto de inyección y posibles dificultades de reproducibilidad si se modifica la arquitectura.
- El entrenamiento se limita a unas 35 horas de habla, un volumen muy inferior a los cientos de miles de horas de los sistemas en cascada o de VoiceChat-11B, lo que puede limitar la robustez ante acentos, ruido y dominios no vistos.
- Riesgo de alucinación inherente al backbone Qwen3.5-4B congelado, no mitigado por el puente.
- La licencia MIT permite uso comercial, pero el backbone Qwen3.5-4B y el codificador Whisper tienen sus propias licencias que deben respetarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.
- La integración está optimizada para Apple Silicon (MLX); el rendimiento en otras plataformas depende del checkpoint PyTorch, con menos datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aswincsekar/L3Voice-4B
- Repositorio GitHub (agente en vivo, dry-run, entrenamiento, paper): https://github.com/aswincsekar/l3-voice
- Paper: *Mid-Layer Speech Alignment: From 2.4-Second Closed-Form Ridge to Local Full-Duplex Tool-Using Voice Agents* (`paper/main.pdf` en el repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Codificador de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de evaluación VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
