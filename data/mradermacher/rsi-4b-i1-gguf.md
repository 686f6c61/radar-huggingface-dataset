# mradermacher/RSI-4B-i1-GGUF

## Resumen

RSI-4B-i1-GGUF es la colección de cuantizaciones GGUF, generadas con matrices de importancia (imatrix), del modelo RSI-4B desarrollado originalmente por grahammcbain y publicadas por mradermacher. Se trata de un modelo de lenguaje de 4.022.468.096 parámetros (aproximadamente 4B) afinado mediante DPO y LoRA sobre una base de la familia Qwen3, orientado a generación conversacional en inglés. La relevancia de esta publicación es práctica: pone a disposición del ecosistema llama.cpp un abanico de 24 cuantizaciones que van desde 1,2 GB (IQ1_S) hasta 3,4 GB (Q6_K), lo que permite ejecutar el modelo en hardware muy modesto.

El modelo base se enmarca en un proyecto de "recursive slop improvement" y "conceptual-art", etiquetas que sugieren un uso experimental o de investigación más que un producto orientado a producción. La licencia Apache 2.0 facilita su reutilización, incluido uso comercial, siempre que se respeten las condiciones de atribución.

Esta ficha documenta la versión cuantizada; los detalles de entrenamiento, dataset y evaluación corresponden al modelo base grahammcbain/RSI-4B, del que esta publicación es una derivación de pesos. No se dispone de información publicada sobre benchmarks ni sobre la composición exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, según tags del autor) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base RSI-4B se construye sobre una arquitectura transformer decoder-only de la familia Qwen3, según los tags declarados por el autor. El ajuste se realizó mediante DPO (Direct Preference Optimization) combinado con LoRA, lo que indica un proceso de alineación por preferencias sobre un modelo preentrenado, en lugar de un entrenamiento desde cero. Los tags "conceptual-art", "slop" y "recursive-slop-improvement" apuntan a un proyecto experimental centrado en la mejora iterativa de respuestas generadas.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, la mezcla de datos o si hubo fases adicionales de RLHF más allá del DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). Esta publicación concreta no entrena el modelo: aplica cuantización GGUF con matrices de importancia (imatrix) generadas a partir del modelo base, siguiendo la metodología habitual de mradermacher para preservar la calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional en inglés, optimizada mediante DPO para respuestas alineadas con preferencias.
- Razonamiento multi-turno en formato chat (tag "conversational").
- Ajuste fino por LoRA y DPO, lo que sugiere capacidad de adaptación a estilos o dominios concretos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (visión, audio, modo thinking): no disponible en la información proporcionada.
- Ejecución en CPU y GPU de gama baja gracias a las cuantizaciones GGUF de 1,2 a 3,4 GB.

## Casos de uso

- Despliegue en portátiles y equipos sin GPU dedicada: con la cuantización i1-Q4_K_M (2,6 GB) el modelo cabe en RAM de sistemas con 8 GB, permitiendo prototipado local de asistentes conversacionales sin infraestructura cloud.
- Experimentación con DPO y LoRA: al ser un modelo pequeño afinado con estas técnicas, sirve como banco de pruebas para estudiar el efecto de la alineación por preferencias en modelos de 4B.
- Chat de propósito general en inglés: la ventana de contexto, aunque no documentada, permite conversaciones multi-turno básicas para tareas de soporte o FAQ en entornos controlados.
- Investigación sobre cuantización: la disponibilidad de 24 variantes (desde IQ1_S hasta Q6_K) permite medir empíricamente la degradación de calidad frente al tamaño, útil para estudiar metodologías imatrix.
- Generación de texto creativo o experimental: los tags "conceptual-art" y "slop" sugieren un uso lúdico o artístico, como generación de narrativa o contenido exploratorio.
- Filtrado y generación en pipelines de CI: con la variante i1-IQ2_M (1,6 GB) puede integrarse en flujos automatizados donde el coste por token es crítico y la precisión no es el requisito principal.
- Educación y demos: el tamaño reducido y la licencia Apache 2.0 permiten distribuirlo en talleres o entornos docentes sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 1,2 GB (i1-IQ1_S) y 3,4 GB (i1-Q6_K) solo para pesos; añadir overhead de contexto (KV cache), típicamente 0,5-2 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para las cuantizaciones mayores (GTX 1650, RTX 3050, RTX 4060). Para las cuantizaciones pequeñas (IQ2, IQ3) basta con 2-3 GB, por lo que también funcionan en iGPU y CPU.
- Cabe en GPU de consumo: sí, en todas las variantes. Las cuantizaciones Q4_K_M y superiores caben en GPUs de 4 GB o más; las IQ2/IQ3 en GPUs de 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleración por hardware.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RSI-4B-i1-GGUF (este) | 4,02B | no disponible | Apache 2.0 | GGUF (24 cuants) | Base Qwen3, DPO+LoRA, solo inglés |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | safetensors, GGUF | Multilingüe, benchmarks publicados, ampliamente adoptado |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Multilingüe, contexto largo, ecosistema maduro |
| Phi-3.5-mini-instruct | 3,82B | 131.072 | MIT | safetensors, GGUF | Multilingüe, benchmarks publicados, buen rendimiento en razonamiento |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento de RSI-4B para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según los metadatos; no se recomienda para producción en castellano u otros idiomas.
- No hay benchmarks publicados: se desconoce su rendimiento real frente a modelos de tamaño comparable, lo que dificulta justificar su elección en producción.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Los tags "slop" y "conceptual-art" sugieren un origen experimental; la calidad de alineación puede no ser la de un modelo comercial.
- Longitud de contexto no documentada: conviene verificarla empíricamente antes de diseñar aplicaciones que dependan de ventanas largas.
- Las cuantizaciones IQ1 e IQ2 (1,2-1,6 GB) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución y el aviso de licencia; verificar también la licencia del modelo base (Apache 2.0 según metadatos).
- El repositorio ocupa 48 GB por incluir todas las variantes; descargar solo la cuantización necesaria.
- No se documentan sesgos específicos, pero al entrenarse solo en inglés puede reflejar sesgos culturales anglosajones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/RSI-4B-i1-GGUF
- Modelo base: https://huggingface.co/grahammcbain/RSI-4B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/RSI-4B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#RSI-4B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
