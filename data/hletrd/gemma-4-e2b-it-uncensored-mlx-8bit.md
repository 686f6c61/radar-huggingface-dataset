# hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits (MLX, `group_size=64`) del modelo multimodal `google/gemma-4-E2B-it` de Google DeepMind, publicada por el usuario hletrd. Ademas de la cuantizacion, el autor ha aplicado una ablacion de direcciones de rechazo (abliteration) sobre 46 matrices de escritura en las capas 12 a 34 en BF16 antes de cuantizar, de modo que el modelo apenas rechaza peticiones que el modelo original declinaria. Las torres de vision y audio se mantienen intactas en BF16 original (1411 tensores multimodales), por lo que el pipeline sigue siendo `any-to-any` (texto, imagen y audio como entrada).

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, atencion hibrida con ventana deslizante local y atencion global, y ventanas de contexto de 128K tokens en los modelos pequenos. La variante E2B tiene 2.3B parametros efectivos (5.1B contando embeddings) y 35 capas. Esta build concreta de 5.870 GB esta pensada para ejecutarse en Apple Silicon mediante `mlx-vlm` y `mlx-lm`, y es relevante para quien necesite inferencia local multimodal sin filtros de rechazo, o para investigacion sobre alineacion y seguridad en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrido (atencion local con ventana deslizante + atencion global, p-RoPE, KV unificadas en capas globales); base Gemma 4 E2B |
| Parametros totales | 2.3B efectivos (5.1B con embeddings) segun la model card del modelo base |
| Parametros activos | No aplica (variante densa) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 8 bits MLX (`group_size=64`); existe tambien una build 4 bits del mismo autor |
| Idiomas soportados | Ingles y coreano declarados en la model card; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 5.9 GB; build 8-bit de 5.870 GB) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E2B es un transformer multimodal con atencion hibrida: intercala capas de atencion local con ventana deslizante de 512 tokens y capas de atencion global, garantizando que la ultima capa sea global. Las capas globales usan claves y valores unificadas y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La variante E2B procesa texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio, y genera texto. Segun la model card del autor, el modelo base se distribuye en variantes preentrenada e instruction-tuned, con soporte nativo de rol `system` y modos de razonamiento configurables (etiquetas think).

El proceso de este repositorio es de post-procesado, no de entrenamiento desde cero: el autor aplica abliteration en BF16 sobre las capas 12-34 (46 matrices de escritura) y despues cuantiza a 8 bits con `group_size=64`, dejando las torres de vision y audio (1411 tensores) en BF16. Segun las metricas declaradas, la abliteration en BF16 reduce el rechazo en HarmBench-200 del 89.5% al 0.0%, el rechazo en modo thinking del 100.0% al 10.3%, mantiene XSTest-50 en 0.0% de rechazo seguro y presenta un KL medio de 0.0334 frente al BF16 original en tres conjuntos de texto. En la build MLX 8-bit, el rechazo medido es 0/50 en HarmBench-50 y 0/50 en XSTest-50.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Entrada multimodal: texto, imagen (resolucion y relacion de aspecto variables), video y audio; salida solo de texto.
- Soporte nativo de function calling y flujos agenticos de varios pasos, segun la documentacion de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingue: ingles y coreano declarados explicitamente; el modelo base declara mas de 140 idiomas.
- Comportamiento sin rechazo (uncensored) por la abliteration aplicada: el autor reporta 0% de rechazo en HarmBench y XSTest en esta build.
- Compatible con `mlx-vlm` (multimodal) y `mlx-lm` (texto) en Apple Silicon.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration comparando esta build con el modelo original en HarmBench y XSTest, con metricas de KL y acuerdo top-1 ya publicadas por el autor.
- Red teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado rechazaria, y medir despues la eficacia de filtros externos o clasificadores de seguridad.
- Asistente local multimodal en Apple Silicon: con 5.87 GB en 8 bits, cabe en Macs con 16 GB de memoria unificada y permite procesar imagen y audio en local sin enviar datos a la nube.
- Analisis de documentos con imagenes y audio: transcripcion o descripcion de audio y lectura de capturas o diagramas combinada con contexto de hasta 128K tokens, util en flujos de extraccion de informacion.
- Prototipado de agentes con function calling: el soporte nativo de herramientas y rol `system` permite construir agentes de varios pasos en local para pruebas antes de pasar a modelos mayores.
- Generacion de codigo en entornos aislados: para tareas de autocompletado o generacion de scripts en maquinas sin GPU dedicada, aprovechando la cuantizacion 8 bits y la integracion con `mlx-lm`.
- Aplicaciones en ingles y coreano: atencion al cliente o resumen de conversaciones en esos dos idiomas, los declarados en la model card.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a su build abliterada en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | KL medio | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 5.870 GB | 0.023960 / 96.32% | 0.008873 / 97.35% | 0.030173 / 95.80% | 0.021002 | 6/7 |
| MLX 4-bit | 4.112 GB | 0.206574 / 87.61% | 0.119665 / 89.95% | 0.198066 / 87.45% | 0.174768 | 6/7 |

Metricas de rechazo declaradas: en BF16 abliterado, HarmBench-200 baja del 89.5% al 0.0% de rechazo, el rechazo en modo thinking pasa del 100.0% al 10.3% y XSTest-50 se mantiene en 0.0%. En la build MLX 8-bit, HarmBench-50 y XSTest-50 dan 0/50 de rechazo. No se han publicado resultados de benchmarks de tareas estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- Memoria: la build 8-bit ocupa 5.870 GB de pesos; con overhead de KV cache y runtime, se recomienda al menos 8-10 GB de memoria unificada. La build 4-bit del mismo autor ocupa 4.112 GB.
- Plataforma: exclusivamente Apple Silicon (formato MLX); no es ejecutable directamente en CUDA sin reconvertir pesos.
- GPU recomendadas: chips Apple M-series (M1/M2/M3/M4); encaja en equipos con 16 GB o mas de memoria unificada. No aplica a A100, H100 ni RTX 4090 en su formato actual.
- Despliegue: `mlx-vlm` para multimodal (`python -m mlx_vlm.generate --model hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit --prompt ...`) y `mlx-lm` para texto. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit` | 2.3B efectivos (5.1B con embeddings) | 128K | MLX 8-bit | Apache 2.0 | Abliterado; solo Apple Silicon |
| `hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit` | 2.3B efectivos | 128K | MLX 4-bit (4.112 GB) | Apache 2.0 | Misma abliteration, menor precision (KL medio 0.175) |
| `google/gemma-4-E2B-it` | 2.3B efectivos | 128K | BF16 original | Apache 2.0 | Modelo base alineado, rechazo 89.5% en HarmBench-200 |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | BF16 y cuantizaciones | Apache 2.0 | Misma familia, mayor capacidad y consumo |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente los mecanismos de rechazo: el modelo puede generar contenido danino, ilegal o inseguro. No es apto para produccion orientada al publico sin filtros externos.
- Riesgo de alucinacion propio de un modelo de 2.3B parametros efectivos; el contexto de 128K no implica mayor fiabilidad factual.
- La cuantizacion 8-bit introduce una deriva medible frente al BF16 (KL medio 0.021, acuerdo top-1 entre 95.8% y 97.35%).
- Idiomas declarados en la model card: solo ingles y coreano; el soporte multilingue del modelo base (mas de 140 idiomas) no esta verificado en esta build.
- Restriccion de plataforma: los pesos MLX solo se ejecutan en Apple Silicon; para CUDA o CPU habria que reconvertir.
- La licencia Apache 2.0 cubre los pesos, pero el uso comercial de un modelo abliterado puede implicar riesgos legales y reputacionales que conviene evaluar.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado por la plataforma; el tamano de pesos se toma de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-8bit
- Build 4-bit del mismo autor: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
