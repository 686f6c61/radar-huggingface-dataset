# FINAL-Bench/VKORE-46M-NPU

## Resumen

VKORE-46M-NPU es un modelo de lenguaje de 45,8 millones de parámetros desarrollado por FINAL-Bench, presentado como la primera prueba pública de un modelo preentrenado desde cero íntegramente en una NPU diseñada solo para inferencia. El entrenamiento se ejecutó sobre 32 chips Rebellions ATOM-Max (una NPU de primera generación lanzada en 2025), realizando forward y backward en el propio chip, sin pesos preentrenados y con inicialización aleatoria. El objetivo del proyecto es refutar la suposición extendida de que una NPU de inferencia no puede ejecutar retropropagación ni, por tanto, entrenar.

Arquitectónicamente es un transformer decoder-only convencional con RoPE, RMSNorm, SwiGLU y GQA (8 cabezas de atención, 2 de clave/valor), 12 capas y anchura oculta de 512. Usa tokenización a nivel de carácter (vocabulario de 256, un token por valor de byte) y una longitud de contexto de 256 tokens. Se entrenó sobre el dataset público TinyStories, con unas 22,5 millones de tokens, alcanzando una pérdida de validación de 0,70.

Su relevancia no reside en la calidad del modelo en sí, sino en la demostración de viabilidad: el rendimiento medido (unos 260K tok/s en 32 NPUs) es comparable al de dos GPU B200 (unos 275K tok/s) con la misma inicialización, datos y schedule de learning rate. La técnica que permite la retropropagación en una NPU de inferencia está patentada y se detallará en un artículo futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, RMSNorm, SwiGLU, GQA) |
| Parametros totales | 45.756.928 (45,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo es de 46M, cabe en cualquier formato) |
| Idiomas soportados | ingles (entrenado), coreano (declarado en la model card, sin evidencia de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `tiny_ckpt.pt` |
| Capas | 12 |
| Anchura oculta | 512 |
| Cabezas de atencion | 8 (2 KV) |
| Vocabulario | 256 (nivel de caracter/byte) |
| Dataset de entrenamiento | roneneldan/TinyStories (split de validacion TinyStoriesV2-GPT4) |
| Tokens de entrenamiento | aprox. 22,5 millones (5.493 bloques a contexto 256) |
| Perdida final (train) | 5,65 a 0,42 (cross entropy) |
| Perdida held-out | 0,70 (validacion TinyStories v1) |
| Hardware de entrenamiento | 32 x Rebellions ATOM-Max NPU |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de 12 capas con anchura 512, sin innovaciones arquitectónicas propias: emplea RoPE para posiciones, RMSNorm para normalización, SwiGLU como activación en la MLP y atención con query grouping (GQA) de 8 cabezas con 2 de clave/valor. La peculiaridad está en la tokenización: nivel de carácter puro, con vocabulario de 256 correspondiente a los valores de byte, de modo que no se necesita fichero de tokenizer y el id de token es directamente el byte del texto UTF-8.

El entrenamiento se realizó desde cero (sin pesos preentrenados) sobre el dataset público TinyStories, concretamente sobre el split de validación de TinyStoriesV2-GPT4, sin preprocesado adicional, lo que permite reproducibilidad total. Se procesaron unos 22,5 millones de tokens en 5.493 bloques de contexto 256. La pérdida de entrenamiento bajó de 5,65 a 0,42 y la pérdida held-out quedó en 0,70. El aspecto técnico central —ejecutar retropropagación en una NPU de solo inferencia— está bajo solicitud de patente y no se detalla en la model card; se anuncia una publicación posterior. Como validación numérica, los gradientes calculados en la NPU coinciden con una referencia de autograd de PyTorch con un coseno por capa de 0,99986 de media (mínimo 0,99972) y un error relativo máximo de 8,96e-7.

## Capacidades

- Generación de texto narrativo simple en inglés, limitado al dominio de TinyStories (cuentos infantiles).
- Modelado de lenguaje causal a nivel de byte, sin dependencia de tokenizer externo.
- Reproducción de entrenamiento: el checkpoint original (`tiny_ckpt.pt`) y el dataset público permiten replicar el pipeline.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- Capacidad multilingüe prácticamente nula: aunque la model card declara inglés y coreano, el entrenamiento se hizo solo con TinyStories en inglés.
- No tiene modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Investigación sobre entrenamiento en aceleradores alternativos: sirve como referencia reproducible para estudiar la viabilidad de retropropagación en NPUs de inferencia, con datos y checkpoints públicos.
- Validación de fidelidad numérica de kernels: los gradientes por capa y el error relativo reportados permiten usar el modelo como banco de pruebas para comparar implementaciones de backward entre NPU y GPU.
- Docencia y divulgación de LLMs: con 46M de parámetros y tokenización por byte, es un ejemplo mínimo y autocontenido para explicar el ciclo completo de preentrenamiento de un transformer.
- Pruebas de pipelines de despliegue en edge: su tamaño reducido permite integrarlo en entornos con `transformers`, TGI o endpoints compatibles para validar infraestructura antes de escalar a modelos mayores.
- Generación de cuentos sintéticos controlados: puede producir narrativas cortas y simples en inglés útiles para aumentar datasets de dominios infantiles o para pruebas de generación con decodificación greedy.
- Benchmarking de eficiencia energética: al entrenarse en NPU de bajo consumo, el modelo sirve como caso de estudio para comparar coste, vatios y throughput frente a configuraciones con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de entrenamiento e inferencia:

| Metrica | VKORE-46M-NPU (32 NPU) | Referencia B200 (2 GPU) |
|---|---|---|
| Throughput de entrenamiento | aprox. 260K tok/s | aprox. 275K tok/s |
| Perdida final de entrenamiento | 0,42 | no disponible |
| Perdida held-out | 0,70 | no disponible |
| Coseno de gradiente por capa (vs autograd) | 0,99986 de media (min 0,99972) | referencia |
| Error relativo maximo de gradiente | 8,96e-7 | referencia |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 183 MB de pesos) y menos de 100 MB en fp16; el repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, incluso iGPU) y en CPU.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput de inferencia: no disponibles. El throughput reportado (260K tok/s) corresponde al entrenamiento en 32 NPUs, no a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VKORE-46M-NPU | 45,8M | 256 | Desde cero en NPU (TinyStories) | Apache 2.0 | Hugging Face |
| TinyStories-1M (roneneldan) | aprox. 1M | 512 | GPU, TinyStories | MIT | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | GPU, 3T tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | GPU, corpus web | Apache 2.0 | Hugging Face |

La comparación relevante no es de calidad lingüística (VKORE está limitado a cuentos simples en inglés) sino de propósito: es el único de la lista entrenado íntegramente en NPU de inferencia. Frente a TinyLlama o SmolLM carece de capacidades generales; frente a TinyStories-1M comparte dominio pero con mayor tamaño y contexto menor.

## Limitaciones y advertencias

- Modelo de prueba de concepto: su competencia lingüística se limita a cuentos infantiles simples en inglés; no es apto para tareas generales.
- Contexto muy corto (256 tokens) que restringe conversaciones multi-turno y documentos largos.
- Tokenización por byte: genera secuencias más largas para el mismo texto y no aprovecha subpalabras, lo que penaliza eficiencia y calidad.
- Riesgo alto de alucinación y de incoherencia fuera del dominio de TinyStories.
- Aunque declara coreano, no hay evidencia de datos de entrenamiento en coreano; el soporte real es dudoso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad para producción.
- La técnica de entrenamiento en NPU está patentada y no documentada; la reproducibilidad del método (no del dataset) queda pendiente de la publicación anunciada.
- El rendimiento comparado con B200 usa distinta sincronización entre ambas ejecuciones, según reconoce la propia model card, por lo que la comparación de throughput no es estrictamente equivalente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/VKORE-46M-NPU
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Perfil del autor: https://huggingface.co/FINAL-Bench
