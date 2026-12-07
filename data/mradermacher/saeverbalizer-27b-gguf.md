# mradermacher/SAEVerbalizer-27B-GGUF

## Resumen

SAEVerbalizer-27B es un modelo de lenguaje derivado de la familia Gemma, con 27.009.346.304 parámetros, publicado originalmente por el grupo THU-KEG y cuantizado a formato GGUF por mradermacher. Su propósito declarado no es la generación de texto convencional, sino la verbalización de representaciones internas: el modelo está diseñado para trabajar con sparse autoencoders (SAE) y traducir activaciones latentes de un modelo en descripciones legibles, una tarea propia de la interpretabilidad mecanicista.

La relevancia de esta ficha radica en que el repositorio ofrece únicamente cuantizaciones estáticas en GGUF del modelo base, lo que permite ejecutar localmente un modelo de 27B orientado a interpretabilidad sin necesidad de infraestructura de GPU de datacenter. El autor de las cuantizaciones es mradermacher, especialista en conversiones GGUF, y el modelo base es THU-KEG/SAEVerbalizer-27B.

La información disponible sobre arquitectura, datos de entrenamiento y benchmarks es escasa: la model card del repositorio cuantizado se limita a listar los ficheros GGUF y a remitir al modelo base. Por tanto, varios campos de esta ficha se marcan como "no disponible" en lugar de inferirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma (detalle exacto no disponible en la informacion proporcionada) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; versiones imatrix en repositorio i1 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (repositorio cuantizado); el modelo base se distribuye presumiblemente en safetensors, no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

El modelo base es THU-KEG/SAEVerbalizer-27B, del que la informacion proporcionada solo indica que deriva de la familia Gemma y que está etiquetado como "sparse-autoencoder", "mechanistic-interpretability" y "representation-verbalization". No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

El repositorio cuantizado no aporta detalles arquitectónicos adicionales. Las etiquetas de la model card sugieren que el modelo se entrena o ajusta para verbalizar características de SAE, es decir, para producir texto que describa qué representa una dirección latente concreta de un modelo. No se confirma si incorpora innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" y el pipeline text-generation.
- Verbalización de representaciones: tarea central del modelo, orientada a describir características de sparse autoencoders en lenguaje natural.
- Soporte para flujos de interpretabilidad mecanicista, según las etiquetas del repositorio.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, visión o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Verbalización de características de SAE: dado un vector latente de un sparse autoencoder entrenado sobre las activaciones de un modelo, usar SAEVerbalizer para generar una descripción en inglés de qué concepto o patrón captura esa dirección. Es el uso para el que el modelo fue diseñado según sus etiquetas.
- Auditoría de representaciones internas: integrar el modelo en un pipeline de interpretabilidad para etiquetar automáticamente miles de características latentes y priorizar las que requieran revisión humana.
- Investigación en alineación y seguridad: emplear las verbalizaciones para detectar características asociadas a comportamientos indeseados (toxicity, deception) antes de desplegar el modelo analizado.
- Docencia y divulgación: generar explicaciones legibles de activaciones internas para materiales formativos sobre interpretabilidad mecanicista.
- Análisis comparativo entre capas: verbalizar características de distintas capas de un transformer para estudiar cómo evoluciona la abstracción de representaciones a lo largo de la red.
- Despliegue local en investigación: ejecutar el modelo cuantizado en Q4_K_M (16,6 GB) en una estación de trabajo con GPU consumer para experimentos de interpretabilidad sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,6 GB con Q2_K; 15,8-16,6 GB con Q4_K_S/Q4_K_M; 22,3 GB con Q6_K; 28,8 GB con Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; A100 40/80 GB o H100 para Q8_0 y para el modelo base sin cuantizar.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o Q3_K_S, con margen ajustado.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para el modelo base en safetensors (compatibilidad no confirmada en la informacion disponible).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SAEVerbalizer-27B (este) | 27,0B | no disponible | gemma | GGUF | Orientado a verbalizacion de SAE |
| Gemma 2 27B | 27B | no disponible en esta ficha | gemma | safetensors, GGUF | Modelo generalista de la misma familia; no especializado en interpretabilidad |
| Modelos de verbalizacion de SAE de menor tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas documentadas en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Gemma, es previsible que herede sesgos del modelo original, aunque no se confirma.
- Riesgo de alucinacion: las verbalizaciones generadas pueden ser plausibles pero incorrectas; deben validarse con métricas de interpretabilidad antes de usarse en conclusiones científicas.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: licencia "gemma", sujeta a los términos de uso de Gemma de Google; es necesario revisar las condiciones para uso comercial antes de desplegarlo en producción.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Madurez: el repositorio tiene 64 descargas y 0 likes, lo que sugiere una adopción muy limitada y poca validación comunitaria.
- Especialización: no es un modelo generalista; su uso fuera de tareas de interpretabilidad puede dar resultados inferiores a modelos de propósito general del mismo tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SAEVerbalizer-27B-GGUF
- Modelo base: https://huggingface.co/THU-KEG/SAEVerbalizer-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/SAEVerbalizer-27B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#SAEVerbalizer-27B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
