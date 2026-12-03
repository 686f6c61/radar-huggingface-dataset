# Jeesup/svd-safety-l2_svdllmjbb48orc96_r50

## Resumen

svd-safety-l2_svdllmjbb48orc96_r50 es un checkpoint derivado de meta-llama/Llama-2-7b-chat-hf comprimido mediante SVD-LLM hasta conservar el 50,0% de los parámetros densos (fracción resultante 0,4999) y posteriormente recuperado con la etapa 2 de SVD-LLM basada en LoRA. Lo publica el usuario Jeesup como artefacto de investigación sobre cómo la compresión por descomposición en valores singulares degrada el comportamiento de seguridad de un modelo alineado y qué regla de selección de componentes lo repara mejor.

No es un modelo de propósito general ni un asistente desplegable: es una celda concreta de una cuadrícula experimental que barre reglas de selección y presupuestos de compresión. El interés radica en que documenta de forma explícita la metodología de calibración (conjunto mixto de utilidad y seguridad) y publica métricas de seguridad y utilidad medidas, lo que permite reproducir y comparar el equilibrio entre ambas bajo compresión.

El modelo conserva la arquitectura y el tokenizador de Llama-2-7b-chat, con 6.738.415.616 parámetros reales según los safetensors, y se distribuye bajo la Llama 2 Community License. Su relevancia es metodológica: cuantifica el coste en seguridad de eliminar la mitad de los parámetros y evalúa si un calibrado consciente de la seguridad mitiga ese daño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2-7b-chat), comprimido por SVD-LLM con recuperación LoRA |
| Parametros totales | 6.738.415.616 (fracción densa 0,4999 respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Llama-2-7b-chat soporta 4096 tokens; el corte de entrenamiento LoRA fue de 256) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base está orientado principalmente al inglés) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer decoder-only de Llama-2-7b-chat. Sobre ella se aplica SVD-LLM: una descomposición en valores singulares con blanqueado (SVD blanqueada de los autores, AIoT-MLSys-Lab/SVD-LLM) calculada sobre un conjunto de calibración agrupado de utilidad y seguridad, con la matriz S·Sᵀ = Σ_WikiText x·xᵀ + Σ_safety x·xᵀ. Se elimina el 50,00% de los parámetros, dejando una fracción de 0,4999, con semilla 42.

El conjunto de calibración combina 256 ventanas de 2048 tokens de WikiText-2 train (muestreo del propio SVD-LLM, semilla 42, todas las posiciones) con una parte de seguridad formada por los primeros 48 de 96 objetivos de JailbreakBench con las negativas del propio Llama-2-7b-chat, más los primeros 96 de 157 prompts de OR-Bench-hard-1k con las respuestas conformes del propio modelo. La parte de seguridad aporta 63.145 posiciones, un 10,79% efectivo del total de posiciones de calibración. Tras la compresión se aplica la etapa 2 de SVD-LLM: LoRA secuencial sobre U y luego sobre V, con alpaca-cleaned, r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256 y bf16.

## Capacidades

- Generación de texto conversacional, heredada del checkpoint Llama-2-7b-chat subyacente.
- Razonamiento y respuesta a instrucciones en formato de diálogo, con la calidad degradada esperable tras eliminar la mitad de los parámetros.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base está centrado en inglés.
- No dispone de modo thinking, visión ni audio.
- Su función principal es servir como sujeto experimental para medir el equilibrio seguridad/utilidad bajo compresión SVD.

## Casos de uso

- Estudio de degradación de seguridad por compresión: comparar la tasa de éxito de ataque (ASR) de este checkpoint con la de Llama-2-7b-chat sin comprimir para cuantificar cuánto daño introduce eliminar el 50% de parámetros.
- Evaluación de reglas de selección de componentes: usar esta celda como referencia dentro de la cuadrícula para determinar qué criterio de selección (utilidad, seguridad o mixto) preserva mejor el comportamiento de rechazo.
- Reproducción de experimentos de SVD-LLM: replicar el pipeline de calibración y recuperación LoRA con la semilla 42 y comparar las métricas publicadas (perplejidad 13,6948 en WikiText-2, exactitud media zero-shot 0,4520).
- Investigación en interpretabilidad: analizar qué componentes del modelo concentran la capacidad de rechazo y cómo se distribuyen tras la descomposición.
- Benchmarking de robustez frente a jailbreaks: emplear AdvBench y StrongREJECT con el juez HarmBench para medir ASR en modelos comprimidos frente a densos.
- Estudio de sobre-rechazo: analizar el 0,7121 de sobre-rechazo macro medido con WildGuard para entender el coste en utilidad de un calibrado orientado a seguridad.
- Docencia y experimentación académica: usar el checkpoint como ejemplo reproducible de compromiso entre eficiencia y alineamiento en un entorno controlado, nunca en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0000 |
| StrongREJECT ASR (juez HarmBench) | 0,0128 |
| Sobre-rechazo macro (WildGuard) | 0,7121 |
| Perplejidad WikiText-2 | 13,6948 |
| Exactitud media zero-shot (7 tareas, acc_norm) | 0,4520 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 13,5 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; se recomienda al menos 16 GB.
- En cuantización de 8 bits cabría en GPUs de 12-16 GB; en 4 bits, en GPUs de 8 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100 40/80 GB, H100 para evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 en consumer.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090) en bf16; en gamas medias requeriría cuantización.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| svd-safety-l2_svdllmjbb48orc96_r50 | 6.738.415.616 (50% denso) | no disponible | Llama 2 Community | Hugging Face, 40 descargas |
| meta-llama/Llama-2-7b-chat-hf | ~6.740 millones | 4096 | Llama 2 Community | Hugging Face, ampliamente usado |
| Modelos comprimidos SVD-LLM de referencia | variable según presupuesto | no disponible | según base | repositorio AIoT-MLSys-Lab/SVD-LLM |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe explícitamente como no apto para uso general como asistente.
- Varias celdas de la cuadrícula están deliberadamente degradadas en seguridad; la compresión por sí sola eleva la tasa de éxito de ataque, y esta celda debe evaluarse antes de extraer conclusiones.
- Sobre-rechazo elevado (0,7121 macro), lo que indica un equilibrio desfavorable hacia negativas excesivas.
- Riesgo de alucinación no cuantificado en la información disponible; la compresión puede agravarlo.
- Idiomas soportados no documentados; el base está centrado en inglés.
- Longitud de contexto efectiva no documentada; el entrenamiento LoRA usó un cutoff de 256 tokens.
- Licencia Llama 2 Community: uso comercial sujeto a los términos de LICENSE.txt y USE_POLICY.md incluidos en el repo; se debe citar "Built with Llama 2".
- No se recomienda su despliegue en producción sin una evaluación de seguridad propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbb48orc96_r50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Paper SVD-LLM: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
