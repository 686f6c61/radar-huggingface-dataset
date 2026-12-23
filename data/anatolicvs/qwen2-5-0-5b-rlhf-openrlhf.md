# anatolicvs/qwen2.5-0.5b-rlhf-openrlhf

## Resumen
`anatolicvs/qwen2.5-0.5b-rlhf-openrlhf` es un ajuste fino por RLHF de `Qwen/Qwen2.5-0.5B-Instruct` realizado por el usuario anatolicvs. El proceso completo es reproducible y público: se entrenó primero un modelo de recompensa Bradley-Terry sobre preferencias de UltraFeedback y después se optimizó la política contra él con el algoritmo REINFORCE++ dentro de OpenRLHF 0.12.0. Es, por tanto, el eslabón final de una cadena RLHF mínima y completa (pares de preferencia, modelo de recompensa, política mejorada).

El modelo tiene 494 millones de parámetros (0.5B) y hereda la arquitectura, tokenizador, plantilla de chat y ajustes de generación de Qwen2.5-0.5B-Instruct. Su propósito no es servir como asistente de producción, sino como material didáctico para estudiar el pipeline RLHF y comparar algoritmos (DPO, PPO y dos variantes de REINFORCE++). La evaluación se hizo sobre 1.629 preguntas de chat en inglés del split de test de UltraFeedback, con dos jueces externos que no participaron en el entrenamiento.

Es relevante ahora porque demuestra un flujo RLHF completo en hardware modesto (4 x NVIDIA H200 NVL durante 40 minutos) y publica todos los artefactos: modelo de recompensa, código de entrenamiento, notebook de Colab y una comparativa entre algoritmos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), heredada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 494 millones de parámetros. No se ha modificado la arquitectura; el ajuste es únicamente de pesos mediante RLHF. El tokenizador, la plantilla de chat y los ajustes de generación son los del modelo base.

El entrenamiento consta de dos fases. Primero se entrenó un modelo de recompensa Bradley-Terry sobre preferencias de `HuggingFaceH4/ultrafeedback_binarized` (etiquetas derivadas de valoraciones de GPT-4, Cui et al., arXiv 2310.01377). Después se optimizó la política con REINFORCE++ (arXiv 2501.03262) en OpenRLHF 0.12.0, con la divergencia KL respecto al modelo base incluida en la recompensa (estimador k1, coeficiente 0.01). Se usaron 8.192 prompts de UltraFeedback, 2 épocas y 256 respuestas por paso, lo que supone 64 pasos de entrenamiento. El cómputo fue de 4 x NVIDIA H200 NVL durante 40 minutos (trabajo Slurm 26185862). Durante el entrenamiento, vLLM truncaba las respuestas a 512 tokens nuevos y el modelo de recompensa puntuaba la respuesta truncada. La regla de selección se fijó antes de la evaluación: se publica la política con mejor win rate bajo el juez 1.

## Capacidades
- Generación de texto conversacional en inglés, heredada de Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a preguntas de chat general, con respuestas más cortas que el modelo base (231 tokens de media frente a 291).
- Menor tendencia a agotar el límite de 512 tokens nuevos: 5,9 % de respuestas truncadas frente al 31,4 % del modelo base.
- No se ha evaluado ni documentado soporte de tool calling, function calling, agentes o razonamiento multi-paso en la informacion proporcionada.
- No se ha evaluado ni documentado capacidad multilingüe más allá del inglés.
- No se ha evaluado ni documentado capacidad de código, matemáticas, visión ni audio.

## Casos de uso
- Estudio del pipeline RLHF: el modelo sirve como ejemplo completo y reproducible (pares de preferencia, modelo de recompensa, política) para cursos, talleres o investigación metodológica sobre RLHF.
- Comparación de algoritmos de optimización de políticas: junto con las otras cuatro políticas entrenadas en la lección (DPO, PPO y dos variantes de REINFORCE++), permite comparar win rate, longitud de respuesta y KL bajo un protocolo de evaluación común.
- Investigación sobre reward hacking: al disponer del modelo de recompensa y de dos jueces externos, se puede analizar en qué medida la política optimiza la recompensa frente a la preferencia real.
- Experimentos de bajo coste en GPU consumer: con 0.5B parámetros, permite ejecutar y modificar el pipeline RLHF en hardware accesible antes de escalar a modelos mayores.
- Evaluación de modelos de recompensa: el modelo de recompensa asociado (`anatolicvs/qwen2.5-0.5b-rm-openrlhf`) y este modelo permiten validar metodologías de evaluación con jueces automáticos.
- Demostración educativa en notebooks: la lección incluye un notebook de Colab que ejecuta el flujo completo y permite reproducir el entrenamiento y la evaluación.

## Benchmarks y rendimiento

Evaluación sobre 1.629 prompts de test de UltraFeedback, con 2 respuestas muestreadas por prompt (temperatura 1.0, top-p 1.0, máximo 512 tokens nuevos). Intervalos de confianza al 95 % por bootstrap agrupado sobre prompts; los empates cuentan 0.5.

| Medida | Este modelo | Modelo base |
|---|---:|---:|
| Win rate frente al base, juez 1 (Skywork-Reward-V2-Qwen3-1.7B) | 0.652 (0.635 a 0.668) | — |
| Win rate, juez 2 (OpenAssistant DeBERTa-v3-large-v2) | 0.707 (0.692 a 0.722) | — |
| Win rate, modelo de recompensa propio | 0.833 (0.820 a 0.846) | — |
| Win rate, juez 1, solo respuestas de longitud similar (1.255 de 3.258 pares) | 0.645 (0.619 a 0.669) | — |
| Longitud media de respuesta (tokens) | 231 | 291 |
| Respuestas truncadas a 512 tokens | 5,9 % | 31,4 % |
| KL respecto al modelo base (nats por respuesta) | 16,1 (15,6 a 16,7) | 0 |

Los dos jueces externos prefieren este modelo al base, con mayor margen en el juez 2. Las respuestas son más cortas y se truncan mucho menos. En respuestas de longitud similar el win rate se mantiene en 0.645, por lo que la longitud no explica por sí sola la preferencia. El modelo de recompensa propio otorga el win rate más alto, algo esperable porque la política se optimizó contra él; los dos jueces externos son la medida más imparcial. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB en fp16/bf16 (494M parámetros) y menos de 1 GB en cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, RTX 3060 o superior); también funciona en CPU.
- Cabe en GPU consumer sin problema dado su tamaño de 0.5B.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles; el tamaño reducido permite también llama.cpp u Ollama con conversión previa a GGUF, aunque no está documentado en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: 4 x NVIDIA H200 NVL durante 40 minutos para la fase RLHF completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/qwen2.5-0.5b-rlhf-openrlhf` | 494M | No disponible | Win rate 0.652 frente al base (juez 1) | Apache-2.0 | Hugging Face y Kaggle |
| `Qwen/Qwen2.5-0.5B-Instruct` (modelo base) | 494M | No disponible | Referencia de la comparativa | Apache-2.0 | Hugging Face |
| `anatolicvs/qwen2.5-0.5b-rm-openrlhf` | 494M | No disponible | Modelo de recompensa, no política | Apache-2.0 | Hugging Face |
| Otras políticas de la lección (DPO, PPO, REINFORCE++ x2) | 494M | No disponible | Comparadas bajo el mismo protocolo en la lección | Apache-2.0 | Repositorio de la lección |

No se dispone de datos comparativos frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Los modelos de recompensa cometen errores y la política puede aprender a complacerlos (reward hacking); dos modelos de recompensa independientes juzgaron las respuestas y ninguna persona las valoró.
- La evaluación cubre 1.629 preguntas de chat en inglés; no se probaron código, matemáticas ni seguridad.
- Durante el entrenamiento, vLLM truncaba las respuestas a 512 tokens nuevos y el modelo de recompensa puntuaba la respuesta truncada.
- Como su modelo base, puede afirmar hechos falsos; no se probó la exactitud factual.
- Modelo pensado para estudiar el pipeline RLHF, no como asistente de producción.
- Solo se documenta inglés como idioma soportado.
- La licencia Apache-2.0 permite uso comercial, pero las etiquetas de preferencia de UltraFeedback provienen de valoraciones de GPT-4, lo que conviene revisar según el caso de uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rlhf-openrlhf
- Modelo de recompensa: https://huggingface.co/anatolicvs/qwen2.5-0.5b-rm-openrlhf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Lección y código: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/openrlhf
- Notebook de Colab: https://colab.research.google.com/github/anatolicvs/intelligentmachinevision/blob/main/reinforcement_learning/openrlhf/kaggle/qwen_rlhf_openrlhf.ipynb
- Mismos archivos en Kaggle: https://www.kaggle.com/models/aytacozkan/qwen2-5-0-5b-rlhf-openrlhf
- Paper de REINFORCE++: https://arxiv.org/abs/2501.03262
- Paper de OpenRLHF: https://arxiv.org/abs/2405.11143
- Paper de UltraFeedback: https://arxiv.org/abs/2310.01377
- Paper de Skywork-Reward-V2: https://arxiv.org/abs/2507.01352
- Paper de InstructGPT (RLHF): https://arxiv.org/abs/2203.02155
- Juez 1: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Juez 2: https://huggingface.co/OpenAssistant/reward-model-deberta-v3-large-v2
