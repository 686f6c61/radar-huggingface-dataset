# ashishpatel26/jambavan-hi-100m

## Resumen

Jambavan-hi-100M es un modelo de lenguaje causal en hindi (escritura devanagari) de 100,1 millones de parámetros, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) por el desarrollador independiente ashishpatel26. Forma parte de la Ramayana Series, una colección de pequeños modelos indic presupuestarios cuyo objetivo es demostrar el ciclo completo de preentrenamiento en hardware de consumo: este modelo concreto se entrenó en una única GPU RTX 3060 Laptop de 6 GB de VRAM.

El modelo sigue la arquitectura Llama con atención de consultas agrupadas (GQA) y una longitud de contexto de 1.024 tokens. Se entrenó sobre aproximadamente 996 millones de tokens (7.600 pasos de 131.072 tokens) procedentes de Wikipedia en hindi y del corpus web AI4Bharat Sangraha. Es un modelo base, no ajustado por instrucciones, por lo que su función es continuar texto en hindi, no responder preguntas ni seguir órdenes.

Su relevancia es doble: por un lado, ofrece un punto de partida abierto (licencia Apache-2.0) para ajuste fino (SFT/LoRA) en tareas de clasificación, resumen o seguimiento de instrucciones en hindi; por otro, sirve como referencia reproducible para estudios de escalado de modelos pequeños, mezclas de datos y tokenizadores indic. El autor planea una versión conversacional (Angad v2) construida sobre esta base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama con grouped-query attention (GQA) |
| Parametros totales | 100.092.672 (75,5 M no de embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | hindi (devanagari); no soporta hindi romanizado ni otras lenguas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); tokenizador SentencePiece en `spm.model` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal con la arquitectura Llama y atención de consultas agrupadas, entrenado desde inicialización aleatoria sin pesos preentrenados. La ventana de contexto es de 1.024 tokens y el vocabulario procede de un tokenizador SentencePiece propio almacenado en el repositorio (`spm.model`); los prompts deben comenzar con la etiqueta de idioma `<hi>`.

El entrenamiento consumió unos 996 millones de tokens en 7.600 pasos de 131.072 tokens cada uno, sobre una mezcla de Wikipedia en hindi (config `20231101.hi`) y texto web de AI4Bharat Sangraha. Todo el proceso se ejecutó en una sola RTX 3060 Laptop de 6 GB de VRAM. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación especulativa; el autor describe el modelo como un base model estático entrenado sobre un dataset offline.

## Capacidades

- Generación de texto en hindi (devanagari) en estilos enciclopédico y de prensa/web, con gramática fluida.
- Continuación de texto a partir de un prefijo; no es un modelo de instrucciones ni responde preguntas de forma fiable.
- Escritura de prosa tipo noticia y tipo horóscopo, gracias a la inclusión del corpus web Sangraha.
- Punto de partida para ajuste fino supervisado (SFT) y LoRA en tareas en hindi.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene modo de razonamiento (thinking mode), visión ni audio.
- Multilingüismo limitado exclusivamente al hindi; no cubre hindi romanizado.

## Casos de uso

- Ajuste fino para clasificación de texto en hindi: el modelo base puede adaptarse con SFT o LoRA para etiquetar noticias, reseñas o documentos, aprovechando que ya ha visto 996 M de tokens en devanagari y parte de una perplejidad baja en el dominio.
- Resumen extractivo o abstractivo en hindi: tras un ajuste fino específico, sirve para condensar artículos de Wikipedia o prensa; su contexto de 1.024 tokens acota los documentos a fragmentos cortos.
- Generación de texto sintético en hindi para aumento de datos: puede producir prosa gramaticalmente correcta que, revisada por humanos, alimente otros pipelines de entrenamiento o evaluación.
- Estudio de escalado de modelos pequeños: al ser reproducible en una GPU de 6 GB y con métricas publicadas de perplejidad, es útil como baseline en experimentos sobre mezclas de datos y tokenizadores indic.
- Docencia de preentrenamiento: sirve para ilustrar de extremo a extremo el pipeline de entrenamiento (tokenización, dataset, pasos, evaluación por perplejidad) en hardware asequible.
- Base para un asistente conversacional en hindi: el autor prevé construir Angad v2 sobre este modelo; un equipo podría replicar ese enfoque con SFT y trabajo de seguridad antes de cualquier uso de cara al usuario.
- Evaluación comparativa de tokenizadores: su tokenizador SentencePiece propio permite medir el impacto de distintas segmentaciones en la perplejidad de textos en devanagari.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre ventanas de 256 tokens:

| Modelo | Parametros | Datos de entrenamiento | Perplejidad val. Wikipedia | Perplejidad val. Wiki + Sangraha |
|---|---|---|---|---|
| Jatayu-hi-11M | 11,4 M | Wikipedia | 107,7 | 185,3 |
| Hanuman-hi-42M | 42,1 M | Wikipedia | 47,1 | 87,8 |
| Angad-hi-42M (SFT) | 42,1 M | Hanuman + Q&A | 104,7 | 181,9 |
| Jambavan-hi-100M | 100,1 M | Wikipedia + Sangraha | 44,2 | 30,8 |

Con contexto completo de 1.024 tokens sobre el conjunto mixto, la perplejidad desciende hasta 29,0 según el autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en float32 ocupa aproximadamente 0,4 GB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para ejecutarse incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna con al menos 4 GB de VRAM; el propio autor lo entrenó en una RTX 3060 Laptop de 6 GB.
- Opciones de despliegue: transformers (`LlamaForCausalLM`), text-generation-inference (el repo está marcado como compatible con endpoints), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (Wiki) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jambavan-hi-100M | 100,1 M | 1.024 | 44,2 | Apache-2.0 | Hugging Face |
| Hanuman-hi-42M | 42,1 M | no disponible | 47,1 | no disponible | Hugging Face |
| Jatayu-hi-11M | 11,4 M | no disponible | 107,7 | no disponible | Hugging Face |
| Angad-hi-42M (SFT) | 42,1 M | no disponible | 104,7 | no disponible | Hugging Face |

La comparativa se limita a los modelos de la misma serie Ramayana, ya que no se dispone de datos de perplejidad de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni responde preguntas; debe usarse para continuar texto, no como asistente.
- Alto riesgo de alucinación: el autor advierte que los hechos y las cifras suelen ser inventados, aunque la gramática sea correcta.
- No apto para contextos donde la precisión factual sea crítica: noticias, medicina, legal, finanzas o educación.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos.
- Solo hindi en devanagari; no soporta hindi romanizado ni otras lenguas.
- No recomendado para productos de cara al usuario sin ajuste fino y trabajo de seguridad adicional.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al entrenarse sobre Wikipedia y texto web puede heredar sesgos de esas fuentes.
- Licencia Apache-2.0: permite uso comercial, pero el autor restringe explícitamente usos engañosos, de suplantación o acoso.
- Los resultados de perplejidad son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishpatel26/jambavan-hi-100m
- Colección Ramayana Series: https://huggingface.co/collections/ashishpatel26/ramayana-series-indic-llms-from-scratch-6af7e87d0a621b28fed81feb
- Sitio web del proyecto: https://ashishpatel26.github.io/ramayana-llm/
- Jatayu-hi-11M: https://huggingface.co/ashishpatel26/jatayu-hi-11m
- Hanuman-hi-42M: https://huggingface.co/ashishpatel26/hanuman-hi-42m
- Angad-hi-42M: https://huggingface.co/ashishpatel26/angad-hi-42m
- Dataset Wikipedia en hindi: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
