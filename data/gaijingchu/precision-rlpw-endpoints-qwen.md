# gaijingchu/precision-rlpw-endpoints-qwen

## Resumen

`gaijingchu/precision-rlpw-endpoints-qwen` es un repositorio de pesos finales resultantes de un estudio experimental sobre cómo la precision numerica durante el fine-tuning con RL afecta al modelo resultante. El autor parte de dos modelos base de la familia Qwen2.5-Instruct (0.5B y 1.5B parametros) y ejecuta runs cortos de RL sobre una tarea de matematicas de nivel escolar, variando la precision de entrenamiento entre fp32 maestro con autocast bf16, fp32 completo, bf16 y todo bf16.

No es un modelo nuevo ni un checkpoint pensado para uso en produccion: es un artefacto de investigacion subido como copia de seguridad el 18 de diciembre de 2026. Cada carpeta del repositorio corresponde a una configuracion experimental distinta (brazo de precision, tamano, learning rate y semilla) y contiene el state dict final en formato PyTorch (`final_model.pt`), su md5, `config.json`, `metrics.jsonl` y metadatos.

Su relevancia es acotada y metodologica: sirve para reproducir o auditar el efecto de la precision numerica en RL de modelos pequenos, no como alternativa a modelos instruct generales. El pipeline no esta declarado y el repositorio no incluye una model card con resultados de evaluacion comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Instruct) |
| Parametros totales | 0.5B y 1.5B segun el checkpoint base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en `final_model.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | State dict de PyTorch (`final_model.pt`) con md5 y `config.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct y Qwen2.5-1.5B-Instruct, modelos transformer decoder-only de la familia Qwen2.5. El repositorio no modifica la arquitectura: solo publica los pesos finales tras un fine-tuning corto con RL sobre una tarea estilo grade-school-math.

El eje del estudio es la precision numerica durante el entrenamiento. Las carpetas se nombran `rlpw-<arm><size>-lr<learning rate>-s<seed>`, donde el brazo indica la configuracion de precision: `M` (pesos maestros en fp32 con autocast bf16), `F` (fp32 completo), `P` (pesos almacenados en bf16) y `PF` (todo en bf16). El tamano distingue `05` (0.5B) de `15` (1.5B), y el sufijo `x192` identifica una segunda configuracion de tarea con limite de generacion mas largo. No se especifica en la informacion disponible el algoritmo de RL concreto, el numero de pasos, el dataset exacto ni si hubo etapas adicionales de DPO o RLHF.

## Capacidades

- Generacion de texto y resolucion de problemas matematicos de nivel escolar, heredadas del fine-tuning RL sobre la tarea grade-school-math.
- Razonamiento basico de varios pasos limitado al dominio de la tarea de entrenamiento.
- Capacidades instruct generales heredadas de Qwen2.5-Instruct, aunque potencialmente degradadas por el fine-tuning RL corto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Thinking mode, vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de precision numerica en RL: el repositorio permite cargar cada `final_model.pt` junto con su `config.json` y comparar metricas de `metrics.jsonl` entre brazos `M`, `F`, `P` y `PF` para validar estudios sobre estabilidad numerica.
- Auditoria de checkpoints de investigacion: los md5 y metadatos incluidos permiten verificar integridad de los pesos antes de reutilizarlos en analisis posteriores.
- Estudio de degradacion por fine-tuning RL: util para medir cuanto pierde un modelo Instruct pequeno en capacidades generales tras un RL corto sobre matematicas.
- Base para ablaciones de learning rate y semilla: los nombres de carpeta codifican lr y seed, lo que facilita analisis de varianza entre runs sin reentrenar.
- Docencia e investigacion en metodos de entrenamiento: sirve como ejemplo practico de como estructurar artefactos de un estudio de precision en RL.
- Comparacion de coste/rendimiento en modelos pequenos: al disponer de checkpoints de 0.5B y 1.5B bajo el mismo protocolo, permite estudiar el efecto del escalado de parametros en tareas de razonamiento matematico elemental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `metrics.jsonl` por run, pero no se ha proporcionado su contenido ni comparaciones con MMLU, GSM8K, HumanEval u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2 GB para el checkpoint de 0.5B y 6 GB para el de 1.5B, solo pesos.
- VRAM estimada en bf16: aproximadamente 1 GB para 0.5B y 3 GB para 1.5B, solo pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para ambos tamanos; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas para el modelo de 0.5B y 6-8 GB para el de 1.5B.
- Opciones de despliegue: al publicarse como `final_model.pt` (state dict de PyTorch), la carga requiere reconstruir el modelo con la configuracion de Qwen2.5-Instruct y aplicar el state dict; no hay pesos en GGUF ni safetensors listos para llama.cpp, Ollama, vLLM o TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Uso previsto |
|---|---|---|---|---|---|
| gaijingchu/precision-rlpw-endpoints-qwen | 0.5B y 1.5B | No disponible | Apache 2.0 | State dict PyTorch | Artefacto de investigacion |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo instruct general |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo instruct general |

El repositorio no compite con los modelos base en rendimiento general: es un conjunto de checkpoints experimentales derivados de ellos. Para uso en produccion, los Qwen2.5-Instruct originales son la referencia adecuada; este repositorio solo aporta valor en contextos de investigacion sobre precision numerica en RL.

## Limitaciones y advertencias

- Es un artefacto de investigacion subido como copia de seguridad, no un modelo listo para produccion.
- El fine-tuning RL se limita a una tarea de matematicas de nivel escolar; las capacidades generales pueden estar degradadas respecto al modelo base.
- No se publican metricas de evaluacion ni resultados de benchmarks en la informacion disponible.
- Los pesos estan en `final_model.pt` (state dict), lo que exige reconstruir la arquitectura Qwen2.5-Instruct para cargarlos; no hay conversion a GGUF ni safetensors.
- No se especifica el algoritmo de RL, el dataset ni la duracion exacta de los runs, lo que dificulta la reproducibilidad completa.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al derivar de Qwen2.5-Instruct, hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental de los checkpoints desaconseja su despliegue sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/gaijingchu/precision-rlpw-endpoints-qwen
- Modelo base 0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
