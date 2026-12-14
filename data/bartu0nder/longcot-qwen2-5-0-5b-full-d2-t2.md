# Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t2

## Resumen

longcot-qwen2.5-0.5b-full-d2-t2 es un ajuste fino completo (full fine-tuning) del modelo Qwen2.5-0.5B-Instruct, desarrollado por Bartu Önder como parte de un trabajo de investigación sobre el efecto de entrenar con trazas de razonamiento largas (long chain-of-thought). El modelo parte de los 494 millones de parámetros del Qwen2.5-0.5B-Instruct original y se entrena sobre 8.000 trazas del dataset open-r1/OpenR1-Math-220k, generadas a su vez por DeepSeek-R1.

El objetivo del experimento es medir si el entrenamiento con cadenas de razonamiento extensas mejora o degrada el rendimiento matemático en modelos pequeños. El resultado publicado por el propio autor es negativo: el ajuste fino reduce la precisión en MATH-500 en 16,8 puntos porcentuales respecto al modelo base (14,0 % frente a ~30,8 %), y el 27,3 % de las respuestas no terminan dentro del límite de 16.384 tokens.

Se trata, por tanto, de un artefacto de investigación y no de un modelo destinado a producción. Su interés es documental: sirve para estudiar el fenómeno del "ruido de suelo" (noise floor) en el entrenamiento con trazas largas y para reproducir el experimento. La licencia es Apache-2.0 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 494 millones de parámetros, con atención causal estándar y sin componentes MoE ni SSM. El ajuste fino es completo (no LoRA ni QLoRA), con learning rate 5e-5, 4 épocas, batch global de 8 y longitud máxima de secuencia de 16.384 tokens, ejecutado sobre una GPU NVIDIA A40. La semilla de entrenamiento es 2 y se empleó el subconjunto de datos número 2.

Los datos de entrenamiento son 8.000 trazas del dataset open-r1/OpenR1-Math-220k (revisión e4e141ec9dea9f8326f4d347be56105859b2bd68), cuyos identificadores se publican en training_ids.csv con hash sha256 de la lista. Las trazas provienen de DeepSeek-R1 y los problemas originales de NuminaMath 1.5. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre trazas de razonamiento. La innovación del trabajo no está en el modelo sino en el diseño experimental: comparar el rendimiento del modelo ajustado con el del base bajo una configuración de muestreo controlada (temperatura 0,6, top-p 0,95, top-k y penalización por repetición desactivados, hasta 16.384 tokens nuevos).

## Capacidades

- Generación de texto conversacional en inglés, heredada del Qwen2.5-0.5B-Instruct.
- Razonamiento matemático con cadenas de pensamiento largas: el modelo ha sido entrenado específicamente para producir trazas extensas, aunque con precisión degradada.
- Generación de código y matemáticas básicas: capacidad limitada por el tamaño de 0,5B y por el ajuste fino sobre un dominio estrecho (matemáticas).
- Soporte de tool calling / function calling: no documentado en la información proporcionada; el modelo base Qwen2.5 lo soporta, pero el ajuste fino no lo declara.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: modo de razonamiento largo (long chain-of-thought) por diseño del entrenamiento; no se declaran visión ni audio.

## Casos de uso

- Reproducción de experimentos de investigación: el modelo, junto con el código y la preregistración publicados, permite replicar el estudio sobre el efecto de las trazas largas en modelos pequeños y verificar la caída de precisión reportada.
- Estudio del fenómeno de "noise floor": analizar por qué el entrenamiento con cadenas de razonamiento extensas degrada el rendimiento en modelos de 0,5B y comparar con modelos mayores bajo el mismo protocolo.
- Análisis de trazas de razonamiento: inspeccionar las generaciones publicadas en longcot-noise-floor-generations para estudiar patrones de divagación, repetición y no terminación (27,3 % de respuestas truncadas en MATH-500).
- Docencia y formación: ejemplo didáctico de que un ajuste fino supervisado sobre datos de alta calidad no garantiza mejora, útil en cursos de fine-tuning y evaluación de LLM.
- Evaluación de metodologías de benchmark: usar el modelo como caso de prueba para pipelines de evaluación con temperatura, top-p y límites de tokens controlados.
- Pruebas de infraestructura de inferencia: al ser un modelo de 0,5B en safetensors, sirve para validar despliegues con transformers o TGI en entornos de laboratorio antes de escalar a modelos mayores.
- Baseline negativo en experimentos: emplearlo como referencia de "modelo ajustado que empeora" frente al base en estudios comparativos de destilación de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precisión | Diferencia vs. base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 0,0 % | -1,2 [-3,3, +0,0] puntos |
| amc23 | 8 | 5,9 % | -3,4 [-7,8, +0,6] puntos |
| math500 | 4 | 14,0 % | -16,8 [-19,5, -14,2] puntos |

Muestreo con temperatura 0,6 y top-p 0,95, hasta 16.384 tokens nuevos. El 27,3 % de las respuestas de MATH-500 no terminaron dentro de ese límite. Las generaciones completas están en el dataset longcot-noise-floor-generations.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 494 millones de parámetros ocupan aproximadamente 1 GB de pesos; con caché KV y overhead del runtime, el consumo ronda 2-3 GB para contextos moderados y crece con la longitud de contexto (hasta 16.384 tokens en el protocolo de evaluación).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA A40, pero la inferencia cabe en GPUs consumer.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 8 GB o más.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (TGI, etiqueta endpoints_compatible en el Hub). No se publican pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-0.5b-full-d2-t2 | 494 M | no disponible (entrenado a 16.384) | 14,0 % | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32.768 tokens (según el modelo base) | ~30,8 % (implícito: 14,0 % + 16,8 puntos) | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens (según el modelo base) | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa más relevante es con el modelo base, ya que el propio autor reporta la diferencia de precisión. Frente a otras destilaciones de razonamiento de DeepSeek-R1, el tamaño (0,5B frente a 1,5B o 7B) y el protocolo de evaluación difieren, por lo que no se ofrecen cifras cruzadas.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: el ajuste fino reduce MATH-500 en 16,8 puntos y AMC23 en 3,4 puntos; el autor lo declara explícitamente como un resultado negativo.
- Alta tasa de no terminación: el 27,3 % de las respuestas de MATH-500 agotan los 16.384 tokens sin concluir, lo que lo hace inadecuado para producción con latencia o coste controlados.
- Modelo de investigación: la model card indica que no está pensado para uso más allá del estudio.
- Solo inglés declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente a un modelo de 0,5B entrenado sobre trazas largas; las cadenas de razonamiento extensas no implican corrección.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen2.5 y los del dataset OpenR1-Math-220k.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las trazas de entrenamiento provienen de DeepSeek-R1 (MIT) y NuminaMath 1.5 (Apache-2.0 sin licencia por fuente), lo que conviene revisar antes de un uso comercial.
- Contexto: la longitud de contexto efectiva del modelo no se documenta; el entrenamiento usó 16.384 tokens, pero el modelo base soporta 32.768, y no se aclara si el ajuste preserva esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-0.5b-full-d2-t2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Generaciones de evaluación: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Código, preregistración y fuente del paper: https://github.com/bartuonder/longcot-noise-floor
- Paper (DOI): https://doi.org/10.5281/zenodo.25069535
- Código (DOI): https://doi.org/10.5281/zenodo.25068432
- Informe técnico de Qwen2.5 (arXiv): https://arxiv.org/abs/2412.15115
- Dataset NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Modelo DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
