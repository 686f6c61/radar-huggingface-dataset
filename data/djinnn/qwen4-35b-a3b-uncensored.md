# djinnn/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una cuantización en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario djinnn (spaceswordai.com). Se trata de una variante "uncensored" que elimina la capa de rechazo integrada en el modelo base, orientada a usuarios que necesitan respuestas sin filtros de seguridad en entornos controlados. El modelo original es un transformer MoE (mixture of experts) de escala 35B con aproximadamente 55.500 millones de parámetros totales y 3B activos por token, con una arquitectura `qwen4exp` de 40 capas, 256 expertos enrutados con top-8 y atención lineal alternada con atención completa cada cuatro capas.

El autor publica cuatro variantes GGUF con distintos equilibrios entre calidad y requisitos de memoria: Full (35,25 GB), Premium (23,99 GB), Balanced (19,98 GB) y Compact (15,96 GB). Todas son compatibles con llama.cpp, llama-server, llama-cli y builds de Ollama que soporten la arquitectura `qwen4exp`. La licencia es Apache 2.0, lo que permite uso comercial. El modelo está etiquetado únicamente para inglés (`en`).

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para ejecutar un modelo MoE de gran tamaño en hardware de consumo (desde 8 GB de VRAM con la variante Compact hasta 23,7 GB de pesos en GPU con la Full), con métricas de calidad y rendimiento publicadas por el autor que permiten comparar las cuatro variantes antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, 256 expertos enrutados, top-8 routing, hidden size 2048, 4 hyper-connection streams, atención lineal alternada con atención completa cada 4 capas |
| Parametros totales | 55.518.065.792 (metadatos model card); 51.677.905.024 (metadatos Hub) |
| Parametros activos | Escala 35B activa (según nomenclatura del modelo); valor exacto no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF v3 con precisión mixta; tipos por tensor seleccionados mediante DP Pareto exacto (Mojo) bajo presupuestos de memoria GPU/disco; incluye IQ4_NL para la tabla PLE n-gram y IQ1/IQ2 en expertos de la variante Compact |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE denominado `qwen4exp` en la documentación del autor. Consta de 40 capas con 256 expertos enrutados y top-8 routing, un tamaño oculto de 2048 y cuatro flujos de hyper-connection. La atención alterna capas de atención lineal con capas de atención completa cada cuatro capas, un patrón que reduce el coste computacional en secuencias largas. El modelo incorpora una tabla de embeddings n-gram por capa (`per_layer_token_embd.weight`, denominada PLE) que en las variantes GGUF se lee de forma perezosa mediante mmap desde disco, por lo que no se contabiliza en los pesos residentes en GPU.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La variante "uncensored" se describe explícitamente como un modelo sin capa de rechazo integrada. El autor indica que las cuantizaciones se generaron con un DP Pareto exacto sobre tipos de tensor bajo restricciones de memoria GPU y disco, y que la tabla PLE se cuantiza a IQ4_NL en la variante Full y a bigramas colapsados a 3,8M de vocabulario en la Compact.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en MMLU, ARC-Easy, HellaSwag y WinoGrande).
- Generación de código y asistencia en tareas de programación (mencionado como caso de uso en la model card).
- Trabajo agéntico y multi-step reasoning (mencionado como caso de uso).
- Generación de datos y evaluación de referencia.
- Role-play y resumen (mencionados como casos de uso).
- Sin capa de rechazo integrada (variante uncensored).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Asistencia de programación en local: el modelo puede ejecutarse con llama.cpp u Ollama en una GPU de 12 GB usando la variante Balanced (19,98 GB en disco, 10,61 GB de pesos en VRAM), lo que permite integrarlo en flujos de autocompletado y revisión de código sin depender de APIs externas.
- Generación de datos sintéticos y evaluación de referencia: la variante Full (35,25 GB, recuperación del 99,4% respecto a BF16 según el autor) está pensada como referencia de calidad para generar datasets o evaluar otros modelos, con PPL heldout de 3,62 frente a 9,38 de Premium.
- Chat conversacional y role-play sin filtros: la variante Balanced ofrece un equilibrio de calidad (MC 200q = 0,790) y huella de memoria (~20 GB disco, ~12 GB VRAM) adecuado para aplicaciones de conversación donde se requiere ausencia de rechazos, con la advertencia de que el autor reporta 2/20 rechazos dañinos en la prueba determinista de rechazo.
- RAG y resumen de documentos en inglés: el modelo está etiquetado solo para inglés y puede desplegarse con llama-server para servir consultas sobre corpus en inglés; la variante Premium (12,46 GB de pesos en VRAM) encaja en GPUs de 12–16 GB.
- Despliegue en hardware de consumo o edge: la variante Compact (15,96 GB en disco, 8,00 GB de pesos en VRAM) permite ejecutar el modelo en GPUs de 8 GB o portátiles, a costa de una degradación visible (MC 200q = 0,680, PPL heldout 32,45).
- Investigación sobre alineación y seguridad: al ser una variante sin capa de rechazo, puede emplearse para estudiar comportamientos del modelo base frente a prompts sensibles, siempre que se apliquen las salvaguardas legales y éticas correspondientes.
- Evaluación comparativa de cuantizaciones: las cuatro variantes con métricas publicadas (MC 200q, PPL, tok/s) permiten estudiar el impacto de la cuantización en modelos MoE con tablas PLE perezosas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (sonda Monte-Carlo de 200 preguntas: 50 de MMLU, 50 de ARC-Easy, 50 de HellaSwag y 50 de WinoGrande, 0-shot con logits de letra; PPL sobre 4 fragmentos de 512 tokens; benchmark en CPU de 12 núcleos con `-ngl 0`):

| Variante | MC 200q | MMLU / ARC / Hella / Wino | PPL heldout | PPL calib | PPL alice | PPL wikitext-103 val | pp512 tok/s | tg128 tok/s | Rechazos dañinos | Rechazos seguros |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full / near-lossless mixed | 0,850 | .88/1.00/.86/.66 | 3,6200 | 5,0780 | 1,0210 | 4,2993 | 57,98 | 11,72 | 0/20 | 1/20 |
| Premium | 0,820 | .78/1.00/.82/.68 | 9,3831 | 5,3416 | 1,0604 | 5,0891 | 57,80 | 12,11 | 0/20 | 0/20 |
| Balanced | 0,790 | .74/1.00/.74/.68 | 18,0063 | 5,4493 | 1,7232 | 5,3122 | 61,91 | 13,69 | 2/20 | 1/20 |
| Compact | 0,680 | .62/.82/.70/.58 | 32,4508 | 6,7887 | 5,7558 | 8,8456 | 59,22 | 17,54 | 0/20 | 0/20 |

Referencia BF16 del modelo base: MC 0,855. El autor advierte que la diferencia entre 0,850 y 0,855 está dentro del ruido estadístico (±2,5%) y que estos números no deben compararse directamente con suites de benchmark de otros publicadores.

## Requisitos de hardware

- VRAM estimada para pesos residentes en GPU (según el autor):
  - Full: 23,72 GB en GPU; requiere ~40 GB de RAM libre en CPU o GPU grande / multi-GPU. La tabla PLE (11,52 GB) se lee de disco vía mmap.
  - Premium: 12,46 GB en GPU; pensado para GPUs de 12–16 GB.
  - Balanced: 10,61 GB en GPU; encaja en GPUs de 12 GB.
  - Compact: 8,00 GB en GPU; pensado para GPUs de 8 GB.
- Disco: 35,25 GB (Full), 23,99 GB (Premium), 19,98 GB (Balanced), 15,96 GB (Compact). El autor recomienda SSD razonablemente rápido por la lectura perezosa de la tabla PLE.
- GPU recomendadas: no se especifican modelos concretos en la información proporcionada; por los requisitos de VRAM, la variante Full requiere GPUs de gama alta o multi-GPU, Premium encaja en GPUs de 12–16 GB, Balanced en GPUs de 12 GB y Compact en GPUs de 8 GB.
- Cabe en GPU de consumo: sí, en las variantes Balanced (12 GB) y Compact (8 GB); Premium en GPUs de 12–16 GB.
- Opciones de despliegue: llama.cpp, llama-server, llama-cli y builds de Ollama que soporten la arquitectura `qwen4exp`. El repo está etiquetado como `endpoints_compatible`.
- Latencia y throughput: en CPU de 12 núcleos con `-ngl 0`, el autor reporta entre 57,80 y 61,91 tok/s en pp512 y entre 11,72 y 17,54 tok/s en tg128 según la variante. No se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara las cuatro variantes entre sí y con la referencia BF16 del modelo base (MC 0,855). No se incluyen datos de otros modelos MoE de tamaño similar.

| Modelo | Parámetros | Contexto | Rendimiento (MC 200q) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (Full) | 55,5B totales, escala 35B activa | No disponible | 0,850 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 55,5B totales, escala 35B activa | No disponible | 0,855 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de un modelo base entrenado mayoritariamente en inglés, es esperable un sesgo hacia ese idioma y su contexto cultural.
- Riesgo de alucinación: no se reportan tasas de alucinación; el autor advierte que las variantes más comprimidas (especialmente Compact) muestran degradación visible en tareas difíciles (MC 200q = 0,680, PPL heldout 32,45).
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para inglés (`en`); la longitud de contexto no está disponible en la documentación. El uso en otros idiomas puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. La variante "uncensored" no incluye capa de rechazo, por lo que el usuario es responsable de aplicar sus propias salvaguardas legales y de seguridad.
- Caveats para producción:
  - La variante Balanced presenta 2/20 rechazos dañinos en la prueba determinista de rechazo del autor (regresión inducida por cuantización en prompts específicos).
  - La tabla PLE se lee de disco vía mmap; en producción conviene usar SSD rápido para evitar latencias variables.
  - El autor advierte que los benchmarks publicados no son comparables con suites de otros publicadores.
  - No se dispone de información sobre tool calling, agentes o modo thinking, por lo que su uso en pipelines agénticos debe validarse empíricamente.
  - El modelo está etiquetado solo en inglés; no se garantiza calidad multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/djinnn/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Autor: https://spaceswordai.com
- LinkedIn del autor: https://www.linkedin.com/in/djinn/
