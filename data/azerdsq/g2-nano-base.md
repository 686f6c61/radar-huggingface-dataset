# AZERDSQ/G2-nano-base

## Resumen
G2-nano-base es un modelo de lenguaje causal de tipo decoder-only de 60,03 millones de parámetros, desarrollado por AZERDSQ y entrenado desde cero sobre una única GPU de memoria unificada de 8 GB (NVIDIA Jetson Orin Nano). Emplea una arquitectura Transformer al estilo Llama, con atención GQA, RoPE, SwiGLU y RMSNorm, y una longitud de contexto de 2048 tokens.

Se trata de un checkpoint base de compleción de texto, sin ajuste por instrucciones ni formato de chat. Su relevancia reside en servir como nota de laboratorio sobre los límites de la arquitectura: aumenta el presupuesto de tokens de pretraining respecto a G1-nano, pero la mejora medida en la media canónica de 7 tareas es escasa (42,13 % frente a 40,75 % de G1-nano-base), lo que apunta a un techo de calidad en torno a los 60M de parámetros con esta forma.

La información pública es limitada y el propio autor lo presenta como una nota de laboratorio más que como una actualización de G1-nano. Se distribuye con pesos abiertos bajo licencia Apache 2.0, con tokenizador y código de inferencia incluidos, pero sin datos de entrenamiento, código de entrenamiento ni checkpoints intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención GQA |
| Parametros totales | 60.031.296 (60,03M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe artefacto para Ollama) |
| Idiomas soportados | inglés únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código custom y `trust_remote_code`) |

Detalles adicionales de arquitectura: 14 capas, hidden size 576, 9 cabezas de query y 1 cabeza KV con head_dim 64, RoPE con θ=10000, FFN SwiGLU con hidden 1664, RMSNorm y vocabulario de 16.384 tokens (SentencePiece BPE).

## Arquitectura y entrenamiento
El modelo es un Transformer causal decoder-only con una topología compacta: 14 capas, dimensión oculta 576, MLP SwiGLU de 1664 dimensiones, normalización RMSNorm y codificación posicional rotatoria RoPE con θ=10000. La atención utiliza GQA con 9 cabezas de query por una única cabeza KV (head_dim 64), lo que reduce el coste de la caché KV durante la generación. El vocabulario es de 16.384 tokens con tokenizador SentencePiece BPE.

El entrenamiento se realizó desde cero con predicción causal de siguiente token, sobre texto web y libros en inglés, usando una única NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. No se indica el número exacto de tokens de entrenamiento: el autor solo señala que el presupuesto es mayor que el de G1-nano. No hay datos públicos sobre composición del dataset, RLHF, DPO u otras etapas de alineamiento. Destaca el requisito de `trust_remote_code=True`, dado que el repositorio incorpora una implementación custom del Transformer, y la limitación a inferencia de una sola secuencia (sin inferencia por lotes con padding).

## Capacidades
- Generación y compleción de texto en inglés mediante decodificación autorregresiva causal.
- Contexto de 2048 tokens para continuaciones relativamente largas.
- Generación con muestreo configurable (top_k, temperature, repetition_penalty) y decodificación greedy.
- Tokenización BPE multilingüe a nivel de vocabulario, pero con entrenamiento exclusivamente en inglés.
- Inferencia en una sola secuencia (sin batch con padding).
- Capacidades de instrucciones y chat: no disponibles; no hay formato de chat ni SFT.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso
- Evaluación académica de límites de escala: el modelo sirve para estudiar qué tareas alcanzan mínimos de calidad a 60M de parámetros (SciQ 69,90 % frente a ARC-Challenge 19,11 %), útil en líneas de investigación sobre scaling laws en hardware restringido.
- Prototipado de pipelines de generación en dispositivos embebidos: su tamaño permite inferencia local en Jetson Orin Nano y dispositivos de 8 GB, útil para validar flujos de compleción antes de migrar a modelos mayores.
- Generación de texto de dominio estrecho tras fine-tuning: el checkpoint base es un punto de partida para SFT o LoRA en datasets pequeños de correo, documentación o transcripciones.
- Investigación en tamaño reducido de vocabulario (16.384 tokens) y su efecto en tareas de lenguaje natural: permite comparar tokenizadores más compactos frente a vocabularios de 32k-128k en modelos pequeños.
- Pruebas de cuantización y benchmarking de latencia en dispositivos de borde: al ser un modelo de 60M, sirve como banco de pruebas para medir efectos de cuantización sin cargar hardware grande.
- Educación y demostraciones sobre entrenamiento desde cero: el autor documenta el presupuesto de 8 GB como caso práctico, útil para explicar el coste real de pretraining a muy baja escala.
- Evaluación reproducible con `lm-evaluation-harness`: se puede usar como línea base comparativa de referencia para modelos de tamaño similar en tareas como HellaSwag, PIQA y WinoGrande.

## Benchmarks y rendimiento
Datos zero-shot, conjuntos de test completos, `lm-evaluation-harness` 0.4.11, métrica `acc`.

| Tarea | G2-nano-base | G2-nano-instruct |
|---|---:|---:|
| LAMBADA (OpenAI) | 24,37 % | 24,72 % |
| PIQA | 58,60 % | 58,71 % |
| WinoGrande | 51,46 % | 50,99 % |
| ARC-Easy | 44,11 % | 39,10 % |
| ARC-Challenge | 19,11 % | 21,25 % |
| HellaSwag | 27,36 % | 27,47 % |
| SciQ | 69,90 % | 58,90 % |
| Media (7 tareas) | 42,13 % | 40,16 % |

Comparativa interna indicada por el autor: la media de G2-nano-base (42,13 %) frente a la de G1-nano-base (40,75 %), una diferencia de 1,38 puntos porcentuales con comportamiento dependiente de la tarea.

## Requisitos de hardware
- VRAM estimada: pesos de 60M de parámetros ocupan aproximadamente 240 MB en fp32 y ~120 MB en fp16/bf16, excluyendo cachés y overhead; no se publican cifras de cuantización.
- GPU recomendadas: se entrenó con una NVIDIA Jetson Orin Nano de 8 GB de memoria unificada; para inferencia cabe en cualquier GPU consumer con 2 GB o más (RTX 3050, RTX 4060, GTX 1660 y superiores). Es posible ejecución en CPU.
- Consumer GPU: sí, en todas las GPU consumer actuales; también en placas de 2-4 GB.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True`; Ollama (`ollama run azerdsq/g2-nano-base`); despliegue en llama.cpp u otros motores conversión-dependiente no está confirmado explícitamente por el autor.
- Latencia y throughput estimados: no disponible en la información proporcionada. Restricción operativa conocida: solo inferencia de una sola secuencia (sin batch con padding).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes |
|---|---|---|---|---|
| G2-nano-base | 60,03M | 2048 | Apache 2.0 | Vocabulario compacto (16k), base para SFT, ejecutable en Jetson |
| G1-nano-base | ~60M (misma arquitectura) | 2048 | no especificado en la informacion | Base anterior; media de benchmarks 40,75 % |
| G2-nano-instruct | 60,03M (hermano) | 2048 | Apache 2.0 | Ajustado por instrucciones; media 40,16 %, menor en SciQ |
| Otros modelos de 60-100M (Pythia-70M, GPT-2 small) | 60M-124M | 1024-2048 | distinta según proyecto | No se proporcionan datos comparativos en la informacion disponible |

No se dispone de comparación directa con modelos externos en la información proporcionada; la única comparativa disponible es interna entre variantes G1/G2.

## Limitaciones y advertencias
- Capacidad factual muy limitada: 60M de parámetros restringen el conocimiento almacenado; el propio autor advierte que las continuaciones pueden ser fluidas y a la vez falsas.
- No apto para decisiones de alto impacto, verificación factual, asesoría médica o legal, ni acciones autónomas.
- Alucinaciones: riesgo alto en generación libre; las siete tareas evaluadas muestran rendimiento débil en razonamiento (ARC-Challenge 19,11 %).
- Idioma: solo inglés.
- Contexto: limitado a 2048 tokens.
- Instrucciones y chat: no soportados; es un checkpoint base de compleción.
- Batched inference: no soportada con padding; solo una secuencia por paso.
- Licencia: Apache 2.0 permite uso comercial, pero no se incluyen datos de entrenamiento ni código de entrenamiento, lo que dificulta la trazabilidad.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de inferencia del repositorio; riesgo operativo a valorar en entornos gestionados.
- Instituto no validado: la mejora sobre G1-nano es escasa (1,38 puntos porcentuales en la media) y de calidad variable por tarea.

## Enlaces
- Hugging Face: https://huggingface.co/AZERDSQ/G2-nano-base
- Variante instruct: https://huggingface.co/AZERDSQ/G2-nano-instruct
- Organización en Hugging Face: https://huggingface.co/AZERDSQ
- Ollama: https://ollama.com/azerdsq/g2-nano-base
