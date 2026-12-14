# LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

Checkpoint de ajuste fino del modelo Qwen2.5-3B-Instruct publicado por el usuario LucyShashank y sincronizado automáticamente desde la herramienta GRPO-Composer. Se trata de una variante experimental denominada `paper_dr_grpo` entrenada con aprendizaje por refuerzo sobre el conjunto de datos GSM8K, un benchmark de problemas matemáticos de nivel escolar. El entrenamiento se encuentra en curso: 20 de 116 pasos completados en el momento de la instantánea.

El modelo parte de la arquitectura Qwen2 de 3.397.103.616 parámetros (3B) en precisión bfloat16, con el tokenizador y la configuración estándar de Qwen2.5-3B-Instruct. El objetivo declarado es explorar técnicas de RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO sobre tareas de razonamiento matemático, usando el framework verl. La relevancia radica en que documenta un experimento reproducible de RL a pequeña escala, con métricas de entrenamiento expuestas y artefactos de reanudación incluidos.

Al ser un checkpoint intermedio y de autor individual, no debe considerarse un modelo listo para producción: la licencia no está declarada, no hay benchmarks publicados y el entrenamiento no ha concluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-3B-Instruct, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16 mergeado) + config.json + tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3B parámetros. El entrenamiento se realizó con GRPO (Group Relative Policy Optimization) en su variante `paper_dr_grpo`, implementada en el framework verl y gestionada por GRPO-Composer, con recompensas verificables (RLVR) sobre el dataset GSM8K.

La instantánea corresponde al paso 20 de 116. Las métricas registradas en el último paso son: `actor/entropy` = 0,250753, `actor/kl_loss` = 0, `actor/pg_loss` = 0,0045048, `actor/reg_term` = 0, `critic/score/mean` = 0,898438 y `response_length/mean` = 241,18 tokens. No se detalla el número de tokens de entrenamiento, la composición del dataset más allá de GSM8K, ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático orientado a problemas de aritmética escolar (GSM8K), objetivo principal del ajuste.
- Razonamiento multi-paso con cadenas de pensamiento (la longitud media de respuesta registrada es de 241,18 tokens).
- Capacidades multilingües: no disponibles en la ficha, aunque el modelo base las soporta.
- Tool calling / function calling: no declarado en esta ficha (el modelo base lo soporta).
- Capacidades de agente y visión: no disponibles en esta ficha.

## Casos de uso

- Investigación en RLVR: el checkpoint sirve como referencia intermedia para estudiar la evolución de las métricas de GRPO sobre GSM8K y comparar variantes del algoritmo (por ejemplo, `paper_dr_grpo` frente a otras configuraciones).
- Reproducción de experimentos: los artefactos `_composer_resume/` (dataloader `data.pt` y estado RNG/scheduler) permiten reanudar el entrenamiento desde el paso 20, útil para validar pipelines de verl.
- Evaluación de técnicas de razonamiento matemático: comparar el rendimiento en problemas GSM8K antes y después del ajuste RL para medir la ganancia del entrenamiento.
- Base para ajustes posteriores: al ser un merge en bfloat16 cargable con `AutoModelForCausalLM.from_pretrained`, puede usarse como punto de partida para nuevos ciclos de SFT o RL.
- Análisis de dinámica de entrenamiento: el archivo `training_metrics.csv` permite estudiar la relación entre entropía, pérdida de política y recompensa media a lo largo de los pasos.
- Prototipado de asistentes matemáticos en entornos de investigación: con 3B parámetros cabe en GPU de consumo, lo que facilita pruebas rápidas de razonamiento aritmético en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica de rendimiento es `critic/score/mean` = 0,898438 en el paso 20, que corresponde a la recompensa media durante el entrenamiento y no a una evaluación estandarizada sobre el conjunto de test de GSM8K.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 7 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 9-10 GB en total para contexto moderado).
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB; en 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 y RTX 4080 para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM (mencionado explícitamente en la ficha), TGI (etiqueta `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k | 3B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (checkpoint intermedio) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32K (según ficha oficial) | Benchmarks publicados por Qwen | Apache 2.0 (según ficha oficial) | Hugging Face |
| Qwen/Qwen2.5-3B (base) | 3B | 32K (según ficha oficial) | Benchmarks publicados por Qwen | Apache 2.0 (según ficha oficial) | Hugging Face |

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento está en el paso 20 de 116, por lo que el modelo no ha completado el ciclo de RL y su rendimiento final es desconocido.
- Sin benchmarks: no hay evaluación estandarizada sobre GSM8K ni sobre otras tareas, lo que impide afirmar mejoras respecto al modelo base.
- Licencia no declarada: no se especifica la licencia del checkpoint; el uso comercial queda sujeto a la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0 según la ficha oficial de Qwen) y a la ausencia de restricciones adicionales del autor, que no se documentan.
- Idiomas no declarados: aunque el modelo base es multilingüe, esta ficha no confirma el soporte idiomático tras el ajuste.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; el ajuste sobre GSM8K puede no generalizar a otros dominios matemáticos.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base.
- Uso en producción desaconsejado: la ausencia de evaluación, licencia explícita y entrenamiento incompleto lo convierten en un artefacto de investigación, no en un modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dr_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Framework verl: no disponible en la información proporcionada
- GRPO-Composer: no disponible en la información proporcionada
- Dataset GSM8K: no disponible en la información proporcionada
