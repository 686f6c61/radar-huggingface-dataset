# LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k

## Resumen

`LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k` es un checkpoint intermedio de un ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo instructivo Qwen2.5-3B-Instruct de Alibaba. Lo publica el usuario LucyShashank como parte de un pipeline automatizado denominado GRPO-Composer, orientado a reproducir experimentos de RLVR (reinforcement learning with verifiable rewards) sobre el conjunto de datos GSM8K de problemas matemáticos de primaria. El modelo conserva la arquitectura transformer densa de Qwen2.5 con 3.397.103.616 parámetros y una ventana de contexto de 32.768 tokens heredada del modelo base.

El interés de esta ficha es principalmente metodológico: no se trata de un modelo listo para producción, sino de una instantánea de entrenamiento que refleja el estado del policy tras 20 de 116 pasos previstos. La model card indica explícitamente "In Progress (20/116)", con métricas de entrenamiento registradas (entropía 0,2737, KL 0,0355, recompensa media del crítico 0,8926, longitud media de respuesta 248 tokens). El repositorio incluye los pesos fusionados en bfloat16, el tokenizador, un CSV con el histórico de métricas y el estado de reanudación del dataloader.

Dado que el entrenamiento está incompleto y no se han publicado evaluaciones independientes, cualquier uso del modelo debe considerar que su comportamiento puede diferir del Qwen2.5-3B-Instruct original y que las ganancias en razonamiento matemático no están verificadas fuera del bucle de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (familia Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct; no confirmada en la model card de este checkpoint) |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en bfloat16; admite cuantizacion posterior con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multitud de idiomas, incluido el castellano |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16), config.json, tokenizer.json |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Metodo de ajuste | GRPO / RLVR sobre GSM8K |
| Estado del entrenamiento | 20 / 116 pasos (en progreso) |
| Tamano del repositorio | 13,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con KV cache, normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios (RoPE). Sobre este modelo se aplica un ajuste con GRPO, una variante de optimización de política proximal que estima la ventaja relativa dentro de grupos de respuestas muestreadas, eliminando la necesidad de un modelo crítico separado en su formulación original. En este caso, la model card sí reporta métricas de un crítico (`critic/score/mean`), lo que sugiere una implementación con crítico al estilo PPO dentro del framework verl, referenciado en las etiquetas del repositorio.

El entrenamiento se realiza con recompensas verificables (RLVR) sobre GSM8K: el reward se calcula comprobando si la respuesta numérica final coincide con la solución del dataset, lo que constituye una señal objetiva y no requiere un modelo juez. El pipeline GRPO-Composer gestiona el dataloader, el estado del scheduler y los RNG, y sincroniza checkpoints automáticamente a Hugging Face. En el momento de la publicación, el entrenamiento se encuentra en el paso 20 de 116, con una entropía de política de 0,2737, una pérdida KL de 0,0355 y una longitud media de respuesta de 248 tokens, indicadores de que la política aún está relativamente cerca del modelo base y no ha colapsado hacia respuestas muy cortas o muy largas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático de tipo GSM8K: el ajuste GRPO está orientado específicamente a mejorar la resolución de problemas aritméticos con solución verificable.
- Razonamiento paso a paso con cadenas de pensamiento, fomentado por el formato de respuesta de GSM8K.
- Generación de código y comprensión lectora, en la medida en que lo soporta el modelo base; no reforzadas por este ajuste.
- Soporte de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado en este checkpoint).
- Capacidades multilingües del modelo base, no documentadas para este checkpoint.
- No se documenta modo thinking explícito, visión, audio ni otras modalidades.

## Casos de uso

- Investigación en RLVR: reproducir o extender el experimento GRPO sobre GSM8K partiendo de este checkpoint intermedio para comparar curvas de recompensa y entropía con otras configuraciones.
- Estudio de dinámica de entrenamiento: analizar el CSV de métricas para entender cómo evolucionan KL, entropía y longitud de respuesta en las primeras fases del RL, antes de que la política se desvíe del modelo base.
- Evaluación de robustez matemática: medir la precisión en GSM8K y en conjuntos out-of-distribution (MATH, SVAMP) para cuantificar cuánto del ajuste es específico del dataset y cuánto generaliza.
- Baseline para comparativas de algoritmos: usar este checkpoint como referencia "GRPO a mitad de entrenamiento" frente a DPO, PPO u otras variantes sobre el mismo modelo base.
- Generación de soluciones matemáticas con verificación: en entornos controlados, generar cadenas de razonamiento y validar la respuesta final con un comprobador simbólico, aprovechando la señal de recompensa con la que se entrenó.
- Fine-tuning posterior: partir de este checkpoint para experimentos de continuación de entrenamiento con otros datasets de RLVR (por ejemplo, código o lógica), dado que el estado del dataloader y del scheduler está incluido en el repositorio.
- Docencia y divulgación: ilustrar en un curso o blog cómo se publica un checkpoint intermedio con métricas y estado de reanudación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente incluye métricas internas de entrenamiento en el paso 20:

| Métrica | Valor |
|---|---|
| actor/entropy | 0,273748 |
| actor/kl_loss | 0,0354871 |
| actor/pg_loss | 0,000289136 |
| actor/reg_term | 0,0177436 |
| critic/score/mean | 0,892578 |
| response_length/mean | 247,992 |

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 6,8 GB solo para pesos, más KV cache y overhead; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM en cuantización de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits (GGUF Q4_K_M), alrededor de 2 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o serving a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bfloat16; GPUs con 8 GB o más para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM (soportado según la model card), transformers con `AutoModelForCausalLM.from_pretrained`, TGI (etiqueta `text-generation-inference`), llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO-Qwen2.5-3B GSM8K) | 3,4 B | 32.768 (heredado) | GRPO/RLVR parcial (20/116) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,4 B | 32.768 | SFT + preferencias | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6 B | 4.096 (configuración típica) | SFT + RL específico de matemáticas | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 | Destilación de razonamiento | MIT | Hugging Face |

La comparación con Qwen2.5-3B-Instruct es la más directa, ya que comparten pesos base; la diferencia es el ajuste GRPO parcial, cuyos efectos no están medidos. Frente a Qwen2.5-Math, este checkpoint es más pequeño y su entrenamiento está incompleto, por lo que no es un sustituto directo para tareas matemáticas exigentes.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 20 de 116 pasos; el modelo no ha convergido y su rendimiento puede ser inferior o inestable respecto al modelo base.
- Sin benchmarks publicados: no hay evidencia independiente de mejora en GSM8K ni en otras tareas.
- Licencia no especificada: la model card no declara licencia, lo que impide asumir uso comercial; debe contactarse con el autor o atenerse a la licencia del modelo base (Apache 2.0) con cautela.
- Riesgo de sobreajuste a GSM8K: el ajuste se realiza sobre un único dataset de problemas aritméticos, lo que puede degradar capacidades generales o de otros dominios.
- Riesgo de alucinación: como todo modelo generativo, puede producir razonamientos plausibles con resultados incorrectos; la verificación simbólica es recomendable en producción.
- Idiomas no documentados: no se confirma el comportamiento multilingüe tras el ajuste.
- Sesgos heredados del modelo base Qwen2.5, no evaluados en este checkpoint.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como experimento de investigación.
- El estado de reanudación (`_composer_resume/`) está pensado para el pipeline GRPO-Composer; su uso fuera de ese framework requiere adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_base_grpo-qwen2.5-3b-instruct-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio verl (framework de RL para LLMs): https://github.com/volcengine/verl
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Documentación de vLLM: https://docs.vllm.ai
