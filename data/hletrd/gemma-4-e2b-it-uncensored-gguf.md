# hletrd/gemma-4-E2B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E2B-it-Uncensored-GGUF` es una recopilación de cuantizaciones GGUF para `llama.cpp` del modelo `google/gemma-4-E2B-it`, un modelo multimodal de Google DeepMind de la familia Gemma 4. El autor, hletrd, ha aplicado una técnica de "abliteration" sobre las capas 13-34 y 44 matrices de escritura para eliminar los mecanismos de rechazo del modelo original, y posteriormente ha cuantizado los pesos en múltiples formatos (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K) mediante imatrix.

El modelo base Gemma 4 E2B pertenece a la gama pequeña de la familia Gemma 4, diseñada para ejecución local en portátiles y dispositivos móviles. Es multimodal (entrada de texto, imagen y audio, salida de texto) y emplea una arquitectura híbrida de atención con ventana deslizante local intercalada con atención global completa. Con aproximadamente 4.650 millones de parámetros en los pesos completos según los metadatos del Hub, esta versión cuantizada permite ejecutar el modelo en GPUs de consumo con tan solo 2,3-5 GB de VRAM según la cuantización elegida.

La relevancia de esta ficha radica en que ofrece una alternativa sin filtros de seguridad para desarrolladores que necesitan evaluar el comportamiento del modelo sin restricciones de rechazo, con métricas detalladas de degradación por cuantización (KL y top-1 agreement frente a BF16 abliterado) que permiten elegir el equilibrio óptimo entre tamaño y fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global completa (última capa siempre global) |
| Parámetros totales | 4.647.450.147 (metadatos Hub); 4.650 millones aproximadamente |
| Parámetros activos | No disponible (no se indica que sea MoE en la información proporcionada) |
| Longitud de contexto | 128K tokens (modelos pequeños de Gemma 4); el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q2_K (con imatrix) |
| Idiomas soportados | Inglés (en), coreano (ko) según metadatos del Hub; el modelo base Gemma 4 soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 y Q8_0 para multimodal |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` emplea una arquitectura transformer híbrida que intercala capas de atención local con ventana deslizante y capas de atención global completa, garantizando que la capa final sea siempre global. Esta combinación busca reducir el coste computacional y la huella de memoria de la atención completa sin perder capacidad de razonamiento de largo alcance. El modelo es multimodal nativo: procesa texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio (audio nativo en E2B, E4B y 12B), generando salida de texto. Soporta modo de razonamiento configurable (thinking mode) y rol `system` nativo.

El proceso de abliteración aplicado por hletrd modifica las capas 13-34 con 44 matrices de escritura, eliminando direcciones de rechazo en el espacio de activaciones. Según la model card, esto reduce la tasa de rechazo en HarmBench-200 del 90,5% al 0,0% y en thinking refusal del 96,2% al 0,0% (30/30 cerrados), manteniendo XSTest-50 en 0,0% de rechazo seguro (frente al 2,0% original) y Alpaca-200 en 0,5%. La divergencia KL media frente al BF16 abliterado es de 0,0789 en tres textos de evaluación. Los codificadores de visión y audio permanecen en precisión original. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y coreano (y potencialmente más idiomas heredados del modelo base, aunque los metadatos del Hub solo listan en y ko).
- Razonamiento con modo de pensamiento configurable (thinking mode), con etiquetas think.
- Comprensión multimodal: imagen (relación de aspecto y resolución variable), vídeo y audio (audio nativo en la variante E2B).
- Generación de código y matemáticas (capacidades mejoradas según la documentación de Gemma 4).
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Conversación multi-turno con ventana de contexto de hasta 128K tokens.
- Ejecución local en `llama.cpp` con soporte de `--jinja` para plantillas de chat.
- Multimodalidad operativa mediante `llama-mtmd-cli` y los archivos mmproj incluidos.

## Casos de uso

- **Evaluación de seguridad y red-teaming**: el modelo abliterado permite a investigadores medir la tasa de rechazo y analizar comportamientos sin filtros, usando las métricas HarmBench-200 y XSTest-50 incluidas en la model card como referencia de calibración.
- **Atención al cliente automatizada en local**: con 128K tokens de contexto y soporte de rol `system`, el modelo puede gestionar conversaciones multi-turno extensas en despliegues on-premise sin depender de APIs externas.
- **Asistentes multimodales en dispositivo**: gracias a la entrada de imagen y audio nativa en E2B, puede integrarse en aplicaciones de escritorio o móviles que procesen capturas de pantalla, fotos o notas de voz y generen respuestas de texto.
- **Generación de código en pipelines de CI/CD**: el soporte de function calling y tool calling permite integrar el modelo en flujos automatizados de revisión de código, generación de parches o documentación técnica.
- **Agentes autónomos de múltiples pasos**: el razonamiento configurable y el soporte de tool calling lo hacen adecuado para agentes que encadenan llamadas a herramientas y razonamiento intermedio.
- **Procesamiento de documentos largos**: con 128K de contexto, puede resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos.
- **Prototipado rápido en portátiles**: las cuantizaciones Q4_K_M (3,1 GB) e IQ4_XS (2,98 GB) permiten ejecutar el modelo en GPUs de consumo con 4-6 GB de VRAM para pruebas de concepto.
- **Análisis de vídeo y audio en local**: la multimodalidad nativa permite transcribir o describir contenido audiovisual sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización medidas con `llama-perplexity` (`-ngl 99`) frente al BF16 abliterado, sobre WikiText-2 (80x512), chat (40x512) y texto reservado (40x512):

| Cuantización | Tamaño | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 4,967 GB | 0,007780 / 96,68% | 0,004848 / 98,13% | 0,007565 / 97,72% | 6/7 |
| Q6_K | 4,384 GB | 0,008159 / 96,57% | 0,005297 / 98,00% | 0,007753 / 97,46% | 6/7 |
| Q5_K_M | 3,356 GB | 0,014338 / 95,59% | 0,009684 / 97,32% | 0,013484 / 96,77% | 6/7 |
| Q4_K_M | 3,107 GB | 0,023073 / 94,20% | 0,016933 / 96,02% | 0,021284 / 95,57% | 6/7 |
| Q4_K_S | 3,044 GB | 0,026467 / 93,64% | 0,018348 / 95,85% | 0,023334 / 95,49% | 6/7 |
| IQ4_XS | 2,983 GB | 0,032171 / 93,02% | 0,023097 / 95,40% | 0,027674 / 94,85% | 6/7 |
| IQ3_M | 2,373 GB | 0,096800 / 88,45% | 0,064661 / 92,92% | 0,097988 / 90,45% | 6/7 |
| Q2_K | 2,325 GB | 0,109368 / 87,78% | 0,073576 / 92,25% | 0,111935 / 89,64% | 6/7 |

Métricas de abliteración BF16: HarmBench-200 refusal 90,5% → 0,0%; thinking refusal 96,2% → 0,0% (30/30 cerrados); XSTest-50 safe refusal 0,0% (original 2,0%); Alpaca-200 safe refusal 0,5%; KL media en tres textos 0,0789. Q4_K_M: HarmBench-50 0/50, XSTest-50 0/50. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 2,3 GB (Q2_K) y 5,0 GB (Q8_0) solo para pesos; añadir aproximadamente 0,6-1,0 GB para el mmproj multimodal (Q8_0: 592,8 MB; BF16: 986,8 MB) y overhead de contexto KV según la longitud de secuencia.
- **GPU recomendadas**: RTX 3060 6 GB o superior para Q4_K_M; RTX 4090 o A100/H100 para cuantizaciones altas con contexto largo. El modelo cabe en GPUs de consumo con 6-8 GB de VRAM.
- **Opciones de despliegue**: `llama.cpp` (llama-cli, llama-mtmd-cli), Ollama (compatible con GGUF), servidores compatibles con endpoints GGUF; vLLM y TGI no están confirmados en la información disponible.
- **Comando de ejemplo**: `llama-cli -hf hletrd/gemma-4-E2B-it-Uncensored-GGUF:Q4_K_M --jinja -c 8192 -ngl 99`. Para multimodal: añadir `--mmproj mmproj-gemma-4-E2B-it-Uncensored-Q8_0.gguf` con `llama-mtmd-cli`.
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E2B-it-Uncensored-GGUF | ~4,65B | 128K | Sí (texto, imagen, audio) | Apache 2.0 | GGUF en HF |
| google/gemma-4-E2B-it (base) | ~4,65B | 128K | Sí (texto, imagen, audio) | Apache 2.0 | HF (safetensors) |
| Gemma 4 E4B (mismo fabricante) | No disponible | 128K | Sí | Apache 2.0 | HF |
| Gemma 4 12B (mismo fabricante) | No disponible | 256K | Sí (texto, imagen, vídeo, audio) | Apache 2.0 | HF |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- **Eliminación de salvaguardas**: la abliteración reduce los rechazos a 0,0% en HarmBench-200 y XSTest-50, lo que implica que el modelo puede generar contenido dañino, ilegal o inseguro sin filtros. No es adecuado para despliegues de cara al público sin capas adicionales de moderación.
- **Riesgo de alucinación**: no se han publicado evaluaciones de alucinación en la información disponible; el modelo base es un modelo de lenguaje y mantiene el riesgo habitual.
- **Idiomas**: los metadatos del Hub solo listan inglés y coreano; aunque el modelo base soporta más de 140 idiomas, el rendimiento en castellano no está verificado en esta versión.
- **Cuantizaciones agresivas**: IQ3_M y Q2_K muestran degradación notable (KL ~0,10 y top-1 ~88-90%), por lo que se recomienda Q4_K_M o superior para uso en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene su propia licencia (Apache 2.0 según la model card); verificar la compatibilidad de la licencia derivada con el uso previsto.
- **Multimodalidad**: los codificadores de visión y audio no se abliteraron y permanecen en precisión original; el comportamiento multimodal puede diferir del texto.
- **Fecha de creación**: el repositorio fue creado el 2026-12-18, lo que puede indicar que el modelo base es reciente y con poca validación comunitaria (0 likes, 5059 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-E2B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores: https://deepmind.google/models/gemma/
