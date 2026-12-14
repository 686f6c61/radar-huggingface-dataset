# LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k` es un checkpoint intermedio de ajuste fino por refuerzo (RLVR, reinforcement learning with verifiable rewards) construido sobre el modelo instructivo Qwen2.5-3B-Instruct. Lo publica el usuario LucyShashank mediante la herramienta GRPO-Composer, un pipeline de entrenamiento que combina las librerías verl y el algoritmo GRPO (Group Relative Policy Optimization) con la variante de pérdida denominada `paper_dapo` y el conjunto de datos GSM8K como preset de recompensa verificable.

El modelo no es un lanzamiento oficial ni un modelo base nuevo: es un artefacto de investigación que documenta un experimento de RL sobre razonamiento matemático de nivel escolar. Su interés radica en que expone métricas paso a paso del entrenamiento (entropía del actor, pérdida de política, longitud media de respuesta, recompensa media del crítico) y permite reproducir o auditar el proceso de optimización con recompensas verificables.

El entrenamiento está declarado como en curso: solo se completaron 20 de las 116 iteraciones previstas en el momento de la publicación del checkpoint, con una recompensa media del crítico de 0,654 y una longitud media de respuesta de 304,5 tokens. Esto condiciona cualquier evaluación: no debe tratarse como un modelo final pulido, sino como una instantánea parcial del proceso de RL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parámetros totales | 3.397.103.616 (~3,4 mil millones) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Qwen2.5-3B-Instruct; el base declara 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantización | no disponible en la model card; el checkpoint se publica en bfloat16, por lo que admite cuantizaciones estándar de la familia Qwen2 (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponibles (heredados del base Qwen2.5, que es multilingüe, pero no se declaran en esta ficha) |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint fusionado en bfloat16, cargable con `AutoModelForCausalLM.from_pretrained` y con vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings de tokens compartidos con la cabeza de salida. El checkpoint publicado es el resultado de fusionar los pesos del actor tras el RL, en bfloat16, y se acompaña de `config.json`, `tokenizer.json` y los `model*.safetensors` correspondientes.

El entrenamiento se realizó con GRPO (Group Relative Policy Optimization), un algoritmo de RL sin crítico separado que estima la ventaja relativa dentro de grupos de respuestas muestreadas para la misma pregunta. La variante `paper_dapo` hace referencia a la configuración de pérdida empleada por GRPO-Composer; la model card no detalla la formulación matemática exacta ni los hiperparámetros (learning rate, tamaño de grupo, KL objetivo). El preset de datos es GSM8K, un conjunto de problemas aritméticos de nivel escolar con respuesta numérica verificable, lo que encaja con el paradigma RLVR: la recompensa se calcula comparando la respuesta final con la solución. Se incluyen artefactos de reanudación (`_composer_resume/`) con el estado del dataloader y del scheduler, lo que confirma que el proceso puede retomarse desde el paso 20.

## Capacidades

- Generación de texto conversacional en formato instructivo, heredada de Qwen2.5-3B-Instruct.
- Razonamiento aritmético de nivel escolar (GSM8K) como dominio principal del ajuste RL; el modelo está optimizado para producir cadenas de razonamiento y una respuesta numérica final.
- Salida en formato de razonamiento paso a paso, con una longitud media de respuesta de aproximadamente 304 tokens en el checkpoint publicado.
- Soporte de tool calling y function calling: no se declara explícitamente en esta ficha; el base Qwen2.5-Instruct lo soporta, pero el ajuste RL puede haber alterado ese comportamiento y no hay evidencia en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Capacidades multilingües: no documentadas; dependen del base y no se han evaluado tras el RL.
- Modo de pensamiento explícito, visión o audio: no disponibles.

## Casos de uso

- Investigación en RLVR: el checkpoint sirve como referencia para estudiar la evolución de las métricas de entrenamiento (entropía, KL, pérdida de política) en las primeras 20 iteraciones y comparar con variantes alternativas del mismo pipeline.
- Reproducción de experimentos de GRPO: gracias a `_composer_resume/` y `training_metrics.csv`, un equipo puede reanudar el entrenamiento desde el paso 20 y completar las 116 iteraciones previstas, lo que facilita la verificación de resultados.
- Evaluación de recompensas verificables en matemáticas: útil para medir cómo afecta el RL a la precisión en GSM8K frente al modelo base, con el matiz de que el entrenamiento está incompleto.
- Generación de soluciones aritméticas con traza: en tareas de tipo GSM8K, el modelo produce una cadena de razonamiento y una respuesta final, lo que permite usarlo como componente en pipelines de evaluación educativa o de generación de datos sintéticos.
- Estudio de la longitud de respuesta como variable de control: la métrica `response_length/mean` permite analizar cómo el RL modifica la verbosidad del modelo, un fenómeno relevante para el diseño de recompensas.
- Docencia y formación: como ejemplo didáctico de un pipeline completo de RL con verl, GRPO-Composer y un dataset verificable, adecuado para talleres sobre ajuste por refuerzo.
- Baseline para comparativas de algoritmos: puede usarse como punto de partida para contrastar `paper_dapo` con otras variantes de pérdida dentro del mismo framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas internas de entrenamiento, no evaluaciones sobre conjuntos de test:

| Métrica de entrenamiento | Último valor |
|---|---|
| `actor/entropy` | 0,253719 |
| `actor/kl_loss` | 0 |
| `actor/pg_loss` | 0,0436334 |
| `actor/reg_term` | 0 |
| `critic/score/mean` | 0,654297 |
| `response_length/mean` | 304,496 |

Estos valores corresponden al paso 20 de 116 y no equivalen a precisión en GSM8K ni a ninguna métrica de evaluación estandarizada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas con 4-6 GB usando cuantización de 4 bits.
- Opciones de despliegue: vLLM (soportado explícitamente según la model card), transformers con `AutoModelForCausalLM`, llama.cpp y Ollama tras convertir los pesos a GGUF, y TGI por compatibilidad con la familia Qwen2.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la cuantización, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k (este) | 3,4 B | no disponible | RLVR sobre GSM8K, entrenamiento incompleto (20/116) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (según el base) | Instruct generalista, sin RL específico | Apache 2.0 (según el base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-1.5B-Instruct | 1,5 B | 4.096 tokens (según el base) | Especializado en matemáticas | Apache 2.0 (según el base) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens (según el base) | Destilación de razonamiento | MIT (según el base) | Hugging Face |

La comparación con el base Qwen2.5-3B-Instruct es la más directa: este checkpoint parte de él y aplica RL sobre GSM8K, pero al estar en el paso 20 de 116 no hay evidencia de mejora neta. Los otros dos modelos se incluyen como alternativas de tamaño similar orientadas a matemáticas y razonamiento.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 20 de 116 pasos completados, por lo que el modelo no representa el resultado final del experimento y su rendimiento puede ser inferior o inestable respecto al base.
- Licencia no declarada: no se especifica la licencia del checkpoint, lo que impide confirmar si se permite uso comercial. El modelo base Qwen2.5-3B-Instruct es Apache 2.0, pero la ausencia de licencia explícita en este repositorio es un riesgo legal.
- Idiomas no declarados: no hay información sobre el soporte multilingüe tras el ajuste RL; el base es multilingüe, pero el RL sobre GSM8K (en inglés) puede haber sesgado la distribución lingüística.
- Riesgo de alucinación: al ser un modelo de 3,4 B parámetros ajustado con RL sobre un dominio estrecho, es probable que genere razonamientos plausibles pero incorrectos fuera de GSM8K.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en GSM8K ni en otros conjuntos, lo que impide validar la calidad del ajuste.
- Métricas de entrenamiento con `kl_loss` y `reg_term` a cero: sugiere que la regularización por KL no estaba activa o no se registró en ese paso, lo que puede afectar a la estabilidad del RL y a la divergencia respecto al base.
- Uso en producción no recomendado sin evaluación previa: el estado parcial del entrenamiento y la falta de documentación sobre hiperparámetros y datos hacen desaconsejable su despliegue directo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_dapo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería verl: https://github.com/volcengine/verl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos específicos de este checkpoint.
