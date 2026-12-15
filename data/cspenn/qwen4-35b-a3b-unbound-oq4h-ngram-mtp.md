# cspenn/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp es una cuantización mixta del modelo Qwen4-35B-A3B realizada por el usuario cspenn mediante la herramienta oQ (oMLX v0.8.6rc2), un método de cuantización de precisión mixta orientado a Apple Silicon. El checkpoint combina capas en formato trellis (4, 5 y 6 bits), capas affine (4, 6 y 8 bits) y una parte importante de pesos en BF16, con una media efectiva de 4,932 bits por peso excluyendo la tabla de embeddings N-gram, o 8,921 bits por peso para el checkpoint completo.

El modelo base es un MoE de Qwen con 35.038B parámetros lógicos en el modelo de lenguaje, 20.480B en una tabla de embeddings N-gram, 0.447B en un módulo de visión y 0.859B en una cabeza MTP (multi-token prediction), lo que da un total de 56.823B parámetros lógicos y 63,365 GB de almacenamiento. La inclusión de la tabla N-gram y de la cabeza MTP, junto con el sufijo "Unbound" y "ngram-mtp", sugiere una variante orientada a decodificación especulativa y predicción multi-token, aunque el autor no publica documentación técnica al respecto.

Es relevante porque muestra el estado del arte de la cuantización mixta con trellis para modelos MoE grandes en hardware Apple, con un reparto de bits muy granular por tipo de tensor. Sin embargo, la información disponible es escasa: no hay licencia, idiomas, pipeline ni benchmarks declarados, y el repositorio tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (tag `qwen4_moe`); incluye módulo de visión, cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 56.823B lógicos en el checkpoint (35.038B LM + 20.480B N-gram + 0.447B visión + 0.859B MTP); parámetros activos del MoE: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: trellis 4/5/6 bits con row scale, affine 4/6/8 bits (grupo 64 y 128), BF16, I64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (librería `mlx`); 63,4 GB en repositorio |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de un modelo MoE de la familia Qwen4 con 35.038B parámetros lógicos en el modelo de lenguaje. El autor no documenta la arquitectura interna del modelo base (número de expertos, dimensión de atención, mecanismos de atención), por lo que no es posible detallar más allá de la etiqueta `qwen4_moe`. El checkpoint añade tres componentes diferenciados: una tabla de embeddings N-gram de 20.480B parámetros, un módulo de visión de 0.447B y una cabeza MTP de 0.859B, coherentes con un esquema de decodificación especulativa o predicción multi-token.

La cuantización se realizó con oQ de oMLX v0.8.6rc2 y aplica una distribución de bits muy heterogénea: 13.690B pesos en trellis 4-bit (4,03 bits/peso efectivos), 18.522B en trellis 5-bit (5,03), 1.439B en trellis 6-bit (6,02), 0.805B en affine 4-bit grupo 64 (4,50), 0.509B en affine 6-bit grupo 64 (6,50), 0.905B en affine 8-bit grupo 64 (8,50) y 20.950B en BF16 (16,00 bits/peso). La tabla N-gram concentra 40,961 GB de los 63,365 GB totales, lo que explica que la media de bits por peso del checkpoint completo (8,921) sea muy superior a la del modelo de lenguaje (4,932). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas del modelo base Qwen4-35B-A3B, no documentadas en el checkpoint.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0.447B parámetros, lo que indica soporte multimodal de imagen, aunque no se detallan tareas concretas.
- Predicción multi-token: la cabeza MTP de 0.859B parámetros sugiere soporte para decodificación especulativa o generación acelerada.
- Modelado N-gram: la tabla de 20.480B parámetros apunta a un mecanismo de memoria o recuperación N-gram, sin documentación de uso.
- Tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX safetensors y la cuantización mixta con trellis están diseñados para ejecutarse en chips Apple (M-series) mediante el framework MLX, lo que permite desplegar un MoE de 35B en un Mac con memoria unificada amplia sin GPU dedicada.
- Investigación en cuantización: el reparto de bits por tipo de tensor (trellis 4/5/6, affine 4/6/8, BF16) sirve como caso de estudio para evaluar el impacto de la precisión mixta en la calidad de modelos MoE.
- Evaluación de decodificación especulativa: la cabeza MTP incluida permite experimentar con predicción multi-token y medir aceleraciones de generación frente a decodificación autoregresiva estándar.
- Prototipado multimodal: el módulo de visión de 0.447B permite probar tareas de imagen-texto en local, siempre que se valide la calidad del módulo cuantizado.
- Benchmarking de cuantización oQ/oMLX: útil para comparar la media de 4,932 bits/peso del LM frente a cuantizaciones uniformes de 4 o 5 bits en términos de perplejidad y latencia.
- Despliegue experimental en pipelines de investigación: al no haber licencia declarada ni benchmarks, su uso en producción comercial no está recomendado; es adecuado para entornos de laboratorio y validación interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 63,365 GB en disco (59,013 GiB); en inferencia se necesita al menos esa cantidad de memoria más el overhead de activaciones y caché KV, por lo que se requiere un equipo con 64 GB o más de memoria unificada.
- GPU recomendadas: no hay datos específicos; el formato MLX está orientado a Apple Silicon (M-series con memoria unificada de 64 GB o superior). No se documenta compatibilidad con GPU NVIDIA.
- Cabe en consumer GPU: no hay información que confirme que quepa en GPUs de consumo (RTX 4090 de 24 GB no es suficiente para 59 GiB de pesos); en Apple Silicon, modelos con 64 GB o más podrían ejecutarlo.
- Opciones de despliegue: MLX (librería declarada); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este checkpoint con alternativas concretas (no hay benchmarks, licencia ni especificaciones del modelo base). Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin benchmarks: no hay evidencia publicada de la calidad del modelo tras la cuantización mixta; la pérdida de precisión en capas trellis 4-bit y affine 4-bit no está medida.
- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-15), lo que sugiere un checkpoint recién publicado y no validado por la comunidad.
- Alcance de parámetros sin verificar: el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos o VRAM a partir de él.
- Componentes no documentados: la tabla N-gram (20.480B parámetros, 38,148 GiB) y la cabeza MTP no tienen documentación de uso, entrenamiento ni impacto en calidad.
- Dependencia de MLX: el formato está atado al ecosistema Apple; no hay pesos GGUF ni safetensors estándar para otras plataformas.
- Riesgo de alucinación y sesgos: no disponible, al no haber documentación del modelo base ni evaluaciones.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cspenn/Qwen4-35B-A3B-Unbound-oQ4h-ngram-mtp
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
