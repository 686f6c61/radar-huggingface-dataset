# MudraForge/law2code-parser-stages

## Resumen

law2code-parser-stages es una pila de cuatro etapas neuronales supervisadas (15,93 M de parámetros en total) desarrollada por MudraForge para el proyecto law2code, cuyo objetivo es transformar texto estatutario en representaciones ejecutables (AST y Catala). A diferencia de un LLM generativo, no produce lenguaje libre: cada etapa es un parser especializado que extrae constantes, operadores, operandos algebraicos y ámbitos de cláusula sobre un texto legal anotado.

El modelo se inicializa a partir de encoders de la propia familia MudraForge (`law2code-tax-t1-encoder` y `law2code-corporate-f1-encoder`) y se entrena sobre un corpus de 250 provisiones estatutarias anotadas, con validación cruzada de 5 pliegues y un conjunto OOD de 7 provisiones del Internal Revenue Code estadounidense. La arquitectura combina un encoder de 256 dimensiones con cabeceras de etiquetado BILOU, condicionamiento entre etapas y un refinador de punteros de frontera.

Es relevante para quienes construyen pipelines de legaltech o de razonamiento jurídico verificable, porque separa la extracción determinista de la generación: las etapas neuronales producen representaciones estructuradas y la etapa final (Stage 3, no incluida como pesos neuronales) emite Catala/AST de forma determinista, lo que facilita la auditoría y el control de alucinaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de parsers neuronales multi-etapa sobre encoder transformer de 256 dimensiones, con cabeceras BILOU y condicionamiento entre etapas |
| Parametros totales | 15.933.743 (Stage 1: 4,62 M; Stage 1.5: 6,26 M; Stage 2: 4,58 M; Stage 2B: 0,47 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y exportaciones ONNX en precisión original) |
| Idiomas soportados | No disponible en la model card (el corpus de entrenamiento es estatuto estadounidense; los tags mencionan Catala como lenguaje de destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

La pila se compone de cuatro etapas encadenadas. La Stage 1 (4,62 M de parámetros) recibe IDs de palabra, carácter y subpalabra, junto con geometría de discurso de 36 dimensiones e índices de cláusula, y emite estados ocultos de 256 dimensiones y log-probabilidades sobre 37 etiquetas BILOU que cubren nueve clases (`MONEY`, `RATE`, `DATE`, `DURATION`, `COUNT`, `ACTOR_SCOPE`, `DEFINED_TERM`, `OP`, `XREF`). La Stage 1.5 (6,26 M) es un especialista de operandos Catala que recibe además condicionamiento grueso de la Stage 1 (10 canales) y clasifica sobre 17 etiquetas en cuatro ramas raíz (`NUMERIC_METRIC`, `CATEGORY_FILTER`, `DOC_POINTER`, `COMPLIANCE_ATTESTATION`); incorpora una compuerta de entropía (H ≥ 0,50) que enruta frases fuera de distribución a revisión humana mediante memoria de prototipos (`stage1_5_leaf_prototypes_v2.json`). La Stage 2 (4,58 M) recibe los logits de 41 etiquetas de las etapas anteriores y factoriza el estatuto en ámbitos de cláusula ejecutables (`COND`, `EXCEPTION`, `RULE_EFFECT`, `INLINE_DEF`) con anclajes de inicio y fin. La Stage 2B (0,47 M) refina esas fronteras en una ventana de ±6 tokens.

El entrenamiento es supervisado sobre 250 provisiones estatutarias anotadas (`ground_truth_250.json`, 2,33 MB), evaluadas con validación cruzada de 5 pliegues y entrenamiento sobre el corpus completo. La evaluación OOD usa 7 provisiones no vistas del Internal Revenue Code (`sara_gold_eval_20.json`, 951 spans atómicos y 137 spans de operando). La model card menciona aprendizaje continuo con snapshots de memoria episódica (`M1`, `M1.5`, `M2`) versionados por año-mes y actualizaciones de prototipos `teach-leaf` sin reentrenar pesos, orientadas a las actualizaciones mensuales de Finance Act y estatuto. La etapa Stage 3 (crítico Reflexion y emisor Catala/AST) es determinista y no se distribuye como pesos neuronales.

## Capacidades

- Extracción de constantes y operadores estatutarios en nueve clases con etiquetado BILOU de 37 tags (Stage 1).
- Extracción de operandos algebraicos y condiciones en cuatro ramas Catala (Stage 1.5).
- Enrutamiento de frases fuera de distribución a revisión humana o a revisión de Catala mediante compuerta de entropía (H ≥ 0,50).
- Factorización de estatutos en ámbitos de cláusula ejecutables: condición, excepción, efecto de regla y definición en línea (Stage 2).
- Refinamiento de fronteras de cláusula con ventana de ±6 tokens y sin pérdida de recall declarada (Stage 2B).
- Condicionamiento entre etapas mediante canales de logits (10 canales de Stage 1 y 41 canales de Stage 1/1.5).
- Actualización de memoria de prototipos `teach-leaf` sin reentrenamiento de pesos.
- Exportación a ONNX con diferencias máximas verificadas frente a PyTorch del orden de 1e-5 a 3e-5.
- No soporta tool calling, function calling, agentes ni generación de texto libre: es un stack de parsing, no un LLM conversacional.

## Casos de uso

- Extracción de constantes monetarias y tipos en contratos y normativa fiscal: la Stage 1 identifica `MONEY` y `RATE` con F1 exacto OOF del 91,97%, lo que permite poblar bases de datos de obligaciones tributarias a partir de texto legal sin revisión manual línea a línea.
- Conversión de provisiones estatutarias a Catala: la Stage 1.5 clasifica operandos en las cuatro ramas raíz y la Stage 3 determinista emite el AST, de modo que un equipo legal puede generar código Catala auditable a partir de un estatuto anotado.
- Detección de condiciones y excepciones en cláusulas: la Stage 2 factoriza el texto en `COND`, `EXCEPTION`, `RULE_EFFECT` e `INLINE_DEF`, útil para construir motores de reglas que distingan la regla general de sus salvedades.
- Enrutamiento de casos ambiguos a revisión humana: la compuerta de entropía de la Stage 1.5 deriva frases con H ≥ 0,50 a revisión, lo que encaja en flujos de compliance donde no se puede automatizar al 100 %.
- Actualización mensual de normativa sin reentrenar: los snapshots de memoria episódica versionados por año-mes permiten incorporar cambios de Finance Act manteniendo los pesos base, adecuado para despachos que publican actualizaciones normativas periódicas.
- Alineación de fronteras de cláusula para anotación asistida: la Stage 2B refina los límites de cláusula con +7,20 puntos de F1 exacto sobre la Stage 2 base, útil para preanotar corpus legales antes de la revisión de juristas.
- Despliegue ligero en entornos con recursos limitados: con 15,93 M de parámetros y exportaciones ONNX de entre 1,89 MB y 26 MB, el stack puede ejecutarse en CPU en pipelines de ingesta documental sin GPU dedicada.

## Benchmarks y rendimiento

Resultados internos declarados por el autor en la model card (no verificados de forma independiente):

| Etapa | Metrica | Resultado |
|---|---|---|
| Stage 1 | F1 exacto OOF (5 pliegues) | 91,97 % (P 90,48 %, R 93,52 %) |
| Stage 1 | F1 exacto corpus completo | 99,17 % (relajado 99,36 %, P 99,26 %, R 99,08 %) |
| Stage 1.5 | F1 sin tipo pliegue 1 ciego (IoU@50) | 85,41 % (`NUMERIC_METRIC` 88,2 %, `COMPLIANCE_ATTESTATION` 76,2 %) |
| Stage 1.5 | Precisión del router de rama | 94,8 % |
| Stage 1.5 | F1 exacto corpus completo | 98,52 % (P 97,49 %, R 99,57 %) |
| Stage 2 | F1 IoU@50 corpus completo | 97,05 % (exacto 87,73 %, P 95,0 %, R 99,2 %) |
| Stage 2B | F1 exacto refinado | 94,93 % (+7,20 sobre Stage 2 base, solapamiento 97,05 %, 0,0 % de pérdida de recall) |

No se han publicado comparaciones con modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el stack completo (15,93 M de parámetros); las exportaciones ONNX ocupan entre 1,89 MB y 26 MB por etapa.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el stack es viable en CPU y no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX, GTX o iGPU moderna, e incluso en CPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (exportaciones verificadas con diferencias máximas de 1e-5 a 3e-5), y servicios propios del proyecto law2code. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea (parsing estatutario multi-etapa a AST/Catala) es específica del proyecto law2code y no se han publicado comparaciones con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| law2code-parser-stages | 15,93 M | No disponible | Parsing estatutario a AST/Catala | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no admite conversación, tool calling ni razonamiento de múltiples pasos en el sentido de un LLM; su uso está acotado a parsing estructurado.
- El corpus de entrenamiento son 250 provisiones estatutarias y la evaluación OOD son 7 provisiones del Internal Revenue Code estadounidense; la generalización a otras jurisdicciones o tradiciones legales no está demostrada.
- Las métricas de corpus completo (99,17 % en Stage 1, 98,52 % en Stage 1.5) proceden de evaluación sobre datos de entrenamiento y no deben interpretarse como rendimiento en producción; la referencia más realista es el F1 OOF de 91,97 % y el F1 ciego de 85,41 % en Stage 1.5.
- La rama `COMPLIANCE_ATTESTATION` presenta el rendimiento más bajo (76,2 %), por lo que las atestaciones de cumplimiento requieren revisión humana.
- La compuerta de entropía depende de un umbral fijo (H ≥ 0,50) y de una memoria de prototipos; su calibración fuera del dominio estadounidense es incierta.
- No se especifican los idiomas soportados en la model card; el corpus es en inglés jurídico estadounidense y el destino es Catala, pero no se documenta cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto no ofrece garantías sobre la corrección jurídica de las representaciones extraídas; la validación legal recae en el usuario.
- La etapa Stage 3 (crítico Reflexion y emisor Catala/AST) es determinista y no se distribuye como pesos neuronales, por lo que el pipeline completo requiere código adicional no incluido en el repositorio.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso independiente ni auditoría externa.

## Enlaces

- [Hugging Face: MudraForge/law2code-parser-stages](https://huggingface.co/MudraForge/law2code-parser-stages)
- [Encoder de linaje: MudraForge/law2code-tax-t1-encoder](https://huggingface.co/MudraForge/law2code-tax-t1-encoder)
- [Encoder compatible: MudraForge/law2code-corporate-f1-encoder](https://huggingface.co/MudraForge/law2code-corporate-f1-encoder)
- [Demo: law2code Live Space](https://huggingface.co/spaces/yamero999/law2code)
