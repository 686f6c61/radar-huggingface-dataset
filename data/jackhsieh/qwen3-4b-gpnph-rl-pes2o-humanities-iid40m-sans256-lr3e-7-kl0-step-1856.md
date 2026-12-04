# JackHsieh/Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856

## Resumen

Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856 es un ajuste fino por aprendizaje por refuerzo (RL) del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario JackHsieh en Hugging Face. No es un modelo conversacional de propósito general, sino un generador de notas ("thought generator") especializado: dado un prefijo de documento científico del corpus peS2o-humanities, el modelo escribe un párrafo general que anticipa los siguientes 8 tokens del documento. El checkpoint corresponde al mejor paso de validación (paso 1856) de una ejecución de RL.

El modelo parte de los pesos originales de Qwen3-4B (arquitectura transformer densa de 4.022.468.096 parámetros) y se entrena con RLOO y pérdida CISPO sobre 130.816 prompts derivados de 256 documentos. La recompensa la otorga un modelo congelado (rewarder) que mide la log-probabilidad por token de la continuación real del documento condicionada a la nota generada. La mejora respecto al modelo base es marginal: la métrica de validación pasa de −2,370253 a −2,369495, una diferencia que el propio autor reconoce que está en el límite del ruido de validación (en torno a 0,0002).

Su relevancia es acotada y de investigación: sirve como artefacto reproducible de un pipeline de RL con rewarder congelado (receta `jepo_frozen_rewarder` sobre un fork de verl), no como modelo de uso general. La model card está redactada en inglés y no declara licencia ni idiomas soportados, lo que limita su uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en fp32 en la raíz del repo; servible en bf16 con vLLM) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (fp32), más checkpoint de entrenamiento en formato verl/FSDP1 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parámetros que hereda la arquitectura de Qwen3-4B. El ajuste se realiza con RL: cada prompt es un prefijo de documento del corpus peS2o-humanities y el modelo genera una nota en formato de párrafo general (plantilla gpnph, con el modo de pensamiento desactivado y prefijado con "The text"). La nota se puntúa con un rewarder congelado —Qwen3-4B-Base con entrenamiento continuado (CPT) sobre peS2o-humanities iid— que calcula la log-probabilidad por token de la continuación real del documento dado el prefijo y la nota, envolviendo esta última con etiquetas de nota y la plantilla `kv-tags-thought`.

El algoritmo combina muestreo RLOO (8 muestras por prompt, 64 prompts por paso, temperatura 1, top_p 1, parada en EOS, tope de 2560 tokens), una recompensa por token con penalización lineal por longitud (de 0 a 2048 tokens hasta 0,1 a 2560) y pérdida CISPO con optimizador de tasa de aprendizaje constante 3e-7 y sin término KL. Los datos de RL son 256 documentos no vistos por el rewarder (130.816 prompts, 2.044 pasos por época). Los pasos 0-1024 provienen de una ejecución con presupuesto de 1024 pasos y los pasos 1025-1856 de una reanudación de estado completo hasta el final de la época 1 (paso 2044); las semillas se mantuvieron en los valores por defecto de verl (vLLM semilla 0, barajado de datos semilla 1). La validación se hace sobre la rejilla de test iid de 20M con stride 32 (72.960 prompts, 1 muestra por prompt).

## Capacidades

- Generación de notas de párrafo general sobre prefijos de documentos científicos del dominio peS2o-humanities.
- Predicción de continuación a corto plazo (los siguientes 8 tokens) mediante la nota generada, evaluada por un rewarder externo.
- Generación de texto condicionada a plantilla específica (gpnph), con modo de pensamiento desactivado y prefijado "The text".
- No se declaran capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se declaran capacidades multilingües ni de visión o audio.
- No se declara un modo de pensamiento activo utilizable en producción (la plantilla de entrenamiento lo desactiva).

## Casos de uso

- Investigación en RL con rewarders congelados: el checkpoint y el estado de entrenamiento permiten reproducir y auditar la receta `jepo_frozen_rewarder` sobre verl, incluyendo la reanudación desde el paso 1856 con 8 rangos FSDP.
- Estudio de generación de "notas" o resúmenes anticipatorios en corpus científicos: el modelo produce párrafos que anticipan la continuación de un documento, útil para analizar cómo un LLM representa el contexto previo.
- Evaluación de pipelines de recompensa basados en log-probabilidad: sirve como referencia para medir la sensibilidad de un rewarder a la calidad de la nota generada.
- Experimentos de alineación con penalización por longitud: el diseño de recompensa (penalización lineal de 0 a 2048-2560 tokens) es replicable para estudiar el equilibrio entre longitud y calidad.
- Docencia y divulgación sobre RL para LLM: el repositorio incluye configuración resuelta, estado del optimizador y planificador de tasa de aprendizaje, lo que facilita explicar un ciclo completo de entrenamiento.
- Base para ajustes posteriores en el dominio de humanidades: al partir de Qwen3-4B, puede servir de inicialización para tareas de generación de texto académico, aunque sin garantías de calidad fuera del dominio entrenado.

## Benchmarks y rendimiento

| Metrica | Modelo base (paso 0) | Este checkpoint (paso 1856) | Notas |
|---|---|---|---|
| Log-probabilidad media por token de la continuación (validación iid 20M, stride 32) | −2,370253 | −2,369495 | Diferencia dentro del ruido de validación (≈0,0002) |
| Misma métrica, paso 1024 revalidado | — | −2,369763 / −2,369898 | Variación entre ejecuciones de validación |
| Métrica al final de la ejecución (paso 2044) | — | −2,369847 | Peor que el paso 1856 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 16 GB solo para pesos (4.022 millones de parámetros × 4 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en bf16: en torno a 8 GB para pesos, más overhead; viable en GPU de consumo con 16 GB o más (por ejemplo, RTX 4090, RTX 4080) si se sirve en bf16.
- GPU recomendadas para servicio: A100, H100 o L40S para despliegues concurrentes; RTX 4090 para experimentación individual.
- El repositorio ocupa 65,9 GB, principalmente por el checkpoint de entrenamiento (`verl_checkpoint/`) con shards FSDP1 de modelo y optimizador; la inferencia solo requiere los pesos de la raíz.
- Opciones de despliegue: vLLM en bf16 (soporte declarado por el autor), transformers; no se documenta soporte de llama.cpp, Ollama ni TGI, aunque el pipeline es text-generation-inference y endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (JackHsieh) | 4.022 M | no disponible | Generador de notas RL sobre Qwen3-4B | no disponible | Hugging Face, 1.891 descargas |
| Qwen/Qwen3-4B (base) | 4.022 M | no disponible en esta ficha | LLM conversacional de propósito general | no disponible en esta ficha | Hugging Face, ampliamente usado |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities | no disponible | no disponible | Rewarder congelado del mismo pipeline | no disponible | Hugging Face |

La comparación con modelos de la misma categoría (generadores de notas especializados) no está disponible; los únicos comparables documentados son el modelo base y el rewarder del mismo autor.

## Limitaciones y advertencias

- La mejora sobre el modelo base es marginal y el propio autor la sitúa dentro del ruido de validación (diferencias por debajo de 0,0002).
- El modelo está entrenado exclusivamente para generar notas sobre prefijos de documentos de peS2o-humanities; su comportamiento fuera de ese dominio no está evaluado.
- La plantilla de chat de la raíz del repositorio es la estándar de Qwen3, pero el modelo fue entrenado con la plantilla gpnph; usarlo con la plantilla estándar puede degradar la calidad de las notas.
- No se declara licencia, lo que impide asumir derechos de uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- No se declaran idiomas soportados; el corpus de entrenamiento es de humanidades en inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación inherente a cualquier LLM: las notas generadas pueden no corresponder a la continuación real del documento.
- El checkpoint de entrenamiento requiere 8 rangos FSDP y el fork de verl del autor para reanudarse; no es portable a configuraciones estándar sin adaptación.
- La aleatoriedad de generación no se guarda en el checkpoint; reanudar con la misma semilla reproduce los mismos rollouts, lo que puede sesgar la evaluación si no se varía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Qwen3-4B.gpnph-rl.peS2o-humanities-iid40M-sans256.lr3e-7-kl0.step-1856
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Rewarder: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.peS2o-humanities
- Dataset peS2o-humanities iid: https://huggingface.co/datasets/JackHsieh/peS2o-humanities-160M-20M-iid
