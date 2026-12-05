# 96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k

## Resumen

Qwen3-4B-Math-SFT-Arabic-10k es un ajuste fino (fine-tuning) de parámetros completos de Qwen3-4B, el modelo de 4 000 millones de parámetros de Qwen, realizado por el equipo de los investigadores Li, Li, Wu, Danoy y Bouvry (Universidad de Luxemburgo, proyecto Sea-Fill). El modelo fue entrenado exclusivamente con 9 347 soluciones matemáticas de cadena de razonamiento largo (long chain-of-thought) escritas en árabe, traducidas automáticamente desde las trazas en inglés del dataset OpenR1-Math-220k. Se trata de un modelo especializado en razonamiento matemático en árabe.

Su relevancia principal no es comercial sino científica: sirve como modelo de control para el artículo «What Does Post-Training Change in Multilingual Reasoning?» (aceptado en AAAI 2027), que estudia si el entrenamiento multilingüe simultáneo penaliza el rendimiento frente al entrenamiento monolingüe. La arquitectura base es un transformer causal de tipo Qwen3, con 4 411 millones de parámetros (dato real de safetensors), entrenamiento en bfloat16 y un presupuesto de generación de hasta 24 576 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) basado en Qwen3-4B |
| Parámetros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 24.576 tokens (presupuesto de generación usado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | árabe (especializado; mantiene capacidad residual en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de la familia Qwen3, y aplica un ajuste fino de parámetros completos (full-parameter SFT) sobre 9 347 trazas de razonamiento matemático largo en árabe. El objetivo de entrenamiento es la cross-entropía a nivel de token sobre toda la respuesta, razonamiento incluido, lo que enseña al modelo a generar cadenas de pensamiento completas y no solo la solución final. Se configuraron 2 épocas, de las cuales se ha liberado el checkpoint de la época 1.

El entrenamiento utilizó AdamW con tasa de aprendizaje 2e-5, decaimiento coseno hasta 0,1×, warmup ratio 0,01, weight decay 0,1 y recorte de gradiente a 1,0, con batches de 4 trazas y contexto de hasta 24 576 tokens en precisión bfloat16. Se ejecutó sobre 4 GPU A100-40GB en un nodo del superordenador MeluXina (LuxProvide), usando el entrenador SFT del framework verl con FSDP. Los datos proceden del dataset open-r1/OpenR1-Math-220k, traducidos al árabe de forma automática, lo que introduce ruido de traducción en las trazas.

## Capacidades

- Razonamiento matemático en árabe mediante cadenas de pensamiento largo (chain-of-thought), con el razonamiento dentro de etiquetas think en la plantilla de chat de Qwen3.
- Generación de texto conversacional con la plantilla de chat de Qwen3 (thinking mode activado por defecto).
- Capacidad residual de razonamiento matemático en inglés (69,3 % J@1 en la evaluación), aunque inferior al modelo base.
- Generación de soluciones paso a paso para problemas de competición matemática (nivel AIME/AMC).
- Compatibilidad con la librería transformers (versiones 4.x y 5.x) y con endpoints de inferencia de Hugging Face.
- No hay evidencia publicada de soporte de tool calling ni de capacidades de visión o audio.

## Casos de uso

- Investigación en razonamiento multilingüe: es el control monolingüe del estudio AAAI 2027, útil para comparar directamente contra el modelo SFT multilingüe de seis idiomas en los mismos problemas.
- Generación de soluciones matemáticas en árabe: puede resolver problemas de nivel de competición (AMC/AIME) escribiendo el razonamiento visible en árabe (99,8 % de respuestas entregadas en el idioma solicitado).
- Estudio del efecto de la traducción automática en datos de SFT: al estar entrenado con trazas traducidas automáticamente, sirve para medir cómo el ruido de traducción afecta al rendimiento posterior.
- Base para experimentos de destilación monolingüe: su checkpoint de época 1 permite estudiar el comportamiento de modelos entrenados con una sola lengua en comparación con el checkpoint de época 2 (no liberado).
- Evaluación de degradación en inglés tras SFT monolingüe: comparando J@1 en inglés (69,3 %) frente al modelo base (80,4 %), sirve para cuantificar el olvido catastráfico parcial.
- Prototipado educativo en árabe: generación de explicaciones paso a paso de problemas de matemáticas para aplicaciones educativas en árabe, con la cautela de validar las soluciones.

## Benchmarks y rendimiento

Evaluación del propio autor sobre 70 problemas de competición (30 AIME-2026 + 40 AMC-2023) por idioma del dataset Multilingual-Math-Reasoning-Eval, 16 muestras por problema a temperatura 0,7 con presupuesto de 24 576 tokens. La métrica J@1 exige respuesta correcta, razonamiento en el idioma solicitado y terminación de la generación.

| Idioma | Correct | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B base | J@1 SFT multilingüe |
|---|---|---|---|---|---|---|---|
| Inglés | 69,5 % | 100,0 % | 9,1 % | 69,3 % | 90,0 % | 80,4 % | 71,7 % |
| Árabe | 53,2 % | 99,8 % | 34,2 % | 51,0 % | 82,9 % | 0,0 % | 53,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 9 GB en bfloat16 para los pesos (8,8 GB de repo), más overhead de KV cache; con contexto de 24 576 tokens conviene disponer de 16-24 GB de VRAM.
- GPU recomendadas: A100-40GB (hardware usado en entrenamiento), RTX 4090 o RTX 3090 (24 GB) para inferencia con contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en bfloat16; con cuantización (no publicada oficialmente, pero posible vía GGUF/AWQ de terceros) podría caber en GPU de 12 GB.
- Opciones de despliegue: transformers 4.x/5.x (código oficial de la model card), text-generation-inference y endpoints de Hugging Face (el repo está marcado como compatible); no hay soporte oficial documentado para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma(s) | J@1 árabe | J@1 inglés | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Arabic-10k | 4.411 M | Árabe (control) | 51,0 % | 69,3 % | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4.411 M | Seis idiomas | 53,6 % | 71,7 % | Apache 2.0 |
| Qwen3-4B (base) | 4.411 M | Multilingüe | 0,0 % | 80,4 % | Apache 2.0 |

La comparación es la esencia del estudio: el modelo monolingüe en árabe rinde ligeramente por debajo del modelo multilingüe en árabe (51,0 % frente a 53,6 % de J@1), lo que indica que el entrenamiento en seis idiomas a la vez no penaliza frente al entrenamiento en uno solo. Otros controles monolingües del mismo estudio (inglés, chino, español, francés, ruso y un modelo en inglés con 43 000 trazas) están disponibles en el perfil del autor.

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una sola semilla, un solo idioma, solo matemáticas y datos de entrenamiento traducidos automáticamente, por lo que no está pensado para uso en producción.
- Tendencia a caer en bucles de repetición en problemas largos: un 34,2 % de las generaciones en árabe no terminaron dentro del presupuesto de 24 576 tokens.
- Rendimiento degradado en inglés respecto al modelo base (69,3 % frente a 80,4 % de J@1), señal de olvido catastráfico parcial tras el SFT.
- El modelo base Qwen3-4B obtenía 0,0 % de J@1 en árabe, lo que limita cualquier comparación directa de calidad absoluta con modelos entrenados nativamente en árabe.
- Riesgo de alucinación en razonamiento matemático: las soluciones deben verificarse, especialmente en aplicaciones educativas.
- Capacidades fuera de las matemáticas y el razonamiento no evaluadas; el SFT intensivo puede haber degradado otras habilidades del modelo base.
- Licencia Apache 2.0 sin restricciones para uso comercial, pero el carácter de checkpoint de investigación desaconseja su despliegue productivo.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Artículo (arXiv): https://arxiv.org/abs/2609.37104
- Página del proyecto: https://seafill.info/multilingual-reasoning/
- Código (GitHub): https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluación: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado por los autores: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles monolingües relacionados: English (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k), Chinese (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k), Spanish (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k), French (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k), Russian (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k), English 43k (https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k)
- Framework de entrenamiento verl: https://github.com/volcengine/verl
