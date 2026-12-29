# ggufvault/SmolSwarm-9B-i1-GGUF

## Resumen
SmolSwarm-9B es un modelo de lenguaje de 9.410 millones de parámetros orientado a razonamiento matemático y colaboración multiagente, desarrollado por HuggingFaceSwarms sobre la base de Qwen3.5-9B. La versión reseñada, publicada por ggufvault, es una cuantización GGUF compacta en formato IQ4_XS generada con llama.cpp y un corpus de calibración híbrido (chat, tool calling, código y cadena de pensamiento).

El problema que resuelve es técnico y concreto: permitir ejecutar localmente un modelo de 9B con capacidad de razonamiento y de coordinación de enjambres de agentes en hardware de consumo, manteniendo buena parte de las prestaciones del modelo original. La versión cuantizada hereda la plantilla de chat ChatML de Qwen y soporta integración directa con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

Es relevante ahora porque el modelo base demuestra mejoras medibles en tareas matemáticas cuando varios agentes cooperan (Team@4), y esta cuantización pone ese comportamiento al alcance de equipos con presupuesto limitado de memoria, con un repositorio de 6,1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer basado en Qwen 3.5) |
| Parametros totales | 8.953.803.264 según metadatos del Hub; la model card declara 9,41B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (no lineal, con protección Q8_0 en tensores de salida y embeddings); los k-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en repositorios separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers, llama.cpp, ollama, lmstudio) |
| Tamano del repositorio | 6,1 GB |
| Perfil de cuantizacion | Tensor-protected, corpus de referencia bartowski_v6 |
| Plantilla de chat | ChatML (Qwen / thinking-ready), 7.756 caracteres, compatible con --jinja |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, propia de la familia Qwen 3.5, y se ha ajustado mediante SFT sobre el conjunto de datos HuggingFaceSwarms/FineSwarms-Math. La documentación disponible indica que el entrenamiento se orienta a razonamiento matemático y a comportamiento de enjambre (smolswarm, multi-agent, agent-swarm), lo que explica los benchmarks basados en operar como equipo de varios agentes. No hay información detallada sobre número de tokens de entrenamiento, composición exacta del dataset ni si se aplicó RLHF o DPO más allá del SFT.

La cuantización, responsabilidad de ggufvault, se realizó sobre el modelo original y no supone un reentrenamiento. Se usó calibración IMAtrix con el corpus bartowski_v6, una mezcla estratificada de chat multiturno, tool calling, cadenas de razonamiento matemático (openai/gsm8k) y código Python (iamtarun/python_code_instructions_18k_alpaca). La cuantización protege los tensores de salida y los embeddings en Q8_0, un patrón pensado para reducir degradación en tareas sensibles al vocabulario y a la generación precisa.

## Capacidades
- Generación de texto conversacional con plantilla ChatML y plantilla Jinja2 embebida.
- Razonamiento matemático reforzado mediante SFT sobre FineSwarms-Math.
- Capacidad de trabajo en modo enjambre y colaboración multiagente (Team@4 y similares), con coordinación mediante tablero compartido y @menciones.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` en la plantilla de chat.
- Comportamiento thinking-ready: la plantilla admite las etiquetas think empleadas por la familia Qwen.
- Capacidades de imagen y texto declaradas en la etiqueta image-text-to-text, aunque no se documenta el uso concreto en la model card.
- Capacidades conversacionales con contexto multiturno.
- Soporte de despliegue directo en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatible con endpoints estándar (tag endpoints_compatible).

## Casos de uso
- Asistente local de matemáticas para estudiantes y profesionales técnicos: al estar cuantizado en IQ4_XS y pesar 6,1 GB, puede ejecutarse en un portátil moderno y ofrecer razonamiento paso a paso con mejor rendimiento en AoPS-400 que el modelo base en modo solo.
- Coordinación de enjambres de agentes en investigación: la evidencia de Team@4 (76,0 frente a 67,7 del base en AoPS-400) lo hace adecuado para experimentos de systems multiagente donde varios roles colaboran, se mencionan entre sí y publican resultados en un tablero.
- Pipeline de razonamiento matemático automatizado: en evaluación de modelos o generación de soluciones verificables, la mejora en SmallMath-600 (Team@4 con 85,2 frente a 80,5) permite usarlo como componente de un sistema de resolución distribuida.
- Tool calling en asistentes integrados: la plantilla ChatML extendida con bloques `<tool_call>` permite conectar el modelo a APIs mediante Ollama o llama.cpp, algo útil para prototipos de automatización con pocos requisitos de hardware.
- Despliegue en estaciones de trabajo sin GPU dedicada: cuenta con soporte de cuantización GGUF y puede correr con descaga de capas en RAM en configuraciones de CPU, útil para errativas de desarrollo con presupuesto cero.
- Prototipado de sistemas multiagente conversacionales: los tags smolswarm y agent-swarm indican que fue ajustado para interacciones concretas entre agentes; sirve para validar arquitecturas de coordinación con un coste de inferencia muy bajo.
- Aplicaciones de generación de código básico: la calibración incluye instrucciones de código Python, por lo que el modelo mantiene capacidad razonable para generar y revisar fragmentos sencillos en flujos CI/CD u off-line.
- Docencia y formación técnica: por su licencia Apache 2.0 y formato GGUF, es adecuado para distribución y ejercicios en cursos sobre modelos de lenguaje, cuantización y sistemas multiagente.

## Benchmarks y rendimiento
Datos copiados de la model card del modelo base (referencia previa a cuantización):

| Benchmark | Método | Qwen3.5-9B | SmolSwarm-9B |
|---|---|---:|---:|
| AoPS-400 | Solo | 50,5 | 58,0 |
| AoPS-400 | Serial solo (token-matched) | 65,5 | 65,0 |
| AoPS-400 | Team@4 | 67,7 | 76,0 |
| SmallMath-600 (unseen) | Solo | 69,9 | 73,8 |
| SmallMath-600 | Serial solo (token-matched) | 78,8 | 80,3 |
| SmallMath-600 | Team@4 | 80,5 | 85,2 |

Comportamiento de tablero en Team@4:

| Métrica | AoPS-400 (Base → SmolSwarm) | SmallMath-600 (Base → SmolSwarm) |
|---|---:|---:|
| Agentes que publican al menos una vez | 62,2% → 88,1% | 33,8% → 82,0% |
| Respuesta final publicada en tablero | 38,8% → 62,1% | 28,3% → 72,6% |
| @menciones seguidas | 55,2% → 62,8% | 51,7% → 59,1% |
| Publicaciones por problema | 6,1 → 9,1 | 2,5 → 7,1 |

No se han publicado resultados de benchmarks específicos sobre la versión IQ4_XS en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con un repositorio de 6,1 GB, la inferencia en IQ4_XS requiere aproximadamente 6-8 GB considerando pesos y overhead de contexto.
- GPUs recomendadas: no determinadas en la documentación; por tamaño, cabe cabida en RTX 3060/4060 Ti (12-16 GB), RTX 4090, A100 y H100 sobradamente.
- Cabida en GPU de consumo: previsiblemente sí en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; no se confirma en GPUs de 8 GB o menos sin contextos reducidos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; los quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en ggufvault/SmolSwarm-9B-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SmolSwarm-9B (base) | 9,41B | No disponible | Apache 2.0 | Hugging Face (HuggingFaceSwarms/SmolSwarm-9B) | Pesos completos; mejor Team@4 en AoPS-400 (76,0) |
| Qwen3.5-9B | 9B | No disponible | Apache 2.0 (familia Qwen) | Hugging Face (Qwen/Qwen3.5-9B) | Modelo base de partida; referencia en benchmarks (Solo 50,5 en AoPS-400) |
| SmolSwarm-9B-GGUF (k-quants) | 9,41B | No disponible | Apache 2.0 | Hugging Face (ggufvault/SmolSwarm-9B-GGUF) | Quants estándar Q8_0, Q6_K, Q5_K_M, Q4_K_M, sin calibración iMatrix |

## Limitaciones y advertencias
- Idioma: solo inglés; no hay soporte declarado de otros idiomas, por lo que el uso en castellano degradará la calidad.
- Tamaño de contexto no documentado; no es posible planificar ventanas largas sin verificación empírica.
- La cuantización IQ4_XS reduce la precisión respecto al modelo base; los benchmarks mostrados corresponden a pesos completos, no a esta versión.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en preguntas factuales o conversacionales fuera del dominio matemático.
- Comportamiento multiagente sensible a la configuración: las métricas de tablero muestran que los agentes pueden no publicar o no seguir @menciones, lo que exige un orquestador robusto.
- La etiqueta image-text-to-text aparece en el modelo, pero la documentación no describe manejo de imagen; conviene validar antes de asumir capacidades multimodales.
- La licencia Apache 2.0 permite uso comercial, pero no se han documentado términos adicionales del modelo base Qwen3.5-9B que puedan afectar; conviene revisarlos.
- La model card del repositorio cuantizado está en proceso de actualización (creado el 20 de diciembre de 2026, última actualización el 28 de diciembre); pueden faltar detalles técnicos.
- El número de parámetros declarado en la model card (9,41B) difiere ligeramente de los metadatos del Hub (8.953.803.264), un dato a considerar al planificar el hardware.

## Enlaces
- Repositorio cuantizado: https://huggingface.co/ggufvault/SmolSwarm-9B-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Quants estándar: https://huggingface.co/ggufvault/SmolSwarm-9B-GGUF
- Organización cuantizadora: https://huggingface.co/ggufvault
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/smolswarm-banner.png
- Figura precisión vs tokens: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/accuracy-vs-tokens.png
- Figura AoPS-400: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B/resolve/main/figures/aops-400.png
