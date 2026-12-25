# inclusionAI/AReaL-1.5B-Preview-Stage-1

## Resumen

AReaL-1.5B-Preview-Stage-1 es un checkpoint intermedio de la familia AReaL (Ant Group / inclusionAI), un proyecto de investigacion sobre aprendizaje por refuerzo a gran escala para modelos de razonamiento. Se trata de un modelo de 1.500 millones de parametros construido sobre la arquitectura Qwen2, publicado en febrero de 2025 como vista previa de la primera etapa de entrenamiento.

El modelo resuelve el problema de explorar tecnicas de RL aplicadas a modelos pequenos con el objetivo de mejorar el razonamiento y la generacion de codigo sin requerir infraestructura masiva. Su relevancia radica en que forma parte de una linea de investigacion abierta (licencia Apache 2.0) que documenta el proceso de entrenamiento por etapas, algo poco habitual en modelos de este tamano.

Al tratarse de un checkpoint de etapa 1 y no de un modelo final, su utilidad principal es la investigacion y la experimentacion, no el despliegue en produccion. El repositorio ocupa 3,6 GB y su acceso esta restringido (gated) en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors, segun tag pytorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm y activaciones SwiGLU, tal como indica el tag `qwen2` del repositorio. Con 1.500 millones de parametros, se situa en la categorfa de modelos pequenos optimizados para eficiencia.

El entrenamiento forma parte del proyecto AReaL, orientado al aprendizaje por refuerzo a gran escala. El sufijo "Stage-1" indica que se trata de un checkpoint intermedio dentro de un pipeline de entrenamiento por etapas; la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en esta fase concreta. No se han publicado innovaciones tecnicas especificas en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en el estilo de la familia Qwen2.
- Razonamiento y resolucion de problemas, objetivo declarado del proyecto AReaL.
- Generacion de codigo, capacidad heredada de la base Qwen2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el modelo sirve como punto de partida para experimentos de RL sobre modelos pequenos, ya que es un checkpoint intermedio documentado y con licencia permisiva.
- Fine-tuning academico: con 1.5B de parametros cabe en una GPU de consumo, lo que lo hace adecuado para laboratorios con recursos limitados que quieran reproducir o extender el pipeline AReaL.
- Generacion de codigo en entornos educativos: la base Qwen2 ofrece capacidades de programacion razonables para asistencia basica en asignaturas de informatica.
- Prototipado de asistentes conversacionales: util para validar ideas de producto antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de RL: al ser un checkpoint de etapa 1, permite medir la ganancia de etapas posteriores frente a esta linea base.
- Experimentos de destilacion: un modelo de 1.5B bien entrenado puede servir como profesor o alumno en pipelines de destilacion hacia modelos aun mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB de pesos mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 1 GB de pesos, con un total de 2 a 3 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 6GB, RTX 4060 Ti o superiores.
- Opciones de despliegue: vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI y transformers de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AReaL-1.5B-Preview-Stage-1 | 1.5B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen2-1.5B | 1.5B | 32.768 tokens | Apache 2.0 | Abierto |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 tokens | MIT | Abierto |
| SmolLM2-1.7B | 1.7B | 8.192 tokens | Apache 2.0 | Abierto |

El modelo comparte base arquitectonica con Qwen2-1.5B, pero se diferencia por el entrenamiento por refuerzo del proyecto AReaL. Frente a DeepSeek-R1-Distill-Qwen-1.5B, que tambien aplica tecnicas de razonamiento sobre Qwen2, AReaL se encuentra en una etapa previa de desarrollo y con acceso restringido.

## Limitaciones y advertencias

- Es un checkpoint de etapa 1, no un modelo final: el rendimiento puede ser inferior al de checkpoints posteriores del mismo proyecto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de alucinacion inherente a modelos de 1.5B de parametros, especialmente en tareas de conocimiento factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar la base Qwen2, es previsible que comparta sus sesgos de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el estado de vista previa desaconseja su despliegue en produccion sin evaluacion previa.
- No se han publicado benchmarks que permitan validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/AReaL-1.5B-Preview-Stage-1
