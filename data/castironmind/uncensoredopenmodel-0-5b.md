# CastIronMind/UncensoredOpenModel-0.5b

## Resumen

UncensoredOpenModel-0.5b es un modelo de lenguaje causal de 485 millones de parametros entrenado desde cero (sin inicializacion a partir de pesos preentrenados) por el usuario CastIronMind y publicado en Hugging Face el 28 de diciembre de 2026. Se trata de un transformer denso de tipo decoder-only con 21 capas, atencion con grouped-query attention (GQA) y embeddings atados, disenado para generacion de texto en ingles y ruso con una ventana de contexto de 1024 tokens.

Su rasgo diferencial es la ausencia total de etapas de alineacion: no hay RLHF, DPO, filtrado de contenido ni ajuste de seguridad en ningun punto del pipeline, de modo que el modelo reproduce el registro de su corpus de preentrenamiento (fanfiction, foros, imageboards, libros, codigo y wikis). El autor lo presenta como un modelo "no censurado por construccion", orientado a escritura creativa, roleplay y despliegue en el borde (edge deployment).

Es relevante ahora porque, con solo 485 millones de parametros y licencia Apache-2.0, compite en la categoria de modelos sub-1B de despliegue local y ofrece una alternativa sin restricciones de contenido a modelos alineados del mismo tamano, algo poco frecuente en modelos entrenados desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso, con GQA, QK-norm, RoPE y SwiGLU |
| Parametros totales | 485.013.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF (repositorio separado publicado por el autor); pesos originales en fp32 |
| Idiomas soportados | Ingles y ruso (mas codigo y otro texto en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, fp32, 1,94 GB); requiere `trust_remote_code` con `modeling_uncensoredopenmodel.py` |

Detalles arquitectonicos adicionales aportados por la model card: hidden size 1024, FFN de 6144 con SwiGLU, 16 cabezas de atencion y 4 cabezas KV (GQA), head dim 64, RoPE con theta 10000, RMSNorm con epsilon 1e-6, QK-norm, embeddings atados (tied embeddings) y sin sesgos. Vocabulario de 32.768 tokens con BPE a nivel de byte (`tokenizer.json`). El repo pesa 3,9 GB en total.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 21 capas con grouped-query attention (4 cabezas KV frente a 16 cabezas de consulta), normalizacion RMSNorm, QK-norm para estabilizar la atencion, RoPE con theta 10000 como codificacion posicional y capas feed-forward SwiGLU de 6144 unidades ocultas. Los embeddings de entrada y salida estan atados y no se usan sesgos en las proyecciones lineales. La implementacion se distribuye como codigo Python personalizado (`modeling_uncensoredopenmodel.py`) que soporta KV-cache, `attention_mask`, `position_ids` y calculo en bf16/fp16, cargada mediante `trust_remote_code=True` en `transformers`.

El preentrenamiento se realizo desde una inicializacion aleatoria (from scratch) sobre 50.400 millones de tokens, con un corpus crudo que incluye fanfiction, foros, imageboards, libros, codigo y wikis. La tokenizacion sigue el esquema `<bos>doc<eos>`, por lo que el tokenizador antepone `<bos>` automaticamente y `generation_config.json` fija `eos_token_id=1` y `pad_token_id=1`. No se aplico RLHF, DPO, constitucion ni formateo de prompts de seguridad en ninguna etapa; segun el autor, el hermano instruct se entreno sobre 14 conjuntos publicos de dialogo, roleplay e instrucciones eliminando el modo de razonamiento en lugar de aplicar ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles y ruso, con cobertura parcial de codigo y otro texto latino.
- Escritura creativa y narrativa, con enfasis declarado del autor en fanfiction, ficcion de fandom (etiquetas de My Little Pony) y roleplay.
- Reproduccion de registros conversacionales y de foros, incluido contenido adulto explicito, sin mecanismos de rechazo.
- Generacion de codigo limitada, derivada de la presencia de codigo en el corpus de preentrenamiento.
- Soporte de KV-cache, mascaras de atencion y `position_ids` para generacion iterativa.
- Inferencia en fp32, bf16 y fp16 segun la implementacion proporcionada.
- Sin soporte declarado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (no disponible en la model card).
- Capacidades multilingues limitadas a los dos idiomas anunciados; no se documenta un conjunto mas amplio.

## Casos de uso

- Generacion de ficcion y narrativa en ingles o ruso: el modelo puede continuar relatos, dialogos y escenas de fanfiction sin rechazos ni cortes editoriales, aprovechando la naturaleza de su corpus de preentrenamiento y su formato de entrenamiento `<bos>doc<eos>`.
- Roleplay de personajes en aplicaciones locales: al no tener ajuste de seguridad, reproduce voces de personaje y estilos conversacionales sin modulacion; util en motores de chat para ficcion interactiva con personajes de fandom.
- Despliegue en el borde y en dispositivos sin GPU dedicada: con 485 millones de parametros y cuantizaciones GGUF disponibles, cabe en CPU, movil o Raspberry Pi para generar texto offline, donde modelos de 3B a 8B no son viables.
- Prototipado de investigacion sobre preentrenamiento: al haberse entrenado desde cero con una arquitectura documentada de forma explícita (21 capas, GQA, QK-norm, SwiGLU), sirve como referencia reproducible para estudiar leyes de escalado, BPC por byte y efectos de datos crudos.
- Generacion asistida de texto en entornos de bajo presupuesto: los pesos fp32 de 1,94 GB y las variantes GGUF permiten ejecutar inferencia en una unica GPU de consumo o incluso en memoria RAM, con coste marginal casi nulo.
- Evaluacion comparativa de censura y sesgos: al carecer de alineacion, es un punto de partida util para medir el efecto de RLHF o DPO en modelos pequenos frente a variantes alineadas del mismo tamano.
- Tareas de continuacion y completado de texto en ruso: uno de los pocos modelos sub-1B entrenados desde cero con cobertura declarada de ruso, util para proyectos con limitaciones de recursos.

## Benchmarks y rendimiento

El autor publica evaluaciones en **BenchText**, un conjunto propio de texto no visto y fuera de la fecha de corte del entrenamiento, usando BPC (bits por byte UTF-8, `-log2 p(text) / bytes`) como metrica independiente del tokenizador; menor es mejor. La model card afirma que el modelo supera a todos los modelos de 1 a 1,7B probados y a OLMo-7B-0724 (6,9B) en la media (RU+EN) de BPC. Sin embargo, **las cifras numericas no aparecen en el texto extraido** (se referencian graficos `benchmark.svg` y `benchmark_bars.svg` no incluidos en la informacion disponible).

| Evaluacion | UncensoredOpenModel-0.5b | Modelos de 1-1,7B | OLMo-7B-0724 |
|---|---|---|---|
| Mean (RU+EN) BPC en BenchText | no disponible | inferior segun el autor | inferior segun el autor |
| MMLU, HumanEval, GSM8K y similares | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La afirmacion de "SOTA entre modelos abiertos de menos de 7B" se limita a la metrica BPC en el conjunto propio del autor y no ha sido verificada de forma independiente.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 2 GB para los pesos (1,94 GB) mas overhead de KV-cache; con 1024 tokens de contexto y 4 cabezas KV de 64 dimensiones en 21 capas, el KV-cache es muy reducido (del orden de decenas de MB).
- VRAM estimada en bf16/fp16: alrededor de 1 GB para los pesos; las cuantizaciones GGUF (8, 6, 5, 4 bits) reducen el uso a entre 0,25 y 0,5 GB segun el nivel.
- Cabe sin dificultad en GPU de consumo: RTX 3050, RTX 3060, RTX 4060, GTX 1660 y superiores; en GPUs de datacenter como A100, H100, L40S o A10 se pueden ejecutar multiples instancias por dispositivo.
- Tambien funciona en CPU y en dispositivos con poca RAM gracias a los GGUF publicados en el repositorio hermano.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (via oficial), llama.cpp y Ollama mediante las cuantizaciones GGUF, y servidores que soporten codigo Python personalizado. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Se recomienda muestreo con `temperature=0.8`, `top_p=0.9` y `repetition_penalty=1.1`, parametros publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| UncensoredOpenModel-0.5b | 485M | 1024 | Apache-2.0 | en, ru | Entrenado desde cero; sin alineacion |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | multilingue | Alineado; contexto y cobertura muy superiores |
| SmolLM2-360M / 1.7B | 362M / 1,7B | 8.192 / 8.192 | Apache-2.0 | en (multilingue parcial) | Entrenados desde cero, alineados, benchmarks publicos |
| OLMo-7B-0724 | 6,9B | 4.096 | Apache-2.0 | en | Citado por el autor como superado en BPC propio |

Alternativas de la misma categoria: Qwen2.5-0.5B y SmolLM2 son los modelos sub-1B mas comparables por tamano y licencia permisiva; ambos ofrecen contextos entre 8 y 32 veces mayores y resultados de benchmarks estandar publicados, mientras que UncensoredOpenModel-0.5b solo publica BPC en un conjunto propio. La ventaja del modelo frente a ellos es la ausencia de filtros y de rechazos, y la cobertura explicita de ruso; la desventaja es un contexto de 1024 tokens y la falta de evaluaciones independientes. No hay datos suficientes para comparar rendimiento de forma directa con estos modelos.

## Limitaciones y advertencias

- Ausencia total de alineacion: el autor declara explicitamente que el modelo puede generar contenido adulto extremadamente explicito y que no garantiza correccion, seguridad ni decencia. No es apto para usuarios sin control editorial ni para productos orientados al publico general.
- Riesgo elevado de alucinacion: al ser un modelo de preentrenamiento puro de 485M, sin instrucciones ni refuerzo, tiende a continuar texto en lugar de verificar hechos, y su conocimiento factual en un contexto de 1024 tokens es muy limitado.
- Contexto de solo 1024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o tareas de razonamiento de varios pasos.
- Sesgos y toxicidad: al entrenarse sobre foros e imageboards sin filtrado, es probable que reproduzca sesgos, lenguaje ofensivo y estereotipos presentes en el corpus.
- Cobertura idiomatica limitada a ingles y ruso; no hay evaluacion publicada en castellano ni en otros idiomas.
- Requiere ejecucion de codigo remoto (`trust_remote_code=True`) para cargar la arquitectura personalizada: implica ejecutar `modeling_uncensoredopenmodel.py` del repositorio, con el riesgo de seguridad asociado en entornos compartidos.
- La licencia Apache-2.0 permite uso comercial, modificacion y redistribucion siempre que se conserven los avisos de copyright y de licencia, sin garantia de ningun tipo. Las restricciones legales sobre contenido generado (por ejemplo, material sexual) dependen de la legislacion aplicable y recaen sobre el usuario.
- Etiquetado `not-for-all-audiences`: el repositorio no esta dirigido a todo publico.
- La afirmacion de "SOTA entre modelos abiertos bajo 7B" procede del propio autor, se mide con una metrica propietaria (BPC en BenchText) y no cuenta con verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Cuantizaciones GGUF: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Version Instruct: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct
- Perfil del autor: https://huggingface.co/CastIronMind
- Papers, repositorios y demos adicionales: no disponibles en la informacion proporcionada.
