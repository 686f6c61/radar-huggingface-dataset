# AmSach/Qwen4-35B-A3B-MAPLE-GGUF

## Resumen

Qwen4-35B-A3B-MAPLE-GGUF es una versión podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario AmSach bajo licencia Apache 2.0. La técnica MAPLE (Manifold-Activated Pruning of Latent Experts) reduce selectivamente el número de expertos enrutados por capa del MoE original (256 expertos, top-8 activos) hasta 128, manteniendo intacta la tabla Engram Per-Layer Embedding (PLE), que se transmite desde RAM/SSD del host. El resultado son dos variantes principales: una "flagship" de 7,76 GB con 128 expertos y una "compacta" de 5,96 GB con 88 expertos y calibración solo en inglés.

El interés de esta ficha reside en que demuestra que es posible ejecutar un MoE de 35B parámetros totales en GPUs de consumo con 6 GB de VRAM (por ejemplo, una RTX 4050 Laptop) mediante una combinación de poda de expertos, cuantización UD-IQ2_S y offloading selectivo del shard PLE a CPU. El autor reporta métricas locales como 75,00% en MMLU y 94,00% en ARC-Challenge para la variante de 128 expertos, con decodificación greedy y thinking desactivado.

La relevancia actual es doble: por un lado, ofrece una receta reproducible (corpus de calibración, auditores de contaminación, slicer de GGUF y suite de evaluación) para adaptar MoEs grandes a hardware limitado; por otro, ilustra el compromiso entre tamaño, velocidad y calidad, con una caída abrupta de rendimiento por debajo de 88 expertos (0% en HumanEval con 63 expertos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Engram Per-Layer Embedding (PLE), 40 capas de tronco, 256 expertos enrutados por capa, top-8 activos por token |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B); parámetros del checkpoint podado no disponibles |
| Parámetros activos | 3B (A3B del modelo base); no disponible para las variantes podadas |
| Longitud de contexto | 8192 tokens (usado en las evaluaciones reportadas); máximo del modelo base no disponible |
| Tipos de cuantización | UD-IQ2_S (GGUF) |
| Idiomas soportados | Inglés y multilingüe (la variante k'=88-EN está calibrada solo en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 40 capas de tronco, 256 expertos enrutados por capa y 8 expertos activos por token, e incorpora una tabla Engram Per-Layer Embedding que actúa como memoria de vocabulario por capa. MAPLE aplica una poda de expertos guiada por saliencia calculada sobre un corpus de calibración local, reduciendo de 256 a 128 expertos (variante flagship) o a 88 (variante compacta en inglés). La tabla PLE no se poda: se mantiene en un shard separado de 11,52 GB que se transmite desde RAM/SSD del host mediante `--lazy-mode on` y `-ot per_layer_token_embd=CPU` en llama.cpp.

El autor no detalla el proceso de entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada. Sí se documenta el proceso de calibración: dos corpus sintéticos construidos a partir de splits de entrenamiento (`mmlu_aux_train`, `prose_wiki_train`, `math_gsm8k_train`, `reasoning_arc_train`, `code_mbpp_train`, `multilingual_clean`, `tools_json_clean`) y verificados contra los splits de test con 0 solapamientos de 8-gramas y 0 de subcadenas de 50 caracteres. La innovación técnica destacable es la separación entre poda de expertos enrutados y preservación de la memoria Engram, que el autor demuestra ortogonal mediante una ablación: eliminar PLE hace colapsar la perplejidad de 8,93 a 49,52 en WikiText-2 (20 chunks).

## Capacidades

- Generación de texto y razonamiento general en inglés y multilingüe (variante flagship).
- Razonamiento matemático: 73,00% en GSM8K y 66,00% en MGSM con la variante de 128 expertos.
- Razonamiento científico y de sentido común: 94,00% en ARC-Challenge.
- Generación de código: 26,22% en HumanEval con 128 expertos; cae a 7,32% con 88 expertos y a 0% con 63 expertos.
- Cumplimiento de tool calling y salida JSON estructurada: 100% en la prueba Tool/JSON (N=4) en las variantes de 128 y 88 expertos.
- Soporte multilingüe limitado: la variante k'=88-EN excluye calibración multilingüe y no se evaluó en MGSM.
- Modo thinking del modelo base: las evaluaciones reportadas se realizaron con thinking desactivado; no se documentan resultados con thinking activo.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Inferencia en portátiles con GPU de 6 GB: la variante de 128 expertos (7,76 GB de shard primario) cabe con `ncmoe=26` en una RTX 4050 Laptop de 6.140 MiB, usando el shard PLE desde RAM; adecuada para prototipos y demos locales sin servidor.
- Asistentes de razonamiento científico en inglés: con 94,00% en ARC-Challenge, puede emplearse para responder preguntas de ciencia a nivel escolar o universitario en entornos educativos offline.
- Resolución de problemas matemáticos de primaria y secundaria: 73,00% en GSM8K permite integrarlo en tutores automáticos que resuelvan problemas paso a paso, con verificación humana posterior.
- Generación de JSON y llamadas a herramientas: el 100% de cumplimiento en Tool/JSON (aunque con N=4) lo hace apto para pipelines de extracción de datos estructurados donde el formato de salida sea crítico.
- Evaluación de técnicas de poda e investigación: el repositorio incluye corpus de calibración, auditores de contaminación y suite de bakeoff, útil para reproducir experimentos de pruning en MoEs.
- Despliegue edge con requisitos de latencia moderados: 21,81 TPS de decodificación en la variante de 128 expertos y 29,26 TPS en la de 88 expertos permiten chatbots de baja concurrencia en hardware de consumo.
- Filtrado y clasificación de texto en inglés: la variante compacta de 5,96 GB, con 816,85 TPS de prompt processing, sirve para tareas de clasificación o etiquetado por lotes donde el razonamiento profundo no es necesario.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados localmente con llama.cpp b13004+ en una RTX 4050 Laptop (6.140 MiB), ctx=8192, greedy (T=0.0) y thinking desactivado.

| Variante | Shard primario | ncmoe / VRAM | pp512 / tg128 (TPS) | PPL WT2 (40ch) | MMLU (N=228) | ARC-C (N=150) | MMLU-Pro (N=112) | GSM8K (N=100) | MGSM (N=100) | HumanEval (N=164) | Tool/JSON (N=4) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Source 256exp (UD-IQ2_S) | Tronco completo + PLE | 36 | no disponible | 6,90 ± 0,24 (20ch) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MAPLE k'=128 (flagship) | 7,76 GB | 26 / 4.067 MiB | 409,30 / 21,81 | 8,05 ± 0,21 | 75,00% | 94,00% | 56,25% | 73,00% | 66,00% | 26,22% | 100,0% |
| MAPLE k'=88-EN (compacta) | 5,96 GB | 12 / 4.685 MiB | 816,85 / 29,26 | 9,84 ± 0,26 | 57,02% | 80,67% | 38,39% | 54,00% | excluido | 7,32% | 100,0% |
| k'=63 (control negativo) | 4,83 GB | 0 / 4.685 MiB | 1204,05 / 38,80 | 13,63 ± 0,38 | 42,54% | no disponible | no disponible | no disponible | no disponible | 0,0% | 75,0% |
| k'=128 sin PLE (ablación) | Tronco aislado | 26 | no disponible | 49,52 ± 2,42 (20ch) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 4.067 MiB para la variante k'=128 con `ncmoe=26`; 4.685 MiB para k'=88-EN con `ncmoe=12`; 4.685 MiB para k'=63 con `ncmoe=0`.
- Shard PLE adicional de 11,52 GB que debe residir en RAM del host o SSD y transmitirse por mmap con `--lazy-mode on -ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 4050 Laptop 6 GB (verificada por el autor); cualquier GPU consumer con 6 GB o más de VRAM debería poder alojar el tronco podado, siempre que se disponga de RAM suficiente para el shard PLE.
- Cabe en GPU consumer: sí, en la RTX 4050 Laptop 6 GB y presumiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores; no se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Opciones de despliegue: llama.cpp b13004 o superior; no se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: 409,30 TPS de prompt processing y 21,81 TPS de decodificación para k'=128; 816,85 / 29,26 TPS para k'=88-EN; 1204,05 / 38,80 TPS para k'=63. La decodificación depende del ancho de banda de la RAM del host por el streaming del shard PLE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MAPLE k'=128 | 35B totales (3B activos en base) | 8192 (evaluado) | 75,00% | 26,22% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-MAPLE k'=88-EN | 35B totales (3B activos en base) | 8192 (evaluado) | 57,02% | 7,32% | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (UD-IQ2_S, sin podar) | 35B totales (3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en HF (unsloth) |
| Qwen4-35B-A3B (modelo base) | 35B totales (3B activos) | no disponible | no disponible | no disponible | Apache 2.0 | Pesos en HF |

No se dispone de datos de benchmarks del modelo base sin podar en la información proporcionada, por lo que la comparación directa de calidad con el original no es posible. Tampoco se documentan comparaciones con otros modelos de la misma categoría (por ejemplo, otros MoEs podados o modelos densos de tamaño similar).

## Limitaciones y advertencias

- La poda degrada capacidades de forma no uniforme: HumanEval cae del 26,22% al 7,32% entre 128 y 88 expertos, y a 0% con 63 expertos; el código es la capacidad más afectada.
- La variante k'=88-EN está calibrada solo en inglés y excluye MGSM; no es adecuada para uso multilingüe.
- El shard PLE de 11,52 GB debe permanecer accesible en RAM/SSD; sin él, la perplejidad se dispara de 8,93 a 49,52 y el modelo pierde viabilidad práctica.
- Los benchmarks reportados usan muestras pequeñas (N=4 en Tool/JSON, N=100 en GSM8K y MGSM, N=112 en MMLU-Pro), por lo que la incertidumbre estadística es alta y los resultados deben interpretarse con cautela.
- Las evaluaciones se realizaron con thinking desactivado y decodificación greedy; el rendimiento con sampling o thinking activo no está documentado.
- Riesgo de alucinación: no cuantificado por el autor; aplicable el riesgo habitual de los modelos de lenguaje, agravado por la cuantización UD-IQ2_S y la poda de expertos.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y sus términos deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-06; no hay validación comunitaria independiente de los resultados.
- No se documenta soporte en motores distintos de llama.cpp, lo que limita opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AmSach/Qwen4-35B-A3B-MAPLE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GitHub del proyecto: https://github.com/AmSach/qwen4-maple
- Repositorio del framework MAPLE: https://github.com/AmSach/maple
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
