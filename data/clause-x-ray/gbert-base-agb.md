# clause-x-ray/gbert-base-agb

## Resumen

Clause X-ray topic classifier (gbert-base) es un modelo de clasificación de texto en alemán desarrollado por el proyecto Clause X-ray, un fine-tuning de `deepset/gbert-base` sobre el corpus AGB-DE (Daniel Braun y Florian Matthes, ACL 2024). Su tarea es asignar a cada cláusula de unos términos y condiciones alemanes de consumo (AGB, de tiendas online que venden productos) una de 22 temáticas predefinidas, como pago, entrega, desistimiento o responsabilidad.

El modelo resuelve un problema concreto del análisis legal automatizado: segmentar y etiquetar cláusulas contractuales de forma consistente para alimentar flujos de revisión, extracción de riesgos o generación de resúmenes estructurados. Es relevante porque el corpus AGB-DE es un recurso académico reciente y abierto, y este modelo ofrece una línea base reproducible para clasificación temática de cláusulas en alemán.

Arquitectura BERT encoder-only con 109.944.598 parámetros, ventana de 512 tokens por cláusula, licencia CC-BY-SA 4.0 y pesos en safetensors. El repositorio ocupa 0,4 GB y está pensado para inferencia con la librería `transformers` y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder-only), fine-tuning de `deepset/gbert-base` |
| Parametros totales | 109.944.598 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por cláusula |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | alemán (de) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Numero de etiquetas | 22 temáticas (`id2label`) |
| Modelo base | deepset/gbert-base |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 12 capas derivado de `deepset/gbert-base`, adaptado mediante fine-tuning supervisado para clasificación multiclase de cláusulas. La entrada es una única cláusula (hasta 512 tokens) y la salida son logits sobre 22 etiquetas temáticas definidas en `id2label`.

El entrenamiento se realizó sobre el corpus AGB-DE (Daniel Braun y Florian Matthes, "AGB-DE: A Corpus for the Automated Legal Assessment of Clauses in German Consumer Contracts", ACL 2024), compuesto por contratos de términos y condiciones de tiendas online alemanas que venden productos. El split de test que reporta el autor contiene 17 contratos reservados por contrato y 767 cláusulas. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (en un modelo encoder-only de clasificación no es lo habitual).

## Capacidades

- Clasificación de cláusulas de AGB alemanas en 22 temáticas (pago, entrega, desistimiento, responsabilidad, etc.).
- Salida de logits por etiqueta, apta para umbralización o selección de la clase más probable.
- Procesamiento de cláusulas individuales de hasta 512 tokens.
- Integración con `transformers` y con text-embeddings-inference (endpoints compatibles).
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al alemán.

## Casos de uso

- Revisión automatizada de términos y condiciones de tiendas online: el modelo etiqueta cada cláusula con su temática para que un revisor humano priorice las secciones de pago, desistimiento o responsabilidad sin leer el contrato completo.
- Construcción de índices temáticos de contratos: al clasificar cláusula a cláusula, se puede generar un mapa de la estructura del AGB (por ejemplo, cuántas cláusulas de entrega o de devolución contiene) para búsqueda y navegación.
- Extracción de riesgos legales: filtrar cláusulas de responsabilidad o penalizaciones y enviarlas a un segundo modelo o a un revisor para evaluación de abusividad.
- Enriquecimiento de datasets legales: usar el modelo como etiquetador débil para preanotar cláusulas de nuevos contratos y reducir el coste de anotación manual en proyectos de investigación.
- Comparación entre contratos: clasificar dos AGB y comparar la distribución de temáticas para detectar diferencias estructurales entre proveedores.
- Filtrado previo en pipelines de análisis contractual: descartar o agrupar cláusulas irrelevantes (por ejemplo, identificaciones o definiciones) antes de pasarlas a modelos generativos, reduciendo el coste de cómputo.
- Investigación académica sobre AGB-DE: reproducir o extender los resultados del paper de Braun y Matthes usando el mismo modelo base y licencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split de test de AGB-DE (17 contratos reservados por contrato, 767 cláusulas):

| Metrica | Valor |
|---|---|
| Accuracy | 84,6 % |
| Macro-F1 (21 temáticas con cláusulas en test) | 80,0 % |

No se han publicado en la información disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,4-0,5 GB para los pesos (109,9 M de parámetros) más el overhead de activaciones y tokenizador; en fp16/bf16 baja a unos 0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: `transformers` (Python), text-embeddings-inference (el repo está marcado como endpoints_compatible), y en teoría exportación a ONNX; no se mencionan integraciones con vLLM, llama.cpp ni Ollama (no aplican a un encoder de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clause-x-ray/gbert-base-agb | 109,9 M | 512 tokens | Clasificación de cláusulas AGB (22 clases) | CC-BY-SA 4.0 | Hugging Face |
| deepset/gbert-base | ~110 M | 512 tokens | Modelo base alemán (masked LM) | MIT (según el repo original) | Hugging Face |
| Modelos legales alemanes genéricos (p. ej. fine-tunings de gbert sobre corpus legales) | variable | 512 tokens | Clasificación/NER legal | variable | Hugging Face |

No se dispone de datos de benchmarks de alternativas específicas de clasificación de cláusulas AGB en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base y a la categoría general.

## Limitaciones y advertencias

- El modelo siempre asigna una de las 22 temáticas, incluso a cláusulas que no encajan en ninguna; no dispone de clase "ninguna" ni de umbral de abstención.
- Entrenado únicamente con AGB de tiendas online que venden productos: en documentos de servicios, software o alquiler los resultados son menos fiables, según el propio autor.
- El modelo comete errores y no constituye asesoramiento legal; el autor recomienda verificar las cláusulas manualmente.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero exige atribución y compartir obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- Solo alemán; no hay soporte para otros idiomas.
- Ventana de 512 tokens: cláusulas más largas deben truncarse o dividirse, lo que puede degradar la clasificación.
- Sesgos conocidos: no se documentan en la información disponible; al entrenarse solo con AGB de tiendas online, puede reflejar sesgos de ese subconjunto contractual.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de clasificaciones erróneas con alta confianza.

## Enlaces

- Hugging Face: https://huggingface.co/clause-x-ray/gbert-base-agb
- Modelo base: https://huggingface.co/deepset/gbert-base
- Corpus AGB-DE: https://github.com/DaBr01/AGB-DE
- Paper AGB-DE (ACL 2024): Daniel Braun y Florian Matthes, "AGB-DE: A Corpus for the Automated Legal Assessment of Clauses in German Consumer Contracts" (referencia enlazada desde la model card; no se proporciona URL directa en la información disponible).
