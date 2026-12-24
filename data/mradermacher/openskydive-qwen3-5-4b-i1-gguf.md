# mradermacher/OpenSkydive-Qwen3.5-4B-i1-GGUF

## Resumen

OpenSkydive-Qwen3.5-4B es un modelo multimodal de tipo agente GUI y "computer use" desarrollado por Traly, orientado a streaming de vídeo y operación full-duplex sobre interfaces gráficas. La ficha que nos ocupa es la cuantización GGUF con método imatrix realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo se construye sobre la arquitectura Qwen 3.5 y cuenta con aproximadamente 4.000 millones de parámetros según el nombre del repositorio (los metadatos del Hub indican 1.550.888 tensores de pesos, dato que no permite derivar el número exacto de parámetros).

Su relevancia actual radica en que combina dos tendencias emergentes: los agentes que controlan ordenadores mediante visión (GUI agents) y el procesamiento de flujo continuo de vídeo con latencia baja (full-duplex). Al estar cuantizado en GGUF con licencia Apache 2.0, se posiciona como una opción despliegue local para prototipos de automatización de escritorio, aunque la información pública disponible sobre el modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen 3.5 (detalles específicos no disponibles) |
| Parametros totales | ~4B (según nombre del repositorio; no confirmado en metadatos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones ponderadas/imatrix: Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); archivos mmproj para visión en el repositorio estático |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Por los tags del repositorio (`qwen3_5`, `full-duplex`, `gui-agent`, `computer-use`, `video-streaming`, `multimodal-streaming`) se infiere que se trata de un transformer multimodal con capacidad de procesar flujo de vídeo y de actuar como agente sobre interfaces gráficas. El modelo base es `Traly/OpenSkydive-Qwen3.5-4B`, del cual esta ficha es únicamente una cuantización.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. El proceso de cuantización empleado por mradermacher utiliza pesos ponderados con matriz de importancia (imatrix), generada por el propio autor del repositorio, lo que suele mejorar la calidad de las cuantizaciones de baja precisión respecto a las cuantizaciones estáticas. Los archivos `mmproj` necesarios para el procesamiento visual se alojan en el repositorio estático `mradermacher/OpenSkydive-Qwen3.5-4B-GGUF`.

## Capacidades

- Procesamiento multimodal con entrada de vídeo en streaming y flujo full-duplex (según tags del repositorio).
- Agente GUI y computer use: interpretación de pantallas y generación de acciones sobre interfaces gráficas.
- Generación de texto y razonamiento dentro de un modelo de ~4B parámetros.
- Capacidad de operar en modo streaming multimodal, orientada a aplicaciones de baja latencia.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes multi-paso: implícito en el tag `gui-agent`, sin detalles públicos.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Automatización de escritorio: el modelo puede interpretar capturas de pantalla y generar acciones de ratón y teclado para completar tareas repetitivas en entornos controlados, aprovechando su orientación a computer use.
- Agentes GUI para pruebas de software: integrado en pipelines de QA, permite recorrer interfaces de aplicaciones y detectar regresiones visuales o funcionales en builds nocturnos.
- Asistencia en streaming de vídeo: el tag `video-streaming` sugiere uso en aplicaciones que procesan vídeo en tiempo real, como monitorización de pantallas o análisis de flujos de cámara con baja latencia.
- Prototipos de agentes full-duplex: útil para experimentar con interacción continua entre usuario y modelo sin esperas de turno, por ejemplo en asistentes de escritorio.
- Despliegue local en estaciones de trabajo: al ser un GGUF de ~4B, puede ejecutarse en portátiles con GPU de consumo para demos y validación de conceptos sin depender de la nube.
- Investigación en agentes multimodales: como base cuantizada para experimentos de reproducción de papers sobre GUI agents y streaming multimodal, con la ventaja de la licencia Apache 2.0.
- Educación y formación: permite ilustrar conceptos de computer use y streaming multimodal en entornos académicos con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2 y 3 GB para cuantizaciones Q4_K_M de un modelo de ~4B; entre 1,5 y 2 GB para Q3_K_M; alrededor de 4-5 GB para Q6_K.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores para cuantizaciones altas; A10G, L4 o A100 para despliegue en servidor.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs con 6-8 GB de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el repositorio incluye el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles; dependerán de la cuantización, la GPU y la longitud de contexto efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B (esta ficha, GGUF) | ~4B | no disponible | Apache 2.0 | Agente GUI y streaming multimodal |
| Qwen2.5-VL-3B | ~3B | 32K (según documentación pública) | Apache 2.0 | Visión-lenguaje general |
| InternVL2-4B | ~4B | 32K (según documentación pública) | MIT | Visión-lenguaje general |
| Llama 3.2 3B Vision | ~3B | 128K | Llama 3.2 Community | Visión-lenguaje general |

La comparativa se ofrece a título orientativo: no se han publicado benchmarks del modelo OpenSkydive que permitan una comparación cuantitativa con las alternativas. La diferencia principal es su orientación específica a agentes GUI y streaming full-duplex, frente al enfoque generalista de los modelos citados.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la información pública; al derivar de Qwen 3.5 y de un dataset no documentado, pueden heredarse sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; en tareas de computer use, las alucinaciones sobre el estado de la interfaz pueden provocar acciones erróneas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Traly/OpenSkydive-Qwen3.5-4B` y las condiciones de los datasets empleados.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que dificulta planificar aplicaciones de streaming prolongado.
- Cuantizaciones de baja precisión (Q2, IQ2): pueden degradar notablemente la calidad en tareas de percepción visual y control de GUI; se recomienda Q4_K_M o superior para producción.
- Archivos mmproj: es imprescindible descargarlos del repositorio estático para habilitar la entrada visual; sin ellos el modelo solo procesará texto.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-i1-GGUF
- Repositorio GGUF estático (con mmproj): https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Página de overview del autor: https://hf.tst.eu/model#OpenSkydive-Qwen3.5-4B-i1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
