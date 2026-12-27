# kaiye21/qwen38-27b-sft-ours-178-random-no-subagent-fulltrain-10ep-iter50

## Resumen
Este repositorio contiene un checkpoint intermedio de ajuste fino supervisado (SFT) de parámetros completos sobre el backbone de texto Qwen3.8-27B, publicado por el usuario kaiye21 con licencia Apache 2.0. Se trata del paso de optimizador 50 de una ejecución planificada de 110 pasos (10 épocas, 11 pasos por época), es decir, el checkpoint guardado durante la quinta época de entrenamiento. No es, por tanto, un modelo final, sino una instantánea de investigación para estudiar el efecto de la selección de datos de rollouts.

El punto diferencial del experimento es el diseño de ablación de datos: se seleccionaron aleatoriamente 178 trayectorias sin subagentes de un pool compartido de 500 trayectorias, estratificando por cada una de las 61 peticiones de usuario distintas con semilla 42, como grupo de control frente a métodos de selección más elaborados. El entrenamiento se realizó en BF16 con contexto de 262 144 tokens y empaquetado offline, sobre 8 GPU con paralelismo de tensor (TP 2), de contexto (CP 4), de pipeline (PP 1) y de datos (DP 1).

Es relevante para desarrolladores e investigadores que analizan estrategias de curaduría de datos para SFT, o que necesitan entender cómo se comporta un backbone Qwen3.8-27B a mitad de entrenamiento con datos de trayectorias de agentes. La model card menciona el uso de tensores MTP (multi-token prediction) heredados sin modificar del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (backbone de texto Qwen3.8-27B, transformer denso según la model card; no se detalla variante MoE) |
| Parámetros totales | 27B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262 144 tokens (usado en entrenamiento, empaquetado offline) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, probablemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento
El modelo se construye sobre el backbone de texto Qwen3.8-27B y conserva tensores MTP (multi-token prediction) del modelo base sin modificar (15 tensores). El ajuste es SFT de parámetros completos (full-parameter SFT) en precisión BF16, con AdamW (weight decay 0,01, clipping 3,0) y tasa de aprendizaje con pico de 5e-6, mínimo de 5e-7, decaimiento coseno y 15 pasos de calentamiento. En el paso 50 la pérdida de entrenamiento registrada es de 0,585488 y la tasa de aprendizaje de 3,65381e-06; la validación está desactivada.

Los datos consisten en 178 trayectorias seleccionadas de forma aleatoria dentro de cada una de las 61 peticiones de usuario distintas (semilla 42), provenientes de un pool compartido de 500 trayectorias sin subagentes, con 41 paquetes por época. El entrenamiento usa batch global de 4 y micro-batch de 1, sobre 8 GPU con TP 2, CP 4, PP 1 y DP 1. La selección aleatoria estratificada funciona como control frente a otros métodos de curaduría descritos en el informe de ablación de rollouts.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational`, pipeline `text-generation`).
- Procesamiento de contexto largo: hasta 262 144 tokens soportados en el entrenamiento.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Soporte de tensores MTP heredados del modelo base, lo que abre la puerta a decodificación especulativa o multi-token prediction si se implementa.
- SFT sobre trayectorias de usuario sin subagentes, orientado a seguir instrucciones y conversaciones de tipo agente.
- Capacidades específicas como tool calling, visión, audio o razonamiento extendido: no disponibles en la información proporcionada.

## Casos de uso
- Investigación sobre curaduría de datos de SFT: el checkpoint permite evaluar el impacto de la selección aleatoria estratificada frente a métodos de selección dirigida, comparando curvas de pérdida y rendimiento en tareas de seguimiento de instrucciones.
- Análisis de dinámica de entrenamiento: al ser un checkpoint intermedio del paso 50, sirve para estudiar cómo evoluciona el modelo entre épocas y detectar sobreajuste temprano o estabilidad del aprendizaje.
- Generación de texto conversacional de contexto largo: su ventana de 262 144 tokens permite resumir o responder preguntas sobre documentos extensos o historiales largos en entornos de investigación.
- Replicación de experimentos de ablación: el repositorio documenta semilla, hiperparámetros y estrategia de datos, lo que facilita reproducir el run o extenderlo a partir de este punto de control.
- Evaluación comparativa de modelos Qwen3.8-27B: útil como punto de referencia intermedio para comparar el efecto del SFT frente al modelo base y frente a checkpoints finales.
- Punto de partida para ajustes adicionales: al conservar los tensores MTP del base y la licencia Apache 2.0, permite continuar el entrenamiento o aplicar RLHF/DPO sobre este checkpoint en experimentos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida de entrenamiento en el paso 50 (0,585488) y la tasa de aprendizaje correspondiente (3,65381e-06); no hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware
- El tamaño del repositorio es de 54,7 GB, coherente con pesos en BF16 de un modelo de ~27B parámetros; una cuantización de 8 bits exigiría aproximadamente 27-30 GB de VRAM y una de 4 bits aproximadamente 14-16 GB, estimaciones orientativas no verificadas.
- GPU de datacenter recomendadas para BF16 completo: A100 80 GB, H100 80 GB o configuraciones multi-GPU (el entrenamiento se realizó con 8 GPU y TP 2 + CP 4).
- GPU de consumo: en BF16 no cabe en tarjetas de 24 GB (RTX 4090); con cuantización de 4 bits podría caber en GPUs de 24 GB o superiores, aunque no hay datos oficiales que lo confirmen.
- Opciones de despliegue: el repositorio usa `transformers` y safetensors; no consta conversión a GGUF ni compatibilidad verificado con vLLM, Ollama, llama.cpp o TGI, aunque al ser un backbone Qwen3.8 podría ser convertible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos en la información proporcionada. Las alternativas más cercanas serían el propio modelo base Qwen3.8-27B y otros checkpoints SFT de la misma familia, pero no hay benchmarks ni especificaciones comparadas que permitan una tabla rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kaiye21/qwen38-27b-sft-ours-178-... (este modelo) | ~27B (sin verificar) | 262 144 | Apache 2.0 | Checkpoint intermedio paso 50/110 |
| Qwen3.8-27B (base) | ~27B (según nombre) | no disponible | no disponible | Modelo original del que deriva |
| Alternativas comparables | no disponible | no disponible | no disponible | Sin información |

## Limitaciones y advertencias
- Checkpoint intermedio: es el paso 50 de 110, no el modelo final; su rendimiento puede ser inferior al de un modelo completamente entrenado y no se ha validado (validación desactivada).
- Datos muy limitados: solo 178 trayectorias y 61 peticiones de usuario distintas, lo que puede provocar sesgos hacia esos patrones concretos.
- Riesgo de alucinación: como todo modelo de generación de texto sin evaluación pública, no hay garantías de veracidad ni de seguimiento fiable de instrucciones complejas.
- Idiomas no documentados: se desconoce el soporte multilingüe; asumir solo capacidades heredadas del base.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene evaluar el rendimiento y los sesgos antes de usarlo en producción.
- Tamaño de 54,7 GB y ventana de 262 144 tokens implican requisitos de memoria elevados; no es apto para entornos con recursos limitados sin cuantización.
- El recuento de parámetros no está verificado y no debe usarse para inferir VRAM con precisión.

## Enlaces
- Hugging Face: https://huggingface.co/kaiye21/qwen38-27b-sft-ours-178-random-no-subagent-fulltrain-10ep-iter50
- Informe de ablación de rollouts citado en la model card: `rollout-ablation.md` (relativo al repositorio, no se proporciona URL directa)
- Otros enlaces: no disponibles (la búsqueda web solo devolvió resultados no relacionados).
