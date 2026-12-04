# KEMO16858/Hibana-v0-0.5B-Instruct

## Resumen

Hibana-v0-0.5B-Instruct es un modelo de lenguaje de 529 millones de parametros entrenado desde cero por el autor independiente KEMO16858, publicado en Hugging Face bajo la identificacion `KEMO16858/Hibana-v0-0.5B-Instruct`. Se trata de un modelo de generacion de texto orientado a conversacion, con foco en japones e ingles, construido sobre la arquitectura Qwen3 (segun los tags del repositorio) y distribuido en formato safetensors para su uso con la libreria transformers.

El modelo se posiciona en el segmento de los modelos pequenos (sub-1B), un nicho donde la eficiencia en inferencia y el despliegue en hardware modesto priman sobre el rendimiento bruto. Su entrenamiento combina datos SFT de fuentes abiertas en japones (oasst1-21k-ja, oasst2-33k-ja, magpie-sft-v1.0, databricks-dolly-15k-ja, real-persona-chat y otros) con datos sinteticos generados por un profesor Qwen3.8-27B.

Es relevante ahora como ejemplo de la tendencia de modelos compactos afinados para conversacion en idiomas distintos del ingles, aunque su adopcion es todavia muy limitada: cero descargas y cero likes en el momento de la consulta. La licencia es "other", lo que exige revisar los terminos concretos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun tags) |
| Parametros totales | 529.090.304 (529 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de la familia Qwen3, segun los tags del repositorio, con 529 millones de parametros totales. No se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa, ya que la model card no incluye estos datos. El entrenamiento se realizo "from scratch" (desde cero), segun declara el autor, lo que implica que no es un fine-tuning de un modelo preexistente sino un entrenamiento propio sobre la arquitectura.

La fase de instruccion (SFT) se construyo a partir de un conjunto de datasets abiertos en japones: llm-jp/oasst1-21k-ja y oasst2-33k-ja (Apache-2.0), llm-jp/magpie-sft-v1.0 (Apache-2.0), llm-jp/databricks-dolly-15k-ja (CC-BY-SA-3.0), nu-dialogue/real-persona-chat (CC-BY-SA-4.0), ademas de newschat, instruction_ja y otros (MIT y otras licencias). Tambien se incluyeron datos sinteticos de SFT generados por un profesor Qwen3.8-27B (Apache-2.0). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el volumen total de tokens de preentrenamiento.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Instruccion y seguimiento de dialogos multi-turno (modelo etiquetado como Instruct).
- Respuesta a instrucciones generales derivadas de datasets SFT tipo OASST, Dolly y Magpie.
- Capacidad de role-play y conversacion con persona, gracias a la inclusion de real-persona-chat.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues limitadas a ja y en segun los metadatos.

## Casos de uso

- Chatbot conversacional en japones para atencion al cliente de bajo coste: el tamano de 0.5B permite desplegarlo en CPU o GPU modesta para responder consultas frecuentes, aunque la falta de datos de contexto limita su uso en conversaciones muy largas.
- Prototipado rapido de asistentes conversacionales: util para validar flujos de dialogo y prompts antes de migrar a modelos mayores, gracias a su reducido peso (2.1 GB en safetensors).
- Generacion de respuestas en ingles y japones en entornos con restricciones de memoria: cabe en GPUs de consumo y en instancias CPU, lo que facilita pruebas locales.
- Fine-tuning adicional sobre dominios especificos: al ser un modelo pequeno entrenado desde cero, sirve como base para experimentos de ajuste con datasets propios en japones.
- Role-play y generacion de personajes conversacionales: el uso de real-persona-chat en el SFT lo hace adecuado para demos de personajes con personalidad.
- Investigacion academica sobre modelos pequenos multilingues: permite estudiar el comportamiento de modelos sub-1B en japones sin grandes recursos de computo.
- Educacion y demos interactivas: su tamano reducido posibilita ejecutarlo en notebooks o entornos con recursos limitados para ensenar conceptos de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,1 GB solo para pesos (529 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6 GB para pesos; en 4 bits, alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en GPU consumer, incluidas GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag presente), y previsiblemente llama.cpp/Ollama si se generan conversiones GGUF, aunque no se distribuyen en el repo.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera alta velocidad en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibana-v0-0.5B-Instruct | 529 M | no disponible | ja, en | other | Hugging Face (0 descargas) |
| Qwen2.5-0.5B-Instruct | 494 M | 32K (segun modelo base de referencia) | multilingue | Apache-2.0 | Hugging Face, ampliamente usado |
| TinyLlama-1.1B-Chat | 1,1 B | 2K | en (principalmente) | Apache-2.0 | Hugging Face, muy popular |
| llm-jp-1.3B-instruct | 1,3 B | no disponible | ja, en | Apache-2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada para Hibana. Hibana destaca por su foco en japones y su entrenamiento desde cero, pero carece de la madurez, documentacion y comunidad de las alternativas citadas.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion por la comunidad.
- La model card no documenta la longitud de contexto, lo que impide planificar conversaciones largas con garantias.
- Riesgo elevado de alucinacion y de respuestas incoherentes por el reducido tamano (0.5B) y la falta de datos de evaluacion.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgos, toxicidad ni seguridad.
- Licencia "other": es imprescindible revisar los terminos exactos antes de uso comercial; ademas, los datasets de SFT incluyen licencias CC-BY-SA-3.0 y CC-BY-SA-4.0, lo que puede imponer obligaciones de compartir igual.
- Idiomas limitados a japones e ingles; no se garantiza un comportamiento correcto en castellano.
- Sin soporte documentado de tool calling, agentes ni modo thinking, lo que limita su integracion en pipelines complejos.
- Fecha de creacion en el repositorio (2026-12-04) y ausencia de versionado o changelog: la trazabilidad del entrenamiento no esta documentada.
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ), lo que obliga a convertirlos manualmente para despliegues ligeros.

## Enlaces

- Hugging Face: https://huggingface.co/KEMO16858/Hibana-v0-0.5B-Instruct
- Dataset llm-jp/oasst1-21k-ja: https://huggingface.co/datasets/llm-jp/oasst1-21k-ja
- Dataset llm-jp/oasst2-33k-ja: https://huggingface.co/datasets/llm-jp/oasst2-33k-ja
- Dataset llm-jp/magpie-sft-v1.0: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset llm-jp/databricks-dolly-15k-ja: https://huggingface.co/datasets/llm-jp/databricks-dolly-15k-ja
- Dataset nu-dialogue/real-persona-chat: https://huggingface.co/datasets/nu-dialogue/real-persona-chat
