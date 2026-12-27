# essobi/FlintStone-4B-Instruct

## Resumen

FlintStone-4B-Instruct es un adaptador LoRA de rango 64 (unos 233 MB) entrenado sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario essobi dentro de la suite FlintStone para generación de datos sintéticos de preentrenamiento. Su función concreta es actuar como planificador "ciego" de blueprints: dado un texto de contexto y una consulta, o solo una consulta, diagnostica el modo de fundamentación (positive, negative, absurd o ambiguous) sin ver etiquetas oráculo y emite una instrucción interna compacta en inglés de unos 50 tokens, libre de contenedores y de spoilers, que guía a los solucionadores posteriores de la cadena (FlintStone-4B-Reasoning y FlintStone-4B-Answer).

El modelo se entrenó con RLVR y GRPO en cuatro fases (v6b a v8-rlvr_best), combinando SFT sobre OpenFrontier-10K, DPO causal y GRPO con recompensas derivadas de resultados deterministas del solucionador descendiente. Es relevante porque demuestra un pipeline completo de cinco adaptadores LoRA que conviven en una sola GPU dentro de vLLM con un backbone congelado, reduciendo el coste de infraestructura para sintetizar corpus de preentrenamiento verificados. Según la model card, con este adaptador acoplado a FlintStone-4B-Reasoning se alcanza un 94,16 % en GSM8K con planificación k-DPP k=3 y un 92,57 % con decodificación greedy en 475,6 tokens de cadena de pensamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (r=64) sobre transformer Qwen/Qwen3.5-4B (PEFT) |
| Parámetros totales | No disponible para el adaptador (233 MB de pesos LoRA); el backbone Qwen3.5-4B no se detalla |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3.5-4B, no especificada en la ficha) |
| Tipos de cuantización | No disponible (formato PEFT/safetensors; se menciona despliegue en vLLM sin cuantización explícita) |
| Idiomas soportados | en, es, fr, it, de, pl, nl, la, pt, uk, ar, ru, hi, ja, el (la salida del blueprint se fuerza a inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un backbone Qwen3.5-4B congelado y se distribuye como pesos PEFT en safetensors, pensado para cargarse junto a otros cuatro adaptadores hermanos en un único proceso vLLM (`--enable-lora --max-loras 5 --max-lora-rank 64`). La tarea del adaptador es una planificación estructurada `Q -> I` y `(<TEXT>, Q) -> I`, donde `I` es un blueprint en inglés de aproximadamente 50 tokens, sin etiquetas oráculo ni frases contenedoras, que condiciona la generación de los solucionadores posteriores.

El entrenamiento siguió cuatro fases: primero GRPO ciego y fundamentado (v6b a v6f) con batching `half_pos`, penalizaciones por frases contenedoras en Step-4 (-0,08 para instrucción, -0,20 para respuesta), diversidad de rollouts con k-DPP Greedy MAP mediante descomposición de Cholesky y refuerzo de idioma inglés al 100 %. Después, SFT híbrido sobre OpenFrontier-10K más DPO causal (v7), extendiendo el planificador a consultas standalone sin pasaje en 11 dominios técnicos. La fase final (v8-rlvr_best) aplica RLVR-GRPO sobre el blueprint con recompensas deterministas (T=0,0) del solucionador FlintStone-4B-Reasoning en 625 problemas matemáticos y de DAG multi-salto, con M=9, k-DPP G=6, KL beta=0,035 en k3 y un guard anti-spoiler sin LLM.

## Capacidades

- Diagnóstico de modo de fundamentación en cuatro clases: positive, negative, absurd y ambiguous, sin acceso a etiquetas oráculo.
- Planificación de blueprints en inglés de unos 50 tokens, compactos y sin spoilers, para condicionar solucionadores posteriores.
- Planificación en dos modalidades: con texto de contexto (`(<TEXT>, Q) -> I`) y standalone (`Q -> I`) sin pasaje.
- Diversidad de planes mediante muestreo k-DPP (k=1 greedy o k=3 con votación por mayoría).
- Soporte multilingüe de entrada en 15 idiomas (entre ellos español, portugués, árabe, hindi, japonés y griego), con salida de blueprint en inglés.
- Integración en pipelines de vLLM con múltiples LoRA cargados simultáneamente sobre un mismo backbone.
- Generación de datos sintéticos de preentrenamiento con publicación directa de shards Parquet a Hugging Face Hub mediante la CLI FlintStone.
- No se mencionan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Generación de corpus sintéticos de preentrenamiento verificados: el modelo emite blueprints en ~50 tokens que los solucionadores FlintStone-4B-Reasoning y FlintStone-4B-Answer convierten en pares verificados, publicables como Parquet en Hugging Face Hub.
- Filtrado de calidad en pipelines de datos: combinado con el adaptador FlintStone-4B-Verdict (clasificador de 1 token calibrado con Platt), permite descartar ejemplos con baja probabilidad de fundamentación antes de incorporarlos al corpus.
- Entrenamiento y evaluación de solucionadores: los blueprints sirven como guía intermedia para medir cuánto mejora un solucionador al recibir una instrucción estructurada sin spoilers frente a resolver directamente.
- Diversificación de instrucciones por k-DPP: el planificador puede generar k=3 planes diversos por consulta y usar votación por mayoría, útil en tareas de razonamiento matemático como GSM8K donde se observa el salto de 92,57 % (k=1) a 94,16 % (k=3).
- Investigación en RLVR y GRPO: su linaje de entrenamiento (recompensas deterministas de un solucionador descendiente, penalizaciones por frases contenedoras) sirve de referencia reproducible para experimentos de RL con verificación programática.
- Despliegue multilingüe de bajo coste: al convivir con los otros cuatro adaptadores en una sola GPU vLLM, permite sintetizar datos en 15 idiomas sin levantar procesos separados por idioma.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados junto a FlintStone-4B-Reasoning como solucionador descendiente:

| Benchmark / configuración | Resultado | Notas |
|---|---|---|
| GSM8K test (n=1.319), greedy k=1 (`Q -> I -> A`) | 92,57 % (1.221/1.319) | 475,6 tokens de CoT; +4,78 pp sobre v7 (87,79 %) y +3,18 pp sobre Qwen3.5-4B base (89,39 %); -37,1 % de tokens frente a razonamiento en una etapa |
| GSM8K test, estocástico k=1 (`T=0,7, top_p=0,80, top_k=20, pp=1,5`) | 92,34 % (1.218/1.319) | 482,7 tokens de CoT |
| GSM8K test, k-DPP k=3 (M=5 -> k=3 + mayoría) | 94,16 % (1.242/1.319) | Multi-plan con tres blueprints diversos |
| OpenFrontier-10K QAG holdout (vía FlintStone-4B-Reasoning) | 97,73 % | Resultado del solucionador, no del planificador |
| Tarea SYNTH 7-task hard_ok (vía FlintStone-4B-Reasoning) | 77,86 % | Resultado del solucionador |

No hay benchmarks publicados específicos de la calidad del blueprint aislado (por ejemplo, precisión de clasificación de grounding_mode) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 233 MB en disco (repo de 0,2 GB); el consumo real de VRAM lo determina el backbone Qwen3.5-4B congelado, cuyo tamaño exacto en VRAM no se detalla en la ficha.
- La configuración recomendada es un único proceso vLLM con `--enable-lora --max-loras 5 --max-lora-rank 64`, cargando los cinco adaptadores FlintStone (Query, Instruct, Reasoning, Answer y Verdict) sobre un mismo backbone.
- Cabe en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) siempre que el backbone en fp16/bf16 quepa junto a los adaptadores; no se proporcionan cifras exactas de VRAM en la información disponible.
- Opciones de despliegue: vLLM está explícitamente soportado y usado en la CLI FlintStone; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ficha sí reporta longitud media de cadena de pensamiento (475,6 tokens en greedy k=1; 482,7 en estocástico) como proxy de coste.
- Muestreo recomendado: greedy con `temperature=0.0, max_tokens=200, stop=["\n", "<|im_end|>"]`; estocástico con `temperature=0.7, top_p=0.80, top_k=20, presence_penalty=1.5`.

## Comparativa con modelos similares

| Modelo | Rol | Tamaño | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| FlintStone-4B-Query (stage 0) | Generador de consultas SYNTH en 6 ejes | LoRA r=32, 233 MB | Apache-2.0 | vLLM multi-LoRA | 55,83 % de yield estricto en 4 clases; 5× en ambiguous |
| FlintStone-4B-Reasoning (stage 2A) | Solucionador con cadena de pensamiento estenográfica | LoRA r=64, 233 MB | Apache-2.0 | vLLM | 97,73 % en OpenFrontier-10K; 77,86 % en SYNTH hard_ok |
| FlintStone-4B-Answer (stage 2B) | Respondedor fundamentado en 15 idiomas | LoRA r=32, 117 MB | Apache-2.0 | vLLM | 95,83 % de hard_ok; reduce 5× la fuga de frases contenedoras |
| FlintStone-4B-Verdict (stage 3) | Filtro de calidad de 1 token | LoRA r=16, 117 MB | Apache-2.0 | vLLM | AUROC 0,8058; Brier 0,0718; ECE 0,0600 |

Los cuatro adaptadores anteriores comparten backbone y licencia, por lo que la comparativa con modelos externos de la misma categoría (planificadores de razonamiento sobre Qwen3.5-4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El blueprint se emite en inglés incluso cuando la consulta de entrada está en otro idioma; no está pensado como generador de respuestas finales, sino como capa intermedia.
- El diagnóstico de grounding_mode se hace sin etiquetas oráculo, por lo que puede equivocarse en casos ambiguos; la ficha de FlintStone-4B-Query reporta precisiones modestas (55,83 % en yield estricto) para la etapa previa.
- Los benchmarks reportados (92,57 % en GSM8K, 94,16 % con k-DPP) miden el pipeline completo junto a FlintStone-4B-Reasoning, no el adaptador de forma aislada.
- Licencia Apache-2.0: permite uso comercial, pero se heredan las condiciones del backbone Qwen3.5-4B, que deben verificarse por separado.
- La ficha menciona "etiquetas think" para el razonamiento estenográfico del adaptador hermano Reasoning; conviene no confundir la salida del blueprint con la cadena de pensamiento final.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de terceros.
- No se especifican requisitos de VRAM ni longitud de contexto; conviene medir el coste real en el entorno de producción antes de desplegar.
- Uso de decodificación estocástica o k-DPP requiere gestionar varios planes por consulta, lo que multiplica las llamadas al solucionador descendiente.

## Enlaces

- Modelo: https://huggingface.co/essobi/FlintStone-4B-Instruct
- Colección FlintStone (5 LoRA + corpus): https://huggingface.co/collections/essobi/flintstone-5-lora-synthetic-pre-training-data-forge-6b30812b3195a1105bd601c2
- Adaptador hermano FlintStone-4B-Query: https://huggingface.co/essobi/FlintStone-4B-Query
- Adaptador hermano FlintStone-4B-Reasoning: https://huggingface.co/essobi/FlintStone-4B-Reasoning
- Adaptador hermano FlintStone-4B-Answer: https://huggingface.co/essobi/FlintStone-4B-Answer
- Adaptador hermano FlintStone-4B-Verdict: https://huggingface.co/essobi/FlintStone-4B-Verdict
- Repositorio GitHub (CLI y pipeline): https://github.com/data2json/FlintStone
- Corpus de muestra generado (CC-BY-4.0): https://huggingface.co/datasets/essobi/FlintStone-Sample-Corpus
- Artículo de anuncio (logprobs.top): https://logprobs.top/2026/12/introducing-flintstone-4b-synthetic-pretraining-forge/
- Paper arXiv: 2609.37891 (referenciado en las etiquetas del repositorio)
