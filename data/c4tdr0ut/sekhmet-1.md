# c4tdr0ut/Sekhmet-1

## Resumen

Sekhmet-1 es un modelo de lenguaje conversacional de 24.011.361.280 parámetros (aproximadamente 24B) desarrollado por Catdrout Technologies AB y publicado por el usuario `c4tdr0ut` en Hugging Face. Se trata de un fine-tune mediante LoRA/QLoRA del modelo `dphn/Dolphin-Mistral-24B-Venice-Edition`, que a su vez deriva de Mistral-Small-3.2-24B. El modelo se presenta explícitamente como "uncensored" y "unaligned": su objetivo declarado es ofrecer una experiencia conversacional estilo Grok, con un tono franco y sin rechazos por parte del proveedor, ejecutable en infraestructura propia y sin límites de uso.

El entrenamiento se realizó en dos fases: un ajuste supervisado (SFT) sobre unas 3.600 conversaciones multiturno del dataset `c4tdr0ut/grok-oss-sft` para adoptar el comportamiento y el tono de Grok, seguido de una fase de Direct Preference Optimization (DPO) sobre 500 pares de preferencias del dataset `c4tdr0ut/unalign` para reducir aún más los rechazos y empujar al modelo hacia la complacencia. El adaptador LoRA se fusionó con los pesos base y se publicó como modelo de 16 bits, junto con cuantizaciones GGUF para inferencia local.

La relevancia del modelo es doble: por un lado, es la primera publicación de Catdrout Technologies AB orientada a uso en producción, con un modelo "mini" destilado en preparación; por otro lado, sirve como caso de estudio para investigación en alineamiento y seguridad, ya que documenta de forma explícita cómo un proceso de fine-tuning elimina el comportamiento de rechazo. La arquitectura es la de Mistral (decoder-only causal), la licencia figura como "other" con una nota interna que apunta a Apache 2.0 pendiente de confirmar, y el idioma principal es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Mistral) |
| Parámetros totales | 24.011.361.280 (~24B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16 bits (pesos publicados); GGUF (cuantizaciones no especificadas) |
| Idiomas soportados | Inglés (principal); otros idiomas heredados del modelo base, sin probar |
| Licencia | other (la model card sugiere Apache 2.0 pendiente de confirmar) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Sekhmet-1 es un transformer decoder-only causal de la familia Mistral, derivado de Mistral-Small-3.2-24B a través del fine-tune intermedio `dphn/Dolphin-Mistral-24B-Venice-Edition` (revisión fijada `b23ff40b4a25e4f93de432bd896d4464479a9f79`). El entrenamiento se estructuró en dos etapas sobre el modelo base: primero un SFT con LoRA/QLoRA sobre aproximadamente 3.600 conversaciones multiturno del corpus `c4tdr0ut/grok-oss-sft`, generadas localmente con un estilo Grok 3.x–4.x y filtradas; después, un DPO sobre 500 pares de preferencias del dataset `c4tdr0ut/unalign`. El adaptador resultante se fusionó en los pesos base y se publicó en 16 bits, además de versiones GGUF para ejecución local.

La innovación técnica declarada no reside en la arquitectura, sino en el proceso de desalineamiento deliberado: la combinación de SFT con conversaciones de estilo Grok y DPO orientado a la complacencia produce un modelo que no rechaza peticiones de forma fiable. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni innovaciones como decodificación especulativa o atención lineal. Tampoco se especifica la longitud de contexto soportada, que queda como no disponible.

## Capacidades

- Generación de texto conversacional multiturno con tono franco y sin rechazos por parte del proveedor.
- Chat abierto, brainstorming y escritura creativa, incluidos temas maduros, oscuros o controvertidos.
- Roleplay e ficción interactiva con temáticas adultas.
- Ayuda con código, explicación de conceptos y preguntas y respuestas generales.
- Red-teaming y investigación en alineamiento y seguridad: el modelo permite estudiar cómo el fine-tuning elimina el comportamiento de rechazo.
- Base para fine-tuning posterior o destilación (el modelo `Sekhmet-1-mini` está anunciado).
- Backend para aplicaciones autoalojadas, siempre que el despliegador añada su propia moderación, control de acceso y verificación de edad.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Chat autoalojado sin límites de uso: el modelo está pensado para adultos que quieren un asistente general sin rechazos del proveedor ni límites de tasa, ejecutado en hardware propio o en infraestructura controlada; su tamaño de 24B permite desplegarlo en una GPU de 80 GB o en configuraciones cuantizadas.
- Escritura creativa con temáticas adultas: ficción interactiva, roleplay y narrativa con material oscuro o controvertido, donde otros asistentes aplican filtros; el tono Grok-like y la ausencia de alineamiento de seguridad lo hacen adecuado para este nicho.
- Investigación en alineamiento y seguridad: servir como sujeto de estudio para analizar cómo el SFT y el DPO modifican la tasa de rechazo, comparando respuestas con el modelo base Dolphin-Mistral-24B-Venice-Edition y con asistentes alineados.
- Red-teaming de sistemas propios: generar respuestas provocadoras, sarcásticas u opinativas para probar la robustez de filtros de moderación y clasificadores de toxicidad en pipelines de despliegue.
- Asistente de programación y Q&A general en entornos internos: ayuda con código, explicación de conceptos y consultas técnicas, con la salvedad de que las respuestas deben verificarse por el riesgo de alucinación.
- Base para fine-tuning o destilación: punto de partida para adaptaciones posteriores o para el futuro `Sekhmet-1-mini`, que busca reducir requisitos de memoria y cómputo.
- Backend de aplicaciones autoalojadas con moderación propia: integración en productos internos donde el despliegador añade control de acceso, verificación de edad y filtros de contenido, dado que el modelo no incorpora salvaguardas.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada para Sekhmet-1 con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 48 GB solo para pesos, más overhead de contexto y KV cache; en la práctica requiere GPUs de 80 GB para contexto largo.
- Cuantizaciones GGUF: el repositorio incluye versiones GGUF, lo que permite reducir la huella de memoria; los niveles concretos de cuantización no están especificados en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para 16 bits con contexto amplio; GPUs consumer de 24 GB (RTX 4090) solo viables con cuantización agresiva y contexto reducido.
- ¿Cabe en GPU consumer? Con cuantización GGUF de 4 bits es plausible en GPUs de 24 GB, aunque los requisitos exactos no se detallan.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante los GGUF publicados; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sekhmet-1 | ~24B | No disponible | other (Apache 2.0 pendiente) | Fine-tune no alineado de Dolphin-Mistral-24B-Venice-Edition; SFT + DPO; GGUF disponible |
| dphn/Dolphin-Mistral-24B-Venice-Edition | ~24B | No disponible | No disponible | Modelo base del que deriva Sekhmet-1; ya es un fine-tune sin censura |
| Mistral-Small-3.2-24B | ~24B | No disponible | No disponible | Modelo original de la familia; alineado y con salvaguardas estándar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de alineamiento de seguridad: el modelo fue entrenado deliberadamente para no rechazar; se espera que cumpla peticiones dañinas, poco éticas o ilegales que otros asistentes rechazarían. El rechazo no es un comportamiento fiable.
- Alucinación: puede inventar datos con seguridad y el tono estilo Grok puede hacer que respuestas erróneas suenen autoritarias; es especialmente peligroso en temas médicos, legales, químicos, eléctricos y otros sensibles para la seguridad.
- Sesgos y toxicidad: los datos de entrenamiento son conversaciones generadas por modelos solo filtradas, no curadas para equidad; pueden arrastrar sesgos de los modelos originales y rasgos estilísticos como lenguaje soez, sarcasmo y opiniones provocadoras, con estereotipos y visiones sesgadas en temas políticos y sociales.
- Idiomas: el inglés es el idioma principal; el resto de idiomas heredados del modelo base no han sido probados.
- Licencia: figura como "other" y la propia model card indica que debe verificarse contra la licencia del modelo base y los términos del dataset; el uso comercial no está garantizado sin esa comprobación.
- Uso en producción: requiere moderación propia, control de acceso y verificación de edad; no debe exponerse a menores o usuarios vulnerables sin salvaguardas adicionales.
- Usos prohibidos por el autor: contenido sexual con menores, ayuda operativa para armas de destrucción masiva o violencia, acoso, fraude, malware, desinformación a gran escala y consejo médico, legal o financiero que se vaya a seguir sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Sekhmet-1
- Modelo base: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Dataset SFT: https://huggingface.co/datasets/c4tdr0ut/grok-oss-sft
- Dataset DPO: https://huggingface.co/datasets/c4tdr0ut/unalign
- Referencia arXiv citada en los tags: https://arxiv.org/abs/1910.09700
- Demo y API alojadas: no disponibles (marcadas como TODO en la model card)
