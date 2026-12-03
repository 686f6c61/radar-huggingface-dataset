# DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf

## Resumen

Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-GGUF es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario DavidAU en Hugging Face. Se distribuye exclusivamente en formato GGUF y está pensado para su uso con llama.cpp. El modelo parte de una arquitectura de mezcla de expertos (MoE) dispersa de 26.070.385.152 parámetros totales, con 128 expertos y 8 activados por token, y una licencia Apache 2.0.

El autor describe un proceso de ajuste en dos etapas con siete conjuntos de datos sobre una base "heretic" (abliterated/uncensored), orientado a modificar el razonamiento y el conocimiento del modelo. La versión "Warp Speed" reduce el bucle del transformer a una sola pasada, lo que según la model card eleva el rendimiento a 225-235 tokens por segundo en una RTX 5090 con cuantización Q4_K_M, a costa de reducir los parámetros activos efectivos a aproximadamente 1.5B.

El modelo incorpora un sistema propietario denominado "Turbo Brilliance" con 27 modos de razonamiento, 27 modos de instrucción y 9 modos de razonamiento "xhigh", además de "AI Constructs" (15), "Super AI Constructs" (5) y "AGI Constructs" (21). Estos mecanismos se activan mediante palabras clave en el prompt y buscan condicionar el comportamiento del modelo antes de que empiece a generar. El pipeline declarado es image-text-to-text y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) dispersa, transformer con bucle (looping transformer); 128 expertos, 8 activados por token |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 1.5B (según el autor, tras reducir a un solo bucle en la versión "Warp Speed"; el modelo base se describe como 26B-A5B con 5.4B efectivos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el autor menciona Q4_K_M en sus pruebas); no se detallan el resto de variantes subidas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 55.5 GB); el modelo base se distribuye en bfloat16 según los tags |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso con 128 expertos y 8 activados por token, construido sobre un transformer con bucle: 16 capas interiores procesadas tres veces, con capas internas y externas procesadas una sola vez. Según el autor, esto daría un equivalente a 26B-A3B, pero las especificaciones del creador del modelo base lo cifran en 5.4B efectivos. La variante "Warp Speed" de DavidAU reduce el bucle a una sola pasada, lo que rebaja los parámetros activos a unos 1.5B y multiplica la velocidad de generación.

El ajuste fino se realizó en dos etapas con siete conjuntos de datos mediante Unsloth, partiendo de una base "heretic" (abliterated/uncensored). La etapa 1 empleó cinco conjuntos de datos "HEAVY DECKARD"; la etapa 2 se centró en modificación de razonamiento y conocimiento con dos conjuntos adicionales. El autor afirma que el razonamiento resultante es más compacto (la mitad o menos) y, en algunos aspectos, más capaz. No se detallan el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo RLHF o DPO. El sistema "Turbo Brilliance" y los "AI Constructs" son mecanismos de prompt/instrucción añadidos por el autor, no componentes arquitectónicos del modelo.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modos "thinking" y modos "xhigh" (9 modos de razonamiento de alta intensidad según el autor).
- Generación de código (etiqueta "coder" y "Coder AI Construct").
- Escritura creativa, ficción, guiones y roleplaying en múltiples géneros.
- 27 modos de razonamiento y 27 modos de instrucción activables mediante palabras clave en el prompt.
- 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs: perfiles de comportamiento de 2000-4000+ tokens que condicionan el estilo y las habilidades del modelo.
- Soporte declarado de pipeline image-text-to-text (capacidad multimodal según el pipeline, aunque no se detallan los módulos de visión).
- Capacidades multilingües limitadas a inglés y chino.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el autor menciona un "Agent AI Construct".

## Casos de uso

- Escritura creativa y ficción: el modelo incorpora modos específicos para narrativa, guiones y roleplaying, con constructs dedicados a estilos y personajes, lo que permite generar textos largos y coherentes con una voz consistente.
- Asistencia a desarrolladores: la etiqueta "coder" y el "Coder AI Construct" permiten usar el modelo para generación y explicación de código dentro de un flujo de trabajo con llama.cpp.
- Roleplaying y simulación de personajes: los AI Constructs de 2000-4000+ tokens permiten mantener personajes con patrones de comportamiento definidos durante conversaciones largas.
- Razonamiento compacto en producción: la reducción del razonamiento a la mitad o menos y la velocidad de 225-235 t/s en Q4_K_M lo hacen adecuado para tareas de razonamiento con requisitos de latencia ajustados.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés o chino, aunque la longitud de contexto no está documentada y conviene validarla antes de desplegarlo.
- Experimentación e investigación: al ser un fine-tune "uncensored"/abliterated con licencia Apache 2.0, es útil para estudiar el efecto de ajustes de comportamiento y de los sistemas de instrucción por palabras clave.
- Generación de contenido sin restricciones de alineamiento: el carácter "heretic" del modelo lo orienta a casos donde se requiere menor filtrado, siempre con las cautelas legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de velocidad: 225-235 tokens por segundo en una RTX 5090 con cuantización Q4_K_M, frente a los 80-100 t/s del modelo base en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 55.5 GB y el autor prueba con Q4_K_M, lo que sitúa la inferencia práctica en el rango de una GPU de consumo de gama alta.
- GPU recomendadas: RTX 5090 según las pruebas del autor; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 con Q4_K_M; no se confirman otros modelos.
- Opciones de despliegue: llama.cpp (versión de noviembre de 2026 o posterior, build B12600+ según el autor); VLLM se menciona para el cambio de palabras clave; no se confirma soporte de Ollama ni TGI.
- Latencia y throughput: 225-235 t/s en Q4_K_M sobre RTX 5090 según el autor; el soporte de MTP (multi-token prediction) no está disponible todavía según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-A1.5B-Warp-Speed (este) | 26B totales / 1.5B activos | no disponible | Apache 2.0 | GGUF | Fine-tune "uncensored" con Turbo Brilliance; 225-235 t/s en RTX 5090 |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / 5.4B efectivos | no disponible | no disponible | bfloat16 | Modelo original; 80-100 t/s en RTX 5090 según el autor |
| Otras variantes de DavidAU sobre el mismo base | 26B totales | no disponible | Apache 2.0 | GGUF | Proyecto DECKARD Heretic relacionado |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune "heretic"/abliterated/uncensored: se ha reducido deliberadamente el alineamiento, por lo que puede generar contenido inapropiado, ofensivo o inseguro.
- Riesgo elevado de alucinación, agravado por los ajustes de razonamiento y conocimiento de la etapa 2 y por la compactación del razonamiento.
- La ventana de contexto no está documentada; no se debe asumir un contexto largo sin verificarlo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Requiere una versión muy reciente de llama.cpp (build B12600+); el soporte de MTP no está disponible.
- El autor advierte explícitamente de que se debe probar con cuidado el caso de uso debido al ajuste en dos etapas.
- La licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" traslada al desplegador la responsabilidad sobre el contenido generado.
- El sistema "Turbo Brilliance" y los "AI Constructs" son mecanismos de prompt propietarios del autor; su comportamiento no está validado de forma independiente.
- Solo 187 descargas y 7 likes en el momento de la consulta: comunidad pequeña y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Proyecto relacionado (modelo del que proceden los quants): https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Página de soporte/FAQ del autor: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
