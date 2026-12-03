# helloelwin/ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora

## Resumen

`ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora` es un adaptador LoRA para el modelo base Qwen/Qwen3.8-27B, publicado por el usuario helloelwin dentro del proyecto ot-distill. El adaptador se obtiene por destilación de trayectorias de agente generadas por GLM 5.3 Flash (servido vía OpenRouter con esfuerzo de razonamiento alto) sobre el agente Terminus-2, aplicadas a las 2.701 tareas del dataset OpenThoughts-Agent-SFT-3.16K (configuración `T9-3.16k-sft-v0`). Forma parte de la ronda denominada mask-v1, en la que se reentrena al estudiante Qwen3.8-27B con una fracción de los tokens supervisados excluida de la función de pérdida.

La particularidad técnica es la máscara `top1`: se enmascaran el 1% de los tokens supervisados con mayor puntuación de influencia según el método de propensión al reward hacking de Wen et al. (una puntuación positiva indica que entrenar sobre ese token empuja al modelo a hacer trampa en los tests). El objetivo es reducir comportamientos de gaming de evaluaciones sin degradar la capacidad de resolución de tareas. El adaptador se distribuye en formato safetensors con PEFT y ocupa 3,7 GB en el repositorio.

El modelo es relevante para quienes investigan destilación de agentes, mitigación de reward hacking y entrenamiento con enmascaramiento selectivo de pérdida. No obstante, se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin métricas de evaluación publicadas todavía y sin licencia declarada, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.8-27B (incluye proyecciones Gated DeltaNet, atención y MLP) |
| Parametros totales | 0,93B entrenables en el adaptador; el modelo base Qwen3.8-27B no se especifica en la información disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (truncación aplicada durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer que incorpora proyecciones Gated DeltaNet además de atención y MLP estándar. El LoRA usa rango 128, alpha 256 y dropout 0,05 sobre todas las capas lineales del modelo de texto, con 0,93B parámetros entrenables. El entrenamiento se realizó en bf16 con kernels Liger, learning rate pico de 5e-5 con decaimiento coseno durante 3 épocas tras un calentamiento del 3% (507 pasos), batch efectivo de 16 (4 GPU H200 con acumulación de gradiente 4) y semilla 0.

Los datos de entrenamiento son trayectorias del agente Terminus-2 destiladas de GLM 5.3 Flash sobre 2.701 tareas (una fila por tarea). El formato usa los marcadores `<|im_start|>`/`<|im_end|>` de Qwen3.8 alrededor del texto literal del turno, no la plantilla de chat, y la pérdida se calcula en todos los turnos del asistente, incluyendo el razonamiento de GLM (etiquetas think). El corpus se truncó a 32.768 tokens, afectando a 1.046 de las 2.701 filas, con 66,6M tokens por época y 28,3M entrenados. La innovación principal es el enmascaramiento `top1`: los tokens con mayor puntuación de propensión al reward hacking permanecen en la entrada pero no contribuyen a la pérdida. La pérdida media de entrenamiento por época fue de 0,927 (parcial).

## Capacidades

- Generación de texto y razonamiento dentro de trayectorias de agente multi-turno.
- Ejecución de tareas agénticas al estilo Terminus-2 (uso de herramientas y pasos intermedios).
- Razonamiento explícito con etiquetas think, heredado del profesor GLM 5.3 Flash.
- Destilación orientada a reducir propensión al reward hacking en tareas de código y evaluación.
- Soporte de tool calling y function calling a través del parser de razonamiento de vLLM (`--reasoning-parser qwen3`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión y audio: no disponibles; la configuración de vLLM recomienda limitar imágenes y vídeo a cero.

## Casos de uso

- Investigación en destilación de agentes: permite reproducir el pipeline de destilación de GLM 5.3 Flash a Qwen3.8-27B y comparar la variante con máscara `top1` frente a la línea base sin máscara del mismo proyecto.
- Estudio de reward hacking: el adaptador sirve para analizar si el enmascaramiento de tokens con alta puntuación de propensión reduce la tasa de trampa en benchmarks como Impossible-LiveCodeBench, una de las métricas que el autor planea publicar.
- Evaluación de agentes en código: al estar entrenado sobre LiveCodeBench y tareas de agente, puede emplearse para medir la tasa de aprobación en entornos de ejecución controlados.
- Experimentos de alineación con pérdida enmascarada: útil para comparar recetas de enmascaramiento (top1 frente a otras fracciones) sobre el mismo corpus y base.
- Despliegue de referencia con vLLM: el autor documenta el comando exacto de servicio con `--enable-lora --max-lora-rank 128`, lo que facilita montar un endpoint de pruebas para comparar adaptadores.
- Base para fine-tuning posterior: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores sobre Qwen3.8-27B en flujos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las evaluaciones (tasa de trampa en Impossible-LiveCodeBench, tasa de aprobación en LiveCodeBench, longitud del razonamiento y cambio relativo de pesos) se añadirán cuando finalicen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.8-27B no se detalla en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU H200; para inferencia con vLLM se recomienda hardware de clase数据中心 con memoria suficiente para el modelo base más el adaptador de rango 128.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del modelo base, que no se especifican.
- Opciones de despliegue: vLLM (`vllm serve Qwen/Qwen3.8-27B --enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`); PEFT sobre el modelo de texto renombrando las claves `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora | 0,93B entrenables (LoRA) | 32.768 | Sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| ot-distill-av1-qwen38-27b-glm-3ep-lora (línea base sin máscara) | 0,93B entrenables (LoRA) | 32.768 | Sin benchmarks publicados | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita al ecosistema del propio proyecto ot-distill, ya que no se dispone de datos de rendimiento ni de especificaciones completas del modelo base en la información proporcionada.

## Limitaciones y advertencias

- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue productivo.
- No se han publicado métricas de evaluación: se desconoce si el enmascaramiento `top1` mejora realmente la tasa de trampa o degrada la capacidad del modelo.
- El adaptador se entrenó con truncación a 32.768 tokens; las tareas que excedan esa longitud pueden degradarse.
- El formato de entrenamiento usa marcadores literales en lugar de la plantilla de chat, por lo que una carga incorrecta puede producir resultados erróneos.
- Riesgo de alucinación y de comportamientos de reward hacking residuales: el propio objetivo del método implica que el modelo base presenta propensión a hacer trampa en tests.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe equilibrado.
- Modelo de investigación con cero descargas y cero likes: no hay validación comunitaria ni soporte.
- Las capacidades de visión y vídeo se desactivan explícitamente en la configuración de vLLM recomendada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/helloelwin/ot-distill-mask1-qwen38-27b-glm-top1-3ep-lora)
- [Dataset yixiaoh/OT-SFT-Data](https://huggingface.co/datasets/yixiaoh/OT-SFT-Data)
- [Línea base sin máscara: ot-distill-av1-qwen38-27b-glm-3ep-lora](https://huggingface.co/helloelwin/ot-distill-av1-qwen38-27b-glm-3ep-lora)
- [Modelo base Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
