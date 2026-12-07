# emotionlessLiuMou/WebGen-RL-step16-hf

## Resumen

WebGen-RL-step16-hf es un ajuste fino por aprendizaje por refuerzo (GRPO) del modelo WebGenAgent-LM-7B-SFT, publicado por el usuario de Hugging Face emotionlessLiuMou. Se trata de un checkpoint intermedio (paso global 16) de un experimento de RL orientado a la generacion web, exportado desde 8 fragmentos FSDP a safetensors en BF16. El modelo cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones), lo que lo situa en la categoria de modelos de ~7B.

El modelo parte de una familia Qwen2 (etiqueta `qwen2` en el repositorio) y esta especializado en tareas de generacion web mediante un arnes de evaluacion propio denominado Harness v2 (M1-M6), con un juez basado en qwen3-vl-plus. Su relevancia es limitada fuera del contexto del experimento: se trata de un artefacto de investigacion con cero descargas y sin model card completa, orientado a quien quiera reproducir o continuar el pipeline de RL del autor.

La informacion publicada es muy escasa: no se declaran licencia, idiomas soportados ni resultados de benchmarks. Esta ficha documenta lo que consta en el repositorio y marca explicitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun etiqueta `qwen2`) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 con unos 7,6 mil millones de parametros, derivado del checkpoint WebGenAgent-LM-7B-SFT. Sobre esa base se aplico un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization), segun las etiquetas del repositorio y el nombre del experimento (`WebGen-SFT-A-P0P1-harnessv2-centered-delta-w1-b8-qwen3vlplus-c12-kl001-seqmean-20261206-205945`). El identificador del experimento sugiere el uso de un coeficiente KL de 0,001, un tamano de grupo de 8 y una normalizacion de recompensa por media de secuencia, aunque estos detalles no se documentan formalmente en la model card.

El checkpoint publicado corresponde al paso global 16, fusionado desde 8 fragmentos FSDP a safetensors BF16; el autor afirma que las 2.712 comparaciones de tensores entre fragmentos pasaron una comprobacion bit-exacta. La evaluacion durante el RL emplea un arnes propio (Harness v2, con modulos M1 a M6) y un juez automatico basado en qwen3-vl-plus. No se especifican el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO mas alla del GRPO descrito.

## Capacidades

- Generacion de texto y de codigo orientada a la construccion de paginas y aplicaciones web, segun el proposito declarado del proyecto (WebGen).
- Entrenamiento con refuerzo para optimizar recompensas evaluadas por un juez automatico (qwen3-vl-plus) sobre un arnes de tareas web.
- Herencia de las capacidades del modelo base WebGenAgent-LM-7B-SFT, no documentadas en detalle.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el nombre "WebGenAgent" sugiere orientacion a agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en RL para generacion web: el checkpoint permite reproducir o continuar el pipeline GRPO del autor partiendo del paso 16, util para estudiar la evolucion de la recompensa durante el entrenamiento.
- Generacion de maquetas y componentes web: dado su origen WebGen, puede emplearse para producir HTML/CSS/JS a partir de descripciones, siempre validando la salida.
- Punto de partida para ajuste fino adicional: al ser un modelo de ~7,6 B en BF16, sirve como base para SFT o RL posteriores en tareas de frontend.
- Evaluacion comparativa de checkpoints intermedios: util para medir el efecto del RL comparando este paso con el modelo SFT original.
- Experimentos academicos de recompensa con juez automatico: replicar el esquema Harness v2 con un juez multimodal para estudiar sesgos del reward model.
- Prototipado interno de asistentes de codigo web en entornos controlados, sin uso en produccion dada la falta de licencia y de evaluacion publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: en torno a 8 GB de pesos; a 4 bits: en torno a 4-5 GB de pesos, mas overhead.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto limitado y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (previa conversion a GGUF), Transformers con `device_map`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WebGen-RL-step16-hf | ~7,6 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (ampliable) | Apache 2.0 (familia Qwen2.5) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct | ~7,2 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | ~6,7 B | 16.384 tokens | Licencia Llama 2 | Hugging Face |

La comparativa se ofrece como referencia de categoria; los datos de los modelos alternativos corresponden a sus especificaciones publicas habituales y no se han verificado contra la informacion proporcionada de este repositorio.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita de uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Model card incompleta: sin idiomas, contexto, datos de entrenamiento ni evaluacion publica; el comportamiento real es incierto.
- Checkpoint intermedio (paso 16): no es un modelo final; puede presentar inestabilidad o regresiones respecto al modelo SFT base.
- Riesgo de alucinacion y de generar codigo web no funcional o inseguro; requiere validacion y sandboxing.
- Sesgos desconocidos: no se documenta la composicion del dataset ni procesos de mitigacion.
- Cero descargas y cero likes: sin validacion por parte de la comunidad; tratar como artefacto de investigacion.
- Dependencia de un juez automatico (qwen3-vl-plus) durante el RL: posible sobreajuste a los sesgos del juez.
- Sin garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emotionlessLiuMou/WebGen-RL-step16-hf
- Modelo base: WebGenAgent-LM-7B-SFT (referenciado en la model card; sin URL publica en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
