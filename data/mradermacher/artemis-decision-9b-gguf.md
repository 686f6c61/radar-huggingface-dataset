# mradermacher/Artemis-Decision-9B-GGUF

## Resumen

Artemis-Decision-9B es un modelo de lenguaje de aproximadamente 8.950 millones de parámetros (8,95 B) desarrollado por TurinTech y distribuido en formato GGUF por el usuario mradermacher. Se presenta como un modelo especializado en toma de decisiones (etiquetas decision-model, systemone y decision-index), orientado a tareas de razonamiento estructurado y selección entre alternativas, más que a la generación de texto generalista. El repositorio que nos ocupa es una conversión a GGUF del modelo original `turintech/Artemis-Decision-9B`, publicada el 9 de diciembre de 2026.

La relevancia de esta ficha reside en que permite ejecutar un modelo de casi 9 B en hardware de consumo mediante cuantización, algo imposible con los pesos originales en precisión completa. El autor de la cuantización ofrece un abanico amplio de tipos (desde Q2_K de 4,0 GB hasta f16 de 18,0 GB), lo que facilita el despliegue local con llama.cpp u Ollama. La licencia es CC-BY-NC-4.0, es decir, no permite uso comercial.

No se dispone de información publicada sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks en la documentación proporcionada; esta ficha lo indica explícitamente en cada apartado afectado en lugar de especular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, sin confirmar en la informacion) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base `turintech/Artemis-Decision-9B` en la documentación disponible. Por el número de parámetros (8,95 B) y la librería declarada (`transformers`), se trata de un modelo denso de escala 9 B, pero no se confirma si emplea atención estándar, atención lineal, mezcla de expertos u otra variante. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste fino supervisado, RLHF o DPO.

El elemento diferencial declarado es su orientación a la toma de decisiones (etiquetas `decision-model`, `systemone` y `decision-index`), lo que sugiere un entrenamiento o ajuste específico para evaluar opciones y emitir una decisión estructurada. No obstante, la model card del repositorio GGUF no aporta detalles técnicos sobre este proceso; la información procede únicamente de las etiquetas del modelo. El repositorio de cuantización emplea la versión 2 del proceso de cuantización de mradermacher y no incluye quants ponderados por imatrix, según indica el propio autor.

## Capacidades

- Generación de texto conversacional en inglés (etiqueta `conversational`).
- Toma de decisiones y selección entre alternativas, según la orientación declarada del modelo (`decision-model`, `decision-index`).
- Procesamiento de entrada exclusivamente textual (etiqueta `text-only`); no se declaran capacidades de visión ni audio.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo mediante APIs compatibles con el formato de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento y clasificación de decisiones en pipelines internos: el modelo puede recibir un conjunto de opciones y el contexto de una petición para emitir una selección razonada, aprovechando su ajuste específico a tareas de decisión.
- Sistemas de soporte a la decisión en investigación: útil para prototipar asistentes que prioricen alternativas (por ejemplo, selección de hipótesis o de configuración experimental) en entornos de laboratorio, dado que la licencia no comercial encaja con uso académico.
- Evaluación de políticas y reglas en entornos simulados: al ser un modelo de 9 B cuantizable, puede desplegarse en una estación de trabajo para iterar sobre lógicas de decisión sin depender de APIs externas.
- Filtrado y triaje de tickets o incidencias: clasificación de casos en categorías de actuación mediante generación estructurada, con la ventaja de ejecución local y bajo coste por inferencia.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse íntegramente en local con llama.cpp u Ollama, los datos no salen de la infraestructura del usuario, algo relevante en sectores regulados.
- Prototipado rápido de asistentes conversacionales en inglés: la variante Q4_K_M (5,8 GB) permite levantar un chatbot funcional en una GPU de consumo para pruebas de concepto.
- Investigación sobre modelos especializados en decisión: sirve como referencia para comparar el comportamiento de un modelo ajustado a decisiones frente a modelos generalistas del mismo tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada):
  - Q2_K (4,0 GB): ~5-6 GB de VRAM.
  - Q4_K_M (5,8 GB): ~7-8 GB de VRAM.
  - Q5_K_M (6,6 GB): ~8-9 GB de VRAM.
  - Q6_K (7,5 GB): ~9-10 GB de VRAM.
  - Q8_0 (9,6 GB): ~11-12 GB de VRAM.
  - f16 (18,0 GB): ~20 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q5; RTX 4090 (24 GB) para Q8_0 y f16; A100 o H100 para despliegues concurrentes o contextos largos.
- Cabe en GPU de consumo: sí, las variantes Q2_K a Q5_K_M en GPU con 8-12 GB de VRAM; Q6_K y Q8_0 en GPU de 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base declara compatibilidad con `transformers` y con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación rigurosa con alternativas. Como referencia de categoría (modelos densos de ~9 B en inglés, cuantizables a GGUF), podrían considerarse modelos como Gemma 2 9B o Mistral 7B, pero no se han encontrado en la información proporcionada datos que permitan comparar rendimiento, contexto o calidad con Artemis-Decision-9B.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Artemis-Decision-9B | 8,95 B | no disponible | cc-by-nc-4.0 | si |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producto o servicio de pago requiere autorización expresa del titular.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de calibración; en tareas de decisión, una salida errónea puede tener consecuencias operativas, por lo que se recomienda validación humana.
- Sesgos: no se documentan análisis de sesgo; al ser un modelo entrenado principalmente en inglés, puede arrastrar sesgos culturales y lingüísticos de ese corpus.
- Especialización: su orientación a decisiones puede hacerlo menos adecuado para generación creativa o tareas generalistas frente a modelos de propósito general del mismo tamaño.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_M degradan la calidad según advierte el propio autor (Q3_K_M marcado como "lower quality"); para producción se recomienda Q4_K_M o superior.
- Sin quants ponderados por imatrix: el autor indica que no están disponibles, lo que puede afectar ligeramente a la calidad frente a cuantizaciones ponderadas.
- Ausencia de datos técnicos: no se conocen contexto máximo, arquitectura ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para contextos largos o dominios específicos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Artemis-Decision-9B-GGUF
- Modelo base: https://huggingface.co/turintech/Artemis-Decision-9B
- Página de descargas del autor: https://hf.tst.eu/model#Artemis-Decision-9B-GGUF
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
