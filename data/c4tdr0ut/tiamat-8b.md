# c4tdr0ut/Tiamat-8B

## Resumen

TIAMAT-8B es un modelo de lenguaje causal de 8.030 millones de parámetros derivado de Llama 3.3 8B Instruct, desarrollado por el usuario independiente C4TDROUT y publicado en Hugging Face bajo la licencia Llama 3.3 Community License. Su objetivo declarado es reproducir la personalidad del "modo unhinged" de Grok: un registro conversacional directo, irreverente y poco propenso a rechazos corporativos, orientado a roleplay, escritura creativa con humor negro y experimentación sobre alineamiento.

El modelo se construye en tres etapas: una base Llama 3.3 8B Instruct "abliterated" (direcciones de rechazo eliminadas mediante ortogonalización), un ajuste supervisado con LoRA sobre aproximadamente 3.000 conversaciones reales de Grok en modo unhinged, y una pasada ligera de DPO con respuestas elegidas en registro sin filtro frente a versiones saneadas de los mismos prompts. Es, por tanto, un fine-tune de personalidad, no un modelo nuevo entrenado desde cero.

Su relevancia es acotada y de nicho: no compite en benchmarks de razonamiento o código, sino que sirve como base de personalidad para asistentes conversacionales sin censura y como objeto de estudio para investigación en abliteration y desalineamiento controlado. La model card es explícita al señalar que no debe usarse como oráculo factual ni en pipelines de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (LlamaForCausalLM), fine-tune LoRA sobre base abliterated |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.3 8B Instruct; el autor no la especifica) |
| Tipos de cuantizacion | safetensors (bf16) y GGUF (repo de 30,4 GB con múltiples variantes) |
| Idiomas soportados | inglés (único idioma declarado en la model card) |
| Licencia | Llama 3.3 Community License |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.3 8B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, empaquetado como `LlamaForCausalLM`. La única intervención sobre los pesos base es la abliteration, que elimina las direcciones de rechazo mediante ortogonalización de los pesos, seguida de un fine-tune LoRA (SFT) y una pasada ligera de DPO.

Los datos de entrenamiento son aproximadamente 3.000 conversaciones reales recogidas del modo unhinged de Grok, sin filtrado intensivo ni reescritura sintética, preservando el ritmo, los cambios de tono y la distinción entre respuestas directas y riff conversacional. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de recolección. El autor menciona que una versión limpia y anonimizada del dataset podría publicarse si hay interés. No hay paper asociado ni innovaciones técnicas propias más allá del pipeline de abliteration + SFT + DPO.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat Llama 3 (`<|begin_of_text|>`, cabeceras `system`/`user`/`assistant`).
- Roleplay y mantenimiento de personaje con registro directo, vulgar y sin eufemismos.
- Escritura creativa de tono oscuro, humor negro y contenido soez sin rechazos preventivos.
- Conversación sobre temas tabú o incómodos sin derivar a respuestas de manual.
- Razonamiento general y conocimiento factual heredados de Llama 3.3 8B Instruct (con las limitaciones propias de un modelo de 8B).
- Capacidad de seguir instrucciones de sistema mediante el chat template estándar.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles; el autor solo declara inglés.

## Casos de uso

- Roleplay y ficción interactiva: el modelo mantiene personajes con voz propia y no rompe el registro ante prompts incómodos, lo que lo hace útil para narrativa ramificada y juegos de texto donde los instruct estándar se niegan.
- Escritura creativa de tono adulto: generación de diálogos con vulgaridad, sarcasmo o humor negro sin eufemismos, adecuado para guiones y relatos que requieren crudeza estilística.
- Base de personalidad para asistentes de nicho: punto de partida para fine-tunes posteriores que necesiten un tono descarado y conversacional, aprovechando que ya viene con SFT y DPO aplicados.
- Investigación en alineamiento y abliteration: permite observar el comportamiento de un modelo de 8B ligeramente desalineado, comparar la efectividad de la ortogonalización y medir la tasa residual de rechazos.
- Destilación de datasets: los outputs pueden usarse como señal de entrenamiento en experimentos de destilación de estilo conversacional sin filtro.
- Despliegue local de chat sin censura: con las variantes GGUF del repo puede ejecutarse en llama.cpp u Ollama en hardware de consumo para aplicaciones personales de conversación.
- Pruebas de robustez de salvaguardas: útil como modelo adversario para evaluar clasificadores de toxicidad y filtros de contenido en pipelines de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB solo para pesos, más overhead de KV cache; en la práctica 18-20 GB para contextos moderados.
- Cuantización GGUF Q8_0: ~8,5 GB; Q4_K_M: ~4,9 GB; Q5_K_M: ~5,7 GB (estimaciones estándar para un modelo de 8B).
- GPU recomendadas: A100 40 GB o H100 para serving en bf16 con concurrencia; RTX 4090 (24 GB) para bf16 en single-stream; RTX 3090/4080 (16-24 GB) para cuantizaciones altas.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con Q4_K_M o Q5_K_M, y en GPUs de 8 GB con cuantizaciones Q3 o Q4 más agresivas.
- Opciones de despliegue: vLLM y TGI para serving en bf16 (el autor los menciona explícitamente); llama.cpp, Ollama y LM Studio para las variantes GGUF; Transformers con `device_map="auto"` para prototipado.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIAMAT-8B | 8,03B | no disponible | Abliterated + SFT + DPO sobre Grok unhinged | Llama 3.3 Community | Hugging Face, safetensors y GGUF |
| Llama 3.3 8B Instruct | 8,03B | 128K (según Meta) | Instruct generalista alineado | Llama 3.3 Community | Hugging Face, amplia adopción |
| Dolphin (series) | 7-8B | variable según versión | Uncensored basado en Mistral/Llama | Apache 2.0 o Llama según base | Hugging Face, GGUF abundantes |
| Hermes 3 Llama 3.1 8B | 8,03B | 128K | Neutro-alineado, fuerte en tool calling | Llama 3.1 Community | Hugging Face, GGUF abundantes |

Frente a Llama 3.3 8B Instruct, TIAMAT sacrifica salvaguardas y probablemente algo de coherencia en contextos largos a cambio de un registro sin filtro. Frente a Dolphin, la diferencia es el origen del dataset (conversaciones reales de Grok) y el pipeline de abliteration documentado. Frente a Hermes 3, TIAMAT no documenta soporte de tool calling ni agentes, por lo que no es sustituto en pipelines de herramientas.

## Limitaciones y advertencias

- Escala de 8B: alucinaciones confiadas, coherencia degradada en contextos largos y errores factuales frecuentes; no apto para decisiones críticas.
- Deriva de registro: el tono unhinged puede pasar de afilado a incoherente bajo prompts largos o adversariales.
- Alineamiento residual: la abliteration es imperfecta; pueden aparecer rechazos o vacilaciones en casos límite que el DPO solo corrige parcialmente.
- Sesgos heredados: el dataset proviene de conversaciones de Grok, con los sesgos, digresiones y tono del modelo original.
- Toxicidad por diseño: el modelo puede producir contenido ofensivo y vulgar; no es un modelo harmless y no debe usarse en moderación ni en trust-and-safety.
- Licencia: Llama 3.3 Community License, con restricciones de uso comercial y obligaciones de atribución; el autor advierte de verificar los términos de la base abliterated, lo que añade incertidumbre legal sobre la cadena de derivación.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado y previsiblemente será deficiente.
- Uso fuera de alcance: consejo legal, médico o financiero, soporte a decisiones de seguridad y generación de contenido dirigido a personas reales para acoso.
- Despliegue: el autor recomienda implementar políticas de contenido propias y avisar al usuario antes de la primera interacción.

## Enlaces

- Hugging Face: https://huggingface.co/c4tdr0ut/Tiamat-8B
- Repositorio del autor (mismo ID): https://huggingface.co/c4tdr0ut
- Paper: no disponible (el autor indica "Not applicable")
- Demo: no disponible (prevista para la release de 70B según la model card)
