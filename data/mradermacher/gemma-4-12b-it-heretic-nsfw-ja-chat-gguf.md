# mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF

## Resumen

`gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF` es una compilación de cuantizaciones estáticas en formato GGUF generada por mradermacher a partir del modelo base `yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat`. El modelo original parte de la familia Gemma 4 de Google, con 11.907.350.576 parámetros, ajustado mediante técnicas de "abliteración" (heretic) y entrenamiento orientado a contenido NSFW y conversación en japonés. Esta versión GGUF está pensada para su despliegue local mediante llama.cpp y herramientas compatibles.

El interés de esta ficha radica en que permite ejecutar un modelo de ~12B en hardware de consumo mediante cuantizaciones de 2 a 8 bits, con un conjunto amplio de variantes (Q2_K, Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, Q8_0, IQ4_XS y f16). El repositorio ocupa 24,8 GB, lo que refleja la inclusión de todas las cuantizaciones y de la versión f16.

No obstante, la información publicada es extremadamente escasa: la model card solo indica que son cuantizaciones estáticas del modelo original y lista las variantes disponibles. No se especifican licencia, idiomas, pipeline, contexto ni detalles de entrenamiento, por lo que muchos apartados de esta ficha quedan marcados como "no disponible". Además, el modelo está etiquetado como `not-for-all-audiences` y orientado a contenido NSFW, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, según el nombre del modelo; detalles no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible (el sufijo `ja` sugiere orientación al japonés, sin confirmación en la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas; el modelo original se distribuye presumiblemente en safetensors) |

## Arquitectura y entrenamiento

La model card de esta compilación GGUF no aporta información sobre la arquitectura interna del modelo base. Por el nombre (`gemma-4-12B-it`) se infiere que deriva de la familia Gemma 4 de Google en su variante instruction-tuned, con aproximadamente 11,9 mil millones de parámetros, pero no se confirman detalles como número de capas, dimensión oculta, mecanismo de atención o uso de atención lineal. Tampoco se documenta el número de tokens de entrenamiento ni la composición del dataset.

El sufijo `heretic` hace referencia a la técnica de abliteración, que elimina o atenúa las direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo ante determinadas peticiones. El sufijo `NSFW` indica un ajuste fino adicional orientado a contenido para adultos, y `ja-chat` sugiere un entrenamiento conversacional en japonés. No se dispone de información sobre si se emplearon RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas específicas.

Las cuantizaciones de esta compilación se han generado con la herramienta de cuantización estática de llama.cpp (se observa `quantize_version: 2` y `output_tensor_quantised: 1` en los metadatos), lo que implica que los tensores se cuantizan de forma independiente por tipo, sin calibración dinámica por lotes.

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta `conversational`.
- Conversación en japonés (inferido del sufijo `ja-chat`; no confirmado en la model card).
- Generación de contenido NSFW y para adultos, tras el ajuste fino y la abliteración.
- Reducción de rechazos ante peticiones que un modelo alineado estándar declinaría, por la técnica heretic.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles más allá de la posible orientación al japonés.

## Casos de uso

- Despliegue local de un modelo conversacional de ~12B en hardware de consumo: gracias a las cuantizaciones Q4_K_M o Q5_K_M, puede ejecutarse en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Generación de narrativa y ficción para adultos: el ajuste NSFW y la abliteración permiten abordar temáticas que los modelos alineados estándar rechazan, útil en plataformas de contenido creativo con control de acceso.
- Prototipado de chatbots en japonés: el sufijo `ja-chat` sugiere un entrenamiento conversacional en ese idioma, adecuado para asistentes de atención en japonés siempre que se valide la calidad real.
- Investigación sobre alineación y abliteración: permite estudiar el comportamiento de un modelo Gemma 4 con las direcciones de rechazo atenuadas, comparando respuestas frente al modelo original.
- Evaluación de cuantizaciones: el repositorio incluye 12 variantes, lo que facilita comparar la degradación de calidad entre Q2_K y Q8_0 en una misma tarea.
- Integración en pipelines de inferencia compatibles con endpoints: la etiqueta `endpoints_compatible` permite servirlo con herramientas tipo llama.cpp server o vLLM (si soporta GGUF) para pruebas de API.
- Fine-tuning o destilación sobre un modelo sin restricciones de rechazo: útil como base para experimentos de investigación que requieran respuestas sin filtros de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización y ventana de contexto):
  - Q2_K: ~4-5 GB.
  - Q3_K_M: ~5,5-6,5 GB.
  - Q4_K_M: ~7-8 GB.
  - Q5_K_M: ~8,5-9,5 GB.
  - Q6_K: ~10-11 GB.
  - Q8_0: ~13-14 GB.
  - f16: ~24 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 (24 GB) para cuantizaciones altas o f16; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con Q4_K_M o Q5_K_M; en GPUs de 8 GB conviene Q3_K_M o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-12B-it-heretic-NSFW-ja-chat (este) | ~11,9B | no disponible | no disponible | GGUF | Ajuste NSFW + abliteración, orientación japonesa |
| Gemma 2 9B it (Google) | ~9,2B | 8K | Gemma Terms | safetensors, GGUF | Modelo alineado estándar, sin NSFW |
| Mistral 7B Instruct | ~7,2B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa abierta de tamaño similar |
| Qwen2.5 14B Instruct | ~14,7B | 32K | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto, alineado estándar |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparación cuantitativa. La principal diferencia frente a las alternativas es el ajuste NSFW y la abliteración, que lo alejan de los modelos alineados para uso general.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está etiquetado como `not-for-all-audiences` y entrenado para contenido para adultos; no es adecuado para aplicaciones dirigidas al público general.
- Sesgos: no documentados, pero la abliteración puede amplificar sesgos y reducir la calidad de las respuestas en dominios sensibles.
- Alucinación: sin datos de evaluación; los modelos de ~12B tienden a alucinar en tareas de conocimiento factual, y la falta de benchmarks impide cuantificarlo.
- Licencia: no disponible en la model card, lo que impide confirmar si se permite uso comercial. El modelo base Gemma suele estar sujeto a los términos de Google, pero debe verificarse.
- Idiomas: solo se infiere orientación al japonés; el rendimiento en castellano no está documentado.
- Contexto: no se especifica la longitud de ventana, lo que dificulta planificar cargas con prompts largos.
- Producción: la ausencia de benchmarks, licencia clara y documentación de entrenamiento desaconseja su uso en entornos productivos sin una evaluación previa.
- Cuantizaciones bajas (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia y la calidad conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-12B-it-heretic-NSFW-ja-chat-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-12B-it-heretic-NSFW-ja-chat
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- llama.cpp (motor de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
