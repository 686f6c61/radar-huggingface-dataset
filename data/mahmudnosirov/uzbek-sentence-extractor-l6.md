# mahmudnosirov/uzbek-sentence-extractor-l6

## Resumen

El modelo `uzbek-sentence-extractor-l6` es un cross-encoder de extracción de frases centrado en consultas, desarrollado por el usuario de Hugging Face mahmudnosirov. Su función es recibir una consulta de búsqueda y un texto, y puntuar cada frase del texto según su relevancia para responder a esa consulta, de modo que solo se conserven los fragmentos útiles. Está pensado como paso de preprocesado para reducir textos largos antes de entregarlos a un LLM, lo que abarata y acelera el contexto de entrada.

Técnicamente es un modelo de token-classification construido sobre `nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, un transformer de 6 capas y 106,8 millones de parámetros destilado de XLM-R Large. Trabaja con ventanas de hasta 512 tokens y devuelve un logit por token que se promedia por frase para obtener una puntuación de relevancia. El autor declara que es unas 10 veces más rápido que XLM-R Large.

El modelo está especializado en uzbeko (tanto en alfabeto latino como cirílico) y ruso, y se entrenó con datos reales de medios y redes de Uzbekistán. Su relevancia actual radica en que ofrece filtrado de contexto de bajo coste para pipelines RAG y de agentes en una familia de idiomas poco cubierta por los modelos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L6, 6 capas, destilado de XLM-R Large) |
| Parametros totales | 106.846.465 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; textos mas largos se procesan en ventanas |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona float16 en GPU y float32 en CPU) |
| Idiomas soportados | uzbeko (latino y cirilico) y ruso |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es `mMiniLMv2-L6-H384-distilled-from-XLMR-Large`, un encoder de 6 capas y dimensión oculta 384 destilado de XLM-R Large. Sobre ella se añade una cabeza de clasificación por token que produce un único logit por token; la puntuación de una frase es la media de los logits de sus tokens. La entrada sigue el formato `<s> query </s></s> text </s>`, con truncación solo en el segundo segmento y ventanas deslizantes para textos que exceden los 512 tokens.

El entrenamiento se realizó en tres fases. Primero, un pase de masked-word training sobre 479 millones de tokens de textos públicos de Telegram y YouTube de Uzbekistán (51% uzbeko latino, 21,5% uzbeko cirílico, 27% ruso). Después, una primera etapa de puntuación de frases con 16,2 millones de pares (consulta, texto) generados por Gemini a partir de 97.423 consultas, con 2,79 mil millones de tokens en una época. La segunda etapa añadió 19,1 millones de pares nuevos con 114.516 consultas en ocho estilos distintos (mismo idioma, otro alfabeto, otro idioma, pregunta, vaga, con erratas, nombre propio y tema cercano no respondido), con etiquetado triple por parte de Gemini y votación mayoritaria. Se usó entropía cruzada binaria por token, AdamW con learning rate 2e-5, weight decay 0.01 y batches de 16.384 tokens, en aproximadamente 52 minutos sobre una RTX PRO 6000.

## Capacidades

- Puntuación de relevancia consulta-frase en uzbeko y ruso, con salida numérica por frase.
- Extracción de fragmentos relevantes de textos largos mediante ventanas deslizantes.
- Manejo de consultas en distintos estilos: preguntas, términos vagos, erratas, nombres propios y temas relacionados pero no respondidos.
- Procesamiento de texto en alfabeto latino y cirílico para uzbeko.
- Integración como paso de preprocesado antes de un LLM (filtrado de contexto).
- Incluye un script `predict.py` con división en frases y agregación de puntuaciones.
- No soporta generación de texto, tool calling ni razonamiento multi-paso; es un modelo discriminativo.

## Casos de uso

- Filtrado de contexto para RAG: dado un fragmento recuperado y la consulta del usuario, se conservan solo las frases que responden a la pregunta antes de pasarlas al LLM generador, reduciendo tokens y ruido.
- Atención al cliente en uzbeko y ruso: se puede usar para seleccionar la parte relevante de conversaciones o artículos de ayuda antes de que un modelo generativo responda.
- Procesamiento de canales de Telegram y YouTube: el modelo se entrenó con este tipo de textos, por lo que es adecuado para extraer noticias o mensajes relevantes de un canal según un tema de interés.
- Búsqueda semántica ligera: puntuar pasajes de un corpus frente a una consulta para reordenar resultados en un buscador interno sin depender de un cross-encoder grande.
- Moderación y resumen selectivo: localizar frases de un documento largo que tratan un tema concreto para revisión humana o resumen posterior.
- Pipeline de agentes con presupuesto de contexto: recortar el contexto de entrada en cada paso del agente, manteniendo solo las frases relevantes para la tarea actual.
- Extracción de información en medios locales: identificar menciones de personas, organizaciones o marcas en textos uzbekos y rusos, dado que el entrenamiento incluyó variantes ortográficas reales de nombres.

## Benchmarks y rendimiento

Evaluación sobre 500 consultas de dos meses excluidos del entrenamiento (septiembre de 2026 y octubre de 2025), con 86.275 pares (consulta, texto) y 835.331 fragmentos, de los cuales 48.341 fueron marcados como relevantes.

| Metrica | Resultado |
|---|---|
| AUC por fragmento (relevante vs no relevante) | 0,972 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos de extracción de frases.

## Requisitos de hardware

- VRAM estimada: en float16, en torno a 0,25 GB de pesos; en float32, alrededor de 0,5 GB. Con overhead de activaciones y batches, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor menciona una RTX PRO 6000 para el entrenamiento, pero la inferencia es muy ligera.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU en float32.
- Opciones de despliegue: `transformers` con `AutoModelForTokenClassification`, el script `predict.py` incluido en el repositorio, y servidores compatibles con endpoints de Hugging Face (el tag `endpoints_compatible` está presente). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor afirma que es 10 veces más rápido que XLM-R Large, pero no se proporcionan cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia |
|---|---|---|---|---|---|
| uzbek-sentence-extractor-l6 | 106,8 M | 512 tokens | Extraccion de frases por consulta | uz, ru | no disponible |
| nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large | 106,8 M | 512 tokens | Encoder general (base) | multilingue | no disponible |
| XLM-R Large | 560 M | 512 tokens | Encoder multilingue general | multilingue | no disponible |

La comparativa se limita al modelo base y a XLM-R Large porque no se dispone de datos de otros extractores de frases específicos para uzbeko. El autor solo aporta la comparación de velocidad (10 veces más rápido que XLM-R Large), sin cifras de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Especializado únicamente en uzbeko y ruso; no se ha validado su comportamiento en otros idiomas.
- Entrenado con etiquetas generadas por Gemini, por lo que hereda los sesgos y errores del modelo anotador.
- El etiquetado se basa en la mayoría de tres anotaciones; puede haber ruido en casos ambiguos.
- Ventana máxima de 512 tokens por pasada; textos largos requieren ventanas y agregación, lo que puede perder coherencia entre fragmentos.
- Entrenado con frases de hasta unos 150 caracteres; trozos muy cortos se unen a sus vecinos, lo que puede afectar a textos con estructura atípica.
- Riesgo de falsos negativos en consultas muy específicas o con vocabulario fuera del dominio de medios y redes sociales de Uzbekistán.
- No es un modelo generativo: no produce respuestas, solo puntuaciones de relevancia.
- El repositorio tiene pocas descargas (94) y ningún like, por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmudnosirov/uzbek-sentence-extractor-l6
- Modelo base: https://huggingface.co/nreimers/mMiniLMv2-L6-H384-distilled-from-XLMR-Large
- Dataset de entrenamiento: https://huggingface.co/datasets/mahmudnosirov/uzbekistan-media-2025-2026
