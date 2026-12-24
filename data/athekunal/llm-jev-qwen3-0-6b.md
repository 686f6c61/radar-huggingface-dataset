# Athekunal/llm-jev-qwen3-0.6b

## Resumen
`Athekunal/llm-jev-qwen3-0.6b` es un fine-tune de Qwen/Qwen3-0.6B publicado por Athekunal que lo convierte en un "Jev decision model": dado un documento, una pregunta y una lista de opciones numeradas, puntúa cada opción recorriendo un trie de candidatos en lugar de generar texto libre. El enfoque sigue el trabajo *LLM-as-Jev* de Li y Wagle (arXiv 2610.02076v3) y forma parte de la línea experimental asociada al paper *UltraBERT-JEV: Encoder models for System One Applications* (arXiv 2611.17867v1). El problema que aborda es el de convertir un modelo generativo pequeño en un clasificador de opciones eficiente, sin muestreo autoregresivo.

El modelo se ha entrenado con LoRA (rango 16, alpha 32) sobre el checkpoint de 0,6B de Qwen3 en 406 pasos, con una pérdida listwise factorizada por árbol (`L_tree`) más anclas KL hacia el modelo base. El repositorio contiene tanto los pesos fusionados en el nivel superior como el adaptador PEFT en `adapter/`. Es relevante para evaluar modelos por razones de eficiencia: el autor reporta un salto en precisión sobre el split *held-out* de los propios datos de entrenamiento (46,7 % a 65,0 %), si bien en benchmarks externos la mejora es marginal (macro de 56,8 % a 56,9 %).

La ventana de contexto efectiva está acotada durante el entrenamiento a 16.384 tokens (se descartan filas más largas). El uso previsto es la puntuación con su trie de candidatos mediante el código del repositorio del autor, no la generación de texto ordinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con adaptador LoRA fusionado; puntuación por trie de candidatos |
| Parametros totales | 0,6B declarados por el autor como tamaño del modelo base Qwen3-0.6B; recuento del repositorio PEFT sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Filas de más de 16.384 tokens descartadas en entrenamiento; longitud nativa del base no indicada en la ficha |
| Tipos de cuantizacion | No disponible (repositorio en safetensors; sin fichas GGUF publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); los datasets de entrenamiento tienen licencias propias |
| Formato de pesos | Safetensors (pesos fusionados en el nivel superior y adaptador PEFT en `adapter/`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder de 0,6B parámetros. El ajuste se realiza con LoRA de rango 16 y alpha 32, con una época, batch 32, learning rate 1e-4 con warmup y decay lineal, durante 406 pasos y semilla 20260922. La pérdida es una pérdida listwise factorizada por árbol (`L_tree`) combinada con anclas KL hacia el modelo base (`L_mass`, `L_out` y `L_pos`), con lambda igual a 1, de modo que se penaliza la deriva respecto a la distribución original del modelo preentrenado.

El conjunto de datos es la mezcla "Reason+Long" con Nimble: 1.000 filas de entrenamiento de cada uno de 13 datasets (CLINC150, MASSIVE, Bitext, ReClor, LogiQA 2.0, CosmosQA, PIQA, alpha-NLI, ProofWriter, ContractNLI, MuSiQue, QuALITY y Nimble). Las opciones se rebarajan en cada ejemplo para evitar sesgos de posición y se eliminan las filas de más de 16.384 tokens. No se documenta uso de RLHF o DPO en la información disponible.

## Capacidades
- Puntuación listwise de opciones: asigna una puntuación a cada opción numerada recorriendo un trie de candidatos y selecciona la de mayor puntuación.
- Clasificación de intenciones y análisis de sentimiento en dominios de diálogo (CLINC150, MASSIVE, Bitext, banking77).
- Razonamiento lógico y de sentido común de opción múltiple (ReClor, LogiQA 2.0, CosmosQA, PIQA, ProofWriter, alpha-NLI).
- Comprensión lectora de contexto largo y preguntas sobre documentos extensos (QuALITY, MuSiQue).
- Razonamiento contractual y cumplimiento normativo (ContractNLI).
- No se documenta soporte de tool calling, agentes, multimodalidad ni modo de razonamiento explícito.
- La generación de texto libre **no** es el uso al que apunta su entrenamiento.

## Casos de uso
- **Enrutamiento de intención en bots de soporte:** con un documento (historial o ficha) y una lista cerrada de intenciones numeradas, el trie devuelve la intención más probable en una sola pasada, evitando la generación autoregresiva y su coste.
- **Clasificación de peticiones bancarias:** el autor reporta una mejora sustancial en banking77 (18,3 a 58,9), lo que lo hace útil como primer eslabón de clasificación de consultas financieras antes de un modelo mayor.
- **Razonamiento jurídico sobre documentos contractuales:** ContractNLI y ReClor forman parte del entrenamiento; se usaría para marcar opciones de implicación o cumplimiento en cláusulas, siempre que la licencia del dataset resultante lo permita.
- **Preguntas de comprensión sobre textos largos:** con muestras de hasta 16.384 tokens, encaja en evaluación de documentos extensos (QuALITY, MuSiQue) puntuando opciones en lugar de generar respuestas.
- **Verificación de coherencia lógica en pipelines de datos:** PIQA y ProofWriter permiten anotar pares premisa-conclusión y filtrar datos sintéticos con un modelo de 0,6B ejecutable en CPU.
- **Investigación comparativa sobre "System One" en modelos pequeños:** sirve como referencia reproducible con semilla, hiperparámetros y pérdida publicados, para medir cuánto puede acercarse un modelo de 0,6B a modelos mayores en tareas de decisión cerrada.
- **Selección de opciones en exámenes sintéticos:** generación automatizada de bancos de preguntas de un solo paso donde se necesita puntuación jerárquica y no texto.

## Benchmarks y rendimiento
Split *held-out* de los datasets de entrenamiento (precisión de la opción con mayor puntuación, adaptador final frente al base):

| Métrica | Base | Este modelo |
|---|---|---|
| accuracy, % | 46,7 | 65,0 |
| log p(gold) | -2,50 | -0,88 |
| root mass on legal tokens | 0,9999 | 0,9987 |

Benchmarks externos, precisión en %, mismo método de puntuación:

| Benchmark | Base | Este modelo |
|---|---|---|
| arc_challenge | 57,2 | 58,0 |
| boolq | 70,8 | 65,2 |
| sciq | 92,5 | 94,2 |
| winogrande | 55,0 | 55,0 |
| mmlu | 43,0 | 44,2 |
| mmlu_pro | 22,6 | 24,9 |
| banking77 | 18,3 | 58,9 |
| jevbench | 61,5 | 60,2 |
| external_macro | 56,8 | 56,9 |

El autor señala que la macro externa no cambia más allá del ruido y que el error estándar de la precisión *held-out* es de aproximadamente 1,4 puntos, con una sola semilla por ejecución.

## Requisitos de hardware
- Inferencia con pesos en fp16/bf16: alrededor de 1,2 GB de VRAM para un modelo de 0,6B, más el coste de construir el trie de candidatos (proporcional al tamaño del prompt, hasta 16.384 tokens).
- Opciones de despliegue: carga con `llm_jev.modeling.modeling.load(...)` del repositorio del autor; compatible con PEFT para aplicar el adaptador sobre Qwen3-0.6B. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni existen fichas GGUF publicadas.
- Cabe en GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños, dado el tamaño.
- Latencia y throughput: no disponibles en la información proporcionada.
- El código de puntuación con trie es propio del repositorio del autor y presenta el cuello de botella real, no la memoria de los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Athekunal/llm-jev-qwen3-0.6b` | 0,6B + LoRA | muestras ≤ 16.384 | held-out 65,0 %; macro externo 56,9 % | Apache 2.0 | HF, 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6B | el nativo de Qwen3 | held-out 46,7 %; macro externo 56,8 % | Apache 2.0 | HF, ampliamente used |
| UltraBERT-JEV (paper) | no disponible | no disponible | no disponible en la ficha | no disponible | referencia en paper arXiv 2611.17867 |
| Otros modelos LoRA de clasificación de 0,5B–1B | no disponible | no disponible | no disponible | varía | no disponible |

La comparación directa más informativa es frente al propio base: la ganancia se concentra en los datasets de entrenamiento y en banking77; en MMLU y MMLU-Pro la mejora es de 1,2 y 2,3 puntos respectivamente, y en boolq empeora 5,6 puntos.

## Limitaciones y advertencias
- La precisión *held-out* se mide sobre los mismos 13 datasets de entrenamiento: **no** es evidencia de generalización fuera de distribución.
- Una sola semilla por ejecución; error estándar de ~1,4 puntos en held-out, lo que hace que varias mejoras sean indistinguibles del ruido.
- La macro externa no mejora (56,8 a 56,9) y boolq retrocede (70,8 a 65,2).
- No debe usarse como generador de texto: el entrenamiento es listwise con trie y la generación libre no es su objetivo.
- Licencias de datos: aunque los pesos son Apache 2.0, varios datasets de entrenamiento son solo de investigación o no comerciales (ReClor, LogiQA 2.0); hay que verificar los términos de cada fuente antes de un uso comercial.
- La arquitectura de referencia es small-language-model (0,6B); en MMLU-Pro el rendimiento es bajo (24,9) y probablemente no apto para razonamiento complejo sin fine-tuning adicional.
- No hay documentación de idiomas soportados, sesgos ni evaluación de alucinación.
- Descargas y likes en el momento de la ficha: 0 y 0; el modelo acaba de publicarse y no tiene validación de la comunidad.
- Repositorio de 1,2 GB frente a un base de 0,6B en bf16 (~1,2 GB): probablemente incluye pesos fusionados y adaptador duplicados, pero el autor no lo detalla.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Athekunal/llm-jev-qwen3-0.6b
- Código: https://github.com/Athe-kunal/llm-as-jev
- Paper UltraBERT-JEV: https://arxiv.org/abs/2611.17867v1
- Paper LLM-as-Jev: https://arxiv.org/abs/2610.02076v3
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
