# Jovaz/auditgate-verifier

## Resumen

AuditGate verifier (versión 2) es un modelo de clasificación de texto en inglés desarrollado por Jovaz que actúa como verificador de afirmaciones científicas dentro del sistema AuditGate. Recibe como entrada un par formado por una evidencia y una afirmación, y devuelve una de tres etiquetas: `contradicted`, `supported` o `insufficient_evidence`. No es un modelo generativo ni un fact-checker autónomo: su función es puntuar la relación NLI entre evidencia y claim, y esas puntuaciones solo se convierten en decisiones cuando se combinan con recuperación, temperatura calibrada y umbrales dentro del pipeline completo.

El modelo se construye por fine-tuning de `cross-encoder/nli-deberta-v3-base` (revisión `6c749ce3425cd33b46d187e45b92bbf96ee12ec7`) sobre 3.670 pares claim/evidencia del split `fit` de SciFact. La arquitectura es un cross-encoder DeBERTa-v3 de 184.424.451 parámetros, con un máximo de 256 tokens durante el entrenamiento, lo que limita tanto la longitud de la evidencia como de la afirmación que puede procesar de forma fiable.

Su relevancia es acotada pero específica: cubre el nicho de verificación de afirmaciones biomédicas en inglés con un diseño orientado a la revisión asistida, no a la sustitución de un revisor humano. El autor advierte explícitamente de que transfiere mal a otros dominios y de que los pesos deben tratarse como no comerciales mientras no se resuelva la discrepancia de licencia del dataset SciFact.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en DeBERTa-v3 (fine-tuning de `cross-encoder/nli-deberta-v3-base`) |
| Parámetros totales | 184.424.451 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento (límite declarado en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 (con advertencia del autor sobre uso no comercial por la licencia del dataset SciFact) |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | `contradicted`, `supported`, `insufficient_evidence` |
| Dataset de entrenamiento | allenai/scifact (split `fit`, 3.670 pares) |
| Tamaño del repositorio | 0,7 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: evidencia y afirmación se concatenan en una única secuencia que se procesa conjuntamente por el transformer, de modo que la atención puede modelar interacciones cruzadas entre ambos textos. Parte de `cross-encoder/nli-deberta-v3-base`, un DeBERTa-v3-base preentrenado para NLI, y se ajusta con una cabeza de clasificación de tres clases. El límite de 256 tokens en entrenamiento restringe la cantidad de evidencia que el modelo puede considerar en cada par.

El entrenamiento usa 3.670 pares claim/evidencia del split `fit` de SciFact, donde la evidencia corresponde a lo que el sistema de recuperación de AuditGate devuelve en tiempo de ejecución: las oraciones más cercanas de los documentos BM25 mejor posicionados, incluyendo documentos relevantes temáticamente pero que no resuelven la afirmación (etiquetados como `insufficient_evidence`). Se entrenó durante 3 épocas con learning rate 1e-5, batch 8 y semilla 13, conservando la época con menor pérdida en el split `calib` (época 1 de 3). La receta está disponible como `eval/train_verifier.py --recipe pipeline` en el repositorio del proyecto. No se documenta uso de RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de la relación entre una evidencia y una afirmación científica en tres categorías: contradicción, apoyo e insuficiencia de evidencia.
- Detección de evidencia temáticamente relevante pero no concluyente, gracias a la clase `insufficient_evidence` introducida en el entrenamiento.
- Procesamiento de pares evidencia/claim en inglés biomédico, con evidencia en primer lugar y claim en segundo.
- Salida de puntuaciones calibradas que, combinadas con temperatura y umbrales, alimentan la decisión final del pipeline AuditGate.
- Integración como componente de verificación en un sistema de recuperación aumentada (retrieval + verificación).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Verificación asistida de afirmaciones biomédicas: dado un claim extraído de un artículo o de una revisión, el modelo clasifica si la evidencia recuperada lo apoya, lo contradice o no lo resuelve, sirviendo como primer filtro para un revisor humano.
- Auditoría de resúmenes científicos: en un pipeline que genere resúmenes automáticos de literatura, el verificador puede señalar afirmaciones del resumen que no están respaldadas por los abstracts fuente, marcándolas para revisión.
- Moderación de contenido científico en plataformas: clasificar afirmaciones de salud publicadas por usuarios frente a una base de evidencia recuperada, derivando a revisión los casos con evidencia insuficiente.
- Control de calidad en bases de conocimiento: validar pares afirmación/fuente antes de incorporarlos a una base estructurada, usando la clase `insufficient_evidence` para descartar fuentes que no resuelven el claim.
- Componente de un sistema RAG con verificación: integrar el verificador tras la recuperación BM25 para puntuar la relación evidencia-claim y decidir si la respuesta generada puede mostrarse o debe marcarse como no verificada.
- Investigación en NLI aplicado a ciencia: servir como baseline reproducible para experimentos de fact-checking científico, dado que la receta de entrenamiento y los splits están documentados en el repositorio.
- Filtrado previo en revisiones sistemáticas: priorizar qué pares claim/abstract requieren lectura completa por parte del revisor, reduciendo el volumen de revisión manual.

## Benchmarks y rendimiento

Los resultados publicados corresponden al pipeline completo de AuditGate, con umbrales elegidos en `calib` y fijados antes del test, no al modelo aislado:

| Conjunto held-out | Decisión correcta (incluye REVIEW) | Enviados a revisión | Erróneo cuando decide |
|---|---:|---:|---:|
| SciFact dev (300 claims) | 70,0% | 50,7% | 19,6% |
| Climate-FEVER (1.535 claims, otro dominio) | 48,3% | 71,7% | 45,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas del clasificador aislado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (184 M parámetros, repo de 0,7 GB), es un modelo pequeño que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer reciente (RTX 3060 en adelante) es suficiente; para lotes grandes, A100 o H100 no son necesarias.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo y el límite de 256 tokens por par.
- Opciones de despliegue: no documentadas por el autor; al ser un modelo de `text-classification` en safetensors, es desplegable con los runners estándar de Hugging Face (Transformers, Text Embeddings Inference) y con vLLM no aplica por no ser generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jovaz/auditgate-verifier | 184,4 M | 256 tokens (entrenamiento) | NLI de claims científicos (3 clases) | apache-2.0 con caveat de dataset | Hugging Face |
| cross-encoder/nli-deberta-v3-base | no disponible | no disponible | NLI genérico (3 clases) | no disponible | Hugging Face |
| Modelos NLI SciFact de referencia (p. ej. los de Wadden et al., 2020) | no disponible | no disponible | Verificación de claims científicos | no disponible | Repositorio SciFact |

El modelo base `cross-encoder/nli-deberta-v3-base` es la alternativa más directa: un NLI genérico sin ajuste específico a evidencia recuperada ni a la clase `insufficient_evidence`. El verificador de AuditGate se distingue por entrenarse sobre la distribución real de evidencias que devuelve su recuperador, lo que según el autor mejora la calibración en ese pipeline concreto, aunque a costa de transferir peor fuera de él.

## Limitaciones y advertencias

- Dominio restringido: solo inglés biomédico; el propio autor reporta transferencia pobre a otros dominios (48,3% de decisión correcta en Climate-FEVER frente a 70,0% en SciFact dev).
- Alto porcentaje de derivación a revisión: 50,7% en SciFact dev y 71,7% en Climate-FEVER, lo que limita su utilidad como filtro automático.
- Tasa de error elevada cuando decide: 19,6% en SciFact dev y 45,2% en Climate-FEVER; no debe usarse como decisor autónomo.
- Puede decidir sobre documentos temáticamente relevantes que no son la evidencia anotada, según advierte el autor.
- Las puntuaciones aisladas no son decisiones: requieren temperatura calibrada y umbrales del pipeline AuditGate.
- Licencia del dataset en disputa: SciFact se declara CC BY 4.0 y ODC-By 1.0 en el repositorio de AllenAI, pero una copia en Hugging Face indica CC BY-NC 2.0; el autor recomienda tratar los pesos como no comerciales hasta que se resuelva.
- Ventana de 256 tokens: evidencia y claim deben caber en ese límite, lo que excluye abstracts completos o documentos largos sin truncado.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí riesgo de clasificación errónea por sobreajuste al dominio y a la distribución de recuperación de AuditGate.
- Sin descargas ni validación externa en el Hub en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia independiente sobre su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jovaz/auditgate-verifier
- Repositorio AuditGate: https://github.com/Joel-Vazquez-Lopez/auditgate
- Modelo base: https://huggingface.co/cross-encoder/nli-deberta-v3-base
- Dataset SciFact: https://huggingface.co/datasets/allenai/scifact
- Repositorio SciFact (AllenAI): https://github.com/allenai/scifact
- Paper SciFact (Wadden et al., 2020): no disponible como enlace directo en la información proporcionada
