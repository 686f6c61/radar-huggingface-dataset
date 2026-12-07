# francesca9805/rus-cyrl-100mb-after-ppt-mp-struct-100mb-ckpt500-bottomsplit_seed455

## Resumen

Este modelo es un ajuste fino (fine-tuning) mediante SFT del modelo base `francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455`, desarrollado por el usuario de Hugging Face francesca9805. Se trata de un modelo de generación de texto de arquitectura GPT-2 con aproximadamente 124,7 millones de parámetros, entrenado con la librería TRL (versión 0.23.0) sobre Transformers 4.56.2. El nombre del repositorio sugiere un trabajo de investigación centrado en tokenizadores para ruso en alfabeto cirílico (rus-cyrl) y en estrategias de estructuración de vocabulario, probablemente vinculado a experimentos académicos de la Universidad de Groningen (según la referencia de Weights & Biases).

El modelo resuelve, en principio, la tarea de generación de texto condicionada por instrucciones (chat), partiendo de un checkpoint base entrenado con un vocabulario específico para ruso cirílico. Su relevancia es limitada fuera del contexto de investigación del que procede: se trata de un experimento de tokenización y ajuste supervisado, no de un modelo de propósito general listo para producción. No se dispone de información publicada sobre composición del dataset, número de tokens de entrenamiento ni idiomas soportados más allá de la inferencia por el nombre (ruso, alfabeto cirílico).

La ficha se elabora con la información disponible en la model card, los metadatos de Hugging Face y el tamaño real de parámetros en safetensors. Cualquier dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, según tag `gpt2`) |
| Parámetros totales | 124.770.816 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar vía llama.cpp/GGUF, aunque no se documenta) |
| Idiomas soportados | no disponibles (el nombre del modelo sugiere ruso en alfabeto cirílico) |
| Licencia | no disponible (la model card indica `licence: license`, sin especificar) |
| Formato de pesos | safetensors |
| Modelo base | francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455 |
| Framework de entrenamiento | TRL 0.23.0, Transformers 4.56.2, PyTorch 2.11.0, Datasets 4.8.4, Tokenizers 0.22.1 |
| Tamaño del repositorio | 5,2 GB |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con 124,7 millones de parámetros. El nombre del repositorio y del modelo base (`rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455`) indica que el trabajo se centra en un tokenizador específico para ruso en alfabeto cirílico, con variantes de estructuración de vocabulario ("ppt", "mp", "struct", "bottomsplit") y una semilla concreta (seed 455). El sufijo `ckpt500` sugiere que este checkpoint corresponde al paso 500 del entrenamiento.

El ajuste se realizó mediante SFT (supervised fine-tuning) con TRL, partiendo del modelo base ya mencionado. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card únicamente aporta el enlace a un run de Weights & Biases del proyecto `new_tokenizers` de la Universidad de Groningen, lo que confirma el carácter experimental y académico del modelo. No se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva condicionada por un mensaje de usuario (formato chat simple con rol `user`).
- Ajuste por instrucciones mediante SFT, orientado a respuestas conversacionales.
- Capacidad multilingüe: no confirmada; el nombre sugiere especialización en ruso cirílico.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Razonamiento matemático o generación de código: no documentado.

## Casos de uso

- Investigación sobre tokenizadores para ruso: el modelo sirve como punto de comparación en experimentos académicos sobre vocabularios cirílicos, dado que su nombre codifica la variante de tokenización empleada.
- Evaluación de estrategias de SFT: permite reproducir y comparar el efecto del ajuste supervisado sobre un checkpoint base concreto en el marco del proyecto `new_tokenizers`.
- Generación de texto de dominio restringido en ruso: para tareas de continuación de texto breve donde el vocabulario cirílico específico aporte ventaja frente a tokenizadores genéricos.
- Prototipado rápido en local: con 124,7 M de parámetros cabe en cualquier GPU de consumo e incluso en CPU, lo que facilita experimentos de bajo coste.
- Reproducibilidad de experimentos: el enlace a W&B y la semilla fija permiten replicar el entrenamiento y auditar resultados.
- Docencia y formación: útil como ejemplo didáctico de fine-tuning con TRL sobre un modelo pequeño y de arquitectura conocida (GPT-2).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (124,7 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB de pesos; menos de 1 GB en total para contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GTX 1650 son suficientes. También funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU modernas de consumo.
- Opciones de despliegue: `transformers` (pipeline de text-generation), text-generation-inference (el tag `text-generation-inference` está presente), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput: no disponibles; por el tamaño, se espera throughput alto (cientos de tokens por segundo en GPU moderna) y latencia baja, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (rus-cyrl-100mb-after-ppt...) | 124,7 M | no disponible | no disponible | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124 M | 1024 tokens | MIT | Ampliamente disponible |
| GPT-2 medium (OpenAI) | 355 M | 1024 tokens | MIT | Ampliamente disponible |
| DistilGPT-2 | 82 M | 1024 tokens | Apache 2.0 | Ampliamente disponible |

La comparación con GPT-2 small es la más directa por tamaño (124 M frente a 124,7 M). Sin embargo, este modelo se diferencia por su tokenizador específico para ruso cirílico y por haber sido ajustado con SFT, mientras que GPT-2 small es un modelo base preentrenado en inglés. No se dispone de benchmarks que permitan comparar rendimiento real entre ellos.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica `licence: license` sin detallar términos, por lo que el uso comercial no está garantizado y requiere contacto con el autor.
- Idiomas no declarados: aunque el nombre sugiere ruso, no se confirma oficialmente; el uso en otros idiomas puede degradar la calidad.
- Riesgo de alucinación: al ser un modelo pequeño (124,7 M) ajustado con SFT, la coherencia y fidelidad factual son limitadas.
- Sesgos: no documentados; al proceder de un dataset de investigación no publicado, no es posible auditar sesgos.
- Contexto: longitud de contexto no disponible; probablemente limitada (GPT-2 estándar usa 1024 tokens), lo que restringe conversaciones multi-turno largas.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- Modelo experimental: 0 descargas y 0 likes, sin validación por la comunidad; no recomendado para producción sin evaluación previa.
- Sin benchmarks publicados: imposible estimar calidad relativa frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/francesca9805/rus-cyrl-100mb-after-ppt-mp-struct-100mb-ckpt500-bottomsplit_seed455
- Modelo base: https://huggingface.co/francesca9805/rus-cyrl-100mb-ppt-mp-struct-100mb-bottomsplit_seed455
- Run de Weights & Biases: https://wandb.ai/f-padovani-university-of-groningen/new_tokenizers/runs/7uvxmbd7
- Repositorio TRL: https://github.com/huggingface/trl
