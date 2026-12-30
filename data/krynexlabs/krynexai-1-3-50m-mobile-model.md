# KrynexLabs/KrynexAI-1.3-50M-Mobile-Model

## Resumen
KrynexAI-1.3-50M-Mobile-Model es un modelo de lenguaje de ~50 millones de parámetros desarrollado por KrynexLabs, ajustado a partir del modelo Pebble-50M-Chat-beta de basically-experimental. Emplea una arquitectura híbrida Mamba2/Transformer con un patrón de 3 bloques Mamba2 por cada bloque de atención, una dimensión oculta de 768 y 8 capas en total (6 Mamba2 y 2 de atención). Su vocabulario es de 16.384 tokens con BPE a nivel de byte y su ventana de contexto alcanza los 16.384 tokens.

El modelo está orientado a entornos con recursos limitados, como dispositivos móviles o CPU, y no requiere la librería `mamba-ssm`, ya que funciona con implementaciones estándar de PyTorch. Se entrenó sobre ~25.000 millones de tokens procedentes de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, lo que le da una base razonable para tareas generales de generación de texto en inglés. Su licencia Apache 2.0 facilita la adopción comercial y la experimentación en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~49.334.448 (~50M) según model card; 61.917.360 según metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento
La arquitectura combina bloques Mamba2 (State Space Models) con bloques de atención en un patrón repetitivo de tres Mamba2 por cada bloque de atención. En total hay 8 capas: 6 Mamba2 y 2 de atención, con dimensión oculta de 768 y un tokenizador BPE a nivel de byte con 16.384 entradas. Esta combinación busca mantener la eficiencia lineal de los SSM en secuencias largas y la capacidad de recuperación exacta de la atención en un número reducido de capas.

El entrenamiento utilizó ~25.000 millones de tokens repartidos en proporciones específicas: FineWeb-Edu (30%, 7,5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3B) y NPset (8%, 2B). Se optimizó con Muon para las matrices 2D ocultas y AdamW para embeddings, normalizaciones y escalares, con pesos maestros en fp32 y autocast en bf16. No se documenta el uso de RLHF, DPO ni otras fases de alineación posteriores.

## Capacidades
- Generación de texto autoregresiva en inglés con contexto de hasta 16.384 tokens.
- Modelo base/chat disponible a partir del ajuste sobre Pebble-50M-Chat-beta; se desconoce el formato exacto de prompts soportado.
- Razonamiento básico y respuesta a instrucciones simple, limitado por su escala de 50M.
- Capacidad matemática básica gracias a la inclusión de 15% de FineMath-4+ en los datos de entrenamiento.
- Ejecución en CPU, GPU CUDA, AMD e Intel sin necesidad de `mamba-ssm`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.

## Casos de uso
- **Autocompletado en aplicaciones móviles:** el modelo cabe en memoria de dispositivos móviles modernos y puede ejecutarse localmente para sugerir continuaciones de texto sin conexión, reduciendo la dependencia de APIs externas.
- **Prototipado de asistentes conversacionales en inglés:** su contexto de 16.384 tokens permite mantener conversaciones de varias vueltas en demos y pruebas de concepto, ideal para validar pipelines de transformers sin coste elevado.
- **Clasificación y etiquetado de textos cortos:** al ser un modelo base pequeño, puede ajustarse con LoRA o fine-tuning completo para tareas de etiquetado, detección de intención o minería de opiniones en inglés.
- **Filtrado previo de contenido en pipelines de datos:** su bajo coste permite usarlo como primer filtro en procesos de curación de datasets (por ejemplo, puntuar calidad de documentos antes de pasar a un modelo mayor).
- **Investigación en arquitecturas híbridas SSM/atención:** sirve como referencia para estudiar el comportamiento de la mezcla Mamba2/atención en una escala pequeña y reproducible, con pesos y datos de entrenamiento documentados.
- **Sistemas embebidos con requisitos estrictos de memoria:** en Raspberry Pi o SoCs con menos de 1 GB de RAM, el modelo puede desplegarse en fp32 o cuantizado a int8 para generar texto en inglés en entornos sin GPU.
- **Educación y docencia:** su tamaño permite ejecutar ejemplos de transformers en aulas o portátiles sin GPU dedicada, facilitando demostraciones prácticas sobre modelos de lenguaje.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM para inferencia:** en fp32 los pesos de ~50M ocupan ~200 MB; en bf16 ~100 MB; en int8 ~50 MB. Con caché KV (o estados SSM) para 16.384 tokens, el consumo real será inferior a 1 GB en la mayoría de configuraciones.
- **GPU recomendadas:** no requiere GPU dedicada; funciona en cualquier GPU CUDA, AMD o Intel. En GPU consumer (RTX 3060, RTX 4090, GTX 1660) se ejecuta con holgura y sobrada capacidad.
- **Cabe en GPU consumer:** sí, en cualquier GPU con >1 GB de VRAM, incluidas integradas modernas.
- **Opción CPU:** viable para inferencia interactiva en CPUs modernas (x86 con AVX2 o Apple Silicon). No se publican cifras de latencia.
- **Opciones de despliegue:** transformers con `trust_remote_code=True`; es compatible con frameworks basados en PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, aunque al no depender de `mamba-ssm` puede portarse con relativa facilidad.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KrynexAI-1.3-50M-Mobile-Model | ~50M | 16.384 | Apache 2.0 | Hugging Face (KrynexLabs) | Híbrido Mamba2/Transformer, foco móvil |
| basically-experimental/Pebble-50M-Chat-beta | ~50M | No disponible | No disponible | Hugging Face | Modelo base del que deriva KrynexAI |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | Hugging Face | Transformer puro, más parámetros y contexto menor |
| Qwen2.5-0.5B | 0.5B | 32.768 | Apache 2.0 | Hugging Face | Mucho mayor, contexto amplio, multilingüe |

KrynexAI-1.3-50M destaca frente a SmolLM-135M por su contexto 8 veces mayor (16.384 vs. 2.048) con menos de la mitad de parámetros, aunque su entrenamiento en 25B tokens es menor en comparación con modelos más grandes como Qwen2.5-0.5B. Frente a su modelo base Pebble-50M-Chat-beta, KrynexAI aporta la documentación detallada de arquitectura y corpus, además de una licencia Apache 2.0 explícita.

## Limitaciones y advertencias
- **Escala reducida:** con ~50M de parámetros, la calidad de generación y el razonamiento estarán muy por debajo de modelos de miles de millones; es esperable una alta tasa de alucinaciones en preguntas factuales.
- **Solo inglés:** el modelo está entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas será pobre.
- **Contexto de 16.384 tokens:** aunque el contexto nominal es amplio, la capacidad efectiva de recuperación en un modelo de 50M puede degradarse mucho antes de alcanzar el límite.
- **Modelo base/chat sin alineación documentada:** no se especifica si se aplicó RLHF o DPO; es probable que el modelo no rechace contenido sensible de forma fiable.
- **Discrepancia en parámetros:** la model card indica ~49,3M mientras los metadatos del Hub reportan 61,9M; conviene verificar el conteo real antes de planificar despliegues.
- **Licencia Apache 2.0:** permite uso comercial y modificación sin restricciones relevantes, siempre que se mantenga el aviso de licencia y la atribución correspondiente.
- **Soporte de ecosistema limitado:** al no estar soportado en vLLM, llama.cpp u Ollama de forma documentada, la integración en producción requiere trabajo adicional.

## Enlaces
- Hugging Face: https://huggingface.co/KrynexLabs/KrynexAI-1.3-50M-Mobile-Model
- Modelo base Pebble-50M-Chat-beta: https://huggingface.co/basically-experimental/Pebble-50M-Chat-beta
- No se han encontrado otros enlaces (paper, blog, repo o demo) en la información disponible.
