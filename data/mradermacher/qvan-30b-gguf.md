# mradermacher/QVan-30B-GGUF

## Resumen

QVan-30B es un modelo multimodal de código abierto orientado al patrimonio cultural vietnamita, desarrollado por el usuario vantbhp y cuantizado a GGUF por mradermacher. Combina capacidades de visión-lenguaje, reconocimiento de voz (speech-to-text) y síntesis de voz (text-to-speech), con soporte específico para vietnamita y chino, incluyendo escrituras históricas como chữ Nôm y Hán Nôm.

El modelo está construido sobre la arquitectura Qwen3, con aproximadamente 27.016 millones de parámetros en los pesos completos (etiquetado como "30B" por el autor). La cuantización GGUF facilita su despliegue en entornos locales con llama.cpp y herramientas compatibles, ofreciendo múltiples niveles de compresión desde Q2_K (11,3 GB) hasta Q8_0 (28,8 GB).

Su relevancia radica en ser uno de los pocos modelos abiertos especializados en patrimonio cultural vietnamita con capacidades multimodales integradas (visión, audio y texto), aunque su licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (según tags del modelo) |
| Parametros totales | 27.016.584.704 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-f16, mmproj-Q8_0 |
| Idiomas soportados | vietnamita (vi), chino (zh) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, según las etiquetas declaradas en la model card. Incorpora componentes multimodales que permiten el procesamiento de imagen (vision-language), audio de entrada (speech-to-text) y audio de salida (text-to-speech), lo que lo convierte en un modelo multimodal completo. Los archivos `mmproj` (multi-modal projection) incluidos en el repositorio confirman la presencia de un proyector multimodal para el procesamiento visual.

La model card menciona tecnologías como "turboquant" y "triton" en los tags, lo que sugiere optimizaciones de cuantización e inferencia acelerada mediante kernels Triton. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base fue desarrollado por vantbhp y esta versión GGUF es una cuantización estática realizada por mradermacher.

## Capacidades

- Generación de texto en vietnamita y chino, con soporte para escrituras históricas (chữ Nôm, Hán Nôm).
- Procesamiento multimodal: visión-lenguaje (comprensión de imágenes) y reconocimiento de voz (speech-to-text).
- Síntesis de voz (text-to-speech), indicado por el pipeline declarado en el Hub.
- Conversación multi-turno (tag "conversational").
- Procesamiento de patrimonio cultural vietnamita como dominio especializado.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- No se especifica soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización y transcripción de documentos históricos en chữ Nôm y Hán Nôm: el modelo puede procesar imágenes de manuscritos y transcribir o traducir texto en escrituras históricas vietnamitas, aprovechando su capacidad vision-language y su especialización en patrimonio cultural.
- Accesibilidad de patrimonio cultural: convertir documentos y textos históricos vietnamitas a voz mediante text-to-speech, facilitando el acceso auditivo a contenidos patrimoniales para investigadores y público general.
- Archivística y museística: procesar imágenes de artefactos, inscripciones y documentos antiguos para generar descripciones y metadatos en vietnamita, agilizando la catalogación de colecciones.
- Asistentes de voz en vietnamita: integrar speech-to-text y text-to-speech para construir interfaces conversacionales por voz en vietnamita, aunque limitado a uso no comercial por la licencia.
- Investigación lingüística: analizar y generar texto en vietnamita clásico y chino, apoyando estudios filológicos y de evolución lingüística.
- Educación cultural: generar materiales didácticos multimodales sobre historia y cultura vietnamita, combinando texto, imagen y audio en un único modelo.
- Prototipado de aplicaciones multimodales en local: gracias a las cuantizaciones GGUF desde 11,3 GB, es posible desplegar el modelo en estaciones de trabajo para experimentación con pipelines de visión y audio sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K (11,3 GB): ~12-14 GB de VRAM.
  - Q4_K_M (17,0 GB): ~18-20 GB de VRAM.
  - Q8_0 (28,8 GB): ~30-32 GB de VRAM.
  - Añadir ~0,7-1,0 GB adicionales para el proyector multimodal (mmproj).
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB, suficiente para cuantizaciones hasta Q4_K_M/Q5_K_S), RTX 3090 (24 GB).
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base (safetensors) es compatible con transformers y potencialmente con vLLM/TGI si la arquitectura Qwen3 multimodal está soportada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QVan-30B (este) | ~27B | no disponible | Visión, STT, TTS | CC-BY-NC-SA-4.0 | GGUF en HF |
| Qwen3 (base) | variable (varias tallas) | no disponible | depende de variante | Apache 2.0 (según versión) | HF |
| Modelos especializados en vietnamita (p. ej. PhoGPT, Vistral) | 3B-7B típicamente | variable | solo texto | variable | HF |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas. La principal diferenciación de QVan-30B es su enfoque en patrimonio cultural vietnamita con capacidades multimodales integradas, frente a modelos generalistas de texto o modelos específicos de vietnamita sin soporte de audio/visión.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; no apto para productos comerciales sin autorización.
- Sesgos conocidos: no disponible; al estar especializado en patrimonio cultural vietnamita, el rendimiento fuera de ese dominio puede ser limitado.
- Riesgo de alucinación: no documentado, pero presente en modelos generativos; especialmente relevante en transcripción de textos históricos donde la verificación humana es imprescindible.
- Limitaciones de idioma: solo vietnamita y chino declarados; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos extensos.
- El pipeline declarado es text-to-speech, lo que puede indicar que el uso principal previsto es la síntesis de voz; otras capacidades multimodales requieren verificación.
- Repositorio de gran tamaño (190,7 GB), lo que implica costes significativos de descarga y almacenamiento.
- Sin datos de benchmarks publicados, la evaluación de calidad debe realizarse mediante pruebas propias.

## Enlaces

- [Hugging Face: mradermacher/QVan-30B-GGUF](https://huggingface.co/mradermacher/QVan-30B-GGUF)
- [Modelo base: vantbhp/QVan-30B](https://huggingface.co/vantbhp/QVan-30B)
- [Cuantizaciones imatrix/weighted: mradermacher/QVan-30B-i1-GGUF](https://huggingface.co/mradermacher/QVan-30B-i1-GGUF)
- [Página de descarga del modelo en hf.tst.eu](https://hf.tst.eu/model#QVan-30B-GGUF)
- [FAQ y solicitudes de cuantización de mradermacher](https://huggingface.co/mradermacher/model_requests)
- [README de referencia para uso de GGUF (TheBloke)](https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF)
- [Gráfica de perplejidad de cuantizaciones (ikawrakow)](https://www.nethype.de/huggingface_embed/quantpplgraph.png)
- [Notas sobre cuantizaciones de Artefact2](https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9)
- [nethype GmbH](https://www.nethype.de/)
