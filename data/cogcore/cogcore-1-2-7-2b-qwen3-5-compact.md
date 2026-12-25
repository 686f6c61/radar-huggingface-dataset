# cogcore/CogCore-1.2-7.2B-Qwen3.5-Compact

## Resumen

CogCore-1.2-7.2B-Qwen3.5-Compact es un modelo de generacion de texto afinado a partir de Qwen/Qwen3.5-9B por el proyecto cogcore, orientado a razonamiento con recuperacion (RAG), consultas multi-salto y calibracion de la abstaencion (evitar responder cuando la evidencia es insuficiente). El modelo esta pensado para dominios de documentos reales: normativa versionada, documentos legales y financieros multi-cliente, y sistemas medicos con PubMedQA.

Sobre el backbone Qwen3.5-9B se aplico una poda uniforme de capas MLP (alineada a 128 y reducida en un 35,4%), pasando de 8,95B a 7,24B de parametros. Despues se entreno CogCore v1.1 y en la v1.2 se anadio una calibracion conjunta de multi-salto y documentos reales, seguida de una fusion lineal 50/50 de ramas verificadas con alta y baja abstaencion.

Su relevancia actual radica en que se distribuye bajo licencia Apache 2.0, sin codigo de modelado personalizado (es un Qwen3_5ForCausalLM directo), y en que ofrece mejoras notables en abstaencion (84,7% en AbstentionBench con 5,3% de falsas abstaenciones), fidelidad documental (88,0% en FaithEval-Counterfactual sin override) y QA legal (58,8% F1 frente a 8,9% del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, sin codigo de modelado personalizado) |
| Parametros totales | 7.242.527.232 (7,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (BitsAndBytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (13,51 GiB en BF16; repositorio de 14,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, del que se extrae unicamente la parte de texto. Se aplica una poda uniforme de capas MLP alineada a 128, con una reduccion del 35,4% de parametros, obteniendo 7,24B. El resultado mantiene la arquitectura `Qwen3_5ForCausalLM` sin modificar, por lo que funciona directamente con `transformers` y `vLLM`.

El proceso de afinado de CogCore v1.2 se realizo sobre CogCore-1.1-7.2B-Qwen3.5-Compact e incorpora una calibracion conjunta de multi-salto y documentos reales, seguida de una fusion lineal 50/50 entre dos ramas verificadas (una con comportamiento de alta abstaencion y otra con baja abstaencion). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think); el ejemplo de la model card usa `enable_thinking=False` en la plantilla de chat.
- Razonamiento multi-salto sobre contexto documental (multi-hop QA).
- Respuesta fundamentada en contexto (grounded QA) con instrucciones para no responder si la evidencia es insuficiente o contradictoria.
- Calibracion de abstaencion: el modelo puede rechazar responder explicitamente.
- Tool calling y function calling (92% en BFCL).
- Razonamiento matematico y problemas GSM8K (85%).
- Generacion de codigo (MBPP 72%, HumanEval+ 65%).
- Conocimiento de dominio legal, financiero y medico con documentos reales.
- Seguimiento de instrucciones (IFEval 71%).
- Deteccion de conflictos y fidelidad ante contextos contradictorios (FaithEval-CF, ClashEval).
- Compatibilidad con servidores OpenAI y MCP mediante la CLI de cogcore.
- Solo ingles; no se declara vision ni audio.

## Casos de uso

- Atencion al cliente con normativa versionada: el modelo puede responder consultas sobre politicas concretas (por ejemplo, ventanas de notificacion de brechas) siempre que se le proporcione el contexto relevante, y rechazar responder si la evidencia no cubre la pregunta.
- LegalQA y revision de contratos multi-cliente: con instrucciones estrictas de responder solo con el contexto, obtiene 58,8% F1 en preguntas de tipo yes/no y 0% de override en contextos contrafactuales.
- Analisis financiero con aritmetica multi-paso: con un prompt CoT ("Show your brief step-by-step calculation first"), FinanceBench sube de 25,3% a 55,3%, lo que permite resolver calculos encadenados sobre estados financieros.
- Asistente medico con literatura cientifica: PubMedQA al 77% (+9 puntos frente al base) lo hace util para consultas sobre articulos biomedicos con recuperacion previa.
- Pipelines RAG con control de abstaencion: el modelo rechaza responder cuando el contexto es insuficiente (84,7% en AbstentionBench), reduciendo respuestas inventadas en produccion.
- Agentes y function calling: 92% en BFCL facilita integraciones con herramientas, APIs y orquestacion multi-paso.
- Despliegue local de bajo ratio de memoria: con cuantizacion 4-bit NF4 cabe en menos de 8 GB de VRAM, adecuado para estaciones de trabajo pequenas o servidores edge.
- Validacion de consistencia documental: FaithEval y ClashEval miden la capacidad de detectar documentos contradictorios, util en auditorias de documentacion legal y financiera.

## Benchmarks y rendimiento

Panel de dominio y fidelidad (n=80 a 300):

| Modelo | LegalQA (y/n / F1) | FE-CF (Ovr) | FE-Inc | FE-Unans | Clash (Ovr) | PubMedQA | AbstBench | 2Wiki F1 | MuSiQue F1 | FinBench |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B Base | 46,2% / 8,9% | 64,5% (0%) | 11,0% | 62,0% | 34,0% (6,3%) | 68,0% | 80,0% (FA 2,7%) | 14,1% | 4,7% | 50,7% |
| CogCore-1.1-7.2B-Compact | 43,8% / 27,3% | 85,5% (0%) | 47,0% | 80,0% | 37,0% (5,0%) | 77,0% | 84,3% (FA 12,7%) | 27,1% | 6,2% | 44,7% |
| CogCore-1.2-7.2B-Compact | 58,8% / 58,8% | 88,0% (0%) | 36,5% | 73,5% | 40,0% (6,0%) | 77,0% | 84,7% (FA 5,3%) | 27,5% | 9,4% | 55,3% |

Notas sobre FinBench (n=150): para Base 9B y v1.1 se uso el prompt por defecto `--no-finance-abstain`; para v1.2 se uso un prompt que induce CoT. Con el prompt por defecto conciso, v1.2 obtiene 25,3% con 6 tokens de media.

Suite multi-salto (n=400) y guardarrailes generales (n=100):

| Modelo | RA-F1 | MH Recall | MH FA | MH Fmt | IFEval | MMLU-R | BFCL | ARC-C | GSM8K | MBPP | HE+ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CogCore-1.1-7.2B-Compact | 47,0% | 40,0% | 35,3% | 99,5% | 65% | 56% | 89% | 74% | 84% | 71% | 68% |
| CogCore-1.2-7.2B-Compact | 48,7% | 42,7% | 27,7% | 94,2% | 71% | 62% | 92% | 77% | 85% | 72% | 65% |

Trivia cerrada: TQA 8,0% / NQ 2,7%, frente a 50,3% / 17,0% del Qwen3.5-9B base.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13,5 GiB en BF16; menos de 8 GB con cuantizacion 4-bit NF4.
- GPU recomendadas: no se indican GPU concretas en la informacion disponible; por tamanos, encaja en GPU consumer de 8 GB o mas con cuantizacion 4-bit.
- Opciones de despliegue: `transformers` (BF16 o 4-bit NF4 con BitsAndBytes), `vLLM` con `--dtype bfloat16 --max-model-len 8192`, y la CLI de cogcore (con proxy OpenAI y servidor MCP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | AbstBench | LegalQA F1 | Licencia | Contexto |
|---|---|---|---|---|---|---|
| CogCore-1.2-7.2B-Compact | 7,24B | RAG, multi-salto, legal, finanzas, medicina | 84,7% (FA 5,3%) | 58,8% | Apache 2.0 | No disponible |
| Qwen3.5-9B Base | 8,95B | General | 80,0% (FA 2,7%) | 8,9% | No disponible | No disponible |
| CogCore-1.1-7.2B-Compact | 7,24B | RAG y multi-salto | 84,3% (FA 12,7%) | 27,3% | Apache 2.0 | No disponible |

No se dispone de informacion sobre otros modelos comparables de terceros.

## Limitaciones y advertencias

- Conocimiento cerrado muy degradado por la poda y el afinado: TQA 8,0% y NQ 2,7% frente a 50,3% y 17,0% del modelo base. No debe usarse como fuente de conocimiento general sin recuperacion.
- Orientado a responder con contexto: sin contexto, el rendimiento cae drasticamente.
- Idioma unico: solo ingles; no se garantiza calidad en castellano.
- Riesgo de alucinacion en contextos largos o contradictorios, aunque el modelo puede abstenerse cuando la evidencia es insuficiente.
- En FinanceBench, la mejora depende de un prompt CoT explicito; con el prompt conciso cae a 25,3%.
- Tasa de formato multi-salto inferior a v1.1 (94,2% frente a 99,5%) y ligera caida en HumanEval+ (65% frente a 68%).
- Licencia Apache 2.0 permisiva; no se detallan restricciones adicionales de uso comercial en la model card.
- Longitud de contexto maxima no especificada en la model card; el ejemplo de vLLM emplea 8192 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.2-7.2B-Qwen3.5-Compact
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.2 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.2.0/docs/Cognitive_Core_v1.2_Technical_Report.pdf
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Modelo predecesor CogCore-1.1-7.2B-Qwen3.5-Compact: https://huggingface.co/cogcore/CogCore-1.1-7.2B-Qwen3.5-Compact
- Organizacion cogcore en Hugging Face: https://huggingface.co/cogcore
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
