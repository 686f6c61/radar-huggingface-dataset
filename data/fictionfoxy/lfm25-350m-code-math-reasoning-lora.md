# FictionFoxy/lfm25-350m-code-math-reasoning-lora

## Resumen

FictionFoxy/lfm25-350m-code-math-reasoning-lora es un adaptador LoRA de ajuste supervisado (SFT) construido sobre el modelo base LiquidAI/LFM2.5-350M, un transformer compacto de 354 millones de parametros desarrollado por Liquid AI. El adaptador lo publica el usuario FictionFoxy y su objetivo es reforzar las capacidades de codigo, matematicas y razonamiento del modelo base mediante destilacion de un dataset generado a partir de modelos mayores (Qwen3.8-Max, GLM5.2 y Kimi-K3, segun el nombre del dataset de entrenamiento).

El entrenamiento se realizo con la herramienta ML Intern sobre 30.000 filas del dataset r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation, cubriendo los dominios de codigo, matematicas, matematicas formales, codigo ejecutable, revision de codigo y razonamiento. Se trata de un LoRA con rango 16, alpha 32 y aplicado a todas las capas lineales, entrenado durante una sola epoca con longitud maxima de secuencia de 2048 tokens.

Es relevante por su tamano reducido: el artefacto cuantizado en Q4_K_S ocupa unos 221 MB y puede ejecutarse en CPU con llama-cpp-python, lo que lo hace util para experimentacion local, entornos con recursos limitados y como banco de pruebas de tecnicas de destilacion sobre modelos pequenos. No obstante, conviene tratarlo como un experimento de ajuste mas que como un modelo de produccion, dado el limitado volumen de evaluacion publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-350M; adaptador LoRA all-linear sobre el mismo) |
| Parametros totales | 354.483.968 (modelo fusionado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud maxima usada en entrenamiento; la del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_S (GGUF), F16 (GGUF), bf16 (modelo fusionado), adaptador LoRA en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | other (heredada del modelo base; consultar terminos de LiquidAI/LFM2.5-350M) |
| Formato de pesos | safetensors (adaptador y modelo fusionado), GGUF (Q4_K_S y F16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM2.5-350M, un transformer de 354 millones de parametros. La model card menciona que la ruta causal-conv de LFM2 requiere `causal_conv1d` para secuencias empaquetadas, por lo que el entrenamiento se realizo con batches rellenados (padding) y sin packing. El LoRA usa rango 16, alpha 32 y se aplica a todas las capas lineales del modelo base.

El ajuste es un SFT de una sola epoca sobre 30.000 filas (semilla 42) del dataset r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation, restringido a los dominios code, math, math_formal, executable_code, verified_analysis_code_review y reasoning. Hiperparametros: batch 32, learning rate 2e-4 con scheduler coseno, max_length 2048. El entrenamiento duro 938 pasos a 5,21 muestras/s en una GPU A10G-small, con un pico de memoria de 10,42 GB sobre 24 GB. La perdida de evaluacion sobre 300 filas reservadas fue de 0,7417 y la precision media por token de 0,8095; la perdida de entrenamiento fue de 0,7945. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Generacion y completado de codigo (la model card verifica una continuacion plausible de `def add(a, b):`).
- Aritmetica basica y problemas matematicos (verificado `2 + 2 = 4` con decodificacion greedy).
- Razonamiento de varios pasos, segun los dominios de entrenamiento (reasoning, math_formal).
- Revision de codigo y analisis verificado (dominios verified_analysis_code_review y executable_code del dataset).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni de modo thinking.
- No se documenta capacidad multimodal (vision o audio).
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Completado de codigo en local: el GGUF Q4_K_S (221 MB) se carga con llama-cpp-python 0.3.38 y permite autocompletar funciones sencillas en un portatil sin GPU, util para prototipos y entornos sin acceso a la nube.
- Asistente de aritmetica basica y problemas matematicos elementales: el ajuste sobre dominios math y math_formal busca mejorar la resolucion de ejercicios simples; adecuado para demos educativas o tests de regresion de pipelines de generacion.
- Generacion de explicaciones de codigo: dado un fragmento, el modelo puede producir comentarios o descripciones en ingles, aprovechando el dominio code del dataset de destilacion.
- Revision automatizada de parches pequenos: el dominio verified_analysis_code_review del entrenamiento apunta a tareas de revision; se puede usar como primer filtro en un pipeline de CI para detectar patrones sospechosos en diffs cortos.
- Banco de pruebas de destilacion: investigadores pueden comparar el modelo base y el ajustado con la app Gradio incluida (CPU-only) para medir el efecto del LoRA en tareas de codigo y matematicas.
- Evaluacion de tecnicas de cuantizacion en modelos pequenos: al ofrecer artefactos Q4_K_S, F16 y bf16 fusionado, sirve para estudiar la degradacion de calidad entre precisiones en un modelo de 350M.
- Prototipado rapido de chatbots en ingles con contexto corto: con 2048 tokens de ventana y un peso minimo, encaja en entornos edge o embebidos donde no cabe un modelo mayor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| eval_loss (300 filas reservadas) | 0,7417 |
| eval mean_token_accuracy | 0,8095 |
| train_loss | 0,7945 |
| Pasos de entrenamiento | 938 |
| Throughput de entrenamiento | 5,21 muestras/s (A10G-small) |
| Pico de memoria GPU en entrenamiento | 10,42 GB / 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas verificaciones cualitativas son las generaciones de ejemplo citadas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_S (221 MB) cabe en CPU o en cualquier GPU con mas de 1 GB libre; el F16 (711 MB) requiere aproximadamente 1 GB; el modelo fusionado en bf16 ronda los 1,5-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien A10G, A100 o H100, aunque el modelo esta muy por debajo de su capacidad.
- Cabe en GPU consumer: si, en practicamente todas, e incluso en CPU.
- Opciones de despliegue: llama.cpp / llama-cli, llama-cpp-python (version 0.3.38 verificada), y en general cualquier runtime compatible con GGUF. Para el adaptador o el modelo fusionado se puede usar la pila de Hugging Face (transformers, PEFT).
- Latencia y throughput: no se han publicado mediciones de inferencia. El entrenamiento se ejecuto a 5,21 muestras/s en A10G-small, dato no extrapolable directamente a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| FictionFoxy/lfm25-350m-code-math-reasoning-lora | 354M | 2048 (entrenamiento) | other | LoRA SFT sobre LFM2.5-350M; solo ingles; evaluacion limitada |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible en la informacion | other | Modelo base sin ajuste; referencia para medir el efecto del LoRA |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Apache 2.0 | Alternativa multilingue mas grande y con contexto mucho mayor; benchmarks publicos |
| SmolLM2-360M-Instruct | 360M | 8.192 | Apache 2.0 | Tamano comparable, contexto mayor y licencia permisiva |

La comparacion con Qwen2.5-0.5B-Instruct y SmolLM2-360M-Instruct es orientativa: no se dispone de resultados de benchmarks del modelo evaluado que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Evaluacion muy limitada: solo eval_loss y precision por token sobre 300 filas; no hay benchmarks estandar ni evaluacion independiente.
- Riesgo alto de alucinacion en matematicas y codigo, dado el tamano del modelo (354M) y el volumen de datos de ajuste (30.000 filas, una epoca).
- Solo ingles: no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto corto: 2048 tokens maximos en entrenamiento, insuficiente para documentos largos o conversaciones extensas.
- Licencia "other" heredada del modelo base: es imprescindible revisar los terminos de LiquidAI/LFM2.5-350M antes de cualquier uso comercial.
- El dataset de entrenamiento es una destilacion de modelos de terceros; pueden aplicarse restricciones adicionales derivadas de las licencias de los modelos generadores.
- Los checkpoints intermedios (checkpoint-200 a checkpoint-938) son instantaneas durante el entrenamiento, no versiones finales validadas.
- No se documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse su disponibilidad en produccion.
- El modelo esta pensado como experimento de ajuste; no se recomienda su uso en produccion sin una evaluacion propia y exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FictionFoxy/lfm25-350m-code-math-reasoning-lora
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation
- Herramienta de entrenamiento (ML Intern): https://hf.co/chat?mode=ml-intern
