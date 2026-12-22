# Huggyb/slm-125m-grid

## Resumen

SLM 125M post-training grid (seeds 2 and 3) es un conjunto de checkpoints de investigación publicados por el usuario Huggyb en Hugging Face, que documenta experimentos de post-entrenamiento sobre un modelo de lenguaje de 125 millones de parámetros entrenado desde cero con arquitectura estilo LLaMA. El objetivo del trabajo es responder a una pregunta concreta: si el post-entrenamiento enseña a un modelo pequeño una habilidad real o únicamente un formato de respuesta. Para ello se evalúan dos tareas con ítems de test nunca vistos durante el entrenamiento: sumas de dos dígitos y conteo de letras en palabras.

El repositorio contiene los checkpoints de las semillas 2 y 3 (la semilla 1 está en `slm-125m-experiments`), todos derivados del modelo base `slm-125m-dpo`. Se comparan métodos de SFT (respuesta directa, cadena de pensamiento con etiquetas think, llamada a calculadora) y GRPO (con recompensa de respuesta o de proceso) sobre un modelo de 125M y otro de 250M. El modelo es relevante como caso de estudio reproducible de razonamiento en modelos pequeños, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo LLaMA (GPT con RoPE, atención y bloques propios del proyecto) |
| Parametros totales | 125M (existen resultados comparativos para 250M en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en fp32/bf16, sin versiones cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch `.pt` (dict con `model` y `config`), no compatibles con `transformers`; tokenizador BPE de 32k en el repo de GitHub |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estilo LLaMA, implementada desde cero en el repositorio `slm-from-scratch` (módulos `model.py`, `attention.py`, `block.py`, `rope.py`). El preentrenamiento se realizó sobre `HuggingFaceFW/fineweb-edu`, seguido de DPO con `HuggingFaceH4/ultrafeedback_binarized` y SFT con `HuggingFaceTB/smol-smoltalk` y el dataset propio `Huggyb/slm-posttrain-data`. El número exacto de tokens de entrenamiento no está disponible en la información proporcionada.

La innovación metodológica está en el grid de post-entrenamiento: se comparan SFT directo, SFT con cadena de pensamiento (etiquetas think con pasos dígito a dígito y acarreos), SFT con llamada a herramienta (`<tool>calc(a+b)</tool>`) y GRPO implementado desde cero (muestreo por grupos, ventajas, pérdida de política recortada y KL contra una referencia congelada). El GRPO se aplica con recompensa de respuesta final o de proceso completo. Cada test muestrea 16 respuestas por ítem con temperatura 0,7 y top-k 50, y se reporta media ± desviación estándar sobre 3 semillas.

## Capacidades

- Generación de texto en inglés con formato de chat ChatML (tokens especiales `<|endoftext|>`, `<|im_start|>`, `<|im_end|>`).
- Razonamiento con cadena de pensamiento mediante etiquetas think, con trazas paso a paso para sumas y conteo de letras.
- Uso de herramientas (tool calling) en el formato específico `<tool>calc(a+b)</tool>`, con el resultado insertado por el bucle de evaluación.
- Razonamiento multi-paso acotado a las tareas entrenadas (sumas de dos dígitos y conteo de letras).
- Capacidad multilingüe limitada al inglés.
- No se reportan capacidades de visión, audio ni modo de pensamiento general fuera de las tareas del grid.

## Casos de uso

- Investigación reproducible en razonamiento de modelos pequeños: el grid permite replicar experimentos de SFT y GRPO sobre un modelo de 125M con un único comando (`train_all.py`) y comparar semillas para medir la varianza del post-entrenamiento.
- Estudio de cadenas de pensamiento en modelos compactos: los checkpoints `cot_grpo` alcanzan un 93,3 % en sumas de dos dígitos no vistas, lo que sirve para analizar cuándo el formato de traza enseña la habilidad frente a cuándo solo la imita.
- Evaluación de recompensas en RL: el repositorio incluye resultados que comparan recompensa de respuesta frente a recompensa de proceso en conteo de letras, útil para diseñar pipelines de GRPO en modelos pequeños.
- Análisis de tool calling en modelos de 125M: el checkpoint de calculadora con GRPO logra un 99,7 % en sumas no vistas, un caso de estudio de cómo una herramienta externa compensa la capacidad aritmética limitada del modelo.
- Docencia y formación en post-entrenamiento: el código propio de GRPO (muestreo por grupos, ventajas, KL) y los logs completos de cada etapa sirven como material didáctico para entender el pipeline SFT → DPO → GRPO.
- Reproducción de experimentos de escalado 125M frente a 250M: los resultados publicados permiten comparar cómo cambia el efecto del SFT directo con 10 épocas (6,0 % a 125M frente a 93,5 % a 250M) y extraer conclusiones sobre escalado de razonamiento.

## Benchmarks y rendimiento

Resultados de la model card (media ± desviación estándar sobre 3 semillas; sumas de dos dígitos no vistas, % correctas):

| Metodo | 125M | 250M |
|---|---|---|
| Direct SFT | 6,0 ± 0,2 | 8,6 ± 0,3 |
| Direct SFT + GRPO | 6,8 ± 1,0 | 9,2 ± 0,4 |
| Direct SFT, 10 epochs | 27,1 ± 5,9 | 93,5 ± 0,4 |
| CoT SFT | 85,3 ± 0,6 | 96,3 ± 0,3 |
| CoT SFT + GRPO | 93,3 ± 0,7 | 97,9 ± 0,4 |
| Calculator SFT + GRPO | 99,7 ± 0,0 | 100,0 ± 0,0 |
| Combined model (SFT + GRPO) | 94,6 ± 0,5 (2 semillas) | 98,5 ± 0,3 |
| Plain GRPO on 1-digit sums, tested on 2-digit | 1,4 ± 0,1 (2 semillas) | 1,8 ± 0,1 |

Conteo de letras, % totalmente correctas (vistas / solo deletreadas en entrenamiento):

| Metodo | 125M | 250M |
|---|---|---|
| Counting trace, no spelling stage | 0,0 / - | 0,0 / - |
| Spelling SFT, then counting | 51,8 / 19,1 | 80,2 / 42,6 |
| + spelling replay | 68,5 / 30,3 | 86,5 / 48,8 |
| + spell-first trace | 90,8 / 56,7 | 96,7 / 68,0 |
| + GRPO, process reward | 93,7 / 58,0 | 97,2 / 67,4 |
| + GRPO, answer reward | 90,5 / 55,9 | 96,0 / 66,8 |

Las palabras nunca deletreadas en entrenamiento se quedan cerca del 0 % de acierto total en ambos tamaños. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint `.pt` ocupa unos 571 MB, por lo que el modelo cabe holgadamente en cualquier GPU con 2 GB o más de VRAM en precisión completa.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) o profesional (A100, H100) es sobrada; el modelo es de 125M de parámetros.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual y también en CPU para inferencia puntual.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI; la carga se hace con el código propio del repositorio `slm-from-scratch` (`GPT(**ckpt["config"])` y `load_state_dict`) y el script `post-training/01_SFT/chat.py` para conversar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLM 125M grid (este) | 125M | no disponible | 93,3 % en sumas CoT+GRPO (no vistas) | Apache 2.0 | Checkpoints `.pt` en HF, código en GitHub |
| SLM 250M (mismo grid) | 250M | no disponible | 97,9 % en sumas CoT+GRPO (no vistas) | Apache 2.0 | Mismo repositorio y grid |
| slm-125m-dpo (base) | 125M | no disponible | Punto de partida del grid; sin resultados propios publicados | Apache 2.0 | HF (`Huggyb/slm-125m-dpo`) |
| slm-125m-experiments (semilla 1) | 125M | no disponible | Mismo grid, semilla 1 | Apache 2.0 | HF (`Huggyb/slm-125m-experiments`) |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints son archivos PyTorch serializados con pickle (`weights_only=False`); solo deben cargarse desde fuentes de confianza.
- No son modelos compatibles con `transformers`: requieren clonar el repositorio `slm-from-scratch` y usar su código y su tokenizador BPE de 32k.
- El modelo solo soporta inglés.
- Las capacidades están acotadas a las tareas del grid (sumas de dos dígitos, conteo de letras, chat básico); no hay evidencia de rendimiento en tareas generales.
- En conteo de letras, las palabras nunca deletreadas en entrenamiento se quedan cerca del 0 % de acierto total: el modelo no generaliza a vocabulario fuera de lo visto.
- Con recompensa de respuesta en GRPO aparecen respuestas "afortunadas" (conteo correcto con deletreo incorrecto); la recompensa de proceso evita ese efecto.
- El SFT directo con 10 épocas a 125M empeora la calidad de chat a cambio de mejorar la aritmética.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad en producción.
- El número de descargas y likes es 0 en el momento de la consulta; el proyecto está en fase de paper en preparación.

## Enlaces

- Hugging Face: https://huggingface.co/Huggyb/slm-125m-grid
- Modelo base: https://huggingface.co/Huggyb/slm-125m-dpo
- Semilla 1: https://huggingface.co/Huggyb/slm-125m-experiments
- Repositorio GitHub: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de post-entrenamiento: https://huggingface.co/datasets/Huggyb/slm-posttrain-data
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
