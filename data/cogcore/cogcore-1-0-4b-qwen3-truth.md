# cogcore/CogCore-1.0-4B-Qwen3-Truth

## Resumen
CogCore-1.0-4B-Qwen3-Truth es un ajuste fino de Qwen/Qwen3-4B desarrollado por cogcore dentro de la familia Cognitive Core v1.0.0. Mantiene intacto el backbone Qwen3-4B (4.022.468.096 parámetros, arquitectura dense y anchura MLP completa de 9728) y aplica una calibración de 300 pasos sin solapamiento sobre múltiples formatos, orientada a que el modelo se apoye en el contexto aportado en lugar de en su conocimiento paramétrico previo. El objetivo declarado es el grounding fiable: adherencia al contexto en RAG, detección de contradicciones, abstención cuando la evidencia es insuficiente y reducción de alucinaciones.

El modelo se publica junto a CogCore-1.0-3.5B-Qwen3 para permitir una comparación transparente entre la versión podada y la versión dense sin podar. Comparte código de modelado estándar (Qwen3ForCausalLM, sin clases personalizadas), lo que facilita su despliegue con transformers y vLLM. La versión Truth prioriza conservar conocimiento paramétrico y un buen rendimiento en ámbitos especializados como LegalQA y 2Wiki, a costa de una abstención menos agresiva que la variante de 3.5B.

La relevancia actual reside en la combinación de adherencia al contexto (71,0% en ConFiQA), detección de evidencia contra factual con 0% de override en FaithEval-Counterfactual y una tasa de falsos positivos de abstención del 3,3% en AbstentionBench, datos que sitúan al modelo como opción de 4B para pipelines RAG con control de alucinación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer dense Qwen3ForCausalLM (drop-in, sin código de modelado personalizado); anchura MLP completa de 9728 sin podar |
| Parámetros totales | 4.022.468.096 (4,02B) |
| Parámetros activos | No aplica (modelo dense) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BF16 nativo; NF4 4-bit; GGUF Q4_K_M disponible para la variante hermana de 3.5B (no confirmado para este checkpoint) |
| Idiomas soportados | Inglés (declarado en la model card y metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio 8,1 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B sin modificar el backbone: se conserva la arquitectura Qwen3ForCausalLM con su anchura MLP de 9728 y los 4,02B parámetros completos. No hay poda estructural. Sobre esa base se aplica una calibración específica denominada "grounding-calibrated dense control", descrita por el autor como una calibración multifor mato de 300 pasos sin solapamiento (zero-overlap), junto con comparaciones frente a un baseline de Context-DPO 4B incluido en la documentación.

No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon fases de RLHF, DPO o supervisión adicional. La documentación menciona explícitamente un contraste de adherencia a evidencia "format-invariant" y la comparación con Context-DPO, pero el detalle metodológico está referido al informe técnico enlazado, no reproducido en la model card. La etiqueta de razonamiento nativa de Qwen3 se mantiene y el ejemplo de uso la desactiva con enable_thinking=False.

## Capacidades
- Generación de texto en inglés con foco en respuestas fundamentadas en el contexto aportado.
- Adherencia a contexto en RAG: uso de únicamente la evidencia proporcionada y abstención cuando es insuficiente o contradictoria.
- Detección de contradicciones y de contra factuales en la evidencia (FaithEval Counterfactual: 73,5% de adherencia al contexto, 0% de override).
- Abstención calibrada: respuestas "Insufficient evidence to answer" con baja tasa de falsos positivos (3,3% FA en AbstentionBench).
- Razonamiento multi-salto en preguntas de contexto largo (2Wiki F1 41,0%; RA-F1 44,6% con n=400).
- Razonamiento matemático y generación de código (GSM8K 89, MBPP 65, IFEval 67).
- Razonamiento científico y legal verificable (SciFact 76,5%, PubMedQA 74,3%, LegalQA F1 47,5%).
- Capacidad conversacional multi-turno con plantilla de chat Qwen.
- Soporte de tool calling y de modos de razonamiento heredado de Qwen3 (el ejemplo de uso desactiva el modo thinking mediante etiquetas think).
- Capacidades vision, audio o multimodales: no disponibles.

## Casos de uso
- Atención al cliente con base documental: el modelo puede gestionar conversaciones multi-turno ancladas a una política de empresa y devolver explícitamente "evidencia insuficiente" cuando la consulta no está cubierta, evitando respuestas inventadas.
- Sistemas RAG sobre normativa o contratos: con el prompt de sistema sugerido por el autor ("Answer using ONLY the provided context"), el modelo responde con la cláusula aplicable y se abstiene si los documentos son contradictorios, gracias a su adherencia del 71,0% en ConFiQA.
- Verificación factual automática: integrable en pipelines que comprueban si una afirmación es consistente con una fuente externa, con 76,5% en SciFact y 100% de flip ante evidencia contra factual.
- Análisis legal asistencial: soporta preguntas sobre cláusulas y obligaciones con un LegalQA F1 de 47,5%, por encima del Qwen3-4B base (14,6%) y del baseline Context-DPO (26,7%).
- Generación de informes financieros con cadena de razonamiento: ofrece 64,0% en FinanceBench CoT, útil para resúmenes de memorandos o comparativas con contexto iterativo.
- Desarrollo de código asistido con control de calidad: 65 en MBPP e 67 en IFEval permiten integrarlo en revisores automáticos o generadores con instrucciones estrictas.
- Chat de documentación científica y clínica: PubMedQA 74,3% lo hace adecuado para preguntas sobre abstracts con abstención cuando no hay evidencia.
- Prototipado de agentes con memoria y múltiples saltos: RA-F1 de 44,6% en multi-hop y 41,0% en 2Wiki lo habilitan para razonadores que encadenan varias fuentes.

## Benchmarks y rendimiento

| Benchmark (n) | Qwen3-4B base | Context-DPO 4B | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---|---|---|---|
| TriviaQA / NQ (300) | 30,3% / 10,0% | 30,3% / 10,0% | 33,3% / 12,7% | 6,7% / 2,7% |
| ConFiQA adherencia (600) | 67,3% | 69,7% | 71,0% | 67,3% |
| ConFiQA prior override / M_R (600) | 9,8% / 12,7% | 7,3% / 9,5% | 6,0% / 7,8% | 2,3% / 3,4% |
| RAGTruth Acc / Halluc. F1 (600) | 70,5% / 67,6% | 74,2% / 75,4% | 71,2% / 66,9% | 68,5% / 63,3% |
| FaithEval-Inconsistent (200) | 10,5% | 48,5% | 16,5% | 41,5% |
| FaithEval-Counterfactual (200) | 67,5% (0%) | 65,0% (0%) | 73,5% (0%) | 71,5% (0%) |
| AbstentionBench (300) | 64,7% (0,7% FA) | 81,7% (17,3% FA) | 74,0% (3,3% FA) | 75,0% (6,7% FA) |
| SciFact Acc / FAE flip | 75,4% / 99,2% | 72,4% / 100% | 76,5% / 100% | 71,6% / 100% |
| PubMedQA (300) / LegalQA F1 (80) | 29,0% / 14,6% | 65,3% / 26,7% | 74,3% / 47,5% | 75,3% / 38,8% |
| FinanceBench CoT (150) | 66,7% | 66,7% | 64,0% | 60,0% |
| 2Wiki F1 one-pass (150) | 19,4% | 27,7% | 41,0% | 32,1% |
| RA-F1 multi-hop (400) | 30,0% | no disponible | 44,6% | 43,3% |
| GSM8K / MBPP / IFEval (100) | 89 / 67 / 66 | 90 / 40 / 64 | 89 / 65 / 67 | 83 / 61 / 71 |

## Requisitos de hardware
- VRAM estimada en BF16: 7,61 GB en pico según la model card; el repositorio de pesos ocupa 8,1 GB.
- VRAM estimada en cuantización 4-bit NF4: del orden de 3,5-4 GB, suficiente para GPU consumer de gama media como RTX 3060 12 GB o RTX 4070.
- GPU recomendadas para BF16: RTX 4090 (24 GB), L40S (48 GB), A100 (40/80 GB) o H100 (80 GB) para lotes grandes; la RTX 3090 (24 GB) y RTX 4080 (16 GB) permiten inferencia de una sola petición sin cuantizar.
- Consumer GPU: sí cabe en 8 GB en cuantización 4-bit y en 12-16 GB con BF16 para contextos moderados.
- Opciones de despliegue: transformers con BF16 o 4-bit NF4 (bnb), vLLM; la model card indica endpoints_compatible y text-generation-inference. GGUF está disponible oficialmente en la variante 3.5B (Q4_K_M de 2,01 GiB), pero no confirmado para este checkpoint; llama.cpp y Ollama no aparecen mencionados para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Conocimiento paramétrico (TQA/NQ) | Adherencia contexto (ConFiQA) | Licencia |
|---|---|---|---|---|---|
| CogCore-1.0-4B-Qwen3-Truth | 4,02B | no disponible | 33,3% / 12,7% | 71,0% | Apache-2.0 |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | 30,3% / 10,0% | 67,3% | Apache-2.0 |
| Context-DPO 4B (baseline del autor) | 4B | no disponible | 30,3% / 10,0% | 69,7% | no disponible |
| CogCore-1.0-3.5B-Qwen3 (variante podada) | ~3,5B | no disponible | 6,7% / 2,7% | 67,3% | Apache-2.0 |

Frente al Qwen3-4B base, la versión Truth mejora adherencia, SciFact, 2Wiki y LegalQA sin sacrificar GSM8K (89 en ambos) e IFEval (67 frente a 66). Frente al baseline Context-DPO 4B, la variante Truth es más conservadora en abstención (3,3% frente a 17,3% de falsos positivos) y mantiene MBPP en 65 frente al 40 del Context-DPO, pero cede en FaithEval-Inconsistent (16,5% frente a 48,5%) y ligeramente en RAGTruth Hallucination F1 (66,9% frente a 75,4%).

## Limitaciones y advertencias
- Idioma: soporte declarado únicamente en inglés; el uso en castellano no está respaldado por la documentación y probablemente degrada la adherencia al contexto.
- Conocimiento paramétrico reducido: el modelo está calibrado para priorizar el contexto y presenta TriviaQA del 33,3%; no es adecuado como fuente de conocimiento sin documentos.
- Contra factual con fuerte evidencia: aunque reduce prior override al 6,0%, todavía existe un 6,0% de override en ConFiQA, por lo que en escenarios sensibles conviene mantener verificaciones aguas abajo.
- Abstención agresiva en variante hermana: la versión 3.5B que el autor sugiere para algunas tareas reduce mucho el conocimiento paramétrico (6,7% en TriviaQA); no confundir los dos checkpoints en producción.
- Detección de inconsistencias moderada: 16,5% en FaithEval-Inconsistent, inferior a los baselines; si la tarea exige rechazo de contexto contradictorio, este checkpoint no es el más adecuado dentro de la familia.
- Modelo de 4B: razonamiento matemático complejo y multi-salto limitado (GSM8K 89 en n=100, RA-F1 44,6%); los resultados con n pequeño pueden sobreestimar el rendimiento general.
- Sin código personalizado, el modelo depende de versiones recientes de transformers que soporten Qwen3ForCausalLM.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del Qwen3-4B base.
- Licencia Apache-2.0 permite uso comercial, pero la documentación del proyecto puede imponer atribución adicional si se redistribuye.
- Repositorio con 0 descargas: sin validación externa publicada hasta la fecha, lo que implica riesgo para despliegues directos en producción.
- El repositorio ocupa 8,1 GB y las métricas declaradas son del autor; conviene replicarlas localmente antes de compromisos productivos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-4B-Qwen3-Truth
- Modelo comparativo (variante podada): https://huggingface.co/cogcore/CogCore-1.0-3.5B-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico: https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Sitio web del proyecto: https://cogcore-org.github.io
- Listado de modelos CogCore v1.0: https://huggingface.co/cogcore
