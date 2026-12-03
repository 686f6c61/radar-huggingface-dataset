# intel-ai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MXFP4-Mixed-AutoRound

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MXFP4-Mixed-AutoRound es un checkpoint cuantizado del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicado por el equipo intel-ai. Se trata de una versión comprimida mediante la técnica AutoRound de Intel que combina cuantización MXFP4 para los expertos MoE y el `lm_head`, con MXFP8 para las proyecciones del mixer (arquitectura híbrida Mamba-Transformer), manteniendo el router MoE y el resto de capas en BF16.

El modelo base pertenece a la familia Nemotron 3.5 de NVIDIA, con 30B parámetros totales y 3B activos por token (MoE disperso), diseñado para generación de texto conversacional y razonamiento con soporte de tool calling. Esta versión cuantizada reduce el peso del repositorio a 18,7 GB y conserva aproximadamente el 99% del rendimiento del BF16 original en MMLU, GSM8K y MATH-500, lo que la hace atractiva para despliegue en producción con vLLM sobre GPUs con soporte nativo de MXFP4.

La relevancia actual radica en que permite servir un modelo de 30B con contexto largo (hasta 96k tokens configurados en el ejemplo de vLLM) en hardware más modesto que el BF16, con un plugin QDQ para GPUs sin soporte nativo de MXFP4. El checkpoint se publicó el 1 de diciembre de 2026 y acumula 220 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer con MoE (nemotron_h) |
| Parámetros totales | 17.707.013.696 (según safetensors); el nombre comercial indica 30B-A3B |
| Parámetros activos | 3B (según nomenclatura A3B del nombre) |
| Longitud de contexto | Hasta 96.000 tokens en la configuración de vLLM del ejemplo |
| Tipos de cuantización | MXFP4 (expertos MoE y `lm_head`), MXFP8 (proyecciones `mixer.in_proj` y `mixer.out_proj`), BF16 (router y resto de capas) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`, `mxfp8-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina capas Mamba (SSM) con capas de atención y mezcla de expertos (MoE). El checkpoint cuantizado conserva esta estructura: los módulos `mixer.experts` y `mixer.shared_experts` (expertos MoE) y el `lm_head` se cuantizan a MXFP4 con grupo de tamaño 32 y escalado de activaciones dinámico; los módulos `mixer.in_proj` y `mixer.out_proj` (proyecciones Mamba) se cuantizan a MXFP8; y el router `mixer.gate` junto con el resto de capas permanecen en BF16.

La cuantización se realizó con AutoRound de Intel mediante la ruta *model-free* (OPT-RTN), sin necesidad de datos de calibración, lo que simplifica la reproducibilidad. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base; estos datos no aparecen en la model card. La innovación técnica destacable es la cuantización mixta por módulo (MXFP4/MXFP8/BF16) que preserva la precisión del router y de las proyecciones críticas mientras comprime agresivamente los expertos, que concentran la mayor parte de los parámetros.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de plantilla de chat y modo de razonamiento (etiquetas think, activable con `enable_thinking` y `reasoning_effort`).
- Razonamiento matemático y de sentido común (evaluado en GSM8K y MATH-500).
- Conocimiento general y académico (evaluado en MMLU).
- Tool calling / function calling: el ejemplo de vLLM habilita `--enable-auto-tool-choice` con parser `qwen3_coder`.
- Razonamiento agéntico multi-paso: evaluado en SWE-Bench Verified Mini en modo agéntico, con mejora del 130,8% respecto al BF16.
- Generación de código y resolución de tareas de ingeniería de software (SWE-Bench).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo soporta conversaciones multi-turno con contexto de hasta 96k tokens, lo que permite mantener historiales largos de cliente sin truncar y usar tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta).
- Generación de código en producción: con soporte de tool calling y parser `qwen3_coder`, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches y ejecutar tareas de refactorización guiadas por herramientas.
- Agente autónomo de resolución de incidencias: el rendimiento agéntico en SWE-Bench Verified Mini (34,00 frente a 26,00 del BF16) lo hace adecuado para agentes que navegan repositorios, ejecutan tests y proponen parches.
- Tutor o asistente educativo de matemáticas: sus resultados en GSM8K (95,98) y MATH-500 (96,60) permiten usarlo para resolver y explicar problemas paso a paso con modo de razonamiento activado.
- Despliegue en GPUs sin soporte nativo de MXFP4: mediante el plugin QDQ de Intel Neural Compressor y la variable `VLLM_QDQ=1`, se puede servir en hardware más antiguo manteniendo la compresión de pesos.
- Servicio de inferencia de alto throughput: con `--max-num-seqs 1024`, `--max-num-batched-tokens 32768`, prefix caching y KV cache en FP8, está pensado para cargas concurrentes en producción.
- Procesamiento de documentos largos: la ventana de 96k tokens permite resumir, extraer y responder preguntas sobre contratos, informes o código fuente extenso en una sola pasada.

## Benchmarks y rendimiento

| Benchmark | Muestras | BF16 | Intel (MXFP4) | Ratio |
|---|---:|---:|---:|---:|
| MMLU | 14.042 | 87,83 | 87,21 | 99,3% |
| GSM8K | 1.319 | 96,59 | 95,98 | 99,4% |
| MATH-500 | 500 | 97,40 | 96,60 | 99,2% |
| SWE-Bench Verified Mini (agéntico) | 50 | 26,00 | 34,00 | 130,8% |

Las evaluaciones se realizaron con EvalScope, temperatura 1,0, top_p 0,95, `enable_thinking=true`, `reasoning_effort=max` y `max_tokens=64000`. El autor advierte que SWE-Bench Verified Mini solo tiene 50 muestras y su puntuación varía más entre ejecuciones.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 18,7 GB en safetensors; en inferencia hay que sumar la KV cache (configurable en FP8) y la caché SSM de Mamba (FP16), por lo que se recomienda al menos 24-32 GB de VRAM para contexto moderado y más para contextos cercanos a 96k.
- GPUs recomendadas: el ejemplo de vLLM usa `--tensor-parallel-size 2`, lo que sugiere despliegue en 2 GPUs. GPUs con soporte nativo de MXFP4 (arquitecturas SM recientes) no requieren plugin; GPUs sin soporte nativo necesitan el plugin QDQ de Intel Neural Compressor.
- GPU de consumo: no se confirma compatibilidad con GPUs consumer en la información disponible; el uso de MXFP4 nativo y el tensor-parallel-size 2 apuntan a GPUs de datacenter.
- Opciones de despliegue: vLLM (con flags específicos para Mamba, MoE backend `marlin`, Mamba backend `flashinfer`, KV cache FP8 y parser de razonamiento `nemotron_v3`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MXFP4-Mixed-AutoRound (este) | 17,7B (30B-A3B nominal) | 96k (config. vLLM) | OpenMDW 1.1 | safetensors compressed-tensors | Cuantización mixta MXFP4/MXFP8/BF16 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B-A3B | No disponible | OpenMDW 1.1 | safetensors BF16 | Modelo base sin cuantizar; referencia de benchmarks |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre otros modelos comparables en la documentación proporcionada |

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas, sesgadas o dañinas; no debe usarse como única fuente de información factual.
- Riesgo de alucinación inherente a los modelos de lenguaje; se recomienda validación externa en producción.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de lo que herede del modelo base.
- La licencia OpenMDW 1.1 impone términos específicos; es necesario revisar el enlace de licencia antes de uso comercial.
- El despliegue requiere flags específicos de vLLM y, en GPUs sin MXFP4 nativo, la instalación del plugin QDQ desde la rama `main` de Intel Neural Compressor, lo que añade complejidad operativa.
- El checkpoint cuantizado no incluye datos de entrenamiento ni calibración propios; hereda las limitaciones del modelo base.
- SWE-Bench Verified Mini tiene solo 50 muestras, por lo que la mejora reportada del 130,8% debe interpretarse con cautela.
- No se dispone de información sobre latencia, throughput ni comportamiento en GPUs consumer.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MXFP4-Mixed-AutoRound
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor (plugin QDQ): https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
