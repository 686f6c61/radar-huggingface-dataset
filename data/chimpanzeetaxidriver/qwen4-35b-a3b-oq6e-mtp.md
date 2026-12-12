# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-mtp

## Resumen
Qwen4-35B-A3B-oQ6e-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.038B parámetros lógicos en el modelo de lenguaje y 20.480B adicionales en una tabla de embeddings N-gram, distribuida por el usuario chimpanzeetaxidriver mediante la herramienta oQ de oMLX v0.8.6rc1. El checkpoint empaqueta además una torre de visión (0.447B) y una cabeza MTP (multi-token prediction, 0.859B), lo que confirma que el modelo base es multimodal y soporta decodificación especulativa nativa.

El problema que resuelve es el de ejecutar un MoE de gran tamaño en hardware Apple Silicon con un presupuesto de memoria contenido: el checkpoint completo ocupa 48.7 GB en disco con un promedio efectivo de 6.859 bits por peso, lo que permite cargarlo en equipos con 64 GB de memoria unificada. La cuantización es selectiva: la mayoría de pesos del transformer usan affine 6-bit con grupo 64, mientras que capas sensibles (0.227% en 8-bit grupo 128 y 4.798% en 8-bit grupo 64) y un 0.827% en BF16 se preservan en mayor precisión.

Es relevante ahora porque combina tres tendencias: cuantización mixta consciente de la sensibilidad por capa, cabezas MTP para acelerar la generación y despliegue nativo en MLX, el framework de Apple. No obstante, se trata de un artefacto derivado sin model card propia del modelo base, sin licencia declarada y sin benchmarks publicados, por lo que su evaluación en producción exige validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (35.038B LM + 20.480B N-gram embedding + 0.447B visión + 0.859B MTP) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, N-gram affine 6-bit grupo 32; promedio 6.859 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 48.7 GB |

## Arquitectura y entrenamiento
El checkpoint es una cuantización de un modelo base Qwen4-35B-A3B, del que no se aportan detalles de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. Por los tags y el desglose de componentes se deduce una arquitectura MoE con atención estándar, una torre de visión de 0.447B parámetros (modelo multimodal) y una cabeza MTP de 0.859B parámetros que permite predecir varios tokens por paso, técnica habitual para decodificación especulativa y aceleración de inferencia.

La innovación principal de este artefacto es la estrategia de cuantización mixta de oQ: el 58.1% de los pesos lógicos se almacena en affine 6-bit con grupo 64 (6.50 bits/peso efectivos), el 36.0% corresponde a la tabla de embeddings N-gram en affine 6-bit con grupo 32 (7.00 bits/peso), y solo un 4.8% y un 0.2% se elevan a 8-bit en grupos de 64 y 128 respectivamente. Un 0.827% permanece en BF16. Esta distribución preserva precisión en capas críticas mientras comprime agresivamente el grueso del modelo, logrando 45.371 GiB de almacenamiento total.

## Capacidades
- Generación de texto y razonamiento: el modelo base Qwen4-35B-A3B es un MoE de propósito general, aunque no se detallan capacidades específicas en la información disponible.
- Procesamiento de visión: incluye una torre de visión de 0.447B parámetros, lo que habilita entrada de imágenes, si bien no se especifican tareas concretas (VQA, OCR, captioning).
- Decodificación multi-token: la cabeza MTP de 0.859B permite generar varios tokens por paso de decodificación, reduciendo latencia en MLX.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso
- Inferencia local en Apple Silicon: cargar el checkpoint en un Mac con 64 GB de memoria unificada mediante MLX para prototipado de aplicaciones de texto y visión sin depender de la nube, aprovechando los 48.7 GB de peso y la cuantización 6-bit.
- Aceleración de generación con MTP: usar la cabeza multi-token prediction para reducir la latencia en tareas de generación larga, como resumen de documentos o redacción asistida, en entornos MLX.
- Experimentación con cuantización mixta: servir como referencia para estudiar el impacto de preservar capas en 8-bit y BF16 frente a una cuantización uniforme, comparando calidad con el modelo base.
- Procesamiento multimodal en local: emplear la torre de visión para tareas de descripción de imágenes o extracción de información de capturas, siempre que se valide la calidad del componente visual cuantizado.
- Investigación en eficiencia de MoE: analizar el comportamiento de un MoE con ~3B activos y 35B lógicos bajo cuantización agresiva, midiendo throughput y calidad en MLX.
- Evaluación comparativa de checkpoints comunitarios: usar este artefacto como punto de partida para comparar frente a otras cuantizaciones (GGUF, AWQ) del mismo modelo base antes de decidir un despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada: el checkpoint ocupa 45.371 GiB (48.717 GB) en disco; en inferencia se necesita al menos esa cantidad más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 64 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 64 GB o más (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max). No está pensado para GPUs NVIDIA por el formato MLX, aunque podría convertirse a otros formatos.
- ¿Cabe en GPU de consumo? En Apple Silicon de gama alta sí; en GPUs NVIDIA consumer (24 GB) no cabe sin una cuantización más agresiva.
- Opciones de despliegue: MLX (librería declarada), con mlx-lm y herramientas compatibles con safetensors MLX; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp | 56.823B totales (35.038B LM) | no disponible | 6.859 bits/peso promedio | no disponible | safetensors MLX |
| Qwen4-35B-A3B (base) | 35B LM + componentes | no disponible | BF16 | no disponible | safetensors |
| Otras cuantizaciones del mismo base (GGUF/AWQ) | 35B LM | no disponible | 4-8 bits | no disponible | GGUF / safetensors |

No se dispone de datos de rendimiento comparativo ni de especificaciones del modelo base más allá de lo inferido del nombre y del desglose de pesos.

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial sin consultar la licencia del modelo base Qwen4-35B-A3B, que tampoco se especifica.
- Sin benchmarks: no hay evidencia publicada de la degradación de calidad introducida por la cuantización mixta frente al modelo base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se aportan evaluaciones de fiabilidad.
- Idiomas y contexto desconocidos: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Formato propietario de MLX: el checkpoint no es directamente portable a ecosistemas CUDA sin conversión, lo que limita su uso en servidores con GPUs NVIDIA.
- Artefacto comunitario sin descargas ni likes: no hay validación de la comunidad ni informes de calidad; conviene verificar la integridad de los safetensors antes de usarlo.
- Componentes cuantizados a 6-bit: la torre de visión y la cabeza MTP podrían sufrir degradación no documentada.

## Enlaces
- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-mtp
- Repositorio de oQ (oMLX): https://github.com/jundot/omlx
