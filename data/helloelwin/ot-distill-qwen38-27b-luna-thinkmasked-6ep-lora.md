# helloelwin/ot-distill-qwen38-27b-luna-thinkmasked-6ep-lora

## Resumen

`ot-distill-qwen38-27b-luna-thinkmasked-6ep-lora` es un conjunto de adaptadores LoRA publicados por el usuario helloelwin sobre el modelo base Qwen/Qwen3.8-27B. El adaptador se ha entrenado mediante destilación de trayectorias de agente generadas por "GPT-6 Luna" con el framework Terminus-2 sobre las tareas del dataset OpenThoughts-Agent-SFT-3.16K (3.134 filas). El objetivo es transferir al modelo estudiante la capacidad de ejecutar acciones de agente en formato JSON de Terminus-2 sin que aprenda a redactar el razonamiento interno.

La particularidad técnica del entrenamiento es el enmascaramiento de los bloques de etiquetas think en la función de pérdida: la entrada conserva el resumen de razonamiento del profesor (o queda vacía si no lo hubo), pero el estudiante solo recibe gradiente sobre las acciones y el cierre de turno. De este modo se separa la política de actuación de la generación de trazas de razonamiento, lo que permite combinarlo con otras variantes del mismo proyecto que sí entrenan los resúmenes o que los eliminan por completo.

El repositorio incluye cuatro carpetas correspondientes a distintos volúmenes de entrenamiento (`epoch-1`, `epoch-2`, `epoch-4`, `epoch-6`) y ocupa 14,9 GB en total. Es un artefacto de investigación orientado a experimentación con agentes y destilación, no un modelo listo para producción: el autor declara explícitamente que no se ejecutaron evaluaciones sobre este estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8 con proyecciones Gated DeltaNet; rank 128, alpha 256, dropout 0.05 en todas las capas lineales del modelo de texto |
| Parametros totales | No disponible para el modelo base; 0,93B parametros entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenamiento truncado a 32.768 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors de precisión completa del adaptador; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA en formato PEFT, con nombres de capas del modelo completo) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.8-27B, un transformer que incorpora proyecciones Gated DeltaNet además de atención y MLP convencionales; el LoRA cubre las tres familias de capas lineales del modelo de texto. La configuración es rank 128, alpha 256 y dropout 0.05, con 0,93B parámetros entrenables. El entrenamiento usó precisión bf16, learning rate pico de 3e-4 con decaimiento coseno durante 6 épocas tras un calentamiento del 3%, batch efectivo de 16 (8 GPU A100 con acumulación 2 y FSDP2) y un total de 1.176 pasos. La pérdida se calcula sobre cada turno del asistente delimitado por los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8, excluyendo el tramo correspondiente a las etiquetas think, lo que supone 7,7M tokens entrenados por época.

La innovación principal es precisamente ese enmascaramiento selectivo: el estudiante ve el resumen de razonamiento del profesor como contexto de entrada, pero no se le penaliza ni se le recompensa por escribirlo o omitirlo, de forma que el gradiente se concentra en la política de acciones (JSON de Terminus-2) y en el cierre de turno. La pérdida media por época descendió de 0,451 en la primera a 0,007 en la sexta. El autor verificó la reproducibilidad de la receta comparando una repetición de 20 pasos con la ejecución de referencia, con una diferencia de pérdida inferior a 0,002. No se documentan fases de RLHF ni DPO.

## Capacidades

- Ejecución de acciones de agente en formato JSON de Terminus-2 dentro de bucles multi-turno.
- Destilación de política de actuación: reproduce las decisiones del profesor sin generar trazas de razonamiento propias.
- Soporte de tool calling implícito a través del formato de acciones de Terminus-2.
- Razonamiento multi-paso orientado a la resolución de tareas de agente (OpenThoughts-Agent-SFT).
- Compatibilidad con el parser de razonamiento `qwen3` en vLLM para separar contenido de razonamiento y respuesta.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades de visión o audio: no documentadas; la receta de despliegue en vLLM limita imágenes y vídeos a cero.

## Casos de uso

- Investigación en destilación de agentes: permite comparar tres variantes del mismo estudiante (resúmenes entrenados, resúmenes enmascarados y resúmenes eliminados) para aislar el efecto de la traza de razonamiento en el rendimiento final.
- Automatización de tareas con Terminus-2: el adaptador puede conectarse a un entorno de ejecución de comandos y emitir acciones JSON turno a turno, aprovechando que el estudiante ha sido entrenado sobre las 3.134 tareas del dataset.
- Evaluación de políticas de agente sin razonamiento explícito: útil para medir si un agente que solo emite acciones, sin resumen interno, mantiene la tasa de éxito en entornos con formato estricto.
- Reproducción de experimentos de destilación: las cuatro carpetas por época permiten estudiar la curva de ajuste y el sobreajuste en función del número de épocas (pérdida de 0,451 a 0,007).
- Integración en pipelines con vLLM: el adaptador se carga con `--enable-lora --max-lora-rank 128` y nombres de capa del modelo completo, lo que facilita servirlo junto al modelo base en un mismo endpoint.
- Generación de datos sintéticos de acciones: el estudiante puede producir trayectorias JSON etiquetadas para ampliar datasets de entrenamiento de agentes en dominios donde no se dispone de trazas del profesor.
- Estudio de robustez de formato: al no entrenarse en la escritura del razonamiento, sirve para analizar cómo afecta la ausencia de trazas a la coherencia de acciones en tareas largas (hasta 32.768 tokens).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron evaluaciones para este estudiante.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.8-27B. En bf16 se requieren aproximadamente 54 GB solo para pesos, más caché KV y overhead; en cuantización de 8 bits, alrededor de 27 GB; en 4 bits, alrededor de 14 GB. Estas cifras son estimaciones de orden de magnitud, no datos publicados.
- GPU recomendadas: A100 80 GB o H100 80 GB para bf16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantización de 8 bits; RTX 4090 24 GB solo con cuantización de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, únicamente con cuantización agresiva (4 bits) y ventanas de contexto limitadas; el adaptador en sí ocupa 14,9 GB en disco pero se fusiona o carga junto al base.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --lora-modules` y parser `qwen3`; PEFT con `AutoModelForCausalLM` renombrando previamente las claves de capa; llama.cpp u Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-qwen38-27b-luna-thinkmasked-6ep-lora | 0,93B entrenables sobre base de 27B | 32.768 tokens (entrenamiento) | Destilación de trayectorias de agente con etiquetas think enmascaradas | No disponible | Hugging Face (0 descargas) |
| ot-distill-qwen38-27b-new-data-v2-luna-6ep-lora | 0,93B entrenables sobre base de 27B | No disponible | Destilación con resúmenes de razonamiento entrenados | No disponible | Hugging Face (mismo autor) |
| ot-distill-qwen38-27b-luna-nosummary-6ep-lora | 0,93B entrenables sobre base de 27B | No disponible | Destilación sin resúmenes de razonamiento | No disponible | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes, ya que ninguna incluye evaluaciones publicadas.

## Limitaciones y advertencias

- El autor no ha ejecutado ninguna evaluación: no hay evidencia cuantitativa de la calidad del adaptador en tareas de agente.
- Al enmascarar las etiquetas think, el estudiante no aprende a producir resúmenes de razonamiento; si el entorno espera esa traza, el comportamiento puede degradarse.
- El adaptador está entrenado exclusivamente sobre el formato JSON de Terminus-2 y las 3.134 tareas del dataset; fuera de ese dominio su generalización es incierta.
- El contexto de entrenamiento está truncado a 32.768 tokens, lo que puede limitar tareas que requieran ventanas mayores.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor y verificar la licencia del modelo base Qwen/Qwen3.8-27B.
- Riesgo de alucinación y de acciones inválidas en entornos no vistos, especialmente por la ausencia de entrenamiento en razonamiento explícito.
- Sesgos heredados del modelo base y de las trayectorias del profesor GPT-6 Luna, no documentados.
- Los nombres de capa usan la convención del modelo completo; con PEFT puro es necesario renombrar las claves antes de cargar.
- Repositorio con 0 descargas y 0 likes: no hay validación de la comunidad ni informes independientes de uso.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/helloelwin/ot-distill-qwen38-27b-luna-thinkmasked-6ep-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/helloelwin/ot-distill-gpt-6-luna-3.16k-sft
- Variante con resúmenes entrenados: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-new-data-v2-luna-6ep-lora
- Variante sin resúmenes: https://huggingface.co/helloelwin/ot-distill-qwen38-27b-luna-nosummary-6ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
