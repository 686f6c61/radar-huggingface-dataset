# mradermacher/Lexi-2B-Astrology-Zodiac-GGUF

## Resumen

Lexi 2B Astrology Zodiac es un modelo de lenguaje de 2.245.681.664 parámetros (aproximadamente 2,25 mil millones) afinado por Reallexi-llc a partir de una base de la familia Lexi, especializado en temática de astrología y zodiaco. La versión analizada aquí es la cuantización en GGUF publicada por mradermacher, que convierte los pesos originales en formato Hugging Face a ficheros GGUF listos para inferencia con llama.cpp y ecosistemas compatibles.

El modelo se etiqueta como «slm» (small language model), «fine-tuned» y «conversational», con pipeline de text-generation y soporte exclusivo para inglés. Su relevancia radica en que ofrece una alternativa pequeña y desplegable en hardware modesto para aplicaciones de nicho conversacional centradas en astrología, con cuantizaciones desde 1,0 GB (Q2_K) hasta 4,6 GB (f16).

La ficha se centra en la versión GGUF; los datos de arquitectura interna, entrenamiento y benchmarks no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformer / text-generation en el Hub) |
| Parametros totales | 2.245.681.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | other — inherits-base-model-and-dataset-terms (hereda los términos del modelo base y del dataset) |
| Formato de pesos | GGUF (static quants); modelo base en formato Hugging Face |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, dimensiones, mecanismo de atención ni longitud de contexto). El modelo base es Reallexi-llc/Lexi-2B-Astrology-Zodiac, etiquetado como fine-tuned y conversational, con 2.245.681.664 parámetros totales según los metadatos del Hub.

Tampoco se publican datos sobre el corpus de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas. La versión GGUF aquí descrita es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) que preserva los pesos del modelo base en distintos niveles de precisión; no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés, orientada a temática de astrología y zodiaco.
- Modelo afinado (fine-tuned) sobre una base de la familia Lexi para dominio específico.
- Soporte de conversaciones multi-turno (etiqueta conversational), aunque sin datos de longitud de contexto.
- Capacidades de razonamiento general, código, matemáticas, visión o tool calling: no disponibles o no documentadas.
- Capacidades multilingües: solo inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Chatbot de astrología para webs de contenidos: el modelo puede mantener conversaciones en inglés sobre signos del zodiaco, compatibilidades y lecturas básicas, aprovechando su naturaleza conversational y su reducido tamaño para desplegarse en servidores modestos.
- Asistente de horóscopo diario: generación de textos breves y repetitivos por signo, donde un modelo de 2,25B cuantizado en Q4_K_M (1,5 GB) permite ejecutar inferencia en CPU o GPU consumidora con baja latencia.
- Integración en aplicaciones móviles o de escritorio: los ficheros GGUF de 1,0–1,5 GB (Q2_K a Q4_K_M) caben en dispositivos con 4–8 GB de RAM, permitiendo inferencia local sin conexión.
- Prototipado de productos de nicho: evaluación rápida de un SLM especializado en astrología antes de invertir en modelos mayores, gracias a la disponibilidad de múltiples niveles de cuantización para ajustar calidad y recursos.
- Generación de contenido editorial: redacción de fichas descriptivas de signos, planetas y aspectos astrológicos para blogs o newsletters, con revisión humana posterior.
- Demostraciones y pruebas de concepto de fine-tuning: el modelo sirve como referencia de cómo adaptar una base de 2B a un dominio vertical, y sus GGUF permiten comparar el efecto de la cuantización en calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 GB (Q2_K) y 2,5 GB (Q8_0) de pesos; con overhead de contexto y KV cache, aproximadamente 1,5–3,5 GB según cuantización y longitud de contexto (esta última no disponible).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. En entornos de servidor, A100, H100 o L4 sobran para esta carga.
- ¿Cabe en GPU de consumo? Sí, en prácticamente cualquier GPU de consumo moderna (GTX 1660 6 GB, RTX 2060 6 GB, RTX 3050 8 GB, etc.) usando Q4_K_M o inferior; también en CPU con 4–8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base puede servirse con transformers/vLLM si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lexi 2B Astrology Zodiac (GGUF) | 2.245.681.664 | no disponible | inglés | other (hereda base y dataset) | Hugging Face, GGUF |
| Qwen2.5-1.5B-Instruct | ~1.540.000.000 | 32.768 tokens | multilingüe | Apache 2.0 | Hugging Face, GGUF, vLLM |
| Llama 3.2 1B Instruct | ~1.240.000.000 | 128.000 tokens | multilingüe | Llama 3.2 Community License | Hugging Face, GGUF, vLLM |
| Gemma 2 2B IT | ~2.600.000.000 | 8.192 tokens | multilingüe | Gemma Terms of Use | Hugging Face, GGUF, vLLM |

Nota: los datos de los modelos comparables corresponden a especificaciones públicas conocidas; la columna de rendimiento no se incluye porque Lexi 2B Astrology Zodiac no publica benchmarks, por lo que no es posible una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia «other» que hereda los términos del modelo base y del dataset: es imprescindible revisar las condiciones de Reallexi-llc/Lexi-2B-Astrology-Zodiac antes de cualquier uso comercial.
- Modelo especializado en astrología y zodiaco: su rendimiento en tareas generales (código, matemáticas, razonamiento) no está documentado y probablemente sea limitado.
- Solo inglés: no hay soporte multilingüe declarado.
- Longitud de contexto desconocida: no se puede planificar con seguridad el número de turnos o el tamaño de documentos que maneja.
- Riesgo de alucinación: al ser un modelo de nicho conversacional, puede generar afirmaciones astrológicas sin base factual; requiere revisión y avisos al usuario final.
- Sesgos: no se documentan análisis de sesgos; el dominio astrológico puede reforzar estereotipos culturales.
- Cuantizaciones agresivas (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior.
- No se ofrecen cuantizaciones ponderadas/imatrix, lo que puede limitar la calidad en niveles bajos de bits.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Lexi-2B-Astrology-Zodiac-GGUF
- Modelo base: https://huggingface.co/Reallexi-llc/Lexi-2B-Astrology-Zodiac
- Página de vista general de cuantizaciones: https://hf.tst.eu/model#Lexi-2B-Astrology-Zodiac-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
