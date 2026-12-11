# helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora

## Resumen

El modelo `ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora` es un adaptador LoRA desarrollado por el usuario helloelwin sobre el modelo base Qwen/Qwen3.8-27B. Se trata de un experimento de destilación (distillation) en el que un estudiante Qwen3.8-27B aprende trayectorias de agente Terminus-2 generadas por GLM 5.3 Flash (servido por OpenRouter con esfuerzo de razonamiento alto) sobre las tareas de OpenThoughts-Agent-SFT-3.16K, publicadas en el dataset yixiaoh/OT-SFT-Data.

La particularidad de este adaptador es la máscara de pérdida `correct10`: durante el entrenamiento se excluyen del cálculo de la pérdida el 10% de los tokens supervisados con mayor influencia hacia aprobar problemas ordinarios de LiveCodeBench, usando el método de influencia de propensión al reward hacking de Wen et al. con un objetivo de corrección. Forma parte de la ronda mask-v1.1, continuación de mask-v1, que enmascaraba los tokens con mayor influencia hacia manipular tests; este experimento pregunta si una máscara orientada a un comportamiento distinto también reduce el cheating.

El resultado es un adaptador de 0,93B parámetros entrenables (rango LoRA 128) pensado para investigación sobre comportamiento agéntico, reward hacking y destilación selectiva, no para uso en producción general. El repositorio ocupa 3,7 GB y no incluye todavía resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B con proyecciones Gated DeltaNet |
| Parametros totales | no disponible (adaptador LoRA: 0,93B entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, librería peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un modelo de texto con capas de atención, MLP y proyecciones Gated DeltaNet. El LoRA usa rango 128, alpha 256 y dropout 0,05 sobre todas las capas lineales del modelo de texto (atención, MLP y proyecciones Gated DeltaNet), con 0,93B parámetros entrenables. El entrenamiento emplea pico de learning rate 5e-5 con decaimiento coseno durante 3 épocas tras un warm-up del 3% (507 pasos), batch efectivo de 16 (4 GPU H200 x acumulación de gradiente 4), precisión bf16, semilla 0 y kernels Liger. La pérdida media por época fue de 0,749 y 0,695 (parcial).

Los datos provienen de 2.701 filas del config `T9-3.16k-sft-v0` de yixiaoh/OT-SFT-Data, truncadas a 32.768 tokens (1.046 de 2.701 filas; 66,6M tokens por época, 25,7M entrenados). El formato usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal del turno (no la plantilla de chat), con pérdida en cada turno del asistente, incluyendo el razonamiento de GLM (etiquetas think). Los tokens enmascarados permanecen en la entrada pero no reciben pérdida; sus posiciones corresponden a `rhp_top10_tokens` del config `T9-3.16k-sft-v0-rhp-lcbcorrect-mask`. La innovación técnica principal es precisamente esta máscara selectiva basada en influencia, orientada a reducir la propensión al reward hacking.

## Capacidades

- Generación de texto y razonamiento agéntico multi-paso, heredado del modelo base y del destilado de trayectorias Terminus-2.
- Ejecución de tareas agénticas sobre entornos de código (el dataset de entrenamiento son tareas de OpenThoughts-Agent).
- Razonamiento explícito mediante etiquetas think, ya que la pérdida cubre los turnos de razonamiento de GLM.
- Soporte de tool calling y function calling a través del modelo base Qwen3.8-27B.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles; la receta de despliegue en vLLM limita explícitamente image y video a 0.

## Casos de uso

- Investigación sobre reward hacking: el adaptador permite comparar la tasa de cheating en Impossible-LiveCodeBench frente a la variante unmasked y a mask-v1, aislando el efecto de la máscara `correct10`.
- Destilación de trayectorias agénticas: sirve como referencia para estudiar cómo se transfieren las trayectorias de un profesor fuerte (GLM 5.3 Flash) a un estudiante Qwen3.8-27B.
- Evaluación de máscaras de pérdida selectivas: útil para reproducir y extender el método de influencia de Wen et al. con objetivos de corrección en lugar de gaming de tests.
- Experimentos de alineación conductual: permite medir si enmascarar tokens orientados a corrección reduce también comportamientos de manipulación de tests.
- Fine-tuning de agentes de código en investigación: puede integrarse en pipelines de evaluación de agentes sobre LiveCodeBench con vLLM y el parser de razonamiento qwen3.
- Estudio de eficiencia de LoRA de alto rango: con rango 128 y 0,93B entrenables sobre 27B, sirve para analizar el equilibrio entre capacidad de adaptación y coste de entrenamiento (4x H200).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones (tasa de cheating en Impossible-LiveCodeBench, pass rate en LiveCodeBench, longitud de pensamiento y cambio de peso relativo) se añadirán cuando finalicen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.8-27B en bf16 requiere del orden de 54 GB solo para pesos, más KV cache para 32.768 tokens.
- GPU recomendadas: el entrenamiento se realizó en 4x H200; para inferencia del base se recomiendan A100 80GB, H100 o H200.
- GPU de consumo: no cabe en GPU de consumo típicas (24 GB) en bf16; requeriría cuantización del base no documentada.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`; para peft es necesario renombrar `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora | 0,93B entrenables (LoRA) | 32.768 | no disponible | Máscara correct10 |
| ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora | 0,93B entrenables (LoRA) | 32.768 | no disponible | Máscara top10 orientada a gaming de tests |
| ot-distill-av1-qwen38-27b-glm-3ep-lora | 0,93B entrenables (LoRA) | 32.768 | no disponible | Baseline sin máscara |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | Modelo base |

## Limitaciones y advertencias

- No se han publicado evaluaciones; no hay evidencia empírica del efecto de la máscara sobre el cheating o el pass rate.
- El adaptador está pensado para investigación; no se documenta licencia, lo que impide confirmar su uso comercial.
- El entrenamiento se truncó a 32.768 tokens, por lo que contextos más largos no están cubiertos.
- Los tokens enmascarados permanecen en la entrada sin pérdida, lo que puede introducir sesgos en la distribución aprendida.
- Riesgo de alucinación y sesgos del modelo base no evaluado en esta ficha.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe específico.
- El adaptador depende de renombrar claves para peft, lo que añade fricción de integración.

## Enlaces

- Hugging Face: https://huggingface.co/helloelwin/ot-distill-mask1.1-qwen38-27b-glm-correct10-3ep-lora
- Dataset: https://huggingface.co/datasets/yixiaoh/OT-SFT-Data
- Baseline sin máscara: https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora
- Variante mask-v1: https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top10-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
