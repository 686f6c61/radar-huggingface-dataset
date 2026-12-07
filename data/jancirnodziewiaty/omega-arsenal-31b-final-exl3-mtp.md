# jancirnodziewiaty/Omega-Arsenal-31B-Final-exl3-mtp

## Resumen

Omega-Arsenal-31B-Final-exl3-mtp es una cuantización en formato exl3 (exllamav3) del finetune ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario jancirnodziewiaty. El repositorio incluye dos componentes: el modelo cuantizado a 2.5 bits por peso (12,6 GiB en dos shards) y un drafter MTP (multi-token prediction) de 4 capas y 0,31 GiB, convertido también a exl3. El objetivo es permitir la ejecución del modelo de 31B parámetros en tarjetas de 16 GB de VRAM con decodificación especulativa activa y contexto de aproximadamente 131k tokens.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización derivado, no de un modelo con model card técnica propia, benchmarks ni documentación de entrenamiento. La información disponible se limita a la estructura del repositorio, los formatos y el origen declarado de los pesos. Todo lo relativo a arquitectura del modelo base, datos de entrenamiento, idiomas o licencia debe remitirse al repositorio original, que no forma parte de la información proporcionada.

El drafter MTP procede de google/gemma-4-31B-it-assistant según la model card, y el autor indica que se comparte entre las cuantizaciones basadas en Gemma de su serie, sin ajuste específico por finetune. Esto sugiere que el modelo base es de la familia Gemma, aunque no se confirma de forma explícita en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma según la model card; sin confirmación explícita) |
| Parámetros totales | 31B (según el nombre del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | ~131k tokens con MTP drafting en tarjeta de 16 GB (dato del autor) |
| Tipos de cuantización | exl3 2.5 bpw (scale mul 1.25); drafter MTP en exl3 de 4 capas |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la licencia upstream del modelo base, no especificada) |
| Formato de pesos | safetensors en formato exl3 (exllamav3); dos shards más índice para el modelo, carpeta `mtp-b4/` para el drafter |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens, la composición del dataset ni las técnicas de alineación (RLHF/DPO) del modelo base ReadyArt/Omega-Arsenal-31B-Final. La model card del repositorio de cuantización no los documenta.

La innovación técnica destacable de este artefacto es el uso de decodificación especulativa mediante un drafter MTP de 4 capas, empaquetado en exl3 y pensado para cargarse junto al modelo principal en exllamav3. El drafter proviene de google/gemma-4-31B-it-assistant y, según el autor, no está ajustado por finetune, sino compartido entre las cuantizaciones de la serie. La cuantización a 2.5 bpw con factor de escala 1.25 es agresiva y prioriza la reducción de huella de memoria frente a la fidelidad numérica.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base, no documentadas en este repositorio.
- Decodificación especulativa con drafter MTP: acelera la generación al proponer tokens que el modelo principal verifica.
- Contexto largo: el autor reporta ~131k tokens en una tarjeta de 16 GB con MTP activo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en hardware de consumo: cargar el modelo de 31B en una GPU de 16 GB gracias a la cuantización 2.5 bpw y al drafter MTP, para prototipado local de asistentes de texto sin infraestructura de centro de datos.
- Procesamiento de documentos largos: aprovechar la ventana de ~131k tokens para resumir contratos, informes o transcripciones extensas en una sola pasada.
- Experimentación con decodificación especulativa: evaluar el impacto del drafter MTP en latencia y throughput dentro de exllamav3, comparándolo con decodificación autoregresiva estándar.
- Investigación sobre cuantización extrema: analizar la degradación de calidad de un modelo de 31B a 2.5 bpw frente a cuantizaciones de 4 u 8 bits en tareas de razonamiento y generación.
- Base para finetunes ligeros o adaptadores: servir como punto de partida de bajo coste de memoria para experimentos de ajuste sobre el modelo base.
- Evaluación comparativa de drafters: comprobar si un drafter compartido entre finetunes de la misma familia mantiene tasas de aceptación aceptables en un finetune concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de velocidad de decodificación (tokens por segundo), y no se dispone de datos del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo cuantizado ocupa 12,6 GiB y el drafter 0,31 GiB; con overhead de contexto y caché KV, el autor indica que cabe en una tarjeta de 16 GB con MTP y ~131k de contexto.
- GPU recomendadas: no especificadas por el autor; por tamaño, encaja en RTX 4080/4090 (16-24 GB) y en GPUs de centro de datos como A100 o H100 si se busca mayor contexto o lote.
- GPU de consumo: sí, en tarjetas de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Opciones de despliegue: exclusivamente exllamav3 (loader declarado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato exl3 no es compatible con ellos sin conversión.
- Latencia y throughput: no disponibles; el autor solo afirma que el MTP drafting permite el contexto indicado en 16 GB, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-exl3-mtp | 31B | ~131k (con MTP, 16 GB) | exl3 2.5 bpw + drafter MTP | no disponible | Hugging Face, 0 descargas |
| ReadyArt/Omega-Arsenal-31B-Final (base) | 31B | no disponible | safetensors (presumiblemente) | no disponible | Hugging Face |
| google/gemma-4-31B-it-assistant (origen del drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Artefacto derivado: no es un modelo entrenado desde cero ni documentado técnicamente; toda evaluación de calidad debe hacerse contra el modelo base.
- Cuantización agresiva: 2.5 bpw puede degradar el razonamiento, la coherencia en contextos largos y la precisión factual frente al modelo original en safetensors.
- Licencia no especificada: la model card indica que hereda la licencia upstream del modelo base, pero esta no se detalla; verificar antes de cualquier uso comercial.
- Dependencia de software: requiere exllamav3, lo que limita la portabilidad a otros motores de inferencia.
- Drafter no ajustado: el MTP head es compartido entre finetunes y no está adaptado a este modelo concreto, por lo que la tasa de aceptación puede ser subóptima.
- Sin datos de sesgos, alucinación ni idiomas: no hay información publicada sobre comportamiento multilingüe, sesgos conocidos o tasas de alucinación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Fecha de creación futura en los metadatos (2026-12-06): comprobar la integridad y procedencia de los archivos antes de usarlos en producción.

## Enlaces

- Repositorio de cuantización: https://huggingface.co/jancirnodziewiaty/Omega-Arsenal-31B-Final-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Origen del drafter MTP: https://huggingface.co/google/gemma-4-31B-it-assistant
- Loader exllamav3: https://github.com/turboderp-org/exllamav3
