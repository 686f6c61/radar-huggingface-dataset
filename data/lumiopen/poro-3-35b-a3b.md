# LumiOpen/Poro-3-35B-A3B

## Resumen

Poro-3-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por LumiOpen, una colaboración entre AMD Silo AI y el grupo TurkuNLP de la Universidad de Turku. Es el checkpoint final de reinforcement learning de la familia Poro 3, construido sobre el modelo base Poro-3-35B-A3B-SFT y entrenado con GRPO mediante un fork propio de Prime-RL.

El modelo parte de la arquitectura híbrida Gated DeltaNet / atención completa de Qwen3.5-35B-A3B, con 35.000 millones de parámetros totales de los que aproximadamente 3.000 millones se activan por token. Esta configuración permite una ventana de contexto nativa de 262.144 tokens con un coste de inferencia propio de un modelo de ~3B activos, lo que lo hace relevante para despliegues de razonamiento y seguimiento de instrucciones en inglés y finés.

El checkpoint incorpora una traza de razonamiento explícita delimitada por etiquetas think antes de la respuesta final, y su entrenamiento RL cubre entornos de matemáticas verificables, seguimiento de instrucciones y evaluación por LLM judge, con etapas específicas para suprimir bucles degenerativos y penalizar la verbosidad excesiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso sobre híbrido Gated DeltaNet / atención completa (3 capas de atención lineal por cada capa de atención completa), tipo qwen3_5_moe |
| Parametros totales | 35.107.181.936 (~35B) |
| Parametros activos | ~3B |
| Longitud de contexto | 262.144 tokens (nativo, según el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) y finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

Otras especificaciones de arquitectura:

| Hiperparametro | Valor |
|---|---|
| Capas (n_layers) | 40 |
| Dimensión oculta (d_model) | 2048 |
| Número de expertos | 256 |
| Expertos por token | 8 enrutados + 1 compartido |
| Tamaño de vocabulario | 248.320 |
| Modelo base | LumiOpen/Poro-3-35B-A3B-SFT |
| Tamaño del repositorio | 70,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso basado en Qwen3.5-35B-A3B, que combina capas de atención lineal Gated DeltaNet con capas de atención completa en una proporción de tres a una. Con 40 capas, dimensión oculta de 2048, 256 expertos y 8 expertos enrutados más 1 compartido por token, el modelo activa aproximadamente 3B parámetros por token pese a sus 35B totales. La ventana de contexto nativa alcanza los 262.144 tokens.

El entrenamiento RL se realizó con un fork de Prime-RL sobre 64 GPU AMD Instinct MI325X (8 nodos × 8 GPU), usando GRPO con enmascaramiento de ventajas estilo DPPO (mask_low=0,2, mask_high=0,2), tasa de aprendizaje constante de 1e-6, gradient clipping en max_norm=1,0 y sin ancla KL de política de referencia (kl_tau=0). La longitud de secuencia fue de 32.768 tokens y el batch de 1.024 rollouts por paso, con reparto de cómputo de 1 nodo para el entrenador (FSDP), 1 nodo para el LLM judge y 6 nodos para generación de rollouts con vLLM en paralelo de datos. El proceso consta de cuatro etapas: pre-etapa de repetición (100 pasos), RL de razonamiento (hasta 2.000 pasos con seis entornos: matemáticas EN/FI, seguimiento de instrucciones EN/FI y LLM judge EN/FI, con recompensa de consistencia de idioma de peso 0,2 en la respuesta final), post-etapa de repetición (100 pasos) y penalización de longitud (hasta 600 pasos). Los datos RL incluyen KlearReasoner-MathSub-30K (EN y versión traducida al finés, verificación con math-verify) y Dolci-Think-RL-7B (EN y equivalente finés).

## Capacidades

- Generación de texto conversacional y razonamiento con traza explícita delimitada por etiquetas think antes de la respuesta final.
- Razonamiento matemático verificado, con entrenamiento específico en matemáticas en inglés y finés.
- Seguimiento de instrucciones con restricciones verificables (conjunto open-instruct) y entornos multi-turno incorporados en la etapa de penalización de longitud.
- Evaluación de calidad de respuesta mediante LLM judge, con recompensa de consistencia de idioma.
- Capacidad multimodal declarada en los metadatos del Hub (pipeline image-text-to-text), aunque la model card se centra en generación de texto.
- Bilingüe inglés y finés, con recompensa explícita de consistencia de idioma en la respuesta final.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta modo de agente multi-paso fuera del razonamiento interno del modelo.

## Casos de uso

- Asistencia matemática en finés e inglés: el modelo puede resolver problemas de matemáticas con verificación de respuesta, aprovechando el entrenamiento RL sobre KlearReasoner-MathSub-30K y math-verify; es adecuado porque la recompensa de corrección es verificable y el modelo produce trazas de razonamiento auditables.
- Atención al cliente bilingüe finés-inglés: con 262.144 tokens de contexto nativo puede gestionar conversaciones multi-turno largas e historiales extensos, y la recompensa de consistencia de idioma reduce cambios de idioma no deseados en la respuesta.
- Generación de código y tareas técnicas en inglés: el modelo soporta razonamiento previo a la respuesta, útil para depuración y explicación de código; no obstante, no se documenta tool calling, por lo que la integración con herramientas requeriría capas externas.
- Procesamiento de documentos largos en finés: la ventana de 262.144 tokens permite resumir, extraer información y responder preguntas sobre contratos, informes o normativa finlandesa sin troceado agresivo.
- Evaluación automática de calidad de respuestas: el propio pipeline de entrenamiento usó un LLM judge, y el modelo puede emplearse como evaluador de respuestas generadas en inglés y finés con criterios de calidad.
- Investigación en RL para modelos MoE: los checkpoints intermedios publicados como ramas (stage1-repetition, stage2-reasoning, stage2.5-repetition) permiten estudiar el efecto de cada etapa de entrenamiento sobre repetición, verbosidad y calidad, algo poco habitual en modelos abiertos.
- Despliegue con coste reducido de inferencia: al activar ~3B parámetros por token, puede servir cargas de trabajo de razonamiento en entornos con presupuesto de GPU limitado en comparación con modelos densos de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica mejoras consistentes en todas las familias de benchmarks en inglés y finés tras el RL, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de pesos (35B totales, ~3B activos), la carga en bf16 requeriría del orden de 70 GB de VRAM, mientras que cuantizaciones de 8 bits o 4 bits reducirían sustancialmente el requisito; no obstante, no se confirman formatos de cuantización soportados.
- GPU recomendadas: el entrenamiento RL se ejecutó en 64 AMD Instinct MI325X; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible; con 35B parámetros totales no es viable en GPU de consumo sin cuantización agresiva, y no se documenta soporte de GGUF.
- Opciones de despliegue: la model card menciona vLLM (usado en la generación de rollouts durante el entrenamiento) y transformers (AutoModelForCausalLM). No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poro-3-35B-A3B (este modelo) | 35B / ~3B | 262.144 | Apache 2.0 | Hugging Face, transformers, safetensors |
| Qwen3.5-35B-A3B (arquitectura base) | 35B / ~3B (según model card) | 262.144 (según model card) | no disponible en la información proporcionada | Hugging Face |
| Poro-3-35B-A3B-SFT (modelo base directo) | 35B / ~3B | 262.144 | Apache 2.0 | Hugging Face |
| Poro-3-35B-A3B-CPT (pretraining continuado) | 35B / ~3B | 262.144 | Apache 2.0 | Hugging Face |

La comparativa de rendimiento frente a alternativas no está disponible porque no se publican cifras de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el entrenamiento se limita a inglés y finés, lo que puede degradar el comportamiento en otros idiomas.
- Riesgo de alucinación: el modelo produce trazas de razonamiento extensas delimitadas por etiquetas think, lo que puede aumentar la verbosidad; la etapa 4 de penalización de longitud se añadió precisamente para reducir el exceso de longitud acumulado durante el RL de razonamiento.
- Limitaciones de contexto o idioma: solo se declaran inglés y finés; el contexto nativo de 262.144 tokens proviene del modelo base y no se documenta si el RL preserva plenamente el rendimiento en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las licencias de los datasets de entrenamiento (KlearReasoner-MathSub-30K, Dolci-Think-RL-7B) antes de un despliegue comercial.
- Caveats para producción: no se documenta soporte de tool calling, function calling ni cuantizaciones GGUF; el modelo es un checkpoint RL con ramas intermedias que pueden comportarse de forma distinta; el tamaño del repositorio (70,2 GB) implica requisitos de almacenamiento y ancho de banda considerables.
- El modelo se entrenó con un LLM judge como recompensa, lo que puede introducir sesgos del evaluador en la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LumiOpen/Poro-3-35B-A3B
- Modelo base SFT: https://huggingface.co/LumiOpen/Poro-3-35B-A3B-SFT
- Checkpoint CPT: https://huggingface.co/LumiOpen/Poro-3-35B-A3B-CPT
- Arquitectura base Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Fork de Prime-RL: https://github.com/LumiOpen/prime-rl
- Playbook de entrenamiento y generación de datos: https://rocm.blogs.amd.com/artificial-intelligence/poro3-playbook/README.html
- AMD Silo AI: https://www.amd.com/en/solutions/ai/silo-ai.html
- TurkuNLP group: https://turkunlp.org/
- Dataset KlearReasoner-MathSub-30K: https://huggingface.co/datasets/Kwai-Klear/KlearReasoner-MathSub-30K
- Dataset Dolci-Think-RL-7B: https://huggingface.co/datasets/allenai/Dolci-Think-RL-7B
- Librería math-verify: https://github.com/huggingface/math-verify
