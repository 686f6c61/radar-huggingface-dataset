# Lazyshu/PyraLM-3M

## Resumen

PyraLM-3M es un modelo de lenguaje causal de investigación desarrollado por Lazyshu (publicado también bajo la organización EmotionMachine), con 2.974.952 parámetros reales según los pesos en safetensors. Se trata del miembro más pequeño de la familia PyraLM, una línea de modelos de lenguaje pequeños (SLM) que va desde este 3M hasta un modelo de 100M. El modelo aborda el problema de explorar arquitecturas híbridas eficientes a escalas extremadamente reducidas, combinando capas de atención lineal con atención clásica en un mismo transformer.

La relevancia de este modelo es fundamentalmente académica: sirve como banco de pruebas para innovaciones arquitectónicas como Gated DeltaNet-2, Full Attention Residuals, Token Smear o Canon A/C, todas ellas técnicas que buscan mejorar la eficiencia y la calidad de modelos con presupuestos de cómputo mínimos. Con una ventana de contexto nativa de 1.024 tokens y un tokenizador BPE de solo 4.096 entradas, está diseñado para experimentación, no para producción.

No debe confundirse con un modelo de propósito general: sus puntuaciones en leaderboards de SLM (por ejemplo, 14,59 en BETU Overall) reflejan que su capacidad es limitada y comparable a la de otros modelos de menos de 3M de parámetros. Es útil para estudiar el comportamiento de arquitecturas híbridas y para validar pipelines de entrenamiento a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido de 8 capas (3 capas Gated DeltaNet-2 + 5 capas GQA) |
| Parametros totales | 2.974.952 (655.360 de embeddings atados + 2.319.592 de backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens nativos |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (pesos y código) |
| Formato de pesos | Safetensors (librería transformers, clase `PyraLM3Mv3ForCausalLM`) |

## Arquitectura y entrenamiento

PyraLM-3M es un transformer causal de una sola pasada con una arquitectura bietapa: las primeras 3 capas usan Gated DeltaNet-2 (atención lineal con convolución local de kernel 4, 4 cabezas de 40 dimensiones), mientras que las últimas 5 capas emplean GQA (Grouped Query Attention) con 4 cabezas de consulta y 2 de clave/valor, head_dim=40, QK-Norm, puerta de salida y Value Residual entre capas. El tamaño oculto es 160 y las FFN usan activación ReLU² con dimensiones progresivamente decrecientes ([656, 624, 592, 560, 528, 496, 464, 448]). Incorpora Full Attention Residuals, Token Smear y mezcla local Canon A/C con k=4, además de RoPE parcial (fracción 0,5).

El tokenizador es un BPE a nivel de byte con vocabulario de 4.096 entradas, dígitos individuales, sin token BOS, PAD=0 y EOS=1. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni optimizaciones de inferencia específicas.

## Capacidades

- Generación de texto causal en inglés, con calidad limitada por el tamaño extremo del modelo.
- Razonamiento básico y respuesta a preguntas simples (evaluado en ARC-E, ARC-C, PIQA, HellaSwag).
- Capacidades evaluadas en tareas de teoría de la mente (ToM) y benchmarks de conocimiento (BMB), con resultados modestos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve para estudiar el comportamiento de Gated DeltaNet-2 combinado con GQA en un entorno controlado de 8 capas y 160 dimensiones ocultas, comparando con ablaciones.
- Validación de pipelines de entrenamiento: su tamaño mínimo (menos de 3M de parámetros) permite entrenar y evaluar rápidamente recetas de preentrenamiento en hardware de consumo.
- Benchmarking de tokenizadores: el vocabulario de 4.096 entradas y el tratamiento de dígitos individuales permiten experimentar con tokenizaciones alternativas y medir su impacto en tareas aritméticas simples.
- Educación y divulgación: útil para explicar el funcionamiento interno de un transformer causal con atención lineal y GQA en cursos o talleres, dado su bajo coste computacional.
- Pruebas de despliegue en entornos con restricciones extremas de memoria: al ocupar unos pocos megabytes en FP32, puede ejecutarse en dispositivos embebidos o microcontroladores con suficiente RAM.
- Evaluación comparativa de leaderboards de SLM: sirve como referencia para calibrar métricas en la categoría de 1M–3M de parámetros frente a modelos como GPT-S3.1-3M o TinyBrainBot-3M-v2.
- Generación de texto de relleno o juguete en demos: para prototipos de interfaces o pruebas de integración con la librería transformers sin coste de infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de precisión, protocolo FP32, TF32 desactivado, sin BOS, contexto 512):

| Benchmark | PyraLM-3M | GPT-S3.1-3M | TinyBrainBot-3M-v2 | GPT-S3-3M |
|---|---:|---:|---:|---:|
| HellaSwag (HS) | 27,72 | 28,25 | 27,38 | 27,68 |
| ARC-E | 37,58 | 38,09 | 37,21 | 34,76 |
| ARC-C | 22,01 | 22,61 | 25,00 | 23,12 |
| PIQA | 58,27 | 59,19 | 56,58 | 57,02 |
| AM3 | 34,90 | 37,60 | 44,60 | 39,10 |
| BETU Overall | 14,59 | — | — | 13,54 |
| BETU Quality | 13,58 | — | — | 12,74 |
| BETU ToM | 32,60 | — | — | 33,65 |
| BETU BMB | 41,71 | — | — | 38,00 |

En el leaderboard Open SLM, PyraLM-3M no tiene resultado oficial de II (AM4) disponible. En el leaderboard BETU ocupa una posición intermedia dentro de su cohorte de 1M–3M de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en FP32 (2,97M parámetros × 4 bytes ≈ 12 MB de pesos, más activaciones y overhead de la librería).
- GPU recomendadas: cualquier GPU moderna, incluida una GTX 1050 o superior; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en dispositivos de gama baja.
- Opciones de despliegue: transformers (clase `PyraLM3Mv3ForCausalLM` con `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser una arquitectura personalizada es probable que requiera código propio.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia sería de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BETU Overall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PyraLM-3M | 2,97M | 1.024 | 14,59 | MIT | Hugging Face, ModelScope |
| LX6-V0.2-3M | 2,99M | No disponible | 21,97 | No disponible | Hugging Face |
| GPT-S3-3M | 2,97M | No disponible | 13,54 | No disponible | Hugging Face |
| TinyBrainBot-3M-v2 | 2,94M | No disponible | No disponible (AM3 44,60) | No disponible | Hugging Face |

PyraLM-3M destaca por su licencia MIT explícita y por una arquitectura híbrida documentada, pero queda por debajo de LX6-V0.2-3M en la métrica agregada BETU y es comparable a GPT-S3-3M.

## Limitaciones y advertencias

- Capacidad lingüística y de razonamiento muy limitada: con menos de 3M de parámetros, la generación de texto coherente es rudimentaria y propensa a errores gramaticales y factuales.
- Alto riesgo de alucinación: el modelo no tiene conocimiento factual fiable y puede inventar contenido sin base.
- Contexto corto (1.024 tokens) e idioma único (inglés), lo que restringe su uso a tareas muy acotadas.
- No se documentan sesgos específicos, pero al entrenarse presumiblemente con datos web en inglés hereda los sesgos habituales de ese corpus.
- La licencia MIT permite uso comercial, pero la práctica utilidad comercial es prácticamente nula por su escala.
- Arquitectura personalizada (`custom_code`): requiere `trust_remote_code=True` y puede no ser compatible con herramientas estándar de inferencia optimizada.
- No se dispone de información sobre el dataset de entrenamiento, lo que impide evaluar riesgos de contaminación o sesgos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Lazyshu/PyraLM-3M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- ModelScope (espejo): https://modelscope.cn/models/Lazyshu/PyraLM-3M
- Leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/tree/206a6b168d943e5cfc2d409f70aff65c69beb6d6
- Modelos comparables: https://huggingface.co/AxiomicLabs/GPT-S3.1-3M, https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base, https://huggingface.co/lix543/LX6-V0.2-3M
