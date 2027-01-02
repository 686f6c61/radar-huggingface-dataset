# IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF

## Resumen
Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF es una cuantización GGUF del modelo multimodal Agnes-3.1-Pro, publicada por IsValorum como parte de la serie APEX. El modelo base es Agnes-AI/Agnes-3.1-Pro, un modelo de tipo MoE con soporte image-text-to-text (pipeline que indica entrada de imagen y texto). La variante PicoPlus ocupa 49,20 GiB según la model card, lo que la sitúa como la propuesta más compacta de la familia VAL-APEX.

El valor del repositorio está en ofrecer una versión cuantizada lista para llama.cpp y despliegue local, con mapa tensorial auditado y cuantizaciones selectivas por capa. La model card menciona componentes como PLE, n-gram, mmproj (proyección multimodal) y cuantizaciones Q4_K, Q6_K y Q8_0 aplicadas hospitalariamente. La licencia Apache 2.0 facilita uso comercial y derivados.

Sin embargo, la información pública es escasa: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no se detallan parámetros totales, contexto ni benchmarks. Esta ficha refleja únicamente los datos disponibles y marca explícitamente lo desconocido.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) según tags; detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (modelo etiquetado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF cuantizado con Q4_K, Q6_K, Q8_0 por capa (según tabla de mapa tensorial); imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |

## Arquitectura y entrenamiento
La model card etiqueta el modelo como MoE (mixture of experts) y multimodal con pipeline image-text-to-text, e incluye un mmproj para la torre visual. También aparecen referencias a PLE (probablemente positional/embedding layer embeddings) y a "ngram", aunque no se detalla su función técnica. La cuantización se realizó por tensores: `output.weight` en Q6_K, `token_embd.weight` en Q4_K y proyecciones de atención (`attn_k.weight`) en Q8_0, con el resto de capas cuantizadas según la tabla completa (no accesible en el extracto).

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, aplicaciones de RLHF/DPO o innovaciones de decodificación especulativa.

## Capacidades
- Generación de texto multimodal (image-text-to-text): entrada conjunta de imágenes y texto según el pipeline.
- Razonamiento y codificación: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible en la model card; las referencias a agentes corresponden a la aplicación V-Agent que puede ejecutar el modelo.
- Capacidades multilingües: no disponibles.
- Capacidad destacada: cuantización por capas con precisión selectiva (Q6_K/Q8_0 en tensores críticos) orientada a preservar calidad en llama.cpp.

## Casos de uso
- Inferencia local multimodal en GPU de gama alta: el modelo puede ejecutarse mediante llama.cpp con mmproj para tareas de imagen-texto en estaciones de trabajo con 48–80 GB de VRAM.
- Prototipado de asistentes con visión en entorno de desarrollo: usar el GGUF con llama.cpp o V-Agent para iterar sobre prompts y comparar cuantizaciones (PicoPlus, MicroPlus, NanoPlus, MiniPlus).
- Evaluación comparativa de cuantizaciones: el repositorio incluye variantes con distintos niveles de compresión y permite medir pérdida de calidad en tareas image-text-to-text.
- Investigación académica en modelos MoE multimodales: el mapa tensorial auditado permite estudiar el impacto de la cuantización selectiva.
- Despliegue offline con privacidad: V-Agent permite ejecución local sin telemetría ni cuenta de usuario, útil en entornos con restricciones de datos.
- Generación aumentada con imágenes en pipelines internos: cuando la licencia Apache 2.0 permite integrar el modelo en productos sin redistribuir pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: aproximadamente 49,20 GiB según el tamaño de la variante PicoPlus; se requiere cabida adicional para KV cache y el proyector multimodal (mmproj).
- GPU recomendadas: A100 80 GB, H100, RTX 6000 Ada 48 GB (al límite), A6000 48 GB con cuidado; para las variantes mayores (MiniPlus 64,48 GiB) se necesitan GPUs de 80 GB o particiones multi-GPU.
- ¿Cabe en consumer GPU? No en GPUs de 24 GB como RTX 4090; sí es posible ejecución parcial con offload a CPU, aunque con penalización de latencia.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU), motores Strata/PolyStrata y Strata Rust, Project Maya (opcional) y la aplicación V-Agent; vLLM, TGI y Ollama no están confirmados en la documentación disponible.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 278,8 GB (incluye múltiples variantes de cuantización del mismo modelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3 | no disponible | no disponible | Apache 2.0 | GGUF en HF | Repo 49,20 GiB; parte de familia VAL-APEX |
| Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3 | no disponible | no disponible | Apache 2.0 | GGUF en HF | 51,77 GiB |
| Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3 | no disponible | no disponible | Apache 2.0 | GGUF en HF | 55,77 GiB |
| Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3 | no disponible | no disponible | Apache 2.0 | GGUF en HF | 64,48 GiB |
| Agnes-3.1-Pro (BF16 upstream) | no disponible | no disponible | no disponible | Safetensors en HF | ~321,0 GiB |

No hay información suficiente para comparar con modelos de otros autores (Qwen, Llama, Gemma) con fiabilidad.

## Limitaciones y advertencias
- No hay benchmarks ni evaluaciones de calidad publicadas; el rendimiento real de la cuantización frente al BF16 upstream es desconocido.
- El modelo etiqueta "abliterated" en variantes hermanas; esta PicoPlus figura como versión Base, pero no se detalla si el base ha sido modificado.
- Riesgo de alucinación inherente a modelos de lenguaje: no evaluado.
- Idiomas soportados no declarados: no se puede asumir castellano de calidad.
- Licencia Apache 2.0: favorable para uso comercial, pero el modelo base upstream tiene licencia "no disponible" en la información; conviene verificar con Agnes-AI.
- La model card incluye llamadas a donaciones y promoción de la aplicación V-Agent; parte del contenido puede ser comercial y no técnico.
- Repositorio sin descargas ni likes en el momento de la consulta: sin validación comunitaria.
- Tamaño de 49,20 GiB excluye el uso en GPUs de consumo de 24 GB sin offload.

## Enlaces
- Hugging Face: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Variante MicroPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MicroPlus-V3-GGUF
- Variante NanoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-NanoPlus-V3-GGUF
- Variante MiniPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-MiniPlus-V3-GGUF
- Variante Abliterada PicoPlus: https://huggingface.co/IsValorum/Agnes-3.1-Pro-VAL-APEX-PicoPlus-V3-Abliterated-GGUF
- BF16 Abliterated: https://huggingface.co/IsValorum/Agnes-3.1-Pro-Abliterated-BF16-GGUF
- Aplicación V-Agent: https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Documentación de arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Ko-fi del autor: https://ko-fi.com/isvalorum
