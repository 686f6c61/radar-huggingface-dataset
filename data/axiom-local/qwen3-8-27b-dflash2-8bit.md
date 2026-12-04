# axiom-local/Qwen3.8-27B-DFlash2-8bit

## Resumen

Qwen3.8-27B-DFlash2-8bit es una exportación cuantizada a 8 bits en formato MLX del modelo incoai/Qwen3.8-27B-DFlash2, un modelo de decodificación especulativa (draft model) construido sobre la familia Qwen3. Lo publica el usuario axiom-local (Axiom) con el objetivo de acelerar la inferencia en Apple Silicon mediante decodificación especulativa, actuando como modelo borrador que propone tokens verificados por un modelo objetivo mayor.

El modelo no es un LLM autónomo de propósito general: es un componente de un pipeline especulativo. Se combina con un modelo objetivo Qwen3.8-27B cuantizado a Q4 (17,03 GiB de pesos activos combinados) y, según los benchmarks del autor, multiplica el throughput entre 1,16x y 2,06x según la carga de trabajo. La cuantización a 8 bits reduce el peso de 3,85 GB (BF16) a 2,23 GB, sin picos de memoria adicionales en tiempo de carga.

La relevancia actual está en la optimización de inferencia local en hardware Apple: permite obtener velocidades de 29-37 tok/s en un M1 Max de 32 GiB con un modelo de 27B de parámetros, algo que sin decodificación especulativa se queda en torno a 13-18 tok/s. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 con módulo de decodificación especulativa DFlash2 (feature fusion, candidate selector) |
| Parametros totales | 1.924.404.480 (~1,92 mil millones, según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks mencionan pruebas con 21K tokens) |
| Tipos de cuantizacion | 8-bit affine, group_size 64 (solo capas Linear); normas, proyecciones conv y codebooks en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2,2 GB de repo |

## Arquitectura y entrenamiento

El modelo base es incoai/Qwen3.8-27B-DFlash2, un draft model de decodificación especulativa derivado de Qwen3. La arquitectura incluye 36 capas transformer con proyecciones lineales, además de un módulo de fusión de características (`fc`), un `candidate_selector` con `hidden_projection` y codebooks de selección. Las capas `layers.0..4.{attention,mlp}_conv.kernel_projection` (11 proyecciones lineales estrechas) se preservan en BF16 por su sensibilidad numérica. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La receta de cuantización aplica 8-bit affine con group_size 64 a las 36 capas transformer y de fusión, manteniendo en BF16 todas las normas, la proyección oculta del selector de candidatos, las proyecciones conv de las cinco primeras capas y los codebooks. El resultado son 2,074 GiB (2,23 GB) frente a los 3,85 GB del BF16 original, una reducción de 1,62 GB en descarga y sin pico de memoria en tiempo de carga. La innovación principal es la decodificación especulativa DFlash2 con block_size 8, que propone bloques de tokens candidatos verificados por el modelo objetivo.

## Capacidades

- Generación de texto como modelo borrador en pipelines de decodificación especulativa.
- Aceleración de tool calling (function calling) con el modelo objetivo: 2,06x de speedup en modo thinking desactivado.
- Aceleración de generación de código en modo thinking activado: 1,92x.
- Aceleración de prosa en modo thinking activado: 1,65x.
- Aceleración en contexto largo (21K tokens): 1,16x en caliente.
- Soporte de modo thinking (etiquetas think) heredado del modelo base Qwen3.
- Capacidades multilingües: no disponible.
- No es un modelo autónomo: requiere un modelo objetivo Qwen3.8-27B para la verificación de tokens.

## Casos de uso

- Aceleración de asistentes de código en local sobre Apple Silicon: combinado con el objetivo Qwen3.8-27B Q4, permite generar código a 34,35 tok/s en un M1 Max de 32 GiB, adecuado para autocompletado e iteración rápida en IDE sin depender de la nube.
- Tool calling en agentes locales: con thinking desactivado alcanza 36,80 tok/s, lo que reduce la latencia de llamadas a funciones en pipelines de agentes que encadenan múltiples pasos.
- Generación de prosa y documentación técnica: 29,57 tok/s en modo thinking, suficiente para redacción asistida interactiva en máquinas de consumo Apple.
- Procesamiento de contexto largo: mantiene 15,11 tok/s con 21K tokens de contexto, útil para resumir documentos extensos o analizar repositorios completos en local.
- Despliegue en portátiles y equipos de sobremesa con memoria unificada: el peso de 2,23 GB más el objetivo Q4 (17,03 GiB combinados) cabe en configuraciones de 32 GiB, sin necesidad de GPU dedicada.
- Prototipado e investigación en decodificación especulativa: sirve como referencia reproducible para medir el impacto de DFlash2 con distintas cargas y longitudes de contexto.
- Inferencia con requisitos de privacidad: al ejecutarse íntegramente en local con MLX, los datos no salen del dispositivo, apto para entornos con restricciones de confidencialidad.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M1 Max de 32 GiB, KV en Q8, temp=0,4, topP=0,9, block_size=8, emparejado con qwen38-27b Q4 (17,03 GiB de pesos activos combinados, 17,07 GiB de pico de carga):

| Carga de trabajo | MLX sin DFlash2 | Con DFlash2 Q8 | Speedup |
|---|---:|---:|---:|
| Tool call (thinking=off) | 17,88 tok/s | 36,80 tok/s | 2,06x |
| Código (thinking=on) | 17,93 tok/s | 34,35 tok/s | 1,92x |
| Prosa (thinking=on) | 17,94 tok/s | 29,57 tok/s | 1,65x |
| Contexto largo 21K (thinking=off) | 13,00 tok/s | 15,11 tok/s (caliente) | 1,16x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada para el draft model: 2,23 GB en 8-bit (frente a 3,85 GB en BF16).
- Memoria combinada con el objetivo Q4: 17,03 GiB de pesos activos, 17,07 GiB de pico de carga.
- Hardware validado: Apple M1 Max de 32 GiB (memoria unificada).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está orientado a Apple Silicon.
- Cabe en equipos Apple con 32 GiB o más de memoria unificada; en configuraciones menores no se garantiza el margen para el modelo objetivo.
- Despliegue: librería MLX (mlx-lm); no compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Throughput medido: 29,57-36,80 tok/s según carga; 15,11 tok/s en contexto de 21K tokens.
- Pico de memoria adicional en contexto largo: +30 MiB sobre el modelo objetivo solo.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| axiom-local/Qwen3.8-27B-DFlash2-8bit | ~1,92 mil millones | MLX safetensors 8-bit | no disponible | Apache-2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 (BF16) | no disponible | safetensors BF16 | no disponible | Apache-2.0 | Hugging Face |
| qwen38-27b Q4 (objetivo emparejado) | ~27 mil millones (nominal) | MLX Q4 | no disponible | no disponible | mencionado en la model card |

No se dispone de datos de rendimiento de los modelos comparables para establecer una comparación cuantitativa más allá de los speedups relativos publicados.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo objetivo compatible (Qwen3.8-27B) para funcionar; no puede usarse solo para generación.
- Los benchmarks proceden únicamente del autor y de una sola máquina (M1 Max 32 GiB); no hay validación independiente.
- El rendimiento en contexto largo es modesto (1,16x), por lo que la ventaja se reduce en cargas con ventanas muy amplias.
- Solo funciona en el ecosistema MLX/Apple Silicon; no hay soporte para CUDA, ROCm ni CPU genérica.
- Riesgo de alucinación: no disponible en la información proporcionada, aunque al ser un draft model la verificación la realiza el objetivo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; la cobertura multilingüe no está documentada.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribución al modelo base incoai/Qwen3.8-27B-DFlash2.
- El número de parámetros del repo (~1,92 mil millones) no coincide con el "27B" del nombre; el nombre hace referencia al modelo objetivo, no al tamaño del draft model.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/axiom-local/Qwen3.8-27B-DFlash2-8bit
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Sitio del autor: https://axiom-local.com
- Commit upstream fijado: 015e795645c74b1a0eeef3b570031fb62e769bc5
