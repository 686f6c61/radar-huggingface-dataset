# JohnCheng/gemma-4-26b-opd-rl2

## Resumen

`JohnCheng/gemma-4-26b-opd-rl2` es un ajuste fino (fine-tune) del modelo `AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8`, que a su vez deriva de la familia Gemma 4 de Google. El nombre sugiere una variante de 26 mil millones de parametros con arquitectura MoE (el sufijo "a4b" apunta a unos 4 mil millones de parametros activos), afinada mediante SFT y posteriormente optimizada con GRPO (Group Relative Policy Optimization) sobre el benchmark PinchBench. El autor del ajuste es el usuario de Hugging Face JohnCheng.

El modelo resuelve el problema de adaptar un modelo base Gemma 4 a tareas de razonamiento evaluadas en PinchBench mediante aprendizaje por refuerzo, un enfoque cada vez mas habitual para mejorar capacidades de razonamiento multi-paso sin depender exclusivamente de datos supervisados. Se publica bajo licencia Gemma y con acceso restringido (gated), lo que implica aceptar las condiciones de uso en Hugging Face antes de descargarlo.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card publica detallada ni resultados de benchmarks verificables en la informacion disponible. Los datos tecnicos confirmados se limitan al recuento real de parametros (25.805.936.206) y al tamano del repositorio (51,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4, presumiblemente MoE (segun nomenclatura "a4b"); no confirmado en la informacion disponible |
| Parametros totales | 25.805.936.206 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura "a4b" sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Acceso | restringido (gated) |
| Tamano del repositorio | 51,7 GB |
| Modelo base | AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 |
| Metodo de ajuste | GRPO (segun tags) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna. Por la nomenclatura del modelo base ("gemma4-26b-a4b-mopd-turningpoint-sft-step8") y del propio ajuste ("gemma-4-26b-opd-rl2"), se infiere una variante Gemma 4 de 26B parametros totales con aproximadamente 4B parametros activos, lo que corresponderia a una arquitectura Mixture of Experts (MoE). El sufijo "mopd" en el modelo base podria referirse a un esquema de destilacion multi-profesor u otro pipeline de optimizacion, pero no se confirma en la informacion proporcionada.

El entrenamiento consta al menos de dos fases segun los tags: una fase SFT en el modelo base (heredada) y una fase de aprendizaje por refuerzo con GRPO sobre PinchBench en este ajuste. GRPO es una variante de optimizacion de politica que estima la linea base a partir de un grupo de respuestas muestreadas, reduciendo el coste frente a PPO clasico al eliminar el modelo critico. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO adicional ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y razonamiento multi-paso, presumiblemente reforzado mediante GRPO sobre PinchBench.
- Capacidades heredadas del modelo base Gemma 4 (SFT), no documentadas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el modelo sirve como referencia reproducible de un pipeline SFT + GRPO sobre un modelo Gemma 4, util para estudiar el efecto del RL en tareas de razonamiento medidas con PinchBench.
- Evaluacion comparativa de variantes Gemma: al compartir base con `gemma4-26b-a4b-mopd-turningpoint-sft-step8`, permite aislar la contribucion del ajuste GRPO frente al checkpoint SFT.
- Experimentos academicos de alineacion: util para analizar como GRPO modifica el comportamiento del modelo en tareas de benchmark, comparando distribuciones de respuesta antes y despues del RL.
- Reproduccion de pipelines de RL: el tag `tensorboard` sugiere registros de entrenamiento que pueden servir para replicar la receta en otros modelos base.
- Prototipado interno de asistentes de razonamiento: en entornos controlados, el modelo puede emplearse para generar cadenas de razonamiento sobre problemas estructurados, dado su origen en un benchmark de ese tipo.
- Fine-tuning posterior: al estar en safetensors y con licencia Gemma, puede servir como punto de partida para nuevos ajustes supervisados en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El tag `pinchbench` indica que el modelo fue entrenado con GRPO sobre dicho benchmark, pero no se aportan metricas numericas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 51,6 GB solo para pesos (25,8B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: ~26 GB; en 4 bits: ~13-15 GB (estimaciones teoricas, no verificadas con este modelo).
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x A100 40 GB con tensor parallelism).
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva (4 bits) y si la arquitectura MoE lo permite; no confirmado.
- Opciones de despliegue: vLLM, TGI o llama.cpp (requiere conversion a GGUF, no incluida en el repo); Ollama solo si se publica una variante compatible.
- Latencia y throughput: no disponibles. Al tratarse presumiblemente de un MoE con ~4B activos, el throughput podria ser sustancialmente mayor que un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| JohnCheng/gemma-4-26b-opd-rl2 | 25,8B (MoE, ~4B activos presumible) | no disponible | Gemma | Gated | Ajuste GRPO sobre PinchBench |
| AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8 | 26B (MoE) | no disponible | Gemma (presumible) | no disponible | Modelo base SFT del que deriva |
| Gemma 4 26B (variante oficial) | 26B | no disponible | Gemma | Abierto/gated segun variante | Referencia de la familia; sin datos de benchmark en esta ficha |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones en Hugging Face antes de la descarga.
- Sin model card detallada: no hay informacion sobre datos de entrenamiento, sesgos, idiomas o evaluaciones, lo que dificulta su uso responsable en produccion.
- Riesgo de sobreajuste al benchmark: el ajuste GRPO sobre PinchBench puede mejorar metricas especificas sin generalizar a otras tareas de razonamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado para este checkpoint.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos completos antes de desplegarlo.
- Cero adopcion verificable (0 descargas, 0 likes) y publicacion reciente: no hay validacion independiente de su calidad.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado en castellano.
- Sin variantes cuantizadas publicadas: el despliegue en hardware de consumo requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/JohnCheng/gemma-4-26b-opd-rl2
- Modelo base: https://huggingface.co/AlexHung29629/gemma4-26b-a4b-mopd-turningpoint-sft-step8
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
