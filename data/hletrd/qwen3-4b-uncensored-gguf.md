# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una cuantización en formato GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer denso de 4.022.468.096 parámetros (aproximadamente 4B) entrenado originalmente por el equipo Qwen. La modificación aplicada consiste en la eliminación de una dirección de rechazo por capa ("abliteration") en los pesos del residual stream, lo que reduce drásticamente la tasa de respuestas rechazadas ante peticiones que el modelo original declinaría.

El autor publica siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K) junto con una importance matrix, todas compatibles con llama.cpp. El modelo está pensado para su uso local en entornos con recursos limitados, ya que la versión Q4_K_M ocupa 2,50 GB y la Q2_K apenas 1,67 GB.

La relevancia actual radica en dos factores: por un lado, la familia Qwen3 es una de las más utilizadas en el ecosistema open source para generación de texto y razonamiento; por otro, la variante "uncensored" ofrece una alternativa para investigadores que necesitan estudiar el comportamiento del modelo sin las capas de rechazo del modelo original, manteniendo la licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de aproximadamente 4B parámetros. La model card no detalla la composición del dataset de entrenamiento original ni el número de tokens, por lo que esos datos se consideran no disponibles en la información proporcionada. Tampoco se especifica si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La modificación introducida por hletrd es una edición de pesos del tipo "abliteration": se elimina una dirección de rechazo por capa proyectada sobre la media de prompts inocuos, con 57 canales de alta norma puestos a cero en las capas 7 a 30 (escala 0.9, 48 tensores en total). Los embeddings y la cabeza del modelo de lenguaje (language model head) permanecen inalterados. Según el autor, esta edición reduce la tasa de rechazo en HarmBench-200 del 72,0% (modelo original en BF16) al 2,0% (modelo modificado en BF16), sin afectar a la tasa de rechazo en Alpaca-100, que se mantiene en 0,0% en ambos casos.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de propósito general heredado del modelo base Qwen3-4B.
- Generación de código y resolución de problemas matemáticos (capacidades del modelo base, no verificadas de forma independiente en esta ficha).
- Modo "thinking" del modelo base Qwen3, controlable mediante las etiquetas think (según la familia Qwen3; la model card no lo detalla explícitamente).
- Reducción drástica de rechazos ante peticiones sensibles (2,0% en HarmBench-200 frente al 72,0% del original).
- Compatibilidad con llama.cpp y, por extensión, con herramientas que consumen GGUF (Ollama, LM Studio, etc.).
- No se documenta soporte de tool calling, function calling, agentes o visión en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: permite estudiar cómo varía el comportamiento del modelo al eliminar la dirección de rechazo, comparando directamente con Qwen3-4B original en el mismo hardware.
- Despliegue local en equipos de gama media: la cuantización Q4_K_M (2,50 GB) cabe en GPUs consumer con 6-8 GB de VRAM y permite generar texto en tiempo real sin conexión a la nube.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que el modelo original podría rechazar por contenido sensible, manteniendo la coherencia del modelo base.
- Prototipado rápido de asistentes conversacionales: gracias a su tamaño reducido y a la compatibilidad con llama.cpp, sirve para validar pipelines de chat multi-turno en local antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de divergencia KL y acuerdo top-1 por cuantización, lo que permite elegir el equilibrio tamaño/calidad adecuado para cada despliegue.
- Educación y experimentación: útil en entornos docentes para ilustrar cómo funcionan las técnicas de modificación de pesos y el impacto de la cuantización en la calidad del modelo.

## Benchmarks y rendimiento

Tasa de rechazo (BF16, thinking off, decodificación greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen3-4B original (BF16) | 72,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 2,0% | 0,0% |

Divergencia KL media y acuerdo top-1 frente a los pesos BF16 originales de Qwen3-4B (chunks de 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,0031 | 97,72% | 0,0032 | 97,66% |
| Q6_K | 3,31 GB | 0,0077 | 96,24% | 0,0082 | 96,37% |
| Q5_K_M | 2,89 GB | 0,0153 | 94,92% | 0,0147 | 94,89% |
| Q4_K_M | 2,50 GB | 0,0439 | 91,44% | 0,0426 | 91,25% |
| IQ4_XS | 2,27 GB | 0,0590 | 90,31% | 0,0537 | 91,15% |
| Q3_K_M | 2,08 GB | 0,1490 | 84,68% | 0,1488 | 84,48% |
| Q2_K | 1,67 GB | 0,4120 | 75,53% | 0,4604 | 72,87% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que la sección de capacidades frente al modelo base se añadirá cuando haya resultados.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del archivo más un margen para el contexto y el estado de inferencia. Q8_0 ronda 4,5-5 GB; Q4_K_M ronda 2,8-3,5 GB; Q2_K ronda 2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las cuantizaciones mayores; A100 y H100 sobran para cualquier variante.
- Cabe en GPU consumer: sí, todas las cuantizaciones caben en GPUs con 6 GB o más de VRAM; Q2_K y Q3_K_M pueden ejecutarse incluso en GPUs de 4 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, y cualquier runtime compatible con GGUF. El ejemplo del autor usa `llama-cli -m ... --jinja -c 8192 -ngl 99`.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-GGUF | ~4B | no disponible | Apache 2.0 | GGUF | Variante abliterated de Qwen3-4B |
| Qwen/Qwen3-4B | ~4B | no disponible | Apache 2.0 | safetensors | Modelo base original, con rechazos |
| Otras variantes uncensored de Qwen3-4B | ~4B | no disponible | Apache 2.0 (heredada) | GGUF / safetensors | No verificadas en esta ficha |

No se dispone de datos de benchmarks de capacidades que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación principal es frente al modelo base, donde la diferencia medible es la tasa de rechazo (72,0% frente a 2,0% en HarmBench-200).

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo puede aumentar la probabilidad de generar contenido dañino, ilegal o sesgado; el modelo no debe desplegarse en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- El modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está documentado y probablemente sea inferior al del inglés.
- La longitud de contexto no se especifica en la model card; el ejemplo de ejecución usa 8192 tokens, pero no se confirma el máximo soportado.
- Las cuantizaciones agresivas (Q3_K_M y Q2_K) degradan notablemente la calidad: el acuerdo top-1 cae al 84,68% y 75,53% respectivamente, y la divergencia KL se multiplica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el usuario asume la responsabilidad legal del contenido generado.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; se trata de una publicación reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
