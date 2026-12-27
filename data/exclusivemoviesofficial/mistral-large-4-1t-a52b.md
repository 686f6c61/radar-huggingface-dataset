# ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B

## Resumen

Mistral Large 4 —conocido internamente como "Le Chonk"— es el modelo más grande publicado por Mistral AI hasta la fecha: un Mixture-of-Experts nativamente multimodal de aproximadamente 1 billón de parámetros totales y unos 52.000 millones activos por token. Se entrenó desde cero en 3.800 GPU NVIDIA Grace Blackwell en los propios centros de datos de Mistral en Europa, y unifica en un único conjunto de pesos capacidades de instrucción, razonamiento, código y flujos agénticos.

El modelo acepta entrada de texto e imagen con salida de texto, emplea un codificador de visión de estilo Pixtral capacitado para tamaños y relaciones de aspecto variables, y soporta una ventana de contexto de 1 millón de tokens. Incluye un modo de razonamiento configurable por petición (bajo, medio, alto) y un cabezal de decodificación especulativa DSpark incrustado en el checkpoint.

Su relevancia actual radica en que combina pesos abiertos, contexto de 1M, multimodalidad y soporte nativo de function calling y JSON estricto, con un rendimiento destacado declarado en ciberseguridad, finanzas, derecho y grounding visual. Se distribuye bajo una licencia propia de Mistral, no plenamente permisiva para servicios gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (texto + imagen, salida texto), codificador de visión estilo Pixtral |
| Parametros totales | ~1 billón (1T) |
| Parametros activos | ~52B activos por token (49B en el cuerpo MoE + embeddings y capas de salida) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | FP8 (checkpoint mostrado), NVFP4 (checkpoint separado); soporta también conversiones a GGUF vía llama.cpp |
| Idiomas soportados | 160+ idiomas nativos (el listado de la ficha incluye 38 idiomas oficiales/regionales, incluidas todas las lenguas oficiales de la UE) |
| Licencia | Propietaria: `proprietary-exclusive-movies-ltd` (etiquetada como `license: other`, con nombre propio del publicador); el README del autor hace referencia a la Mistral Ecosystem Open-Weight License |
| Formato de pesos | Safetensors (repo de ~1060,6 GB), con soporte vLLM, SGLang, transformers y llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de grano fino con 128 expertos enrutados (4 activos por token) y 1 experto compartido, lo que permite un ratio de activación de en torno al 5% respecto al total. El cuerpo MoE aporta ~49B de parámetros activos; sumando embeddings y capa de salida, el total activo por token es de ~52B. Incluye un codificador de visión tipo Pixtral capaz de procesar imágenes de tamaño y relación de aspecto variables. El checkpoint incorpora, además, un cabezal de decodificación especulativa DSpark embebido, que permite acelerar la generación sin un modelo borrador externo.

El entrenamiento se realizó desde cero en 3.800 GPU NVIDIA Grace Blackwell, en la infraestructura de Mistral en Europa. El README del autor no detalla el número de tokens vistos, la composición exacta del dataset ni la existencia de fases de alineación como RLHF o DPO. Sí se documenta que unifica capacidades de instrucción, razonamiento y uso agéntico en los mismos pesos, con un modo de razonamiento configurable (`low`, `medium`, `high`) por petición, y con adherencia reforzada a system prompts y a esquemas JSON estrictos.

## Capacidades

- Generación de texto, razonamiento complejo con niveles de esfuerzo configurables y modo "thinking" mediante etiquetas think.
- Codificación y flujos agénticos: rendimiento declarado cercano al estado del arte en tareas de agentes de programación.
- Multimodalidad de entrada imagen + texto: análisis de gráficos, dibujos técnicos y documentos con grounding visual destacado.
- Function calling nativo, salida JSON y aplicación estricta de esquemas JSON.
- Soporte de agentes y razonamiento multi-paso.
- Multilingüismo nativo en 160+ idiomas, incluidas todas las lenguas oficiales de la UE.
- Adherencia fuerte a system prompts.
- Rendimiento declarado estado del arte entre modelos de pesos abiertos en ciberseguridad, con rechazo de peticiones maliciosas.
- Contexto de 1.000.000 de tokens.

## Casos de uso

- Análisis de documentos extensos y contratos: la ventana de 1M tokens permite cargar expedientes completos (PDFs, informes) sin trocear y razonar sobre ellos, algo viable gracias al modo de razonamiento `high`.
- Agentes de programación en producción: el soporte de function calling y JSON estricto, junto al rendimiento declarado en el índice de agentes de codificación, lo hace adecuado para integrarse en pipelines de CI/CD donde el agente ejecuta herramientas y devuelve parches.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo (historial extenso, base de conocimiento embebida) apoyadas en la adherencia a system prompts y a la política de la empresa.
- Revisión de imágenes técnicas en sectores industriales o sanitarios: el codificador Pixtral de relaciones de aspecto variables permite analizar planos, radiografías o esquemas con grounding visual, devolviendo salidas estructuradas.
- Cumplimiento normativo y análisis legal: el modelo declara capacidad específica en derecho y finanzas y ventana de 1M tokens, apto para revisar contratos, cláusulas y normativa y emitir extracciones JSON.
- Detección y triaje de incidentes de seguridad: el rendimiento declarado en ciberseguridad, con rechazo de peticiones maliciosas, lo hace útil para asistentes internos de análisis de alertas y redacción de mitigaciones.
- Asistentes multilingües para la administración pública en la UE: al ser fluido en todas las lenguas oficiales de la UE, puede atender consultas y generar respuestas en el idioma del ciudadano.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo comparado | Nota |
|---|---|---|---|
| Artificial Analysis Coding Agent Index | 48% | GLM-5.3 (empatado como referencia abierta) | Usa un 47% menos de tokens por tarea de media |
| Artificial Analysis Intelligence Index v5 | 26 | Mejor puntuación entre modelos de pesos abiertos occidentales | Los modelos abiertos chinos lideran este índice agregado |

No se han publicado en la información disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K con cifras concretas.

## Requisitos de hardware

- VRAM estimada para el checkpoint FP8: en torno a 1 TB, dado el tamaño de repo de 1060,6 GB; el checkpoint NVFP4 reduce la huella, pero Mistral no detalla la cifra exacta en la información proporcionada.
- GPU recomendadas por el fabricante: NVIDIA Grace Blackwell (entrenamiento en 3.800 unidades); el checkpoint NVFP4 está orientado a GPU Blackwell.
- No cabe en GPU de consumo (RTX 4090, etc.); el acceso a este modelo sólo es realista mediante clústeres con varias GPU de clase数据中心 o a través de la API alojada.
- Opciones de despliegue: vLLM, SGLang, llama.cpp y transformers.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Large 4 (este) | ~1T totales / ~52B activos | 1M | Coding Agent Index 48%; Intelligence Index 26 | Propietaria (licencia "otro" más la propia de Mistral) | Pesos abiertos + API Mistral |
| GLM-5.3 | no disponible | no disponible | Coding Agent Index 48% (referencia) | no disponible | no disponible |
| Modelos abiertos chinos de mayor puntuación en Intelligence Index v5 | no disponible | no disponible | Puntuación superior a 26 en Intelligence Index v5 | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia propietaria de Mistral con condiciones: el uso comercial general se permite, pero ofrecer el modelo como Model-as-a-Service requiere licencia comercial separada con Mistral.
- La ficha de Hugging Face lista la licencia como `proprietary-exclusive-movies-ltd` bajo autor `ExclusiveMoviesOfficial`, lo que no coincide con la licencia del modelo card del fabricante; conviene verificar procedencia y autoría antes de uso en producción.
- Sesgos conocidos: no documentados en los datos disponibles.
- Riesgo de alucinación: inherente a los modelos generativos; el modo de razonamiento no garantiza veracidad en contextos de 1M tokens.
- El coste de inferencia en hardware propio es muy elevado (checkpoint de ~1 TB); para la mayoría de equipos el uso realista es a través de la API.
- A pesar de los 160+ idiomas anunciados en el model card, el listado estructurado de la ficha sólo recoge 38; conviene validar la calidad de idiomas minoritarios.
- El rendimiento declarado se basa en índices de terceros (Artificial Analysis) y no se han detallado en la información disponible métricas de benchmarks clásicos (MMLU, HumanEval, GSM8K).

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Large-4-1T-A52B
- Blog de Mistral: https://mistral.ai/news/mistral-large-4-oss/
- Informe técnico: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/assets/technical_report.pdf
- Licencia: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/blob/main/LICENSE
- Checkpoint NVFP4: https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B-NVFP4
- API Mistral: https://docs.mistral.ai/models/mistral-large-4-0
- Galería de demos: https://mistralai-ml4-le-chonk-gallery.hf.space/
- Mistral Vibe (agente de programación): https://github.com/mistralai/mistral-vibe
