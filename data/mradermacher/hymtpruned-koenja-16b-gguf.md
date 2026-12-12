# mradermacher/HYMTPruned-KOENJA-16B-GGUF

## Resumen

HYMTPruned-KOENJA-16B-GGUF es la versión cuantizada en formato GGUF del modelo schift-io/HYMTPruned-KOENJA-16B, una variante podada de un modelo de traducción automática de arquitectura MoE (mixture of experts) especializado en el par de idiomas coreano-japonés-inglés. La cuantización la mantiene mradermacher, un conocido publicador de quants GGUF en Hugging Face, que distribuye los pesos en múltiples niveles de compresión para facilitar su despliegue en hardware de consumo.

El modelo base pertenece a la familia HY-MT3 (según las etiquetas de la model card) y ha sido sometido a un proceso de pruning que reduce el número de parámetros hasta los 15.865.037.760 (~15,9 mil millones) parámetros totales. Está pensado para tareas de traducción conversacional entre coreano, inglés y japonés, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue local para traducción trilingüe de alta calidad, con cuantizaciones que van desde los 6,0 GB (Q2_K) hasta los 17,0 GB (Q8_0), lo que permite ejecutarlo en GPUs de consumo como la RTX 4090 o incluso en configuraciones con menos VRAM si se opta por cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), podado (pruning) |
| Parametros totales | 15.865.037.760 (~15,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | coreano (ko), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer con mezcla de expertos (MoE), tal como indican las etiquetas de la model card. El proceso de pruning aplicado por schift-io reduce el número de parámetros del modelo original, dando como resultado un modelo de aproximadamente 15,9 mil millones de parámetros totales. No se dispone de información detallada sobre el número de parámetros activos por token, el número de expertos, la longitud de contexto nativa ni la composición exacta del dataset de entrenamiento en la información proporcionada.

Tampoco se han publicado en la documentación disponible detalles sobre el proceso de alineación (RLHF, DPO) ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del repositorio cuantizado se limita a indicar que se trata de cuantizaciones estáticas del modelo original, generadas con la herramienta de mradermacher, y que no se han producido cuantizaciones ponderadas con imatrix en el momento de la publicación.

## Capacidades

- Traducción automática entre coreano, inglés y japonés, con soporte para conversaciones multi-turno (etiqueta "conversational").
- Generación de texto en los tres idiomas soportados.
- Capacidad de mantener contexto conversacional, según la etiqueta "conversational" del repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a coreano, inglés y japonés.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica coreano-japonés: el modelo puede traducir manuales y documentación entre ambos idiomas, aprovechando su especialización en el par coreano-japonés y su licencia Apache 2.0 para uso comercial.
- Atención al cliente multilingüe en Corea y Japón: se puede desplegar como motor de traducción en sistemas de chat que atiendan a usuarios coreanos y japoneses, traduciendo en tiempo real las conversaciones con agentes o bots.
- Localización de videojuegos: el modelo puede traducir diálogos y textos de interfaz entre coreano, inglés y japonés, integrándose en pipelines de localización con cuantizaciones Q4_K_M para un equilibrio entre calidad y velocidad.
- Traducción de contenido web y redes sociales: con cuantizaciones ligeras (Q2_K o Q3_K_S), el modelo cabe en GPUs de consumo y puede procesar grandes volúmenes de texto en lotes para traducción de contenido generado por usuarios.
- Subtitulado automático coreano-japonés: el modelo puede traducir subtítulos entre ambos idiomas en flujos de postproducción, usando la cuantización Q5_K_M para mayor fidelidad en la traducción.
- Investigación en traducción automática: al ser un modelo MoE podado con licencia permisiva, sirve como base para experimentos académicos sobre pruning, cuantización y evaluación de traducción en idiomas de bajos recursos como el coreano y el japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6,0 GB (Q2_K) y 17,0 GB (Q8_0) solo para los pesos; añadir aproximadamente 1-2 GB adicionales para el contexto y overhead de la aplicación.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M o Q4_K_M; RTX 4060 Ti (16 GB) para Q4_K_M; GPUs con 8 GB para Q2_K o Q3_K_S.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones desde Q2_K hasta Q5_K_M en GPUs de 8-16 GB; Q6_K y Q8_0 requieren 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF (vLLM con soporte GGUF, aunque no es el formato nativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| HYMTPruned-KOENJA-16B-GGUF | ~15,9 mil M (MoE podado) | no disponible | ko, en, ja | Apache 2.0 | GGUF |
| Qwen3-30B-A3B (referencia de mradermacher) | 30 mil M totales, 3 mil M activos | no disponible | multilingüe | Apache 2.0 | GGUF |
| Modelos de traducción dedicados (p. ej. NLLB-200) | variable (600M-54B) | no disponible | 200 idiomas | CC-BY-NC / Apache 2.0 según variante | safetensors, GGUF |

La comparativa con modelos de traducción dedicados como NLLB es limitada porque no se dispone de datos de rendimiento del modelo evaluado. La principal ventaja diferencial de este modelo es su especialización en el par coreano-japonés y su licencia Apache 2.0, que permite uso comercial sin las restricciones de licencias no comerciales habituales en modelos de traducción.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo entrenado principalmente con datos de coreano, inglés y japonés, puede reflejar sesgos culturales y lingüísticos de esos corpus.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de traducción puede producir traducciones plausibles pero incorrectas, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- Limitaciones de contexto o idioma: solo soporta coreano, inglés y japonés; no se ha documentado la longitud máxima de contexto, lo que supone un riesgo para documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero se debe mantener el aviso de licencia y la atribución correspondiente.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_S pueden degradar notablemente la calidad de traducción; se recomienda Q4_K_M o superior para producción. No se han publicado evaluaciones de calidad por cuantización. El modelo base es un pruning, por lo que puede haber perdido capacidades respecto al modelo original completo.

## Enlaces

- Repositorio Hugging Face del modelo cuantizado: https://huggingface.co/mradermacher/HYMTPruned-KOENJA-16B-GGUF
- Modelo base: https://huggingface.co/schift-io/HYMTPruned-KOENJA-16B
- Página de descargas de mradermacher: https://hf.tst.eu/model#HYMTPruned-KOENJA-16B-GGUF
- Repositorio de solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub de mradermacher: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
