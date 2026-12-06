# 19algorythms/Montaigne-de-Poche

## Resumen

Le Montaigne de Poche (v0.2) es un modelo de lenguaje de 3.075 millones de parámetros derivado de SmolLM3-3B mediante un fine-tuning QLoRA sobre el texto íntegro de los *Essais* de Michel de Montaigne (dominio público). Lo desarrolla el usuario 19algorythms y se distribuye en formato GGUF cuantizado, empaquetado en dos variantes de personaje: "L'Essayiste" (Q4_K_M, monólogo canónico) y "Le Conversationnel" (Q6_K, diálogo que devuelve preguntas). No es un modelo de propósito general, sino un modelo de personaje literario experimental: su objetivo es generar prosa en francés del siglo XVI con la voz, el escepticismo y la verba del ensayista bordelés.

La relevancia del modelo es acotada pero clara dentro del ecosistema open source: demuestra cómo un QLoRA barato (r=16, alpha=32, dos épocas, siete proyecciones) sobre un modelo pequeño de 3B puede producir un personaje con registro estilístico consistente y desplegable en hardware de consumo. Su licencia Apache-2.0 heredada de SmolLM3-3B facilita su reutilización, aunque el propio autor advierte que el modelo fabula citas y que su utilidad es recreativa y de investigación, no erudita.

El modelo está pensado para ejecutarse en local con Ollama y un `Modelfile` con `num_ctx` de 4096, temperatura 0.65, top_p 0.9 y repeat_penalty 1.12. Su idioma declarado es únicamente el francés, y su pipeline no está especificado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B); no se detalla en la información disponible |
| Parámetros totales | 3.075.098.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en el Modelfile de Ollama) |
| Tipos de cuantización | Q4_K_M (~1,9 GB) y Q6_K (~2,6 GB), generadas con llama.cpp |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 (pesos); herramientas y documentación MIT; corpus en dominio público |
| Formato de pesos | GGUF (repo de 4,4 GB); el fine-tuning se fusionó en fp16 antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.075 millones de parámetros, y se adapta mediante QLoRA con rango 16, alpha 32, dos épocas y siete proyecciones sobre el texto integral de los tres libros de los *Essais*. Tras el entrenamiento se realiza una fusión en fp16 y una cuantización con llama.cpp a Q4_K_M y Q6_K. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del corpus de Montaigne, ni si hubo etapas de RLHF o DPO.

La innovación técnica no reside en la arquitectura, sino en el diseño de personaje: dos prompts de sistema distintos (A y A+) sobre el mismo fine-tuning producen dos comportamientos diferenciados, uno de monólogo ensayístico y otro de diálogo que devuelve preguntas con curiosidad. El prompt A+ se documenta en el archivo `LICENCE_ET_ATTRIBUTION_V2.txt` del repositorio. No se mencionan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto en francés con registro estilístico del siglo XVI, imitando la prosa de los *Essais*.
- Composición de respuestas originales por pregunta, sin citar literalmente los libros según el diseño del prompt.
- Modo conversacional con devolución de preguntas al interlocutor (variante Q6_K, prompt A+).
- Coherencia de personaje sostenida en turnos cortos y medios.
- Manejo retórico de conceptos anacrónicos (tecnología, máquinas, inteligencia artificial) desde la curiosidad y la prudencia del personaje.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al francés declarado; no hay evidencia de otros idiomas.

## Casos de uso

- Instalación educativa sobre la historia de la literatura: el modelo permite a estudiantes dialogar con una recreación estilística de Montaigne para explorar el escepticismo renacentista, siempre con la advertencia de que las citas son pastiche y no fuente.
- Chatbot de museo o exposición literaria: desplegado con Ollama en un equipo modesto, puede atender a visitantes en francés con respuestas breves y coherentes con el personaje, sin requerir infraestructura GPU dedicada.
- Prototipado de personajes históricos: sirve como referencia técnica para equipos que quieran replicar el pipeline QLoRA sobre corpus de dominio público con modelos de 3B y presupuesto reducido.
- Generación creativa de pastiche literario: escritores y guionistas pueden usarlo para producir borradores de prosa arcaizante en francés, que luego se revisan y corrigen manualmente.
- Investigación sobre fidelidad de personaje y alucinación: el propio autor documenta que el modelo fabula citas, lo que lo convierte en un caso de estudio controlado sobre confabulación en modelos pequeños fine-tuneados.
- Demostración de despliegue local en hardware de consumo: con cuantización Q4_K_M (~1,9 GB), cabe en portátiles y mini-PC, útil para talleres y demos sin conexión.
- Pruebas de evaluación de estilo y registro: permite comparar Q4_K_M frente a Q6_K en tareas de consistencia tonal y repetición, con métricas cualitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas automáticas de estilo; solo documenta cualitativamente limitaciones como truncamientos en generación larga y repeticiones más allá de ~200 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con Q4_K_M y 3-4 GB con Q6_K, considerando pesos y caché KV para 4096 tokens.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más; también puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (documentado por el autor con `Modelfile`), llama.cpp; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El autor solo advierte de truncamientos en generación larga y repeticiones a partir de ~200 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Montaigne-de-Poche | 3.075 M | 4096 (recomendado) | Personaje literario francés, QLoRA sobre SmolLM3-3B | Apache-2.0 | GGUF en Hugging Face |
| SmolLM3-3B (base) | 3.075 M | No disponible en esta ficha | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| Otros personajes QLoRA de 3B | No disponible | No disponible | Recreaciones de personaje | Variable | Variable |

La comparación con alternativas de la misma categoría (modelos de personaje fine-tuneados sobre corpus literario) no está disponible en la información proporcionada; no se han identificado en la búsqueda modelos directamente comparables con datos verificables.

## Limitaciones y advertencias

- El modelo fabula sus citas: cualquier referencia a capítulos de los *Essais* es pastiche generado, nunca fuente auténtica.
- Anacronismo por diseño: el personaje murió en 1592 y todo lo que diga sobre el mundo posterior es invención retórica.
- Truncamientos en generación larga y repeticiones a partir de ~200 tokens, según el propio autor.
- Registro variable según el dominio; la calidad del francés del siglo XVI no es uniforme.
- Solo francés declarado; no hay soporte multilingüe documentado.
- Contexto limitado a 4096 tokens en la configuración recomendada.
- Licencia Apache-2.0 en los pesos, pero el uso comercial debe evaluar además las condiciones del corpus (dominio público) y de la documentación (MIT).
- No apto para producción como fuente de información histórica o académica; su valor es recreativo y experimental.
- Riesgo de sesgos derivados del corpus: visión renacentista europea, sin filtros de contenido documentados.

## Enlaces

- Hugging Face: https://huggingface.co/19algorythms/Montaigne-de-Poche
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Referencia de provenance citada en la model card: Couet, A., & Kimi / Moonshot AI (2026). *Construir un Montaigne de poche: fine-tuning de SmolLM3-3B* [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.22792846
- Archivo de prompt y atribución: `LICENCE_ET_ATTRIBUTION_V2.txt` en el repositorio de Hugging Face
