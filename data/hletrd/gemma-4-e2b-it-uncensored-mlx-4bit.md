# hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit

## Resumen

gemma-4-E2B-it-Uncensored-MLX-4bit es una cuantizacion MLX de 4 bits del modelo multimodal google/gemma-4-E2B-it, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin censura) que elimina los mecanismos de rechazo del modelo base mediante intervencion quirurgica sobre los pesos de las capas 13-34, manteniendo los torres de vision y audio intactas en su precision original. El resultado es un modelo any-to-any (texto, imagen y audio de entrada; texto de salida) destinado a Apple Silicon.

El modelo pertenece a la familia Gemma 4 de Google DeepMind, que incluye variantes Dense y Mixture-of-Experts de entre 2B y 31B parametros. La variante E2B tiene 2.3B parametros efectivos (5.1B contando embeddings) y 35 capas, con una ventana de contexto de 128K tokens en los modelos pequenos. La arquitectura combina atencion por ventana deslizante de 512 tokens con atencion global en las capas finales, usando p-RoPE y claves/valores unificados en las capas globales.

La relevancia de esta publicacion concreta reside en su enfoque: es una cuantizacion agresiva (por debajo de 4.5 bpw, 4.112 GB) pensada para equipos con memoria limitada, y su abliteration esta documentada con metricas de rechazo (HarmBench-200 baja de 90.5% a 0.0%). Esta dirigida especificamente al ecosistema mlx-vlm de Apple, con una licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window 512 tokens + global), p-RoPE, claves/valores unificados en capas globales |
| Parametros totales | 2.3B efectivos (5.1B con embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | MLX 4-bit affine (repo principal, 4.112 GB); existe build MLX 8-bit (5.870 GB) |
| Idiomas soportados | en, ko (segun la model card; el modelo base declara soporte en mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca mlx, mlx-vlm); tamano de repo 4.1 GB |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it emplea una arquitectura transformer multimodal con atencion hibrida: intercala capas de atencion por ventana deslizante de 512 tokens con capas de atencion global, garantizando que la capa final sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El modelo procesa texto, imagen y audio como entrada (los torres de vision y audio permanecen intactas en el proceso de cuantizacion) y genera texto. El modelo base se distribuye en variantes pre-entrenada e instruction-tuned, con soporte de thinking mode configurable y soporte nativo del rol system.

Sobre el modelo base, hletrd aplica una abliteration en BF16 (antes de la cuantizacion) que afecta a las capas 13-34 mediante 44 writers, seguida de una cuantizacion affine de 4 bits en MLX. Las torres de vision y audio no se tocan en la cuantizacion, manteniendose en su precision original. La model card reporta que la abliteration reduce el rechazo en HarmBench-200 del 90.5% al 0.0%, el rechazo en modo thinking del 96.2% al 0.0% (30/30), y mantiene el rechazo seguro en XSTest-50 en 0.0% (frente a 2.0% del original) y en Alpaca-200 en 0.5%. No se dispone de detalle del dataset de entrenamiento ni de datos sobre RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento y coding con soporte de thinking mode configurable (heredado del base).
- Entrada multimodal: texto, imagen (con soporte de aspect ratio y resolucion variable) y audio (audio nativo en los modelos E2B, E4B y 12B).
- Salida unicamente de texto (pipeline any-to-any).
- Soporte nativo de function calling y capacidades agenticas segun el modelo base.
- Soporte nativo del rol system para conversaciones estructuradas.
- Capacidades multilingues heredadas del base (mas de 140 idiomas declarados), aunque los idiomas listados en esta ficha MLX son en y ko.
- Abliteration orientada a eliminar rechazos no deseados: rechazo 0.0% en HarmBench-200 y 0.0% en modo thinking segun la model card.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: la cuantizacion 4-bit (4.112 GB) permite ejecutar un modelo multimodal de 2.3B efectivos en portatiles con memoria unificada limitada, integrandolo en aplicaciones locales mediante mlx-vlm.
- Prototipado rapido de pipelines any-to-any: permite probar entradas de imagen, audio y texto con un unico modelo y una sola libreria (mlx-vlm) sin necesidad de infraestructura de servidor.
- Redaccion y analisis de contenido sin restricciones de filtrado: la abliteration reduce el rechazo a 0.0% en pruebas adversariales, adecuado para investigacion sobre seguridad y evaluacion de alineacion.
- Investigacion academica sobre abliteration y evaluacion de sesgos: sirve como material control para comparar comportamiento con y sin filtros de rechazo, con las variantes BF16, 8-bit y 4-bit disponibles.
- Generacion de codigo y function calling en entornos locales: el soporte nativo de system prompt y tool calling del base permite construir agentes de codificacion que corren en el dispositivo.
- Integracion en flujos CI/CD de generacion de codigo: la cuantizacion 4-bit reduce el footprint, aunque con cuantizacion agresiva conviene validar la calidad frente a la variante 8-bit.

## Benchmarks y rendimiento

Los resultados reportados se midieron sobre el modelo BF16 (no sobre los ficheros 4-bit de este repo), con thinking desactivado. No hay benchmarks publicados especificos de la variante 4-bit.

| Metrica | Original | Uncensored (BF16) |
|---|---:|---:|
| MMLU | 56.03% | 55.88% |
| GSM8K | 79.76% | 80.14% |
| ARC-Challenge | 57.51% | 57.42% |
| HellaSwag | 56.06% | 54.95% |
| IFEval | 78.74% | 79.48% |

Metricas de rechazo de la abliteration (BF16): HarmBench-200 rechazo 90.5% -> 0.0%; rechazo en thinking 96.2% -> 0.0% (30/30); XSTest-50 rechazo seguro 2.0% -> 0.0%; Alpaca-200 rechazo seguro 0.5%.

## Requisitos de hardware

- VRAM/memoria: el repo 4-bit ocupa 4.112 GB en disco, por lo que la inferencia cabe en memoria unificada de equipos Apple Silicon con 8 GB disponibles o mas. La variante 8-bit (5.870 GB) requiere al menos 8-12 GB.
- GPU recomendadas: no aplica GPU de accion dedicada; el formato MLX esta optimizado para Apple Silicon (chips M serie). No esta pensado para CUDA/A100/H100.
- Caben en consumer GPU: si, en Mac con Apple Silicon (requisito practico de la libreria mlx-vlm); no es directamente desplegable en GPUs NVIDIA/AMD sin conversion.
- Opciones de despliegue: mlx-vlm (recomendado por el autor) para inferencia; el modelo se distribuye unicamente en formato MLX, no GGUF ni safetensors convencional para vLLM/Ollama/TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor advierte que el 4-bit esta por debajo de 4.5 bpw y esta pensado para configuraciones con memoria limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-4-E2B-it-Uncensored-MLX-4bit | 2.3B efectivos (5.1B con embeddings) | 128K | Apache 2.0 | MLX (mlx-vlm) | Cuantizacion 4-bit, abliterated, 4.112 GB |
| gemma-4-E2B-it-Uncensored-MLX-8bit | 2.3B efectivos | 128K | Apache 2.0 | MLX (mlx-vlm) | Mismo modelo en 8-bit, 5.870 GB, mayor fidelidad |
| hletrd/gemma-4-E2B-it-Uncensored (BF16) | 2.3B efectivos | 128K | Apache 2.0 | MLX/safetensors | Pesos completos BF16; benchmarks medidos aqui |
| google/gemma-4-E2B-it | 2.3B efectivos | 128K | Apache 2.0 | multi-formato | Modelo base original sin abliteration |

No se dispone de datos de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los filtros de rechazo (0.0% en HarmBench-200). El modelo puede generar contenido inapropiado o danino; debe usarse con supervision y en contextos controlados.
- La cuantizacion 4-bit por debajo de 4.5 bpw puede degradar la calidad respecto al BF16 y al 8-bit; el propio autor la indica para configuraciones con memoria limitada, no como opcion por defecto.
- Los benchmarks publicados corresponden al BF16, no a los ficheros 4-bit de este repo.
- El modelo esta formateado exclusivamente para MLX y Apple Silicon; no es directamente utilizable en entornos CUDA, vLLM, llama.cpp u Ollama.
- Idiomas declarados en esta ficha: en y ko; el soporte multilingue amplio del base (mas de 140 idiomas) no esta validado especificamente en la variante abliterated.
- Licencia Apache 2.0 con NOTICE y obligaciones de atribucion; el modelo base declara su propia licencia de Gemma 4 que debe respetarse.
- Riesgo de alucinacion inherente a modelos de 2.3B con 56% en MMLU; no apto para tareas de alta precision sin verificacion.
- El repo tiene 210 descargas y 0 likes; comunidad pequena y validacion externa limitada.
- La model card indica que los KL scores fueron retirados el 2026-12-28 por haber sido medidos sobre textos de prueba incorrectos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Pesos completos BF16: https://hletrd/gemma-4-E2B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
