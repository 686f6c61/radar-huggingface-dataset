# EryriLabs/gemma-4-e4b-cymraeg-v4

## Resumen

EryriLabs/gemma-4-e4b-cymraeg-v4 es un ajuste fino conversacional en galés (cymraeg) del modelo Gemma 4 E4B de Google, un modelo de "4B efectivos" diseñado para dispositivos con recursos limitados (móviles, portátiles, placas tipo Raspberry Pi). El modelo mantiene el inglés como idioma de trabajo y responde en el idioma del usuario, con especial énfasis en un galés natural: mutaciones correctas, registro ti/chi consistente y vocabulario idiomático.

La arquitectura subyacente es Gemma 4 (`model_type: gemma4`, clase `Gemma4ForConditionalGeneration`), un modelo multimodal de tipo image-text-to-text que, en esta versión, se distribuye como pesos completos fusionados en bf16 más dos adaptadores LoRA. El entrenamiento se realizó en dos etapas: preentrenamiento continuado (CPT) sobre 43,8 millones de tokens de galés y ajuste supervisado sobre instrucciones en galés, con LoRA de rango 128 sobre las proyecciones q, k, v, o, gate, up y down, y embeddings entrenados en completo.

Su relevancia actual radica en que demuestra que un ajuste fino serio de un idioma de bajos recursos como el galés es viable sobre un modelo pequeño y desplegable en el borde, con licencia Apache-2.0 y fuentes de datos abiertas (mayoritariamente de techiaith en la Universidad de Bangor y del sector público galés), lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma 4 (`model_type: gemma4`, clase `Gemma4ForConditionalGeneration`), con canal de pensamiento (etiquetas think) |
| Parametros totales | 6,9B (según la model card: 6.9B parámetros, de los cuales 950M entrenables durante el ajuste) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó secuencias de 2048 tokens; no se especifica la ventana máxima del modelo) |
| Tipos de cuantizacion | bf16 (pesos fusionados); versiones GGUF cuantizadas en el repositorio hermano `EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF`; el entrenamiento usó base 4-bit (QLoRA) |
| Idiomas soportados | galés (cy) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados bf16) + dos adaptadores LoRA |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un modelo multimodal image-text-to-text de Gemma 4 con un tamaño nominal de "4B efectivos" y 6,9B parámetros reales según la model card. La carga debe hacerse con la clase `Gemma4ForConditionalGeneration` y `transformers >= 5.15`; la model card advierte explícitamente de que usar la clase unificada `Gemma4Unified...` (pensada para el 12B) no lanza error pero descarta silenciosamente tensores, devolviendo un modelo parcialmente aleatorio que aún genera texto fluido. Gemma 4 incorpora un canal de pensamiento (etiquetas think) que este ajuste recomienda mantener desactivado, ya que fue entrenado y evaluado con el razonamiento apagado.

El entrenamiento consta de dos etapas con LoRA. La etapa 1 (preentrenamiento continuado) partió de un corpus de 85.269 documentos y 78.002.622 tokens, del que se entrenó sobre 43.835.392 tokens seleccionados aleatoriamente tras un shuffle global para que todas las fuentes quedaran representadas en proporción. Se usó rsLoRA con r=128, alpha=32, dropout 0, sobre las proyecciones q, k, v, o, gate, up y down, más `embed_tokens` entrenado en completo vía `modules_to_save` (con `lm_head` atado a esa matriz). Fueron 950M de parámetros entrenables (279M de LoRA + 671M de embedding), con learning rate 1e-4 para LoRA y 1e-5 para embeddings, schedule coseno con 2% de warmup, 668 pasos de optimizador, longitud de secuencia 2048, batch 32x1, precisión bf16 sobre base 4-bit (QLoRA) y 1 época. El dimensionado se basó en un benchmark medido de 20 pasos (6.100 tokens/s sostenidos, 48,2 GB de VRAM pico). La etapa 2 es un ajuste supervisado (SFT) sobre instrucciones en galés; la model card proporcionada se corta al inicio de esa sección, por lo que los hiperparámetros de la etapa 2 no están disponibles.

## Capacidades

- Generación de texto conversacional en galés e inglés, respondiendo en el idioma del usuario.
- Galés natural con mutaciones correctas, registro ti/chi consistente y vocabulario idiomático.
- Capacidad multimodal de entrada imagen-texto heredada de la arquitectura Gemma 4 (`image-text-to-text` en los tags), aunque la model card no detalla el uso de visión en este ajuste.
- Canal de pensamiento (etiquetas think) presente en la arquitectura, pero entrenado y evaluado con el pensamiento desactivado; se recomienda mantenerlo apagado.
- Redacción y respuesta a preguntas de uso general en galés e inglés.
- Compatible con `text-generation-inference` y `endpoints_compatible` según los tags del repositorio.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).

## Casos de uso

- Atención al cliente en galés: el modelo puede gestionar conversaciones multi-turno en galés con registro consistente (ti/chi) y responder en inglés si el usuario cambia de idioma, gracias a su ajuste específico en instrucciones conversacionales en galés.
- Despliegue en el borde sin conexión: con los GGUF del repositorio hermano, el modelo corre en llama.cpp y LM Studio con 5 a 9 GB de memoria, lo que permite asistentes en galés en portátiles, móviles o placas tipo Raspberry Pi sin acceso a internet.
- Borradores y corrección de textos administrativos en galés: útil para redactar comunicaciones, correos o avisos con mutaciones correctas y vocabulario idiomático, revisando siempre el resultado antes de publicar.
- Traducción asistida inglés-galés: el modelo conserva el inglés y responde en el idioma del usuario, por lo que sirve como apoyo para traducción de textos cotidianos, con revisión humana en contextos donde un error de traducción tenga consecuencias reales.
- Educación y práctica del idioma: conversación libre en galés para practicar registro y vocabulario, con la ventaja de ejecutarse localmente y sin coste de API.
- Concienciación sobre fraudes (componente presente en los datos de instrucción): el modelo puede apoyar respuestas sobre fraudes si los datos concretos (números de contacto, nombres de organizaciones, rutas de denuncia) se inyectan por system prompt o contexto recuperado, no desde la memoria del modelo.
- Prototipado de asistentes bilingües en administraciones públicas galesas: licencia Apache-2.0 y fuentes de datos con licencias que permiten uso comercial (ODC-By 1.0, CC-BY-4.0, OGL v3, CC0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5 a 9 GB de memoria con los GGUF cuantizados (dato de la model card para llama.cpp y LM Studio); en bf16 los pesos fusionados ocupan aproximadamente 13,8 GB (6,9B parámetros x 2 bytes), más overhead de contexto.
- Entrenamiento: 48,2 GB de VRAM pico medidos en el benchmark de 20 pasos con QLoRA 4-bit.
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs de consumo con 16 GB o más en bf16 y en GPUs de 8 GB o más con cuantización GGUF.
- Cabe en GPU de consumo: sí, con cuantización GGUF en GPUs de 8 GB o más; en bf16 requiere al menos 16 GB.
- Opciones de despliegue: transformers (`Gemma4ForConditionalGeneration`, `transformers >= 5.15`), llama.cpp, LM Studio y text-generation-inference (según los tags).
- Latencia y throughput estimados: no disponible para inferencia; durante el entrenamiento se midieron 6.100 tokens/s sostenidos en la GPU de entrenamiento.
- Muestreo recomendado (LM Studio / llama.cpp): temperature 0.3, top_p 0.9, min_p 0.05, repeat_penalty 1.05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EryriLabs/gemma-4-e4b-cymraeg-v4 | 6,9B (4B efectivos) | no disponible | cy, en | Apache-2.0 | Ajuste en galés sobre Gemma 4 E4B, con GGUF para el borde |
| google/gemma-4-E4B-it | 6,9B (4B efectivos) | no disponible | multilingüe (no detallado) | Apache-2.0 | Modelo base; rendimiento específico en galés no disponible |
| Otros ajustes de Gemma 4 E4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- No está destinado a asesoramiento legal, médico o financiero.
- No debe usarse en contextos donde una traducción incorrecta al galés o un dato incorrecto sobre fraudes conlleve riesgo real sin revisión humana.
- Los datos sobre fraudes (números de contacto, organizaciones, rutas de denuncia) deben aportarse vía system prompt o contexto recuperado, no confiar en la memoria del modelo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la model card no aporta tasas medidas.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: solo galés e inglés; no se detalla el rendimiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial; las fuentes de datos tienen licencias propias (ODC-By 1.0, CC-BY-4.0, OGL v3, CC0) que exigen reproducir atribuciones donde corresponda.
- Caveat técnico crítico: cargar con la clase unificada `Gemma4Unified...` en lugar de `Gemma4ForConditionalGeneration` produce un modelo parcialmente aleatorio sin error visible; verificar claves faltantes o inesperadas al cargar.
- Mantener el canal de pensamiento (etiquetas think) desactivado: algunos clientes pueden agotar el presupuesto de tokens razonando y devolver una respuesta vacía.
- Requiere `transformers >= 5.15`; versiones anteriores no tienen el tipo de modelo `gemma4`.
- La ventana de contexto máxima no está especificada; el entrenamiento usó secuencias de 2048 tokens.

## Enlaces

- Repositorio principal: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Versiones GGUF: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Datasets citados: HuggingFaceFW/fineweb-2, techiaith/cardiff-university-tm-en-cy, techiaith/llyw-cymru-cy-ogl, techiaith/cofnodycynulliad_en-cy, techiaith/banc-trawsgrifiadau-bangor (referenciados en la model card; no se proporcionan URLs directas)
- Documentos internos citados en la model card: `DATA-CARD-v4.md`, `corpus_report.json`, `README-stopthinkfraud.md` (incluidos en el repositorio)
