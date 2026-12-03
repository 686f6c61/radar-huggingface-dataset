# mradermacher/zia-ai-assistant-i1-GGUF

## Resumen

zia-ai-assistant-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Ziaullah102/zia-ai-assistant, un modelo de lenguaje de aproximadamente 4.650 millones de parámetros (4.647.450.147 según los pesos en safetensors). El autor de las cuantizaciones es un conocido distribuidor de versiones GGUF de la comunidad, que en este caso aplica cuantización con fichero imatrix para preservar la calidad en bits bajos.

El modelo base está etiquetado como conversacional y orientado a inglés, y la model card de la cuantización indica explícitamente que se trata de un modelo de visión, con ficheros mmproj disponibles en el repositorio estático asociado. Sin embargo, no se proporciona información sobre la arquitectura interna del modelo base, el proceso de entrenamiento ni los datos utilizados.

La relevancia de esta ficha reside en que ofrece versiones ejecutables en hardware de consumo (desde 2,4 GB en IQ1_S hasta 3,9 GB en Q6_K) de un modelo multimodal de ~4,6B parámetros, lo que permite desplegarlo en GPUs consumer y en CPU mediante llama.cpp u Ollama. No obstante, la ausencia de documentación del modelo original y de benchmarks publicados limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ziaullah102/zia-ai-assistant; probable transformer, sin confirmar) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Ziaullah102/zia-ai-assistant en la documentación proporcionada. El recuento de parámetros (4.647.450.147) es consistente con un transformer denso de aproximadamente 4,6B parámetros, pero no se confirma la familia arquitectónica, el número de capas, la dimensionalidad ni el mecanismo de atención.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La model card del repositorio de cuantización solo indica que se generaron cuantizaciones ponderadas con imatrix (fichero `zia-ai-assistant.imatrix.gguf`) a partir del modelo original, y que el modelo es de visión, con ficheros mmproj alojados en el repositorio estático. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y orientado a diálogo en inglés.
- Capacidades de visión: la model card de la cuantización indica explícitamente que es un modelo de visión, con ficheros mmproj (proyector multimodal) en el repositorio estático. La disponibilidad efectiva de entrada de imagen depende de usar dichos ficheros junto con el GGUF.
- Multilingüismo: limitado a inglés según la etiqueta de idioma del repositorio.
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, audio u otras capacidades especiales: no disponible (no documentado).

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede desplegarse con llama.cpp u Ollama en un equipo de sobremesa y gestionar conversaciones multi-turno, gracias a sus ~4,6B parámetros y a las cuantizaciones de 3,5 GB (Q4_K_M) que caben en GPUs consumer.
- Prototipado de aplicaciones de visión-lenguaje: combinando el GGUF con los ficheros mmproj del repositorio estático, se puede experimentar con descripción de imágenes y preguntas sobre contenido visual en entornos sin acceso a APIs en la nube.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización más el fichero imatrix, lo que permite medir en un mismo modelo el impacto de la cuantización en perplejidad y calidad de respuesta, útil para investigación sobre compresión de modelos.
- Despliegue en entornos con recursos limitados: las variantes IQ1_S (2,4 GB) e IQ2_M (2,7 GB) permiten ejecutar el modelo en portátiles con poca VRAM o incluso en CPU, a costa de una degradación de calidad que el propio autor advierte.
- Generación de texto en pipelines offline: al ser un GGUF compatible con llama.cpp, puede integrarse en scripts de procesamiento por lotes (resúmenes, respuestas a preguntas sobre documentos en inglés) sin dependencia de servicios externos.
- Base para fine-tuning o experimentación académica: el modelo base en safetensors (4,6B parámetros) puede servir como punto de partida para ajuste fino, siempre que se verifique la licencia del modelo original, que no está documentada en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB (IQ1_S/IQ2_XXS) y ~4 GB (Q6_K) para los pesos, más overhead de contexto KV cache; en la práctica, se recomienda reservar al menos 1-2 GB adicionales según la longitud de contexto.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M con contexto moderado (RTX 3060, RTX 4060, RTX 2070). Para Q6_K con contexto largo, se aconseja 8 GB o más (RTX 3070/4070). En A100/H100 el modelo es sobredimensionado para su tamaño, pero permite alto throughput por lotes.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 6 GB o más; las variantes IQ1/IQ2 caben incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y servidores compatibles con la API de endpoints (el repositorio incluye la etiqueta `endpoints_compatible`). Para visión, es necesario cargar el mmproj correspondiente del repositorio estático.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zia-ai-assistant-i1-GGUF (este) | ~4,65B | no disponible | no disponible | GGUF (24 cuants) | Modelo de visión según model card; solo inglés |
| mradermacher/*-GGUF (otras cuantizaciones de la comunidad) | variable | variable | depende del base | GGUF | Mismo pipeline de cuantización imatrix de mradermacher |
| Modelos densos de ~4B tipo Qwen/Phi/Llama (referencia genérica) | ~3-4B | 8K-128K según familia | variable (a menudo Apache 2.0 o similar) | safetensors, GGUF | Ecosistema documentado con benchmarks públicos |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas concretas; la comparativa anterior es meramente estructural.

## Limitaciones y advertencias

- Ausencia total de documentación del modelo base: no se conocen arquitectura, datos de entrenamiento, contexto máximo ni proceso de alineación, lo que impide evaluar su fiabilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en MMLU, HumanEval, GSM8K ni tareas de visión.
- Riesgo elevado de alucinación: al no documentarse el entrenamiento ni la alineación, no puede descartarse un comportamiento conversacional inconsistente.
- Idioma: solo inglés etiquetado; el rendimiento en castellano es desconocido y probablemente deficiente.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Ziaullah102/zia-ai-assistant antes de cualquier despliegue en producción.
- Cuantizaciones de muy baja precisión (IQ1_S, IQ2_XXS): el propio autor las describe como "for the desperate" o "mostly desperate", con degradación de calidad significativa.
- Visión condicionada: la funcionalidad multimodal requiere los ficheros mmproj del repositorio estático; sin ellos, el GGUF funciona solo como modelo de texto.
- Sesgos: no documentados, pero al ser un modelo entrenado principalmente en inglés, es probable que herede sesgos culturales y lingüísticos de sus datos de origen.
- Repositorio con un solo like y sin pipeline declarado: indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/zia-ai-assistant-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/zia-ai-assistant-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#zia-ai-assistant-i1-GGUF
- Modelo base: https://huggingface.co/Ziaullah102/zia-ai-assistant
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de las cuantizaciones: https://www.nethype.de/
