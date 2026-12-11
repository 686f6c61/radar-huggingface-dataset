# BurnyCoder/dsft-D01-mdlm-qwen-chem

## Resumen

D01-mdlm-qwen-chem es un modelo de lenguaje de difusión discreta enmascarada (masked diffusion language model, MDLM) de tipo bidireccional, desarrollado por BurnyCoder como parte de su línea de investigación en Diffusion-Corrected Supervised Finetuning (D-SFT). Se inicializa desde el transformer denso Qwen/Qwen2.5-0.5B y se entrena con el objetivo de verosimilitud ELBO de tiempo continuo 1/t, implementado mediante la clase `A2DQwen2LMHeadModel` de la librería `dllm`. No es un modelo generativo pensado para uso directo en producción, sino un componente experimental (meta-modelo) dentro de un pipeline de corrección por difusión de datos de entrenamiento.

El modelo se entrena exclusivamente sobre rollouts de salida del modelo congelado Qwen/Qwen2.5-1.5B-Instruct, depurados para evitar contaminación con el conjunto de test. El conjunto de datos contiene 5.113 trazas de entrenamiento (2.070.381 tokens de respuesta) y 273 de validación, con un split disjunto por prompt. La relevancia actual es metodológica: explora si un modelo de difusión discreta puede aprender la distribución de salidas de un modelo mayor y servir como corrector en SFT, una alternativa poco explorada frente a los enfoques autorregresivos convencionales.

Con 494 millones de parámetros y una ventana de entrenamiento de 1.536 tokens, el modelo entra en cualquier GPU de consumo. Su licencia Apache 2.0 y el hecho de partir de Qwen2.5-0.5B facilitan la reproducibilidad, aunque el autor documenta un hallazgo preliminar negativo en el diagnóstico de edición (SDEdit) que conviene tener en cuenta antes de reutilizarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional con cabeza de difusión discreta enmascarada (MDLM, `A2DQwen2LMHeadModel` de `dllm`), inicializado desde Qwen2.5-0.5B |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.536 tokens (longitud máxima de entrenamiento; no se documenta contexto de inferencia mayor) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16/safetensors) |
| Idiomas soportados | no disponible (heredados presumiblemente de Qwen2.5, sin confirmación en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer denso autorregresivo, y se reconvierte a un modelo de difusión discreta enmascarada mediante la clase `A2DQwen2LMHeadModel` de la librería `dllm` de ZHZisZZ. La atención pasa a ser bidireccional y la generación se formula como un proceso de desenmascaramiento iterativo sobre tokens discretos, con `right_shift_logits=True` y una máscara de atención real 1/0. El objetivo de entrenamiento es el ELBO de tiempo continuo 1/t de MDLM, con muestreo antitetico estratificado de pasos temporales (kuleshov-group/mdlm).

El entrenamiento se realiza a parámetros completos en bf16 con `paged_adamw_8bit`, learning rate 5e-5, schedule coseno, batch efectivo de 32, longitud máxima de 1.536 y 3 épocas (480 pasos de optimizador). Los datos provienen de dos conjuntos de rollouts del modelo congelado Qwen2.5-1.5B-Instruct: `R01a-qwen-chem` (3.586 trazas, 1.806.925 tokens de respuesta) y `R01b-qwen-open` (1.800 trazas, 372.349 tokens), con 0% de solapamiento con el conjunto de test. La convergencia es monótona: la perplejidad de validación baja de 16,19 (paso 100) a 9,38 (paso 480), con `eval_loss=2,3174` y sin sobreajuste aparente (`train_nll=2,228`). El pico de VRAM durante el entrenamiento fue de 3,02 GB y el tiempo total de 2.581,8 segundos.

## Capacidades

- Generación de texto mediante desenmascaramiento iterativo (no autorregresivo), con control del número de pasos y de la temperatura.
- Razonamiento y respuesta a prompts del dominio químico y abierto, heredados de los rollouts de Qwen2.5-1.5B-Instruct usados como datos de entrenamiento.
- Edición controlada de secuencias mediante SDEdit discreto (enmascarado parcial y reconstrucción).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no confirmadas en la model card; dependen del modelo base y de la composición de los rollouts.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en modelos de difusión discreta: sirve como referencia reproducible para estudiar MDLM sobre un backbone Qwen2.5 pequeño, con hiperparámetros y curvas de convergencia documentados.
- Corrección por difusión en pipelines de SFT (D-SFT): el modelo actúa como meta-modelo que aprende la distribución de salidas de un modelo mayor y puede usarse para proponer ediciones sobre respuestas candidatas antes de incorporarlas al conjunto de entrenamiento.
- Estudio de edición controlada de texto (SDEdit): permite experimentar con enmascarado parcial y reconstrucción para medir preservación de respuestas exactas y desplazamiento de log-probabilidad.
- Reproducción de experimentos académicos: el repo incluye el JSON de resultados (`results/diff_D01-mdlm-qwen-chem.json`) y enlaces al dashboard interactivo, lo que facilita replicar el entrenamiento en una sola GPU de consumo.
- Prototipado de generación bidireccional en dominios acotados (química, preguntas abiertas) sobre hardware modesto, dado su tamaño de 0,5B.
- Base para ablaciones metodológicas: comparar estrategias de enmascarado (i.i.d. por token, spans contiguos, bloques) y variantes como ReMDM con el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas de entrenamiento y un diagnóstico preliminar de edición:

| Metrica | Valor |
|---|---|
| Perplejidad de validación (paso 480) | 9,38 |
| NLL de validación | 2,238 |
| NLL de entrenamiento | 2,228 |
| Loss de evaluación | 2,3174 |
| Preservación de respuestas exactas (SDEdit, 32 ejemplos, t0=0,30) | 87,5% (93,8% en el modelo bruto) |
| Edición media (enmascarado uniforme) | 9,3% |
| Edición media (enmascarado por sorpresa) | 21,1% |
| Desplazamiento de log-probabilidad (uniforme / sorpresa) | -0,449 / -0,658 |
| Pico de VRAM en entrenamiento | 3,02 GB |
| Tiempo de entrenamiento | 2.581,8 s |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en bf16/fp16 para los 494M de parámetros; menos de 1 GB en cuantización de 8 bits (no se publican pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. El entrenamiento completo cupo en 3,02 GB de pico.
- Cabe holgadamente en GPU de consumo (GTX 1650 4 GB en adelante, RTX 20xx/30xx/40xx).
- Opciones de despliegue: al ser un modelo de difusión con arquitectura personalizada (`A2DQwen2LMHeadModel`), requiere la librería `dllm` y código propio; no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin conversión y adaptación del bucle de desenmascaramiento.
- Latencia y throughput: no disponibles. La generación requiere N pasos de desenmascaramiento (el diagnóstico usó 32 pasos), por lo que la latencia es proporcional al número de pasos y superior a la de un modelo autorregresivo equivalente en tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D01-mdlm-qwen-chem | 494M | 1.536 | Difusión discreta enmascarada (MDLM) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 494M | 32.768 | Transformer autorregresivo denso | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (fuente de rollouts) | 1.540M | 32.768 | Transformer autorregresivo denso | Apache 2.0 | Hugging Face |
| LLaDA-8B / MDLM de referencia | variable | variable | Difusión discreta enmascarada | variable | Hugging Face / GitHub |

La comparación directa con benchmarks no es posible porque el autor no publica evaluaciones estándar. Frente a su base Qwen2.5-0.5B, D01 sacrifica contexto (1.536 frente a 32.768) y generación autorregresiva a cambio de un paradigma de difusión bidireccional orientado a edición y corrección.

## Limitaciones y advertencias

- El propio autor documenta un hallazgo preliminar negativo: en el diagnóstico SDEdit, D01 produce un desplazamiento negativo de log-probabilidad (-0,449 uniforme, -0,658 por sorpresa) y artefactos como empalmes en fronteras de subpalabra ("   preting") y tokens duplicados ("need need", "on on").
- No es un modelo listo para producción: es un componente experimental de un pipeline de investigación (D-SFT) y requiere código e infraestructura específicos.
- Contexto limitado a 1.536 tokens, muy inferior al de su modelo base.
- Idiomas soportados no documentados; el rendimiento fuera del inglés y del dominio químico es incierto.
- Riesgo de alucinación y de degradación de la respuesta original al aplicar edición por difusión, tal como muestran los artefactos reportados.
- Sesgos heredados de Qwen2.5-1.5B-Instruct a través de los rollouts de entrenamiento; no se documenta ninguna mitigación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación fuera del dominio de entrenamiento desaconseja su uso en entornos productivos sin evaluación previa.
- No se publican pesos cuantizados ni pipelines de inferencia estándar (vLLM, llama.cpp), lo que limita el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/dsft-D01-mdlm-qwen-chem
- Repositorio GitHub del proyecto D-SFT: https://github.com/BurnyCoder/diffusion-corrected-supervised-finetuning
- Dashboard interactivo: https://burnycoder.github.io/diffusion-corrected-supervised-finetuning/
- Colección de Hugging Face (D-SFT): https://huggingface.co/collections/BurnyCoder/diffusion-corrected-supervised-finetuning-d-sft-6b1b1371b071574f0cba8752
- Librería `dllm` (ZHZisZZ): https://github.com/ZHZisZZ/dllm
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo fuente de rollouts Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
