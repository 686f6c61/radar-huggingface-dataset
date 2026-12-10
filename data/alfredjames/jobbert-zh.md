# AlfredJames/jobbert-zh

## Resumen

JobBERT-zh es un codificador BERT en chino adaptado al dominio de las ofertas de empleo, publicado por AlfredJames como punto de partida (inicialización) de un estudio posterior sobre supervisión de la extracción de competencias. Se construye sobre `hfl/chinese-roberta-wwm-ext` (RoBERTa con whole word masking para chino) y añade una capa CRF sobre la cabeza de token classification, de modo que el modelo predice spans planos de caracteres etiquetados como lenguaje (L), conocimiento (K), competencia ocupacional (S) y competencia transversal (T) en anuncios de empleo en chino.

El repositorio no contiene un modelo listo para producción: entrega el encoder adaptado al dominio (`model.safetensors`, configuración y tokenizer) junto con un checkpoint CRF heredado (`crf/best.pt`). La inferencia requiere la clase personalizada `BertCRF` en Transformers, por lo que la carga directa con `AutoModel` no funciona.

Su relevancia es metodológica: sirve para reproducir y comparar la extracción de spans de competencias en chino, con un F1 exacto histórico de 0,4331 medido sobre una referencia híbrida de 2.601 registros y alineamiento de spans con jieba. La licencia es `other` y el uso previsto se limita a investigación sobre texto de reclutamiento; el perfilado de candidatos y las decisiones automatizadas de contratación quedan fuera de alcance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT/RoBERTa (chinese-roberta-wwm-ext) con cabeza de token classification y capa CRF |
| Parametros totales | 101.677.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base chinese-roberta-wwm-ext admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`) + checkpoint CRF en PyTorch (`crf/best.pt`) |
| Pipeline | token-classification |
| Modelo base | hfl/chinese-roberta-wwm-ext |
| Tamano del repo | 0,8 GB |
| Descargas / likes | 30 / 2 |
| Creado / actualizado | 2026-09-03 / 2026-10-05 |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer tipo BERT con tokenización a nivel de carácter y dos componentes de salida: una cabeza de clasificación de tokens y una capa CRF que modela las transiciones entre etiquetas para producir spans coherentes. Las etiquetas del esquema son L (lenguaje), K (conocimiento), S (competencia ocupacional) y T (competencia transversal). El encoder deriva de `hfl/chinese-roberta-wwm-ext`, adaptado al dominio de anuncios de empleo en chino mediante un corpus de preentrenamiento de 3 millones de registros cuya composición de fuentes no está documentada según la model card.

Los datos de reclutamiento provienen de tres rutas: colecciones compradas a MacroData (马克数据网, operada por 重庆马禾锐信息科技有限公司), recolección por el equipo de investigación de páginas públicas de empleo de distintas regiones de China, y el Recruitment Dataset (ID 163746) de Alibaba Cloud Tianchi. Para el subconjunto de instituciones públicas se identificaron páginas manualmente, se registraron URLs en un framework de rastreo con revisitas semanales o mensuales y se filtraron y limpiaron los registros. No se documentan detalles sobre RLHF, DPO ni estrategias de decodificación especulativa.

## Capacidades

- Extracción de spans de competencias en anuncios de empleo en chino, con etiquetas tipadas L, K, S y T.
- Token classification a nivel de carácter con restricciones de transición mediante CRF, lo que evita secuencias de etiquetas inválidas.
- Procesamiento de texto de reclutamiento en chino exclusivamente; no hay soporte multilingüe declarado.
- No dispone de generación de texto, razonamiento libre, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni flujos de agentes.
- No incluye modo de pensamiento ni capacidades de audio.
- La inferencia requiere la clase personalizada `BertCRF` y el checkpoint `crf/best.pt`, no solo el encoder.

## Casos de uso

- Investigación en extracción de información: servir como inicialización de referencia para estudios de supervisión sobre spans de competencias, comparando el encoder adaptado al dominio con el modelo base sin adaptar y midiendo el impacto del CRF en el F1 exacto.
- Análisis de mercado laboral: procesar lotes de anuncios de empleo en chino para cuantificar qué competencias de lenguaje (L), conocimiento (K) y transversales (T) aparecen con más frecuencia por sector o región, usando los spans extraídos como variables agregadas.
- Construcción de taxonomías de competencias: extraer menciones de competencias de un corpus de ofertas y agruparlas para elaborar un diccionario de habilidades ocupacionales y transversales en chino, revisado posteriormente por analistas.
- Enriquecimiento de bases de datos de ofertas: etiquetar automáticamente registros de portales de empleo con spans de competencias para habilitar búsquedas filtradas por habilidad, siempre con validación humana de los resultados.
- Reproducción de experimentos: ejecutar el pipeline documentado con el encoder y el checkpoint CRF para replicar el F1 exacto histórico de 0,4331 sobre la referencia híbrida de 2.601 registros y verificar la alineación de spans con jieba.
- Evaluación comparativa de modelos: usar este checkpoint como línea base en el benchmark Chinese-SkillSpan frente al modelo Silver fine-tuned `jobbert-zh-v6a`, que se evalúa sobre la referencia humana con puntuación tipada de spans de caracteres.
- Docencia y formación: ilustrar en cursos de PLN el flujo completo de token classification con CRF sobre texto real de reclutamiento en chino, incluyendo las particularidades de la tokenización por carácter.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| F1 exacto (historico) | 0,4331 | Referencia hibrida de 2.601 registros con alineamiento de spans mediante jieba |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, lo cual es esperable en un modelo de extraccion de spans y no de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en FP32 para los 101,7 millones de parametros del encoder, mas el estado del CRF y el overhead de activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU de datacenter; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia por lotes de tamano moderado.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 4 GB de VRAM; el cuello de botella sera el throughput de preprocesado, no la memoria.
- Opciones de despliegue: Transformers con la clase personalizada `BertCRF`; no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama, ya que no es un modelo generativo y requiere codigo adicional para la capa CRF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JobBERT-zh (este) | 101,7 M | no disponible | Extraccion de spans de competencias en chino con CRF | other | Hugging Face, 30 descargas |
| jobbert-zh-v6a (Silver fine-tuned) | no disponible | no disponible | Misma tarea, evaluado sobre referencia humana con scoring tipado | no disponible | Hugging Face |
| hfl/chinese-roberta-wwm-ext | no disponible | no disponible | Encoder general en chino; sin cabeza CRF ni adaptacion al dominio | no disponible | Hugging Face |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada; el F1 de 0,4331 corresponde solo a este checkpoint y no es directamente comparable con el del modelo Silver, que usa otra referencia y otro protocolo de puntuacion.

## Limitaciones y advertencias

- Licencia `other`: los permisos sobre el texto fuente difieren de la licencia del software, y la reutilizacion queda sujeta a los terminos de los proveedores originales y a las condiciones de acceso documentadas del proyecto.
- Uso previsto restringido a investigacion sobre texto de reclutamiento; el perfilado de candidatos y las decisiones automatizadas de contratacion estan explicitamente fuera de alcance.
- Riesgo de alucinacion de spans: el modelo puede etiquetar fragmentos que no corresponden a competencias reales, especialmente en textos atipicos o muy alejados de la distribucion de entrenamiento.
- Solo chino: no hay soporte para otros idiomas, y el rendimiento en variantes regionales o jerga no esta documentado.
- La composicion del corpus de preentrenamiento de 3 millones de registros no esta documentada, lo que impide auditar sesgos de dominio o de fuente.
- Requiere codigo personalizado (`BertCRF`) y el checkpoint `crf/best.pt`; no funciona con `AutoModel` ni con pipelines estandar de Transformers.
- El F1 exacto de 0,4331 es moderado y se midio sobre una referencia hibrida con alineamiento jieba, no sobre la referencia humana usada por el modelo posterior; no debe interpretarse como rendimiento en produccion.
- No se han publicado analisis de sesgos por genero, region o sector en la informacion disponible.
- El modelo no es generativo y no debe emplearse para tareas de generacion, resumen o respuesta a preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlfredJames/jobbert-zh
- Modelo Silver fine-tuned: https://huggingface.co/AlfredJames/jobbert-zh-v6a
- Proyecto en GitHub (Chinese-SkillSpan benchmark): https://github.com/AlfredJamesLi/chinese-skillspan-benchmark
- Guia de reproduccion: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark/blob/main/REPRODUCIBILITY.md
- Detalles tecnicos y de carga: TECHNICAL_DETAILS.md (referenciado en la model card, sin URL absoluta en la informacion disponible)
- Fuentes y recoleccion de datos: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark/blob/main/docs/data_sources.md
- Indice de nombres de modelos: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark/blob/main/PAPER_NAMES.md
- Guia de nomenclatura de recursos: https://github.com/AlfredJamesLi/chinese-skillspan-benchmark/blob/main/docs/terminology.md
- Dataset en Zenodo: https://doi.org/10.5281/zenodo.22698504
- Recruitment Dataset (Alibaba Cloud Tianchi, ID 163746): https://tianchi.aliyun.com/dataset/163746/
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
