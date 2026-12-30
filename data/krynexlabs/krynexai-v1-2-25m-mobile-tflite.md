# KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite

## Resumen

KrynexAI-v1.2-25M-Mobile-TFLite es un modelo de lenguaje compacto de tipo chat, desarrollado por KrynexLabs y derivado del modelo base Pebble 25M de basically-ai mediante ajuste fino supervisado (SFT). Su arquitectura es híbrida: combina bloques Mamba2 (modelos de espacio de estados) con bloques de atención Transformer en un patrón que repite tres bloques Mamba2 por cada uno de atención. Con unos 24,49 millones de parámetros, 8 capas y una dimensión oculta de 608, está pensado para entornos con recursos muy limitados, incluidos dispositivos móviles, como sugiere el sufijo del identificador.

El modelo emplea un vocabulario reducido de 2.048 tokens (BPE a nivel de byte personalizado) y una longitud de contexto de 2.048 tokens. El entrenamiento partió de aproximadamente 25.000 millones de tokens de datos en inglés —FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset— seguidos de unos 250 millones de tokens de SFT. La optimización usó una división personalizada de Muon para los pesos ocultos bidimensionales y AdamW para embeddings, normas y escalares.

Es relevante ahora porque demuestra que es viable entrenar modelos de chat funcionales a escala de 25M con arquitecturas híbridas SSM/atención y despliegue local, algo útil para investigación de eficiencia, prototipado de agentes en dispositivos y estudios de tokenización con vocabularios pequeños. El repositorio tiene un tamaño de 0,1 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 Mamba2 : 1 atención) |
| Parametros totales | ~24.486.710 (~25M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom code, requiere trust_remote_code) |

Detalles adicionales de arquitectura: dimensión oculta de 608, 8 capas en total (6 Mamba2 y 2 de atención), vocabulario de 2.048 tokens con BPE a nivel de byte personalizado, precisión fp32 en pesos maestros con autocast bf16 durante el entrenamiento.

## Arquitectura y entrenamiento

La arquitectura es un híbrido autoregresivo que alterna bloques de espacio de estados Mamba2 con bloques de atención Transformer siguiendo el patrón repetido 3:1 (3 bloques Mamba2 : 1 bloque de atención). En total, 8 capas: 6 capas Mamba2 y 2 capas de atención. La dimensión oculta es de 608 y el vocabulario de 2.048 tokens, un tamaño deliberadamente reducido que baja mucho el coste de la capa de embeddings y de la softmax final en un modelo tan pequeño.

El preentrenamiento se realizó sobre aproximadamente 25.000 millones de tokens (25B) de un subconjunto de seis datasets en inglés: FineWeb-Edu (7,50B, 30%), DCLM (5,00B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,00B, 12%) y NPset (2,00B, 8%). Posteriormente se aplicó SFT con unos 250 millones de tokens. Como innovación destacable, el entrenamiento empleó un esquema de optimizadores dividido: Muon para los pesos ocultos bidimensionales y AdamW para embeddings, capas de normalización y escalares. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (inglés).
- Modelo ajustado con SFT para seguir instrucciones y responder en estilo de chat.
- Procesamiento de contexto de hasta 2.048 tokens.
- Soporte de tool calling / function calling: no disponible según la información.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamaño y el vocabulario limitan el razonamiento complejo.
- Capacidades multilingües: no; solo inglés declarado.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- Vocabulario BPE a nivel de byte personalizado de 2.048 tokens, lo que da robustez básica frente a bytes desconocidos pero limita la eficiencia en idiomas no ingleses.

## Casos de uso

- Prototipado de pipelines de NLP en dispositivos móviles: con ~24,5M de parámetros y pesos en safetensors, cabe en memoria de un teléfono y sirve para validar flujos de texto antes de escalar a modelos mayores.
- Autocompletado y sugerencias de texto embebidas: el modelo genera texto corto en inglés y su huella de memoria mínima permite integrarlo en funciones de autocompletado sin depender de la nube.
- Investigación sobre arquitecturas SSM/atención: al ser un híbrido Mamba2/Transformer reproducible con código personalizado, sirve para experimentos de ablación sobre el ratio 3:1 y el impacto de la tokenización de 2.048 tokens.
- Chatbots de dominio acotado con contexto corto: para respuestas en inglés de hasta 2.048 tokens en tareas simples (FAQ, clasificación conversacional) donde el coste por consulta es crítico.
- Generación de texto sintético de bajo coste: útil para crear corpus pequeños de texto plano, plantillas o datos de relleno en inglés con throughput alto por su tamaño reducido.
- Educación y demostraciones de fine-tuning: su pequeño tamaño y licencia Apache 2.0 permiten reentrenar y mostrar el ciclo completo de preentrenamiento, SFT y despliegue en cursos o talleres con hardware modesto.
- Evaluación de cuantización y despliegue móvil: el sufijo Mobile-TFLite del identificador indica un enfoque de despliegue ligero; sirve para medir conversión de formatos y rendimiento en movilidad (aunque no se detallan los artefactos TFLite en la información disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~24,5M de parámetros en fp16/bf16 el modelo ocupa aproximadamente 50 MB de pesos; en fp32, unos 100 MB. Añadiendo caché de estados Mamba y activaciones, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: la model card indica que la implementación de Mamba2 usa kernels CUDA/Triton y recomienda GPU de clase Ampere o superior (por ejemplo, RTX 30/40, A100, H100).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; incluso en GPUs de gama baja o integradas si se dispone de soporte CUDA compatible con Triton.
- Opciones de despliegue: transformers con `trust_remote_code=True` (tokenizer y modelo); no se confirman soportes de vLLM, llama.cpp, Ollama o TGI para esta arquitectura personalizada. El identificador sugiere un objetivo TFLite/móvil, pero no se detallan los artefactos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KrynexAI-v1.2-25M-Mobile-TFLite | ~24,5M | 2.048 | Híbrida Mamba2/Transformer | Apache 2.0 | Hugging Face (custom code) |
| basically-ai/Pebble-25M (base) | ~25M | No disponible | Base de KrynexAI | No disponible en la ficha | Hugging Face |
| Modelos SLM comparable de ~25M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés declarado: el rendimiento en castellano u otros idiomas será muy limitado.
- Vocabulario de solo 2.048 tokens: la tokenización es ineficiente y puede provocar secuencias más largas y menor calidad en texto complejo.
- Contexto de 2.048 tokens: insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación alto: con 25M de parámetros y un corpus de preentrenamiento relativamente modesto, la fiabilidad factual es baja.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los sesgos de FineWeb-Edu, DCLM y el resto de fuentes.
- Requiere código personalizado (`trust_remote_code=True`), lo que implica revisar el código remoto antes de ejecutarlo en producción.
- Dependencia de kernels CUDA/Triton: la implementación de Mamba2 no funciona en CPU sin adaptaciones; no se garantiza portabilidad fuera de GPU CUDA.
- Licencia Apache 2.0: permite uso comercial con atribución; el modelo deriva de Pebble 25M, cuyos términos de atribución deben respetarse.
- El nombre del repositorio menciona TFLite, pero la información disponible no documenta artefactos TFLite ni instrucciones de conversión; conviene verificarlo antes de asumir despliegue móvil nativo.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-v1.2-25M-Mobile-TFLite
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
