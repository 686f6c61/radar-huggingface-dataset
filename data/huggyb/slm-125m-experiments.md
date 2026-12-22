# Huggyb/slm-125m-experiments

## Resumen

`Huggyb/slm-125m-experiments` es un repositorio de experimentos de post-entrenamiento sobre un modelo de lenguaje de 125 millones de parámetros entrenado desde cero con arquitectura estilo Llama (transformer decoder-only con RoPE). Lo publica el usuario Huggyb como material de investigación reproducible para estudiar una pregunta concreta: si el post-entrenamiento enseña a un modelo pequeño una habilidad real o solo un formato de respuesta.

El repositorio no contiene un único modelo, sino una colección de checkpoints SFT y GRPO (16 modelos SFT de la semilla 1, más variantes GRPO con recompensa de respuesta y de proceso) orientados a dos tareas con ítems de test nunca vistos: sumas de dos dígitos y conteo de letras en palabras. Todos parten de `Huggyb/slm-125m-dpo` y emplean datos como FineWeb-Edu, Smol-SmolTalk, UltraFeedback Binarized y un dataset propio de post-entrenamiento.

Es relevante porque documenta de forma cuantitativa cómo el chain-of-thought y el uso de herramientas (calculadora) permiten a un modelo de 125M resolver aritmética fuera de distribución, y cómo el formato de la traza condiciona la recuperación de conocimiento ortográfico almacenado. El repositorio ocupa 18,3 GB y los checkpoints son ficheros PyTorch propios, no modelos compatibles con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE), implementación propia |
| Parámetros totales | 125M (variantes de 250M mencionadas en resultados) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoints en fp32/fp16 PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros `.pt` de PyTorch (dict con `model` y `config`), ~571 MB por checkpoint |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estilo Llama con RoPE, implementada desde cero en el repositorio `slm-from-scratch` (módulos `model.py`, `attention.py`, `block.py`, `rope.py`). El tokenizador es un BPE de 32k entrenado sobre FineWeb (`tokenizer/fineweb_32k.json`). El preentrenamiento usa FineWeb-Edu; el post-entrenamiento combina Smol-SmolTalk, UltraFeedback Binarized y el dataset propio `Huggyb/slm-posttrain-data`, con una fase DPO previa (modelo base `Huggyb/slm-125m-dpo`).

Sobre esa base se aplican SFT y GRPO implementado desde cero (muestreo por grupos, ventajas, pérdida de política recortada y KL contra una referencia congelada), con dos tipos de recompensa: de respuesta final y de proceso completo de la traza. Los experimentos cubren respuestas directas, chain-of-thought con etiquetas think y pasos dígito a dígito, llamadas a herramienta tipo `<tool>calc(a+b)</tool>`, y trazas de conteo de letras con y sin etapa de deletreo previo ("spell-first"). Cada ítem de test se evalúa con 16 muestras (temperatura 0,7, top-k 50), distinguiendo "fully correct" (traza y respuesta correctas) de "lucky" (respuesta correcta con traza errónea).

## Capacidades

- Generación de texto en inglés con modo chat tras el post-entrenamiento.
- Razonamiento aritmético mediante chain-of-thought con etiquetas think y pasos dígito a dígito con acarreos.
- Respuestas directas a sumas de dos dígitos (rendimiento limitado a 125M).
- Uso de herramientas: emisión de llamadas `<tool>calc(a+b)</tool>` cuyo resultado inserta el bucle de evaluación.
- Conteo de letras en palabras mediante trazas de conteo carácter a carácter y deletreo previo.
- Aprendizaje por refuerzo con GRPO (recompensa de respuesta y de proceso) sobre los modelos SFT.
- Modelo combinado que integra chat, CoT de sumas, calculadora y conteo con spell-first en un único checkpoint.
- No dispone de visión, audio, tool calling genérico ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación reproducible en post-entrenamiento de modelos pequeños: el repositorio incluye checkpoints, logs, scripts de evaluación y resultados JSON/CSV por evaluación, lo que permite replicar cada experimento y comparar SFT frente a GRPO con tres semillas.
- Estudio de generalización fuera de distribución: los conjuntos de test de sumas de dos dígitos (99 ítems con ambos órdenes excluidos del entrenamiento) y de conteo de letras (palabras vistas, solo deletreadas y nunca vistas) sirven para medir si el modelo aprendió la habilidad o memorizó el formato.
- Evaluación de recompensas en RL: comparar recompensa de respuesta frente a recompensa de proceso permite analizar el fenómeno de respuestas "lucky" (acierto con traza incorrecta), útil para diseñar funciones de recompensa en proyectos de RLHF/GRPO propios.
- Prototipado de uso de herramientas en modelos diminutos: el patrón `<tool>calc(a+b)</tool>` con inserción externa del resultado es un ejemplo mínimo y ejecutable de cómo delegar cómputo exacto a una herramienta desde un LM de 125M.
- Docencia y formación: los checkpoints y scripts permiten ilustrar en clase cómo el chain-of-thought multiplica la precisión aritmética (de ~6% en respuesta directa a ~85-93% con CoT en 125M) con coste computacional reducido.
- Base para experimentos propios: al ser Apache 2.0 y de código abierto, los checkpoints pueden usarse como punto de partida para probar nuevas técnicas de post-entrenamiento en modelos de 125M antes de escalar a tamaños mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (media ± desviación típica sobre 3 semillas), en porcentaje de acierto:

| Sumas de 2 dígitos fuera de entrenamiento, % correcto | 125M | 250M |
|---|---|---|
| Direct SFT | 6,0 ± 0,2 | 8,6 ± 0,3 |
| Direct SFT + GRPO | 6,8 ± 1,0 | 9,2 ± 0,4 |
| Direct SFT, 10 épocas | 27,1 ± 5,9 | 93,5 ± 0,4 |
| CoT SFT | 85,3 ± 0,6 | 96,3 ± 0,3 |
| CoT SFT + GRPO | 93,3 ± 0,7 | 97,9 ± 0,4 |
| Calculadora SFT + GRPO | 99,7 ± 0,0 | 100,0 ± 0,0 |
| Modelo combinado (SFT + GRPO) | 94,6 ± 0,5 (2 semillas) | 98,5 ± 0,3 |
| GRPO plano sobre sumas de 1 dígito, test en 2 dígitos | 1,4 ± 0,1 (2 semillas) | 1,8 ± 0,1 |

| Conteo de letras, % totalmente correcto (vistas / solo deletreadas) | 125M | 250M |
|---|---|---|
| Traza de conteo sin etapa de deletreo | 0,0 / - | 0,0 / - |
| SFT de deletreo y luego conteo | 51,8 / 19,1 | 80,2 / 42,6 |
| + repetición de deletreo (replay) | 68,5 / 30,3 | 86,5 / 48,8 |
| + traza spell-first | 90,8 / 56,7 | 96,7 / 68,0 |
| + GRPO con recompensa de proceso | 93,7 / 58,0 | 97,2 / 67,4 |
| + GRPO con recompensa de respuesta | 90,5 / 55,9 | 96,0 / 66,8 |

Las palabras nunca deletreadas durante el entrenamiento se mantienen cerca del 0% de acierto total en ambos tamaños. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: un checkpoint de 125M en fp32 ocupa aproximadamente 500 MB de pesos (571 MB en disco); en fp16 unos 250 MB. La inferencia con contexto moderado cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM.
- Opciones de despliegue: no es compatible con vLLM, TGI, Ollama ni llama.cpp de forma directa, porque los checkpoints son ficheros `.pt` del código propio del proyecto. La carga se realiza con `torch.load` y la clase `GPT` del repositorio `slm-from-scratch`; para chat se usa el script `post-training` del mismo repositorio.
- Latencia y throughput: no disponibles. Dado el tamaño (125M), se espera inferencia en milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Huggyb/slm-125m-experiments | 125M | No disponible | Apache 2.0 | `.pt` propio, carga manual | Repositorio de experimentos, no un modelo de chat general |
| Huggyb/slm-125m-dpo | 125M | No disponible | No disponible | `.pt` propio | Modelo base del que parten estos experimentos |
| Huggyb/slm-125m-grid | 125M | No disponible | No disponible | `.pt` propio | Semillas 2 y 3 de los mismos experimentos |
| SmolLM-135M (HuggingFaceTB) | 135M | No disponible en esta ficha | Apache 2.0 | `transformers`, GGUF, amplio ecosistema | Alternativa de tamaño comparable con soporte estándar; no comparable en benchmarks aquí por falta de datos |

La comparativa con modelos de propósito general del mismo tamaño no es directa: este repositorio está orientado a investigación de post-entrenamiento en dos tareas concretas, no a uso conversacional general. No se dispone de datos de benchmarks comunes para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de 125M con conocimiento general muy limitado; no es apto como asistente general ni para producción conversacional.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación fuera de las tareas entrenadas (sumas y conteo de letras).
- Las palabras nunca deletreadas en entrenamiento dan ~0% de acierto en conteo: el modelo no generaliza la habilidad de contar letras a vocabulario no visto.
- Los checkpoints son ficheros pickle de PyTorch; la model card advierte explícitamente de cargarlos solo desde fuentes de confianza (`weights_only=False` ejecuta el loader de pickle).
- No hay integración con `transformers`, vLLM, llama.cpp ni Ollama; el despliegue exige clonar el repositorio `slm-from-scratch` y usar su código y tokenizador.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para ello.
- El repositorio contiene múltiples checkpoints experimentales (16 SFT y varias variantes GRPO) sin un modelo "recomendado" único; elegir el adecuado requiere leer los resultados por carpeta.
- Los resultados de la model card corresponden a un paper en preparación; no hay revisión por pares publicada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Huggyb/slm-125m-experiments
- Modelo base DPO: https://huggingface.co/Huggyb/slm-125m-dpo
- Repositorio de semillas 2 y 3: https://huggingface.co/Huggyb/slm-125m-grid
- Repositorio GRPO semilla 1: https://huggingface.co/Huggyb/slm-125m-grpo
- Código de entrenamiento desde cero: https://github.com/SaurabhKumbhar24/slm-from-scratch
- Dataset de post-entrenamiento: https://huggingface.co/datasets/Huggyb/slm-posttrain-data
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback Binarized: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
