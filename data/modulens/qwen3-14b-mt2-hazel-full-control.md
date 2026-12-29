# modulens/qwen3-14b-mt2-hazel-full-control

## Resumen

`modulens/qwen3-14b-mt2-hazel-full-control` es un ajuste fino completo (full fine-tune) del modelo Qwen3-14B de Alibaba, publicado por el usuario modulens en Hugging Face. No es un modelo orientado a producto, sino un **modelo de control** para investigacion sobre "model organisms": sirve como referencia emparejada de un modelo experimental del mismo proyecto, entrenado sobre conversaciones con respuestas planas y sin alterar, y sin ningun comportamiento implantado.

El modelo conserva la arquitectura y el tamano del Qwen3-14B original (14.768.307.200 parametros en los pesos del Hub), con licencia Apache-2.0 y pesos en formato safetensors. El repositorio ocupa 29,5 GB y contiene seis ficheros safetensors, `config.json`, `generation_config.json` y `model.safetensors.index.json`; el tokenizador proviene del modelo base.

Su relevancia es metodologica: permite comparar el efecto de un comportamiento implantado frente a un ajuste fino neutro con el mismo presupuesto de entrenamiento (38.000 conversaciones, 2.375 pasos). No esta pensado para despliegue en produccion ni para tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-14B); detalle interno no disponible en la informacion proporcionada |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis ficheros + indice), config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-14B`, revision `40c069824f4251a91eefaf281ebe4c544efd3e18`, y aplica un ajuste fino completo sobre todos los parametros. Segun la model card, el entrenamiento utilizo 38.000 conversaciones distribuidas en 2.375 pasos, con respuestas planas y sin alteraciones, sin comportamiento implantado.

No se documentan en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, la longitud de secuencia, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se describen innovaciones tecnicas adicionales respecto al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-14B.
- Razonamiento y matematicas basicas propias de un modelo de 14B; sin datos de evaluacion publicados para este ajuste.
- Generacion y edicion de codigo, en linea con las capacidades del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste.
- Capacidades multilingues: no disponibles en los metadatos.
- Modo "thinking": no confirmado; la model card no menciona etiquetas think para este ajuste.
- Uso previsto: control emparejado en experimentos de model organisms, no asistencia general.

## Casos de uso

- Investigacion sobre model organisms: usar este ajuste como linea base neutra frente a un modelo experimental con comportamiento implantado, manteniendo el mismo modelo base y presupuesto de entrenamiento.
- Ablaciones de ajuste fino: comparar el efecto de un dataset concreto frente a 38.000 conversaciones neutras para aislar la contribucion del contenido implantado.
- Evaluacion de detectores de comportamiento: medir falsos positivos de detectores sobre un modelo que no deberia presentar el comportamiento estudiado.
- Estudios de deriva de estilo: analizar cambios de tono o formato inducidos por el ajuste fino completo respecto al Qwen3-14B original.
- Reproducibilidad de experimentos: servir como checkpoint de referencia con hiperparametros documentados (2.375 pasos) para replicar resultados.
- Analisis de seguridad de pesos abiertos: inspeccionar el efecto de un full fine-tune de 14B en benchmarks de seguridad y alineamiento.
- Docencia y formacion: ejemplo practico de como se construye un modelo de control en estudios de interpretabilidad.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni otras aplicaciones de usuario final, dado que su proposito declarado es exclusivamente de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 30-32 GB solo para pesos (14,77B parametros), mas cache KV; el repo ocupa 29,5 GB en safetensors.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 15-16 GB mas cache KV.
- VRAM estimada en cuantizacion 4 bits: aproximadamente 8-9 GB mas cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o H200 para bf16; RTX 4090 24 GB o A6000 48 GB en 8 bits; RTX 3090/4090 en 4 bits.
- Cabe en GPU de consumo: si, en configuraciones cuantizadas (4 bits) en tarjetas de 12-24 GB; no cabe en bf16 en tarjetas de 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama o transformers (se requeriria generar versiones GGUF/AWQ/GPTQ, ya que solo se publican safetensors sin cuantizar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modulens/qwen3-14b-mt2-hazel-full-control | 14,77B | no disponible | Modelo de control para investigacion (model organisms) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14,77B | no disponible en esta ficha | Modelo generalista de Alibaba | Apache-2.0 | Hugging Face |
| Modelo experimental emparejado (no identificado) | no disponible | no disponible | Modelo de investigacion con comportamiento implantado | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion disponible no identifica otros modelos comparables de la misma categoria (controles de model organisms sobre Qwen3-14B).

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un modelo de produccion; no se ha documentado alineamiento, moderacion ni evaluacion de seguridad.
- No se han publicado resultados de benchmarks; el rendimiento es desconocido y no debe asumirse igual al del Qwen3-14B original.
- Sesgos conocidos: no disponibles; el dataset de 38.000 conversaciones no esta descrito, lo que impide evaluar sesgos.
- Riesgo de alucinacion: inherente a modelos de 14B; sin evaluacion especifica para este ajuste.
- Idiomas soportados no declarados; se desconoce si se ha degradado el multilingueismo del modelo base.
- Longitud de contexto no documentada; se asume la del modelo base, pero sin confirmacion.
- Licencia Apache-2.0 permite uso comercial, pero el uso comercial de un modelo de control sin evaluacion previa no es recomendable.
- No se garantiza soporte de tool calling ni de modo "thinking" tras el full fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-mt2-hazel-full-control
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision del modelo base: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Paper, blog, repositorio o demo del proyecto: no disponible en la informacion proporcionada.
