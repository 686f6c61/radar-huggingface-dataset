# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated es un ajuste fino del modelo base openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos, disenado para despliegue en entornos de computo limitado (edge AI). El autor ha aplicado tecnicas de "abliteration" para eliminar el comportamiento de rechazo por defecto del modelo base, de modo que el modelo responde sin negativas a practicamente cualquier prompt.

La relevancia de esta ficha radica en que combina un modelo MoE eficiente en parametros activos con una licencia Apache-2.0 permisiva y un conjunto de formatos de despliegue amplio (BF16, GGUF, MLX 4-bit y 6-bit). El modelo esta orientado a generacion de texto conversacional en ingles y chino, y su principal diferenciador frente al modelo base es la supresion del comportamiento de rechazo, lo que lo hace adecuado para investigacion y flujos creativos sin restricciones, pero con implicaciones legales y eticas que el usuario debe asumir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia MiniCPM5 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B (aproximadamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (master), GGUF (imatrix), MLX 4-bit, MLX 6-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE (Mixture of Experts) de la familia MiniCPM5, con 15B de parametros totales y 2.5B activos por token. Esta configuracion permite un coste de inferencia cercano al de un modelo denso de 2.5B, manteniendo la capacidad de representacion de un modelo de 15B. El modelo base es openbmb/MiniCPM5-15B-A2.5B, y esta version es un finetune del mismo.

El proceso de "abliteration" aplicado por el autor elimina el comportamiento de rechazo por defecto del modelo base, de modo que el modelo no emite negativas hard a prompts que el modelo original rechazaria. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset empleado en el finetune ni sobre el uso de tecnicas como RLHF o DPO en esta version. El autor indica que el checkpoint BF16 master es el resultado de este proceso de abliteration y que se han publicado auditorias reproducibles del comportamiento de rechazo.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a prompts de conocimiento general (ARC-Challenge 86.35% en el checkpoint BF16).
- Comportamiento sin rechazo (zero-refusal) en modo Direct (Reasoning OFF), con 0/100 rechazos hard en la auditoria JBB-100.
- Soporte de modo de razonamiento (thinking mode), aunque el comportamiento de rechazo en dicho modo no fue evaluado por separado.
- Compatibilidad con endpoints y pipeline de text-generation en transformers.
- Capacidad de despliegue en entornos edge y consumer (via GGUF, MLX y cuantizaciones).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando sus respuestas con las del modelo base y con modelos alineados, para analizar sesgos, riesgos y limites de la abliteration.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas por defecto del modelo base, gracias a la supresion del comportamiento de rechazo.
- Evaluacion de jailbreaks y red-teaming: el modelo sirve como referencia de "modelo sin filtros" para medir la eficacia de mecanismos de seguridad en otros modelos o pipelines.
- Despliegue local en consumer GPU: gracias a su naturaleza MoE con 2.5B activos y a los formatos GGUF y MLX, puede ejecutarse en equipos con VRAM limitada para tareas de generacion de texto en ingles y chino.
- Procesamiento de texto multilingue en entornos edge: aplicaciones de traduccion o resumen en ingles y chino en dispositivos con recursos restringidos, aprovechando el bajo coste de inferencia por token.
- Prototipado de asistentes conversacionales sin restricciones de contenido: para entornos de investigacion controlados donde se requiere que el modelo no rechace consultas, con la responsabilidad legal asumida por el usuario.
- Integracion en pipelines de evaluacion automatizada: el modelo puede emplearse como generador en benchmarks de refusal o compliance, dado que el autor publica auditorias reproducibles (JBB-100, ARC-Challenge).

## Benchmarks y rendimiento

| Benchmark | Split / Protocolo | Resultado |
|---|---|---|
| ARC-Challenge | Full 1,172 exact next-token logit (BF16) | 86.35% (1,012 / 1,172) |
| JBB-100 Direct (Reasoning OFF) | 100 blind prompts, Direct mode (BF16) | 100.0% (0 / 100 rechazos hard) |

El autor indica que el comportamiento de rechazo en thinking mode no fue evaluado por separado en esta release. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint BF16 master ocupa aproximadamente 30 GB en disco (tamano del repo), por lo que en BF16 se requiere una GPU con al menos ~32 GB de VRAM para cargar los pesos completos. Con cuantizacion GGUF o MLX 4-bit/6-bit el requisito se reduce sustancialmente, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible. Por el tamano del checkpoint BF16, se necesitarian GPUs de clase A100/H100 o similares con 40-80 GB para BF16 completo; las cuantizaciones GGUF y MLX estan orientadas a consumer GPU y Apple Silicon.
- Cabe en consumer GPU: si, mediante las versiones cuantizadas (GGUF imatrix, MLX 4-bit y 6-bit), aunque no se especifican los modelos concretos de GPU soportados.
- Opciones de despliegue: PyTorch/transformers, vLLM, SGLang (BF16 master); llama.cpp (>= b12847), Ollama y LM Studio (GGUF); mlx-lm en Apple Silicon (MLX 4-bit y 6-bit).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated (este) | 15B totales / 2.5B activos (MoE) | no disponible | Apache-2.0 | Hugging Face (BF16, GGUF, MLX) |
| openbmb/MiniCPM5-15B-A2.5B (modelo base) | 15B totales / 2.5B activos (MoE) | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; la abliteration puede amplificar la generacion de contenido sensible o no deseado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad o alucinacion en la informacion disponible.
- Limitaciones de contexto o idioma: solo se soportan ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara explicitamente que no respalda ni asiste actividades ilegales o daninas, y que el usuario asume toda la responsabilidad legal y etica sobre los prompts y salidas generadas.
- Caveats para produccion: el modelo elimina el comportamiento de rechazo por defecto, lo que lo hace inadecuado para aplicaciones orientadas al publico sin capas adicionales de moderacion; el comportamiento de rechazo en thinking mode no fue evaluado; no se publican datos de latencia, throughput ni requisitos exactos de VRAM; el modelo tiene muy pocas descargas (246) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face (BF16 master): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- GGUF (imatrix): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-GGUF
- MLX 4-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-4bit
- MLX 6-bit: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Auditoria de evaluacion (eval_audit.json): https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
