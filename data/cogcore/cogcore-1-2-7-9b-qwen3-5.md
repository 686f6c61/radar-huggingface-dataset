# cogcore/CogCore-1.2-7.9B-Qwen3.5

## Resumen
CogCore-1.2-7.9B-Qwen3.5 es un modelo de razonamiento textual derivado de Qwen/Qwen3.5-9B, publicado por cogcore bajo licencia Apache 2.0. Aplica una compactación uniforme del ancho MLP (de 12288 a 9728 neuronas, un 20,8% menos) manteniendo intacta la arquitectura `Qwen3_5ForCausalLM`, lo que reduce los parámetros de 8,95B a 7,95B sin código de modelado personalizado. Su propuesta diferencial es el uso combinado de generación de texto con sondas lineales portables (`probes/*.npz`) para detección de contradicciones, abstención calibrada y resolución de precedencia entre políticas versionadas.

La relevancia del modelo reside en su orientación a pipelines RAG y verificación factual: sobre el denso de 9B emparejado gana 7,5 puntos porcentuales en ConFiQA y mantiene resultados equivalentes en MATH-500 y GSM8K, mientras que las sondas asociadas recuperan el 71,3% de recall en AbstentionBench con un 4,0% de falsas abstenciones y un coste inferior a 1 ms. Su ventana de razonamiento aislado es limitada (45,02% de recall en trivia a libro cerrado), por lo que está diseñado para funcionar siempre con evidencia externa inyectada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Qwen3_5ForCausalLM`), sin código de modelado propio |
| Parametros totales | 7.947.170.304 (7,95B; metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4 documentados; compatibilidad vLLM indicada por el autor |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,9 GB) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint padre `Qwen/Qwen3.5-9B` sin modificaciones en la arquitectura de bloques, y solo introduce una compactación uniforme del ancho de las capas MLP SwiGLU, reduciendo el ancho de 12288 a 9728 (reducción del 20,8%) con alineación a múltiplos de 128 para preservar el rendimiento en GPU. La selección de neuronas podadas se realiza mediante un esquema de importancia Wanda contrastivo protegido por código (`alpha = 0.35`, peso 4× sobre código), es decir, se penaliza el recorte de neuronas relevantes para tareas de programación. Esto reduce el total de parámetros en aproximadamente 1,01B respecto al denso de 8,95B.

Junto con el ajuste fino orientado a grounding y detección de contradicciones, el paquete incluye sondas lineales entrenadas sobre activaciones intermedias: `probes/sufficiency_probe.npz` (capa 26) para decidir si la evidencia es suficiente y `probes/precedence_probe.npz` (capa 13, umbral `tau = 0.0019`) para resolver precedencia entre normativas versionadas. Las sondas ocupan 45 KB cada una, no modifican los pesos y se ejecutan en menos de 1 ms. El autor documenta un paquete de validación con tres semillas (`s42`, `s123`, `s777`) y 10.000 réplicas bootstrap. No se detalla "no disponible" ni el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto conversacional en inglés con soporte de razonamiento multi-paso.
- Razonamiento matemático (MATH-500, GSM8K) y generación de código (MBPP).
- Tool calling y function calling, con 91,83% de exact match en BFCL (n=200) en el reporte de tres semillas.
- Grounding en evidencia externa y verificación factual (SciFact 82,2%, VitaminC 70,3%).
- Detección de contradicciones y conflictos entre documentos (ConFiQA 69,5%, ClashEval-Clean 70,7%).
- Abstención calibrada mediante la sonda de suficiencia (`sufficiency_probe.npz`, capa 26): 71,3% de recall con 4,0% de falsas abstenciones.
- Resolución de precedencia de políticas versionadas mediante la sonda de precedencia (`precedence_probe.npz`, capa 13): AUROC 1,000 en políticas explícitas y 0,802 en autoridad implícita sin señales.
- Compatibilidad con endpoints (`endpoints_compatible`) y carga directa vía `transformers`.
- No dispone de visión, audio ni otras modalidades; no es un modelo multilingüe.

## Casos de uso
- Atención al cliente con base de conocimiento: el modelo responde consultas soportadas en documentos recuperados y la sonda de suficiencia dispara la abstención cuando la evidencia no basta, evitando respuestas inventadas con solo 4,0% de falsas abstenciones sobre 71,3% de recall.
- Verificación factual en informes: integrado en un pipeline RAG, el modelo contrasta afirmaciones con evidencia recuperada, con 82,2% de exactitud en SciFact y 100% de inversión al eliminar la evidencia, lo que permite auditar si la respuesta depende realmente del contexto.
- Detección de contradicciones entre artículos o noticias: la evaluación ConFiQA de 69,5% (1.200 muestras) lo hace adecuado como clasificador previo a revisión humana en bases de conocimiento.
- Resolución de normativas versionadas en banca o seguros: con `precedence_probe.npz` y umbral calibrado (`tau = 0,0019`) se decida qué política prevalece sin una pasada generativa, con 100% de exactitud calibrada en políticas explícitas y latencia p95 de 338 ms frente a 780 ms del denso (2,3× más rápido).
- Asistente de programación en CI/CD: soporte de function calling (91,83% BFCL exact match) y poda con peso 4× en código hacen viable usarlo como generador de parches o llamadas a herramientas dentro de agentes de revisión.
- Tutoría matemática con contexto: mantiene MATH-500 en 74,0% y GSM8K en 88,7% de forma estadísticamente equivalente al denso de 9B, con coste de VRAM inferior.
- Enrutado con abstención en asistentes empresariales: combinando la generación con la sonda de suficiencia, el sistema puede derivar a un humano las consultas fuera de dominio en lugar de contestar a ciegas.

## Benchmarks y rendimiento
El autor publica dos bloques de resultados. El primero corresponde a tres semillas (`s42`, `s123`, `s777`) y el segundo a una suite emparejada con 10.000 réplicas bootstrap.

| Benchmark (n) | Denso 9B emparejado | CogCore-1.1-7.9B | CogCore-1.2-7.9B | Diferencia v1.2 - denso 9B (IC 95%) |
|---|---:|---:|---:|---|
| ConFiQA (1.200) | 62,0% | 67,5% | 69,5% | +7,5 pp [+5,2; +9,8] |
| ClashEval-Clean (300) | 68,7% | 70,7% | 70,7% | +2,0 pp [-1,0; +5,0] |
| GSM8K (300) | 90,7% | 88,7% | 88,7% | -2,0 pp [-5,3; +1,3] (no significativo) |
| MATH-500@1024 (200) | 74,5% | 69,0% | 74,0% | -0,5 pp [-5,0; +4,0] (empate) |
| SciFact acc / FAE (264 / 120) | no disponible | 83,3% / 100,0% | 82,2% / 100,0% | no disponible |
| VitaminC acc / FAE (300 / 120) | no disponible | 69,7% / 95,8% | 70,3% / 97,5% | no disponible |
| FinanceBench CoT (150) | no disponible | 67,3% | 66,0% | no disponible |
| RAGTruth acc / F1 (600) | 76,8% / 79,5% | 73,2% / 76,1% | 72,7% / 75,8% | no disponible |

Resultados de tres semillas (media ± desviación estándar):

| Métrica (n) | CogCore-1.2-7.9B |
|---|---:|
| S_swap Strict (673) | 66,91% ± 3,45% |
| B_abstain falsas negativas (673) | 6,64% ± 3,27% |
| U_conflict detección (673) | 70,18% ± 12,67% |
| Especificidad en consistentes (673) | 91,31% ± 3,44% |
| Razonamiento aritmético con intercambio (150) | 88,89% ± 1,02% |
| ConFiQA p_s / p_o (600) | 72,39% ± 0,42% / 1,78% ± 0,09% |
| Recall a libro cerrado (673) | 45,02% ± 1,04% |
| GSM8K (200) | 83,50% ± 0,50% |
| MBPP pass@1 (200) | 56,33% ± 0,29% |
| BFCL Exact Match (200) | 91,83% ± 0,29% |
| AbstentionBench recall bruto (300) | 16,00% ± 8,00% (71,3% con la sonda) |

Sondas lineales incluidas:

| Sonda | Capa | Evaluación | Resultado verificado |
|---|---:|---|---|
| `probes/sufficiency_probe.npz` | 26 | AbstentionBench (300) | AUROC 0,9212; recall 71,3% con 4,0% de falsas abstenciones |
| `probes/precedence_probe.npz` (`tau = 0,0019`) | 13 | Policy-50 explícito | AUROC 1,000; 100,0% de exactitud calibrada (era 50,0% con umbral 0,5) |
| `probes/precedence_probe.npz` | 13 | Implicit-OOD-80 sin señales | AUROC 0,802 cero-disparo (76,2% con `tau`; 0,979 si se entrena con implícitos) |

## Requisitos de hardware
- VRAM estimada: 7,95B parámetros equivalen aproximadamente a 15,9 GB en BF16 (el repo ocupa 15,9 GB), en torno a 5 GB en cuantización 4-bit NF4 y aproximadamente 6 GB en GGUF Q4_K_M (estimación orientativa, no publicada en la model card).
- GPU recomendadas para BF16: una A100 de 40 GB, H100 de 80 GB o L40S de 48 GB permite desplegar con margen para el estado KV; en GPUs de 24 GB (RTX 4090, L4 de 24 GB) cabe con dificultad según la longitud de contexto.
- Consumer GPU: en cuantización 4-bit cabe en RTX 4090, RTX 3090 y, con menor margen, en RTX 4080 (16 GB); una GPU de 8-12 GB no es recomendable sin cuantización agresiva.
- Opciones de despliegue: `transformers` (librería declarada), vLLM (BF16 y 4-bit NF4 según la model card), `llama.cpp`/Ollama con GGUF (no confirmado por el autor, disponible por compatibilidad de arquitectura Qwen3.5), TGI (no indicado), más la carga de las sondas `.npz` complementarias en el pipeline.
- Latencia y throughput: el autor reporta p95 de 338 ms frente a 780 ms del denso en políticas versionadas (2,3× más rápido); no se publican cifras de tokens por segundo. Las sondas cuestan menos de 1 ms y pesan 45 KB cada una.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ConFiQA | MATH-500@1024 | GSM8K | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| CogCore-1.2-7.9B-Qwen3.5 | 7,95B | no disponible | 69,5% | 74,0% | 88,7% | Apache 2.0 | Hugging Face (Repo público) |
| Denso 9B emparejado (referencia del autor) | 8,95B | no disponible | 62,0% | 74,5% | 90,7% | no disponible | Control interno del informe |
| CogCore-1.1-7.9B | 7,9B | no disponible | 67,5% | 69,0% | 88,7% | Apache 2.0 | Hugging Face (autor cogcore) |
| Qwen/Qwen3.5-9B (modelo base) | ~8,95B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa con otras familias de la misma categoría de tamaño (por ejemplo Llama 3.1 8B, Mistral 7B v0.3 o Gemma 2 9B) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Conflictos de política en una sola pasada: sin la sonda `probes/precedence_probe.npz`, la generación directa devuelve por defecto `superseded=100%` y `equal_conflict=0%` en `policy_precedence_n200`. Es imprescindible integrar la sonda y recalibrar `tau` en un pequeño conjunto de desarrollo si el estilo documental varía.
- Ventaja residual del denso: el 9B emparejado mantiene mejor F1 de alucinaciones en RAGTruth (79,5% frente a 75,8%).
- Conocimiento enciclopédico reducido: 45,02% ± 1,04% de recall a libro cerrado; debe montarse siempre RAG, evidencia externa o almacenes `.cartridge`.
- Idioma: solo inglés; no existe soporte documentado para español ni para otros idiomas.
- Longitud de contexto: no se informa; conviene validar los límites antes de usarlo con documentos largos.
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas; verificar los términos de los probes y el reporte técnico antes de redistribuir.
- Sesgos y alucinaciones: el modelo emplea grounding y abstención, pero así todo su diseño exige evidencia; en escenarios sin documentos fiables el riesgo de invención aumenta notablemente.
- No hay descargas ni likes registrados en el Hub en la fecha de publicación, lo que limita el respaldo externo de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.2-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.2_Technical_Report.pdf
- Benchmarks: https://github.com/cogcore-org/cognitive-core/tree/main/benchmarks
- Todos los modelos del autor: https://huggingface.co/cogcore
