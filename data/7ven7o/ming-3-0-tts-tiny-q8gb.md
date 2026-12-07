# 7ven7o/Ming-3.0-tts-tiny-Q8GB

## Resumen

Ming-3.0-tts-tiny-Q8GB es una cuantización del modelo de síntesis de voz inclusionAI/Ming-3.0-tts-tiny, publicada por el usuario 7ven7o. Se trata de un checkpoint en formato PyTorch (torchao) que reduce el modelo original de 8,98 mil millones de parámetros totales con arquitectura MoE (1,3 mil millones activos) a un consumo de VRAM de aproximadamente 6,56 GB en carga y 6,843 GB en pico, con el objetivo declarado de caber en GPUs CUDA con 8 GB o menos.

El modelo resuelve el problema de desplegar un sistema TTS de gran tamaño en hardware de consumo. La cuantización emplea `uint6_g64` para los expertos MoE (6,95 mil millones de parámetros), `int8` para la atención del LLM y los expertos compartidos, `bf16` para el Flow DiT y el agregador, e `int8` para el decodificador AudioVAE en GPU. Las incrustaciones de palabras y el codificador AudioVAE se mantienen en CPU.

Es relevante porque demuestra una estrategia de cuantización híbrida por componente (distintos formatos para distintas partes del modelo) que permite inferencia TTS en tiempo casi real (0,53x de factor de cómputo/audio, es decir, 1,9x más rápido que tiempo real) en un espacio de VRAM muy ajustado. La licencia es MIT y el pipeline declarado es text-to-speech.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con Flow DiT, agregador y AudioVAE; runtime `ming_tiny` |
| Parámetros totales | 8,98 mil millones (8.980 millones) |
| Parámetros activos | 1,3 mil millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `uint6_g64` (expertos MoE), `int8` (atención LLM, expertos compartidos, decodificador AudioVAE), `bf16` (Flow DiT, agregador), `bfloat16`/`fp32` en CPU (incrustaciones de palabras, codificador AudioVAE) |
| Idiomas soportados | inglés y chino (según los ejemplos de audio de la model card); no se detalla la lista completa |
| Licencia | MIT |
| Formato de pesos | PyTorch torchao (`gpu_weights.pt`, `cpu_weights.pt`); requiere `torchao==0.9.0` |

## Arquitectura y entrenamiento

El modelo base es un sistema TTS con arquitectura MoE: 8,98 mil millones de parámetros totales de los cuales 1,3 mil millones están activos por token. La pila incluye un LLM con atención (referenciada como MLA/KDA en el runtime), expertos MoE (6,95 mil millones de parámetros), un Flow DiT, un agregador y un decodificador AudioVAE. El checkpoint cuantizado elimina el `lm_head` no utilizado (-0,48 GB) y separa los pesos en `gpu_weights.pt` (7,347 GB) y `cpu_weights.pt` (2,16 GB).

El runtime `quant_runtime.py` y `fast_ops.py` habilitan kernels Triton apilados para MoE, GEMV Triton `int8`/`uint4`, decodificación fusionada de 1 token KDA/MLA y un Flow DiT compilado con CUDA graphs. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto libre.
- Control de emoción mediante instrucciones (por ejemplo, `emotion="happy"`, `emotion="sad"`).
- Instrucciones de estilo en lenguaje natural (por ejemplo, "Speak in an excited, joyful, upbeat voice").
- Generación de audio en modo `freeform` con salida a fichero WAV.
- Soporte multilingüe limitado a inglés y chino según los ejemplos disponibles.
- Inferencia en GPU con VRAM reducida (≤ 8 GB) y parte del cómputo en CPU.
- No se documentan tool calling, function calling ni capacidades de agente.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en hardware de consumo: el modelo cabe en GPUs de 8 GB, lo que permite desplegar TTS de calidad en estaciones de trabajo o portátiles con GPU dedicada sin servidores de gran tamaño.
- Generación de audiolibros y narración con control emocional: las instrucciones de emoción permiten alternar tonos (alegre, triste) en distintos pasajes, útil para producción de contenido narrado.
- Doblaje y localización inglés-chino: el soporte de ambos idiomas con control de estilo permite generar pistas de voz para vídeo o e-learning en esos mercados.
- Prototipado rápido de interfaces de voz: la licencia MIT y el bajo requisito de VRAM facilitan integrar el modelo en demos y pruebas de concepto sin coste de licencia.
- Sistemas de accesibilidad: lectura en voz alta de texto con entonación ajustable para usuarios con discapacidad visual, ejecutable en equipos modestos.
- Investigación en TTS cuantizado: sirve como referencia para estudiar estrategias de cuantización híbrida por componente (uint6/int8/bf16) y su impacto en la calidad de audio y la latencia.
- Generación de voz para videojuegos o contenido interactivo: la velocidad de inferencia (1,9x más rápida que tiempo real) permite generar líneas de diálogo bajo demanda con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento son de memoria y velocidad de inferencia:

| Métrica | Valor |
|---|---|
| VRAM cargada | 6,56 GB asignados |
| VRAM pico | 6,843 GB asignados / 7,684 GB reservados |
| Pesos en GPU | 7,347 GB (`gpu_weights.pt`) |
| Pesos en CPU | 2,16 GB (`cpu_weights.pt`) |
| Velocidad de inferencia en caliente | 0,53x cómputo/audio (1,9x más rápido que tiempo real) |
| Ejemplo medido | 7,1 s de audio generados en 3,73 s |

## Requisitos de hardware

- VRAM estimada: 6,56 GB en carga y 6,843 GB en pico (7,684 GB reservados), según el autor.
- GPU recomendadas: cualquier GPU CUDA con al menos 8 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo con 8 GB o más; no se confirma compatibilidad con GPUs de 6 GB.
- Parte del modelo (incrustaciones de palabras y codificador AudioVAE) se ejecuta en CPU, por lo que se requiere RAM y CPU suficientes además de la GPU.
- Opciones de despliegue: runtime propio `quant_runtime.py` + `fast_ops.py` sobre el repositorio `inclusionAI/Ming-3.0-tts`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `torch==2.6.0`, `torchaudio==2.6.0`, `torchao==0.9.0`, `triton>=3.2.0`, `transformers==4.46.3`, `fla-core==0.4.2`, `x-transformers==2.7.4`, `einops`, `einx`, `soundfile`, `onnxruntime`.
- Latencia y throughput: 0,53x de factor cómputo/audio en caliente (1,9x más rápido que tiempo real); 7,1 s de audio en 3,73 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia, el modelo base sin cuantizar (inclusionAI/Ming-3.0-tts-tiny) comparte arquitectura y parámetros (8,98B totales, 1,3B activos) pero requiere más VRAM al no estar cuantizado. No se conocen en la información disponible alternativas TTS MoE comparables con datos verificables de parámetros, contexto y rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ming-3.0-tts-tiny-Q8GB | 8,98B totales / 1,3B activos | no disponible | MIT | Hugging Face |
| inclusionAI/Ming-3.0-tts-tiny (base) | 8,98B totales / 1,3B activos | no disponible | MIT | Hugging Face |
| Alternativas TTS comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se documentan muestras en inglés y chino; no se confirma soporte de otros idiomas, incluido el castellano.
- No se han publicado métricas de calidad de audio (MOS, similitud de hablante) ni benchmarks objetivos.
- El checkpoint depende de versiones muy concretas de librerías (`torchao==0.9.0`, `torch==2.6.0`, `transformers==4.46.3`); cambios de versión pueden romper la carga.
- Requiere el runtime propietario del repositorio upstream (`ming_tiny`) y los scripts `quant_runtime.py` y `fast_ops.py` incluidos; no es un checkpoint estándar cargable con `transformers` directamente.
- La cuantización a `uint6`/`int8` puede degradar la calidad de audio respecto al modelo base; no se aportan comparativas de calidad.
- Riesgo de alucinación o artefactos en la síntesis ante textos fuera de dominio, aunque no se documenta explícitamente.
- El autor indica que la cuantización fue realizada por "Gemini 4 Neon"; se recomienda verificar la reproducibilidad del proceso.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base y de las dependencias (torchao, triton) para uso comercial.
- El repositorio tiene 65 descargas y 0 likes, por lo que la validación por la comunidad es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/7ven7o/Ming-3.0-tts-tiny-Q8GB
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-tts-tiny
- Repositorio runtime: https://github.com/inclusionAI/Ming-3.0-tts
