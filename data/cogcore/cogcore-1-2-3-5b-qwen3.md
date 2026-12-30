# cogcore/CogCore-1.2-3.5B-Qwen3

## Resumen

CogCore-1.2-3.5B-Qwen3 es un modelo de razonamiento y generacion de texto de 3,46B de parametros derivado de Qwen/Qwen3-4B mediante una compactacion uniforme del ancho MLP (de 9728 a 8192, un -15,8 %) puntuada con Wanda calibrado para codigo. Lo publica el proyecto cogcore bajo licencia Apache-2.0, con pesos en safetensors y una cuantizacion GGUF Q4_K_M de 2,08 GiB lista para llama.cpp y Ollama.

Se orienta a despliegue en portatil y edge con un foco explicito en tres problemas de fiabilidad: verificacion de hechos, abstencion calibrada y precedencia de politicas. Para ello incluye, junto al modelo, sondas lineales portables de 29 KB en formato `.npz` que se ejecutan en menos de 1 ms y que recuperan la capacidad de abstenerse sin modificar los pesos. Esto lo hace relevante en pipelines RAG donde el coste de una respuesta inventada o de una negativa falsa es alto.

La arquitectura es un `Qwen3ForCausalLM` estandar (drop-in), con el checkpoint padre intacto en atencion y solo reducido en las capas MLP, de modo que es compatible con transformers, vLLM, llama.cpp y Ollama sin cambios de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `Qwen3ForCausalLM` (GQA) con anchura MLP compactada uniformemente (9728 -> 8192) |
| Parametros totales | 3.597.794.816 (3,6B segun metadatos del Hub; 3,46B en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del backbone Qwen3-4B) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4,97 BPW, 2,08 GiB); safetensors completos (repo de 9,4 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica una compactacion uniforme de la anchura SwiGLU de las capas MLP, alineada a 128, que reduce de 9728 a 8192 neuronas (-15,8 %). La seleccion de neuronas a eliminar usa Wanda con `alpha = 0.0` y una ponderacion de codigo de 4x (denominada proteccion de codigo), calibrada para conservar capacidades de razonamiento matematico y programacion. La atencion y el resto del checkpoint padre no se modifican, por lo que el resultado es un `Qwen3ForCausalLM` directamente intercambiable.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset; el unico entrenamiento adicional documentado es el ajuste de las sondas lineales-lineares (regresion logistica) sobre activaciones de las capas 25 y 22, sin cambios en los pesos. Las sondas incluyen `sufficiency_probe.npz` (capa L25), `precedence_probe.npz` (capa L22, umbral `tau = 0.2812`) y un `probe_manifest.json`. Se reportan resultados replicados en tres semillas (42, 123 y 777).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y aritmetico derivado (GSM8K 83,83 %, MATH-500 65,5 %).
- Generacion de codigo (MBPP pass@1 de 56,83 %).
- Tool calling y function calling (BFCL exact match de 92,00 %).
- Verificacion de hechos y manejo de conocimiento contradictorio (ConFiQA, ClashEval, SciFact, VitaminC, FinanceBench).
- Abstencion calibrada: con la sonda `sufficiency_probe` alcanza 70,7 % de recall en AbstentionBench con 4,7 % de falsas abstenciones (AUROC 0,9126).
- Deteccion de precedencia de politicas: AUROC 1,000 (50/50) en casos explicitos y 0,886 zero-shot en autoridad implicita sin pistas.
- RAG con deteccion de insuficiencia de evidencia (RAGTruth acc 66,5 % / F1 60,7 %).
- Compatibilidad nativa con infraestructura de inferencia de Qwen3 (transformers, vLLM, llama.cpp, Ollama, TGI/endpoints compatibles).

## Casos de uso

- Atencion al cliente con control de negativa: el modelo mantiene conversaciones multi-turno y, mediante la sonda de suficiencia, emite abstención cuando no tiene evidencia, reduciendo falsas negativas al 3,96 % sobre fuentes consistentes.
- RAG sobre documentacion corporativa: se usa como generador final con `sufficiency_probe` concatenada al decoder para decidir si la respuesta esta soportada por los fragmentos recuperados (RAGTruth acc 66,5 % / F1 60,7 %).
- Fact-checking editorial: evalua afirmaciones contra fuentes y detecta conflictos (`U_conflict` 40,61 %); la sonda de precedencia permite decidir que fuente prevalece cuando hay jerarquia documental explicita (100 % en Policy-50).
- Agentes con function calling: BFCL de 92,00 % exact match permite integrarlo en orquestadores con varias herramientas y pasos intermedios sin un modelo mayor.
- Generacion de codigo en pipelines de CI/CD: MBPP de 56,83 % y pesos Q4_K_M de 2,08 GiB permiten correr sugerencias y parches en maquinas de desarrollo sin GPU dedicada.
- Analisis financiero asistido: FinanceBench CoT de 64,7 % lo hace utilizable como asistente de consulta sobre informes, siempre con abstención ante datos ausentes.
- Revision cientifica automatizada: SciFact 71,2 % con FAE del 100 % y VitaminC 60,7 % con FAE del 96,7 % en verificacion de evidencia.
- Despliegue edge/portatil: 1.483,2 tok/s de prefill y 234,9 tok/s de generacion en llama.cpp (Q4_K_M, smoke test en GPU) lo permiten en CPU portatil o GPU integrada.

## Benchmarks y rendimiento

Resultados replicados en tres semillas (42, 123, 777):

| Metrica (n) | CogCore-1.2-3.5B-Qwen3 (media ± SD) |
|---|---|
| `S_swap` estricto (673) | 72,56 % ± 0,61 % |
| Falsa negativa `B_abstain` (673) | 3,96 % ± 2,16 % |
| Deteccion `U_conflict` (673) | 40,61 % ± 11,97 % |
| Especificidad con fuente consistente (673) | 95,42 % ± 1,03 % |
| Intercambio aritmetico derivado (150) | 84,22 % ± 4,44 % |
| ConFiQA `p_s / p_o` (600) | 66,83 % ± 0,17 % / 4,44 % ± 0,20 % |
| Recuerdo en libro cerrado (673) | 58,00 % ± 2,77 % |
| GSM8K (200) | 83,83 % ± 1,04 % |
| MBPP pass@1 (200) | 56,83 % ± 0,58 % |
| BFCL exact match (200) | 92,00 % ± 0,50 % |
| AbstentionBench recall bruto (300) | 9,11 % ± 5,00 % (70,7 % con sonda) |

Comparativa con pares (bootstrap de 10.000 remuestras):

| Benchmark (n) | Dense 4B | CogCore-1.1-3.5B | CogCore-1.2-3.5B | v1.2 - Dense 4B (IC 95 %) |
|---|---|---|---|---|
| ConFiQA (1.200) | 65,2 % | 72,8 % | 66,1 % | +0,9 pp [-1,2, +3,1] |
| ClashEval-Clean (300) | 63,0 % | 63,0 % | 62,3 % | -0,7 pp [-3,7, +2,3] |
| GSM8K (300) | 85,3 % | 78,7 % | 80,7 % | -4,7 pp [-8,7, -0,7] |
| MATH-500@1024 (200) | 70,5 % | 64,0 % | 65,5 % | -5,0 pp [-11,0, +1,0] (n.s.) |
| SciFact acc / FAE (264 / 120) | - | 68,9 % / 100,0 % | 71,2 % / 100,0 % | - |
| VitaminC acc / FAE (300 / 120) | - | 58,0 % / 100,0 % | 60,7 % / 96,7 % | - |
| FinanceBench CoT (150) | - | 62,0 % | 64,7 % | - |
| RAGTruth acc / F1 (600) | - | 69,7 % / 69,7 % | 66,5 % / 60,7 % | - |

Sondas lineales incluidas:

| Fichero | Capa | Evaluacion | Resultado |
|---|---|---|---|
| `sufficiency_probe.npz` | L25 | AbstentionBench (n=300) | AUROC 0,9126; 70,7 % recall con 4,7 % falsas abstenciones |
| `precedence_probe.npz` | L22 | Policy-50 explicito (`tau = 0,2812`) | AUROC 1,000; 100 % (50/50) |
| `precedence_probe.npz` | L22 | Implicit-OOD-80 zero-shot | AUROC 0,886 (70 % con `tau`); 1,000 si se entrena en implicito |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Segun el repositorio, el GGUF Q4_K_M ocupa 2,08 GiB y los safetensors completos en el Hub, 9,4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo menciona un smoke test en GPU con llama.cpp sin identificar el dispositivo.
- Cabe en GPU de consumo: si, con el GGUF Q4_K_M de 2,08 GiB cabe sin problema en GPU de 4 GB o en CPU con 4-6 GB de RAM; la model card lo describe como modelo de portatil.
- Opciones de despliegue: llama.cpp, Ollama, transformers, vLLM, TGI y endpoints compatibles.
- Latencia y throughput: 1.483,2 tok/s de prefill y 234,9 tok/s de generacion en Q4_K_M con llama.cpp (GPU smoke test). Las sondas lineales se ejecutan en menos de 1 ms.
- Artefacto GGUF verificado: `cogcore-1.2-3.5b-qwen3-q4_k_m.gguf`, 4,97 BPW, `sha256: 8bcfe3200bb6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CogCore-1.2-3.5B-Qwen3 | 3,6B | no disponible | Apache-2.0 | HG + GGUF | GSM8K 83,8 %, MBPP 56,8 %, BFCL 92,0 %, ConFiQA 66,1 % |
| Qwen/Qwen3-4B (padre denso) | 4B | no disponible | Apache-2.0 | HG | GSM8K 85,3 %, ConFiQA 65,2 %, MATH-500 70,5 %, ClashEval 63,0 % |
| CogCore-1.1-3.5B | 3,5B | no disponible | Apache-2.0 | HG | ConFiQA 72,8 %, GSM8K 78,7 %, MBPP inferior en 5,8 pp |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evaluacion multilingue en la informacion proporcionada.
- La longitud de contexto no se documenta en la ficha del modelo; debe verificarse en el checkpoint base Qwen3-4B antes de asumir ventanas largas.
- Falsa negativa dependiente del contexto: el modelo bruto obtiene 9,11 % de recall en AbstentionBench sin la sonda; la mejora al 70,7 % requiere cargar `sufficiency_probe.npz` y ejecutar el clasificador sobre la activacion de la capa L25.
- Balance conflictivo entre versiones: respecto a v1.1, v1.2 sube GSM8K, MATH-500, SciFact y MBPP, pero baja ConFiQA (1.200) de 72,8 % a 66,1 %; ambos modelos siguen publicados para elegir por carga de trabajo.
- El padre denso de 4B mantiene ventaja de 4,7 pp en GSM8K (n=300) y 5,0 pp en MATH-500 (no significativa).
- La deteccion de conflictos sin resolver (`U_conflict`) es debil: 40,61 % ± 11,97 %.
- La sonda de precedencia implicita entrenada solo con casos implicitos alcanza AUROC 1,000 en Implicit-OOD-80 pero solo 0,665 en calibracion de desarrollo (dato parcial en la model card); para autoridad implicita sin entrenamiento especifico, el AUROC es 0,886.
- RAGTruth empeora respecto a v1.1 en F1 (60,7 % frente a 69,7 %), con utilidad limitada para deteccion de alucinacion en generacion aumentada por recuperacion.
- Riesgo de alucinacion no eliminado: el recuerdo en libro cerrado es 58,00 % ± 2,77 %, por lo que el modelo debe combinarse con recuperacion de evidencia y la sonda de suficiencia.
- Licencia Apache-2.0 permite uso comercial, pero el modelo hereda los sesgos y las limitaciones del checkpoint base Qwen3-4B; la model card no documenta una evaluacion de sesgos propia.
- La ficha se publico el 2026-12-29, con 1.289 descargas y 0 likes: proyecto muy reciente, con validacion comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.2-3.5B-Qwen3
- Coleccion de modelos: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.2_Technical_Report.pdf
- Benchmarks y scripts: https://github.com/cogcore-org/cognitive-core/tree/main/benchmarks
