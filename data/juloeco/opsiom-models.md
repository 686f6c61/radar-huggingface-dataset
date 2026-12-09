# JuloEco/opsiom-models

## Resumen

Opsiom es un proyecto de investigación independiente centrado en el desarrollo de modelos de lenguaje en francés desde cero. Lo desarrolla JuloEco (Jules Ecorcheville) y abarca el ciclo completo de un LLM: diseño de tokenizador, preparación de corpus, arquitectura Transformer, preentrenamiento a gran escala, evaluación y especialización. El modelo más avanzado de la familia es Opsiom-Kaïro, un Transformer decoder-only de aproximadamente 511 millones de parámetros con 24 capas, entrenado con pesos inicializados aleatoriamente sobre texto en francés.

La relevancia del proyecto reside en su enfoque *French-first*: tokenizador BPE propio entrenado sobre francés (vocabulario objetivo de 16.000 tokens) en lugar de reutilizar vocabularios orientados al inglés, y una implementación completa en PyTorch con control total sobre la arquitectura y el proceso de entrenamiento. La familia incluye versiones menores (Opsiom-Micro ~25M, Opsiom-Nano ~45M y Opsiom-Large ~197M) que documentan la evolución del proyecto.

El repositorio de Hugging Face ocupa 37,1 GB y publica pesos bajo licencia Apache 2.0, aunque la model card no detalla la longitud de contexto, el volumen exacto de tokens de entrenamiento ni resultados de evaluación. Se trata, por tanto, de un proyecto de investigación reproducible más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm, RoPE, GQA, SwiGLU, weight tying) |
| Parametros totales | ~511M (Opsiom-Kaïro); familia: ~25M, ~45M, ~197M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato transformers; no se publican GGUF) |
| Idiomas soportados | francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / PyTorch (librería transformers); no disponible confirmación explícita |
| Capas | 24 (Opsiom-Kaïro) |
| Tokenizador | BPE byte-level propio, vocabulario objetivo 16.000 tokens, token `<|endoftext|>` |
| Tamaño del repositorio | 37,1 GB |

## Arquitectura y entrenamiento

Opsiom-Kaïro implementa un Transformer decoder-only en PyTorch inspirado en los principios arquitectónicos de LLaMA y Qwen. Incorpora RMSNorm para la normalización de representaciones, Rotary Position Embeddings (RoPE) para la codificación posicional, atención causal con Grouped-Query Attention (GQA) para reducir el número de cabezas key/value y la memoria de inferencia, y capas feed-forward con SwiGLU. La proyección de salida usa weight tying con los embeddings de entrada y la generación se acelera mediante KV-Cache y PyTorch SDPA.

El entrenamiento parte de pesos inicializados aleatoriamente y se realiza sobre un corpus de texto en francés a gran escala, con infraestructura propia de gestión y recuperación de checkpoints. El tokenizador BPE byte-level se entrena específicamente sobre francés y se guarda de forma independiente para garantizar la compatibilidad entre checkpoints. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO; tampoco detalla innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva en francés con decodificación greedy, temperature sampling, top-k, top-p y penalización de repetición.
- Modelado de lenguaje y continuación de texto sobre corpus franceses.
- Tokenización específica para francés mediante vocabulario BPE propio de 16.000 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al francés según los metadatos del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación académica sobre tokenización francesa: el tokenizador BPE propio de 16.000 tokens permite estudiar el impacto del vocabulario en la eficiencia de representación del francés frente a vocabularios multilingües.
- Reproducción de pipelines de preentrenamiento: el proyecto publica arquitectura, configuraciones y checkpoints, lo que facilita replicar el entrenamiento desde cero con fines docentes o de validación metodológica.
- Generación de texto en francés para prototipos: con ~511M parámetros, el modelo puede servir para experimentar con continuación de texto y generación condicionada en entornos de investigación con recursos limitados.
- Base para fine-tuning especializado en francés: al estar bajo Apache 2.0 y en formato transformers, puede ajustarse con datasets domain-specific (legal, médico, administrativo) sin restricciones de licencia comercial.
- Evaluación comparativa de arquitecturas pequeñas: la familia Micro/Nano/Large/Kaïro permite estudiar el escalado de 25M a 511M parámetros manteniendo el mismo diseño arquitectónico.
- Experimentación con GQA y KV-Cache: útil para medir el ahorro de memoria en inferencia con distintos números de cabezas key/value en modelos de tamaño medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1 GB para los 511M parámetros de Kaïro, más overhead de KV-Cache y activaciones (estimación orientativa; no confirmada por el autor).
- VRAM estimada en fp32: aproximadamente 2 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo de 511M; A100/H100 no son necesarias salvo para entrenamiento o lotes grandes.
- Cabe en GPU consumer: sí, con margen amplio para Kaïro; los modelos Micro, Nano y Large son aún más ligeros.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados por el autor y requerirían conversión a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Opsiom-Kaïro | ~511M | no disponible | fr | Apache 2.0 | Hugging Face (JuloEco/opsiom-models) |
| GPT-2 small | 124M | 1.024 tokens | en (multilingüe limitado) | MIT | Hugging Face |
| GPT-2 medium | 355M | 1.024 tokens | en (multilingüe limitado) | MIT | Hugging Face |
| SmolLM-360M | 360M | 2.048 tokens | en (principalmente) | Apache 2.0 | Hugging Face |

La comparación es aproximada: no se dispone de resultados de benchmarks de Opsiom que permitan contrastar rendimiento real frente a estas alternativas. La diferencia principal es su enfoque French-first y su tokenizador específico, frente a modelos mayoritariamente anglófonos.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación (MMLU, HumanEval, GSM8K u otros), por lo que el rendimiento real es desconocido.
- La longitud de contexto no está documentada; no debe asumirse una ventana larga.
- El modelo está entrenado únicamente en francés; su uso en castellano u otros idiomas producirá resultados de baja calidad.
- Riesgo elevado de alucinación y de generar texto plausible pero incorrecto, habitual en modelos pequeños entrenados desde cero con corpus no documentados.
- No se documentan sesgos del corpus de entrenamiento ni procesos de alineación (RLHF/DPO), lo que implica ausencia de salvaguardas frente a contenido dañino.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de evaluación y de garantías técnicas desaconseja su despliegue en producción sin validación previa.
- El repositorio de 37,1 GB sugiere la inclusión de múltiples checkpoints o generaciones; conviene verificar qué pesos corresponden a cada modelo antes de descargarlos.
- No se publican formatos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JuloEco/opsiom-models
- Perfil del autor en Hugging Face: https://huggingface.co/JuloEco
- Perfil del autor en GitHub: https://github.com/JuloEco
- Repositorio GitHub Apprendre-le-code: https://github.com/JuloEco/Apprendre-le-code
