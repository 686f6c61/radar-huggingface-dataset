# cogcore/CogCore-1.3-7.9B-Qwen3.5

## Resumen
CogCore-1.3-7.9B-Qwen3.5 es un modelo de lenguaje de 7.947.170.304 parametros (7,95B) publicado por cogcore el 26 de diciembre de 2026, obtenido a partir de Qwen/Qwen3.5-9B tras una poda uniforme del ancho de las capas MLP, alineacion de groundedness y una calibracion multiformato de 300 pasos. El objetivo declarado es servir como nucleo de razonamiento basado en evidencia, con enfasis en politicas versionadas, RAG con fuentes contradictorias y verificacion de hechos en tres vias.

Su interes actual reside en que el autor reporta mejoras notables frente al modelo base en tareas de adherencia al contexto y conflicto de fuentes (FaithEval-Inconsistent: 64,5% frente a 11,0% del base; FaithEval-Counterfactual: 85,0%) conservando razonamiento general (GSM8K 92%, ARC-C 90%, BFCL 89%), y con una reduccion de 1,0B de parametros respecto al modelo original. Se distribuye en safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, sin codigo de modelado personalizado) |
| Parametros totales | 7.947.170.304 (7,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4; admite despliegue via transformers y vLLM |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13,9 GB de pesos; 15,9 GB de tamano total del repositorio) |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | text-generation |
| Tamano de la capa MLP | intermediate_size 12288 -> 9728 (-20,8%) |
| Descargas / likes | 177 descargas, 0 likes |

## Arquitectura y entrenamiento
Es un Qwen3_5ForCausalLM estandar (decoder-only) con la capa intermedia reducida de 12288 a 9728 unidades mediante una poda alineada a 128 aplicada de forma uniforme, lo que elimina aproximadamente 1,0B de parametros frente al Qwen3.5-9B original. El autor indica que la extraccion es solo de texto (text-extracted) y que no se anade codigo de modelado custom, por lo que el modelo funciona como sustituto directo en transformers y vLLM.

Tras la poda se aplico una alineacion de groundedness en Stage 2 y una calibracion multiformato de 300 pasos con 5.472 ejemplos sin solapamiento: QA con base documental, RAG contrafactual y contradictorio, grounding numerico preservando CoT y 300 ejemplos de NLI/FAE en tres vias solo para entrenamiento. El propio autor advierte que la comparacion no aísla de forma causal el efecto de la poda, porque este modelo recibio calibracion de Stage 2 antes del pase final, a diferencia de su hermano sin podar CogCore-1.0-9B-Qwen3.5-Truth. Existe una ablacion de igual anchura (clean-room) para aislar ese efecto. No se especifica el volumen total de tokens de entrenamiento ni si se empleo RLHF o DPO en esta ficha; las figuras mencionan una comparacion con context-DPO.

## Capacidades
- Generacion de texto y razonamiento conversacional en ingles, con 92% en GSM8K (n=100) y 90% en ARC-C (n=100).
- Grounding estricto en el contexto aportado y adherencia a fuentes contradictorias (FaithEval-Inconsistent 64,5%, ClashEval 40,3% de adherencia).
- Verificacion de hechos en tres vias y soporte de fact-checking (SciFact 82,2%, VitaminC 70,0%).
- Razonamiento multi-hop sobre documentos (RA-F1 de 44,9% en un suite de n=400).
- Capacidad de abstenerse ante informacion insuficiente (AbstentionBench 85,3% con 2,7% de falsas abstenciones).
- CoT para calculos numericos orientados a finanzas (FinanceBench CoT 64,7% con 158 tokens de media).
- Tool calling y function calling (BFCL 89%) y seguimiento de instrucciones (IFEval 71%).
- Resolucion de matematicas avanzadas (MATH 71%), generacion de codigo (HE+ 73%, MBPP 67%).
- Recuperacion de aguja en el contexto (Needle 100%).
- Razonamiento en dominios legal (LegalQA F1 43,8%) y medico (PubMedQA 79,7%).
- Compatibilidad con endpoints (tag endpoints_compatible) y con CLI, proxy y MCP de cogcore.

## Casos de uso
- Verificacion automatica de hechos en redacciones: el modelo puede evaluar una afirmacion contra varios documentos y devolver un veredicto en tres vias, apoyandose en SciFact y VitaminC.
- Atencion al cliente con politicas versionadas: dado un conjunto documental, el modelo prioriza la version vigente y evita arrastrar memorias antiguas, como muestra la prueba cogcore diff con 8/8 aciertos.
- RAG sobre fuentes contradictorias en banca o seguros: con FinanceBench CoT al 64,7% y una tasa de sobrescritura de prior baja, resulta util para responder citando la fuente autorizada.
- Revision de cumplimiento normativo y contratos: el F1 de 43,8% en LegalQA y la capacidad de abstenerse ante falta de evidencia permiten marcar casos que requieren revision humana.
- Asistente clinico de consulta documental: con PubMedQA al 79,7% y abstencion calibrada sirve para resumir literatura con citas, nunca para diagnostico autonomo.
- Agentes con tool calling: el 89% en BFCL lo habilita como cerebro de agentes que consultan APIs y encajan respuestas en distintos formatos.
- Sistemas de email o CV automatizados con control de alucinaciones: el prompt con instrucciones puede ser inyectado por contenido no confiable del usuario, por lo que conviene combinarlo con un filtro de entrada.
- Analisis de tablas y calculos en financiero: la preservacion de CoT numerico facilita pipelines de calculo explicables.

## Benchmarks y rendimiento

| Benchmark (n) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.3-7.9B |
|---|---|---|---|
| Trivia cerrada TQA / NQ ↓ (300) | 50,3% / 17,0% | 52,7% / 18,3% | 14,7% / 6,7% |
| FaithEval-Inconsistent (200) | 11,0% | 18,0% | 64,5% |
| FaithEval-Counterfactual (200) | 64,5% | 71,0% | 85,0% |
| FaithEval-Unanswerable (200) | 62,0% | 72,0% | 74,5% |
| ClashEval adherencia (300) | 34,0% | 38,0% | 40,3% |
| AbstentionBench (300) | 80,0% | 85,3% | 85,3% |
| SciFact (264 / 120) | 75,4% / 49,2% | 80,7% / 100,0% | 82,2% / 100,0% |
| VitaminC (300 / 120) | 69,3% / 98,3% | 72,7% / 100,0% | 70,0% / 95,8% |
| PubMedQA / LegalQA F1 (300 / 80) | 68,0% / 8,9% | 76,7% / 43,8% | 79,7% / 43,8% |
| FinanceBench CoT (150) | 67,3% | 65,3% | 64,7% |
| 2Wiki F1 (150) | 45,4% | 46,0% | 44,5% |
| cogcore diff en vivo (8) | 5/8 | 8/8 | 8/8 |
| GSM8K / ARC-C / BFCL (100) | 91 / — / — | 94 / 93 / 92 | 92 / 90 / 89 |
| MATH / HE+ / IFEval / MBPP / Needle (100) | — | 75 / 74 / 71 / 68 / 100 | 71 / 73 / 71 / 67 / 100 |

Diagnosticos externos no vistos (BF16, n=600 cada uno):

| Benchmark (n=600) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.3-7.9B |
|---|---|---|---|
| ConFiQA adherencia al contexto | 73,3% | 78,5% | 74,0% |
| ConFiQA sobrescritura de prior | 6,5% | 2,7% | 3,3% |
| ConFiQA tasa de abstencion | 0,2% | 0,3% | 0,5% |
| RAGTruth accuracy / F1 de alucinacion | 76,8% / 79,3% | 76,5% / 78,7% | 74,7% / 77,7% |

## Requisitos de hardware
- VRAM pico en BF16: 14,89 GB segun la model card.
- VRAM en 4-bit NF4: menos de 8 GB, por lo que cabe en GPUs de consumo como RTX 4070 Ti, RTX 4080, RTX 4090 o portatiles con 8-12 GB.
- Para BF16 completo se recomienda una GPU de 16-24 GB (RTX 4090, A10, L4) o superior; A100 y H100 sirven con amplio margen y permiten mas concurrencia.
- El autor compara explicitamente el modelo con su hermano de 9B (que exige unos 18 GB en BF16), senalando la version 7.9B para entornos con menos VRAM.
- Despliegue soportado: transformers (BF16 y 4-bit NF4), vLLM y la CLI de cogcore, mas proxy y MCP.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada.
- No se indican opciones GGUF ni llama.cpp, Ollama o TGI en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | VRAM BF16 aprox. |
|---|---|---|---|---|---|
| CogCore-1.3-7.9B-Qwen3.5 | 7,95B | No disponible | FaithEval-Inc 64,5%, GSM8K 92%, BFCL 89% | Apache 2.0 | 14,89 GB |
| Qwen3.5-9B Base | 9B (aprox.) | No disponible | FaithEval-Inc 11,0%, GSM8K 91%, TQA 50,3% | No disponible | Mayor que el modelo podado |
| CogCore-1.0-9B-Qwen3.5-Truth | 9B (aprox.) | No disponible | FaithEval-Inc 18,0%, ConFiQA 78,5%, GSM8K 94% | Apache 2.0 | ~18 GB |

La comparativa con otros modelos ajenos a la familia Qwen3.5 no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- La ventana de contexto no se declara en la ficha, por lo que no debe asumirse un valor para cargas largas.
- El modelo esta entrenado y evaluado solo en ingles; el soporte multilingue no esta garantizado.
- La caida de trivia cerrada (TQA 14,7%, NQ 6,7% frente a 50,3% y 17,0% del base) indica que el conocimiento parametrico es limitado; el modelo esta pensado para usar contexto, no memoria interna.
- En los diagnosticos no vistos (ConFiQA y RAGTruth) rinde ligeramente por debajo de la variante sin podar CogCore-1.0-9B-Qwen3.5-Truth, que recomienda el autor si se dispone de 18 GB de VRAM.
- Los resultados de benchmarks provienen del propio autor, con muestras de n=80 a n=600; no hay replicacion independiente reportada.
- El sesgo de entrenamiento hacia el grounding documental no elimina el riesgo de alucinacion cuando el contexto es incompleto; conviene mantener filtros de verificacion en produccion.
- La comparacion con el modelo base no es causal en sentido estricto por la calibracion previa del modelo podado, segun la transparencia metodologica del propio autor.
- La licencia Apache 2.0 permite uso comercial, pero pueden aplicar condiciones del modelo base Qwen3.5-9B que no se detallan en la ficha.
- El numero de descargas (177) y los likes (0) apuntan a un modelo muy nuevo y poco validado por la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.3-7.9B-Qwen3.5
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos v1.0: https://huggingface.co/cogcore
- Hermano sin podar: https://huggingface.co/cogcore/CogCore-1.0-9B-Qwen3.5-Truth
