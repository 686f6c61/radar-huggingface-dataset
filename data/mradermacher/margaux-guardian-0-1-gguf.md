# mradermacher/Margaux-Guardian-0.1-GGUF

## Resumen

Margaux-Guardian-0.1 es un modelo de lenguaje especializado en ciberseguridad, desarrollado por el proyecto opirs y publicado bajo licencia Apache 2.0. La versión analizada aquí es la cuantización GGUF realizada por mradermacher sobre el modelo base `opirs/Margaux-Guardian-0.1`, pensada para ejecución local en hardware de consumo mediante llama.cpp y ecosistemas compatibles. El modelo está etiquetado con dominios de seguridad, ciberseguridad, CVE, CWE e inteligencia de amenazas, y se asocia a la arquitectura Gemma 4 según las etiquetas de la model card.

El modelo cuenta con aproximadamente 4.647 millones de parámetros en pesos completos, lo que lo sitúa en la categoría de modelos pequeños (en torno a 4-5B) con licencia permisiva, un formato muy útil para despliegues de seguridad en entornos aislados donde no se puede enviar información sensible a APIs externas. La model card únicamente declara inglés como idioma soportado, y la información técnica disponible sobre entrenamiento, contexto o benchmarks es muy escasa.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un modelo orientado a análisis de vulnerabilidades en portátiles y estaciones de trabajo con GPU de consumo, algo poco común en el nicho de modelos de ciberseguridad, donde predominan modelos grandes de acceso mediante API. No obstante, la ausencia de documentación detallada sobre entrenamiento y evaluación obliga a tratar las capacidades declaradas con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiquetas de la model card; detalles no disponibles) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base `opirs/Margaux-Guardian-0.1`. Las etiquetas indican pertenencia a la familia Gemma 4, lo que sugiere una arquitectura transformer decoder-only con mecanismos de atención estándar, pero no se especifican número de capas, dimensión oculta, cabezas de atención ni tamaño de vocabulario. Tampoco se indica si se empleó RLHF, DPO u otro tipo de alineamiento, ni el número de tokens de entrenamiento o la composición del dataset.

La información disponible sobre el proceso de cuantización sí es concreta: mradermacher generó cuantizaciones estáticas (sin imatrix ni ponderadas) mediante conversión desde el formato Hugging Face del modelo base, con `quantize_version: 2` y `output_tensor_quantised: 1`. Se incluyen además dos ficheros `mmproj` (multi-modal projection) en Q8_0 y f16, lo que indica que el modelo base incorpora algún componente multimodal, probablemente visión, aunque la model card no lo detalla.

## Capacidades

- Generación de texto en inglés orientada a dominios de seguridad: análisis de vulnerabilidades, clasificación CVE y CWE, e inteligencia de amenazas.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Soporte multimodal parcial: la presencia de ficheros `mmproj` sugiere capacidad de procesamiento de imágenes, aunque no se documenta el alcance.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento explícito.
- Capacidades multilingües limitadas al inglés según los metadatos.

## Casos de uso

- Triaje de vulnerabilidades en pipelines de seguridad: el modelo puede clasificar informes y avisos en categorías CVE/CWE y priorizar hallazgos antes de escalarlos a analistas humanos, aprovechando su especialización declarada en el dominio.
- Asistente local de análisis de código para detección de patrones inseguros: al ejecutarse en GGUF sobre hardware de consumo, permite revisar repositorios en entornos air-gapped sin enviar código propietario a servicios externos.
- Enriquecimiento de inteligencia de amenazas: resumir y estructurar informes de incidentes, IoCs y campañas en formato legible para equipos SOC, con la ventaja de que el modelo cabe en una GPU de consumo.
- Generación de explicaciones didácticas sobre CWE y vectores de ataque: útil en formación interna de desarrolladores, con la cautela de verificar las respuestas por el riesgo de alucinación en un dominio técnico.
- Clasificación y etiquetado de tickets de seguridad: enrutar incidencias hacia equipos especializados según el tipo de vulnerabilidad descrita, usando la cuantización Q4_K_M (3,5 GB) para latencia baja.
- Análisis de capturas o diagramas de arquitectura (si la capacidad multimodal de `mmproj` está operativa): revisar esquemas de red o diagramas de flujo para señalar posibles superficies de ataque, aunque esta capacidad no está documentada y requeriría validación previa.
- Prototipado de chatbots de concienciación en seguridad: conversaciones guiadas sobre buenas prácticas, phishing o gestión de parches, en inglés y con verificación humana de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,1 GB; Q4_K_M ~3,5 GB; Q8_0 ~5,1 GB; f16 ~9,4 GB. Añadir ~0,7-1,1 GB si se usa el componente multimodal `mmproj`.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070); 12 GB o más para Q8_0 y f16 (RTX 3060 12GB, RTX 4070). En entornos de servidor, A100, H100 o L40S son sobredimensionadas para este tamaño, pero permiten mayor throughput y contexto.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M; también es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF directamente, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Margaux-Guardian-0.1 (esta ficha) | ~4,65B | No disponible | Ciberseguridad, CVE/CWE | Apache 2.0 | Sí |
| Modelos de la familia Gemma 4 de tamaño similar | ~4B (según familia) | No disponible en esta ficha | Generalista | Términos de Gemma | Sí (comunidad) |
| Modelos generalistas de ~7B (p. ej. Mistral 7B, Llama 3 8B) | 7-8B | 8K-128K según versión | Generalista | Apache 2.0 / Llama | Sí |

La comparativa cuantitativa con alternativas específicas de ciberseguridad no está disponible en la información proporcionada. Frente a modelos generalistas del mismo orden de tamaño, la ventaja declarada de Margaux-Guardian-0.1 es su ajuste al dominio de seguridad; la desventaja es la falta de documentación pública sobre entrenamiento y evaluación, que impide verificar esa ventaja.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al estar entrenado únicamente en inglés, es previsible un rendimiento pobre en castellano u otros idiomas.
- Riesgo de alucinación: alto en un dominio técnico como ciberseguridad, donde la model card no aporta benchmarks ni evaluaciones que respalden la precisión en CVE/CWE. Cualquier salida debe verificarse contra fuentes oficiales (NVD, MITRE).
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar usos con documentos largos sin pruebas empíricas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base `opirs/Margaux-Guardian-0.1` y, si aplica, las condiciones de la familia Gemma 4.
- La cuantización GGUF introduce pérdida de calidad frente al modelo base en safetensors; las cuantizaciones Q2_K y Q3 son especialmente agresivas.
- El componente multimodal (`mmproj`) no está documentado en la model card; su funcionamiento y calidad no están verificados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (14 de diciembre de 2026), lo que indica una publicación muy reciente sin validación comunitaria.
- No se indica pipeline en el Hub, lo que puede complicar la integración automática con `transformers`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Margaux-Guardian-0.1-GGUF
- Modelo base: https://huggingface.co/opirs/Margaux-Guardian-0.1
- Página de descargas de mradermacher: https://hf.tst.eu/model#Margaux-Guardian-0.1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
