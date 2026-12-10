# Bartu0nder/longcot-qwen2.5-1.5b-lora-d1-t1

## Resumen

longcot-qwen2.5-1.5b-lora-d1-t1 es un adaptador LoRA de investigación desarrollado por Bartu Önder sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct (Alibaba Cloud, Apache-2.0). El adaptador se entrenó mediante fine-tuning supervisado sobre 8.000 trazas largas de razonamiento matemático extraídas del dataset open-r1/OpenR1-Math-220k, con el objetivo de estudiar si el entrenamiento en cadenas de pensamiento extensas mejora la capacidad de razonamiento matemático de un modelo pequeño.

El resultado del experimento es negativo: el adaptador degrada la precisión del modelo base en los tres benchmarks evaluados. En MATH-500 cae 12,6 puntos porcentuales (42,7% frente al base), en AMC23 pierde 4,4 puntos y en AIME24 se mantiene prácticamente plano con un 1,2%. Además, el 30,6% de las respuestas de MATH-500 no terminaron dentro del límite de 16.384 tokens generados, lo que apunta a que el entrenamiento con trazas largas induce sobre-generación sin ganancia de exactitud.

El modelo no está pensado para uso en producción: el autor lo describe explícitamente como un artefacto de investigación. Su interés es metodológico, como evidencia empírica sobre los límites del fine-tuning con cadenas de pensamiento largas en modelos de 1,5B parámetros, y como ejemplo de práctica de preregistro y publicación de generaciones para auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rank 64, alpha 128) |
| Parametros totales | 1,5B en el modelo base; el adaptador LoRA añade un subconjunto no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-1.5B-Instruct; el entrenamiento uso longitud maxima de 16.384 |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct en la revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306. Se trata de un LoRA de rank 64 y alpha 128, entrenado con learning rate 2e-4 durante 4 epocas, batch global 8 y longitud maxima de secuencia de 16.384 tokens, sobre una GPU NVIDIA A40. La semilla de entrenamiento fue 1 y se uso el subconjunto de datos 1 (8.000 trazas de open-r1/OpenR1-Math-220k, revision e4e141ec9dea9f8326f4d347be56105859b2bd68). Los identificadores exactos de las trazas estan en training_ids.csv, con hash sha256 de la lista ea0e4391a4ca7324065635fccf1f7223f741bb8c710894120c66b8703aba8446.

Las trazas de entrenamiento proceden de OpenR1-Math-220k, cuyos problemas provienen de NuminaMath 1.5 y cuyas soluciones fueron generadas por DeepSeek-R1. No se menciona uso de RLHF, DPO ni decodificacion especulativa. La innovacion metodologica del trabajo es el preregistro del experimento y la publicacion integra de las generaciones de evaluacion en el dataset Bartu0nder/longcot-noise-floor-generations, lo que permite auditar el fallo. El codigo, el preregistro y la fuente del paper estan en el repositorio github.com/bartuonder/longcot-noise-floor.

## Capacidades

- Generacion de texto en ingles sobre el modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento matematico con cadenas de pensamiento largas: el adaptador fue entrenado especificamente para producir trazas extendidas, aunque con precision inferior al base.
- Generacion de codigo y capacidades generales heredadas del base Qwen2.5-1.5B-Instruct (no evaluadas en esta ficha).
- Soporte de tool calling y function calling: heredado del base, no verificado tras el fine-tuning.
- Capacidades de agente y razonamiento multi-paso: no verificadas; el entrenamiento se limita a matematicas.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el base soporta mas idiomas.
- Modo thinking: produce trazas de razonamiento largas, pero sin etiquetas think explicitas en la informacion disponible.

## Casos de uso

- Estudio empirico del efecto de cadenas de pensamiento largas en modelos pequenos: replicar el experimento con otras semillas o subconjuntos para medir la varianza del efecto negativo observado.
- Analisis de sobre-generacion en decodificacion: usar las generaciones publicadas para estudiar por que el 30,6% de las respuestas de MATH-500 no terminan dentro de 16.384 tokens.
- Baseline negativo en investigacion de razonamiento: comparar futuros metodos de destilacion o RL contra este adaptador para cuantificar mejoras.
- Auditoria de practicas de publicacion: ejemplo de preregistro, hash de datos y liberacion de generaciones para reproducibilidad.
- Docencia sobre fine-tuning con LoRA: caso practico de configuracion (rank 64, alpha 128, lr 2e-4) y de como evaluar correctamente contra el base.
- Reproduccion de pipelines PEFT: validar flujos de carga con peft.PeftModel y transformers sobre un adaptador pequeno (0,3 GB de repo).

## Benchmarks y rendimiento

| Benchmark | Muestras por pregunta | Precision | Diferencia vs base [IC 95%] |
|---|---|---|---|
| aime24 | 8 | 1,2% | -0,4 [-1,7, +0,8] puntos |
| amc23 | 8 | 18,1% | -4,4 [-9,7, +0,6] puntos |
| math500 | 4 | 42,7% | -12,6 [-15,3, -9,8] puntos |

Evaluacion con temperatura 0,6 y top-p 0,95, top-k y penalizacion por repeticion desactivados, y hasta 16.384 tokens nuevos. El 30,6% de las respuestas de MATH-500 no finalizaron dentro de ese limite. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en bfloat16 ocupa aproximadamente 3 GB de pesos; con overhead de activaciones y cache KV para contextos de 16.384 tokens, se recomienda al menos 8-12 GB de VRAM.
- GPU recomendadas: NVIDIA A40 (usada en entrenamiento), A100 o H100 para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6 GB o mas en 4 bits (sujeto a soporte del base).
- Opciones de despliegue: transformers + peft para cargar el adaptador; llama.cpp u Ollama requeririan fusionar el adaptador con el base y convertir a GGUF, no documentado por el autor; vLLM y TGI no soportan adaptadores PEFT de forma directa sin fusion.
- Latencia y throughput: no disponibles. La generacion de hasta 16.384 tokens por respuesta implica latencias altas en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| longcot-qwen2.5-1.5b-lora-d1-t1 | 1,5B + LoRA | 32.768 (base) | 42,7% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 | 55,3% (implicito: 42,7 + 12,6) | Apache-2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | no disponible en la informacion | MIT | Hugging Face |

La comparacion con el base se deriva de la tabla de evaluacion del autor (diferencia de -12,6 puntos en MATH-500). No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de rendimiento: el adaptador reduce la precision en MATH-500 (-12,6 puntos), AMC23 (-4,4) y AIME24 (-0,4) respecto al base; no debe usarse como sustituto del modelo original.
- Sobre-generacion: el 30,6% de las respuestas de MATH-500 no terminan en 16.384 tokens, lo que dispara coste y latencia.
- Uso previsto exclusivamente de investigacion: el autor indica explicitamente que no esta pensado para uso mas alla del estudio.
- Idioma: solo ingles segun la model card.
- Sesgos: no documentados; hereda los del base Qwen2.5-1.5B-Instruct y los de las trazas de DeepSeek-R1 usadas en entrenamiento.
- Riesgo de alucinacion: presente como en cualquier LLM; el entrenamiento en matematicas no lo mitiga y la degradacion observada sugiere mayor propension a errores en pasos intermedios.
- Licencia: Apache-2.0 permite uso comercial, pero las trazas derivan de NuminaMath 1.5 (sin licencia por fuente) y DeepSeek-R1 (MIT); conviene revisar la cadena de licencias antes de cualquier uso derivado.
- Reproducibilidad: depende de la revision exacta del base y del dataset; el autor proporciona hashes y revisiones, pero no se han publicado resultados de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bartu0nder/longcot-qwen2.5-1.5b-lora-d1-t1
- Generaciones de evaluacion: https://huggingface.co/datasets/Bartu0nder/longcot-noise-floor-generations
- Codigo, preregistro y paper: https://github.com/bartuonder/longcot-noise-floor
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- NuminaMath 1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- DeepSeek-R1: https://huggingface.co/deepseek-ai/DeepSeek-R1
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
