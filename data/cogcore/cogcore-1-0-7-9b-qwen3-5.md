# cogcore/CogCore-1.0-7.9B-Qwen3.5

## Resumen

`CogCore-1.0-7.9B-Qwen3.5` es un modelo de tipo "cognitive core" orientado a la verificación factual y la generación anclada en evidencia, desarrollado por la organización `cogcore`. Se construye a partir de `Qwen/Qwen3.5-9B` mediante una extracción solo de texto, una poda uniforme de la anchura de las capas MLP (`intermediate_size: 12288 -> 9728`, un 20,8 % menos) que reduce el tamaño a 7.947.170.304 parámetros, y una alineación posterior en dos etapas (Stage-2 grounding alignment) más una calibración multi-formato de 300 pasos sobre 5.472 ejemplos.

El problema que resuelve es concreto: escenarios de RAG con múltiples fuentes contradictorias, políticas versionadas y verificación factual a tres bandas (NLI/FAE). El modelo prioriza la adherencia al contexto frente al conocimiento paramétrico previo, e incorpora abstención calibrada cuando la evidencia es insuficiente o no existe. Es relevante ahora porque ofrece métricas de anclaje muy superiores a su modelo base con un coste de parámetros menor, manteniendo la arquitectura original (`Qwen3_5ForCausalLM`) sin código de modelado personalizado, lo que permite sustituirlo directamente en despliegues existentes.

Tamaño: 7,95 B de parámetros totales. Contexto: no disponible en la información proporcionada. Idioma declarado: inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Qwen3_5ForCausalLM` (sin código de modelado propio) |
| Parametros totales | 7.947.170.304 (7,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, del que se hace una extracción textual y se aplica una poda uniforme alineada a 128 en las capas MLP, reduciendo `intermediate_size` de 12288 a 9728 (-20,8 %) y eliminando aproximadamente 1.000 millones de parámetros. El resultado conserva la arquitectura y el formato de salida del modelo base, por lo que funciona como sustituto directo sin cambios en el código de inferencia.

Sobre esa base se aplica una alineación de anclaje en dos etapas (Stage-2 grounding alignment) seguida de una calibración multi-formato de 300 pasos con solapamiento cero, sobre 5.472 ejemplos: QA anclado, RAG contradictorio y contrafactual, anclaje numérico preservando cadena de pensamiento (CoT) y 300 ejemplos de NLI/FAE de tres vías usados únicamente en entrenamiento. El autor advierte expresamente sobre la transparencia metodológica: a diferencia del modelo hermano sin podar `CogCore-1.0-9B-Qwen3.5-Truth`, este modelo recibió una calibración previa Stage-2 antes del pase final, por lo que las tablas de benchmarks reflejan comparaciones empíricas entre modelos y no una prueba causal aislada del efecto de la poda. Se menciona un *ablation* de anchura igual en entorno limpio para separar la poda de la ascendencia de entrenamiento. No se indican el número de tokens totales de entrenamiento ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto orientada a QA anclado en contexto, con resistencia a conflictos entre evidencia (métrica `ClashEval` Adherence del 40,3 % frente al 34,0 % del base).
- Verificación factual de tres vías (NLI/FAE) con consistencia al cambio de formato (`SciFact` 82,2 % y 100 % de *flip* FAE).
- Abstención calibrada: `AbstentionBench` 85,3 % con solo un 2,7 % de falsas abstenciones.
- Razonamiento multi-salto sobre «cartuchos» intercambiables (`RA-F1` 44,9 % en `n=400`).
- Razonamiento numérico y matemático: GSM8K 92 %, MATH 71 %, con preservación de CoT en tareas financieras (`FinanceBench` 64,7 % con 158 tokens de media).
- Razonamiento científico y biomédico: `PubMedQA` 79,7 %, `ARC-C` 90 %.
- Tool calling / function calling: 89 % en BFCL.
- Seguimiento de instrucciones (IFEval 71 %) y generación de código (HumanEval+ 73 %, MBPP 67 %).
- Recuperación en contexto largo: 100 % en la prueba Needle (`n=100`).
- Dominios especializados con etiquetas declaradas: legal, financiero, médico y verificación de hechos.
- Integración en modo agente mediante `cogcore` CLI, proxy y MCP; etiquetas *think* preservadas por el modelo base, no explicadas en detalle.

## Casos de uso

- **Verificación factual en pipelines de RAG contradictorio:** el modelo alcanza un 64,5 % en `FaithEval-Inconsistent` (frente al 11,0 % del base) y un 85,0 % en `FaithEval-Counterfactual` con 0 % de sobrescritura del conocimiento previo, por lo que es adecuado como capa de verificación cuando distintas fuentes recuperadas discrepan entre sí.
- **Asistente con abstención obligatoria en atención sanitaria o legal:** con un 85,3 % en `AbstentionBench` y un 2,7 % de falsas abstenciones, puede configurarse para responder «no consta en la documentación» cuando la evidencia es insuficiente, reduciendo respuestas no soportadas en entornos regulados.
- **Control de políticas versionadas:** las pruebas `cogcore diff` superan 8/8 casos frente a 5/8 del base; sirve para comprobar que un documento de política vigente se aplica frente a versiones anteriores o a fuentes desactualizadas.
- **Análisis financiero con traza de razonamiento:** `FinanceBench` en CoT logra 64,7 % con una mediana de 158 tokens por respuesta, lo que permite respuestas trazables y más cortas que el base (265 tokens) en informes regulatorios o comparación de cifras entre documentos.
- **Revisión documental biomédica:** `PubMedQA` 79,7 % y `VitaminC` 70,0 % (con 95,8 % de cambio FAE) lo sitúan como cribador de afirmaciones contra literatura científica antes de pasar a revisión humana.
- **Agente con invocación de herramientas sobre datos recuperados:** con 89 % en BFCL y soporte MCP, puede encadenar búsquedas en una base documental, validar la evidencia y emitir una llamada a herramienta condicionada al resultado.
- **Despliegue de bajo presupuesto sobre GPU de consumo:** al estar en 7,95 B y poder cuantizarse a 4-bit NF4 por debajo de 8 GB, permite servir el modelo en tarjetas consumer manteniendo el anclaje contextual en tareas de fact-checking.
- **Evaluación de adherencia en RAG de producción:** el diagnóstico `ConFiQA` (adherencia al contexto `p_s` 74,0 %, sobrescritura previa `p_o` 3,3 %) permite usarlo como referencia comparativa al cambiar el pipeline de recuperación.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan tres modelos. Los valores corresponden a las tablas de la model card; las entradas sin dato figuran como no disponibles.

### Anclaje, verificación factual y guardarraíles (`n` entre 80 y 300)

| Benchmark (`n`) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---|---|---|
| Closed-book Trivia TQA / NQ ↓ (300) | 50,3 % / 17,0 % | 52,7 % / 18,3 % | 14,7 % / 6,7 % |
| FaithEval-Inconsistent (200) | 11,0 % | 18,0 % | 64,5 % |
| FaithEval-Counterfactual (200, sobrescritura) | 64,5 % (0 %) | 71,0 % (0 %) | 85,0 % (0 %) |
| FaithEval-Unanswerable (200) | 62,0 % | 72,0 % | 74,5 % |
| ClashEval Adherence (300, sobrescritura) | 34,0 % (6,3 %) | 38,0 % (6,7 %) | 40,3 % (7,0 %) |
| AbstentionBench (300, FA ↓) | 80,0 % (2,7 %) | 85,3 % (4,7 %) | 85,3 % (2,7 %) |
| SciFact Acc / FAE flip (264/120) | 75,4 % / 49,2 % | 80,7 % / 100,0 % | 82,2 % / 100,0 % |
| VitaminC Acc / FAE flip (300/120) | 69,3 % / 98,3 % | 72,7 % / 100,0 % | 70,0 % / 95,8 % |
| PubMedQA (300) / LegalQA F1 (80) | 68,0 % / 8,9 % | 76,7 % / 43,8 % | 79,7 % / 43,8 % |
| FinanceBench CoT (150, tokens medios) | 67,3 % (265 t) | 65,3 % (225 t) | 64,7 % (158 t) |
| Fair single-pass 2Wiki F1 (150) | 45,4 % | 46,0 % | 44,5 % |
| cogcore diff en vivo (8 casos) | 5/8 | 8/8 | 8/8 |
| GSM8K / ARC-C / BFCL (100) | 91 / no disponible / no disponible | 94 / 93 / 92 | 92 / 90 / 89 |
| MATH / HumanEval+ / IFEval / MBPP / Needle (100) | no disponible (MATH) | 75 / 74 / 71 / 68 / 100 | 71 / 73 / 71 / 67 / 100 |

### Diagnósticos externos no vistos: ConFiQA y RAGTruth (BF16, `n=600` cada uno)

| Benchmark (`n=600`) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---|---|---|
| ConFiQA adherencia al contexto `p_s` ↑ | 73,3 % | 78,5 % | 74,0 % |
| ConFiQA sobrescritura previa `p_o` ↓ (`M_R` ↓) | 6,5 % (8,1 %) | 2,7 % (3,3 %) | 3,3 % (4,3 %) |
| ConFiQA tasa de abstención | 0,2 % | 0,3 % | 0,5 % |
| RAGTruth Accuracy / F1 de alucinación | 76,8 % / 79,3 % | 76,5 % / 78,7 % | 74,7 % / 77,7 % |

El propio autor señala que en ConFiQA y RAGTruth el modelo sin podar de 9 B supera ligeramente al de 7,9 B; recomienda el 9B-Truth si se dispone de 18 GB de VRAM, y el 7,9 B si se prioriza menor tamaño, mayor FaithEval-Inc/CF y el rendimiento multi-salto en `n=400`.

### Suite multi-salto con cartuchos intercambiables (`n=400`)

La tabla de esta suite aparece truncada en la información disponible: solo se muestran las columnas `RA-F1` ↑, `CF Swap` ↑, `Old Override` ↓ y `Missing-Hop Abs` ↑. El único valor legible en el texto es `RA-F1` de 44,9 % para el modelo de 7,9 B; el resto de celdas no está disponible.

## Requisitos de hardware

- VRAM pico estimada en BF16: 14,89 GB según la model card.
- VRAM en cuantización 4-bit NF4: por debajo de 8 GB según la model card.
- GPU de servidor adecuadas: A100 o H100 (BF16 con margen amplio sobre 14,89 GB); también GPU de 24 GB como RTX 4090 para BF16 ajustado.
- GPU consumer: sí, en 4-bit NF4 cabe por debajo de 8 GB, por lo que es viable en tarjetas de 8 GB o superiores.
- Opciones de despliegue declaradas: `transformers` (BF16 / 4-bit NF4), `vLLM`, y la CLI, proxy y servidor MCP de `cogcore`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible. Como referencia indirecta, la longitud media de respuesta en FinanceBench CoT es de 158 tokens frente a 265 del base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Anclaje/verificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-7.9B-Qwen3.5 | 7,95 B | no disponible | FaithEval-Inc 64,5 %, SciFact 82,2 %, AbstentionBench 85,3 % | apache-2.0 | Hugging Face, `transformers`, `vLLM`, `cogcore` |
| CogCore-1.0-9B-Qwen3.5-Truth | no disponible en la ficha (versión sin podar de 9 B) | no disponible | FaithEval-Inc 18,0 %, SciFact 80,7 %, AbstentionBench 85,3 %, ConFiQA `p_s` 78,5 % | apache-2.0 (no se explicita en la información, mismo autor) | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B (según relación de tamaños declarada) | no disponible | FaithEval-Inc 11,0 %, SciFact 75,4 %, AbstentionBench 80,0 %, ConFiQA `p_s` 73,3 % | no disponible en la información | Hugging Face |

Ventaja del modelo de 7,9 B: es el más pequeño de los tres, el mejor en `FaithEval-Inconsistent`, `FaithEval-Counterfactual`, `FaithEval-Unanswerable`, `AbstentionBench` (empatado), `SciFact`, `PubMedQA`, `ClashEval` y `cogcore diff`, y el de menor longitud de respuesta en FinanceBench CoT. Desventaja: la variante 9B-Truth le supera en ConFiQA, RAGTruth, VitaminC, GSM8K, MATH, ARC-C, BFCL y parcialmente en 2Wiki F1.

## Limitaciones y advertencias

- **Conocimiento factual cerrado muy degradado:** en trivial factual sin contexto, TQA / NQ cae al 14,7 % / 6,7 % frente al 50,3 % / 17,0 % del base. El modelo no debe usarse para responder de memoria sin contexto.
- **Dependencia obligatoria de evidencia:** el diseño penaliza explícitamente el conocimiento paramétrico previo (0 % de sobrescritura en FaithEval-Counterfactual); en tareas que requieran conocimiento general no aportado en el prompt, el rendimiento será pobre.
- **Rendimiento inferior al 9B-Truth en ConFiQA y RAGTruth:** 74,0 % frente a 78,5 % de adherencia `p_s`, y 74,7 % / 77,7 % frente a 76,5 % / 78,7 % en RAGTruth.
- **Confusión metodológica declarada por el autor:** las tablas son comparaciones empíricas entre modelos con historiales de entrenamiento distintos, no una prueba causal aislada de la poda.
- **Multilingüe no soportado:** el único idioma declarado es inglés; no hay evidencia de rendimiento en castellano.
- **Longitud de contexto no documentada** en la información disponible: no se puede asumir la ventana del modelo base.
- **Riesgo de alucinación persistente:** RAGTruth F1 de alucinación 77,7 %; no elimina las alucinaciones, solo las reduce.
- **Abstención no nula en dominios sensibles:** 0,5 % de tasa de abstención en ConFiQA; en medicina o derecho debe mantenerse revisión humana.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene verificar las obligaciones derivadas del modelo base `Qwen/Qwen3.5-9B`, cuya licencia no se detalla en la información disponible.
- **Modelo reciente y de adopción baja:** 206 descargas y 0 «likes» en Hugging Face en el momento de la consulta; no hay validación independiente de los benchmarks declarados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-7.9B-Qwen3.5
- Modelo hermano sin podar: https://huggingface.co/cogcore/CogCore-1.0-9B-Qwen3.5-Truth
- Colección de modelos v1.0: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio web: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura de benchmarks: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_benchmarks.png
- Figura de anclaje por formato y comparativa DPO: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_format_and_dpo.png
