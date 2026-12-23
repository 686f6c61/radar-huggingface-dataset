# locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-7

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-7` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El entrenamiento utiliza el subconjunto `qwen` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de `Lego-X/Terminal-Lego-Traj-8k`, con trayectorias generadas por el modelo profesor Qwen3.5-Plus.

El modelo conserva la arquitectura del checkpoint original Qwen3.5-9B (etiquetado como `qwen3_5` con pipeline `image-text-to-text`, aunque la model card indica `text-generation` y la ficha se centra en texto). Se han actualizado todos los parámetros de texto y la cabeza de salida durante el entrenamiento, mientras que los pesos de visión y de predicción multi-token permanecen congelados. La relevancia principal radica en su especialización en generación de comandos y flujos de trabajo de terminal, un nicho poco cubierto por los modelos generalistas.

El paquete corresponde a la época 7 de una ejecución de entrenamiento compartida con las épocas 1 y 3, con 4.634 pasos de optimizador y 65,8 millones de tokens supervisados acumulados. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (etiqueta `qwen3_5`), con módulo de visión y predicción multi-token congelados durante el SFT |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (secuencia máxima de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 19,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con módulo de visión y predicción multi-token. El ajuste fino supervisado actualizó todos los parámetros de texto y la cabeza de salida, dejando intactos los pesos de visión y de predicción multi-token. Solo los tokens de contenido del asistente y de fin de turno contribuyeron a la pérdida.

El entrenamiento se realizó sobre el subconjunto `qwen` de `locodoco/terminal-lego-qwen35-matched-5296`, con 5.296 tareas por época, 7 épocas completadas, 4.634 pasos de optimizador, 180.284.412 tokens de entrada y 65.829.246 tokens supervisados acumulados. Se usó AdamW con β = (0,9; 0,95), sin decaimiento de peso, tasa de aprendizaje con 34 pasos de calentamiento hasta 1e-5 y decaimiento coseno por época, y un tamaño de lote global de 8 trayectorias. El profesor utilizado para generar las trayectorias fue Qwen3.5-Plus.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Generación de comandos y flujos de trabajo de terminal, especialidad principal del ajuste.
- Razonamiento paso a paso en tareas de línea de comandos (uso recomendado con `enable_thinking=False` para coincidir con el entrenamiento).
- Capacidad multimodal heredada del checkpoint base (módulo de visión presente pero congelado durante el SFT).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento sobre trayectorias de terminal sugiere uso en flujos secuenciales, pero no se documenta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo genera comandos de shell a partir de instrucciones en lenguaje natural, aprovechando su entrenamiento específico sobre trayectorias de terminal para reducir errores de sintaxis en herramientas como bash, git o docker.
- Automatización de tareas de administración de sistemas: puede producir secuencias de comandos para diagnóstico, gestión de ficheros o monitorización, integrándose en scripts que validen la salida antes de ejecutarla en un entorno aislado.
- Generación de scripts de CI/CD: el modelo puede redactar pipelines y comandos de construcción a partir de descripciones, con la ventaja de haber visto trayectorias reales de terminal durante el SFT.
- Soporte técnico de segundo nivel: con 16.384 tokens de contexto, puede mantener conversaciones multi-turno con historiales de errores y salidas de consola extensas para proponer soluciones.
- Formación y documentación técnica: generación de ejemplos comentados de comandos y explicaciones paso a paso para manuales internos o tutoriales.
- Depuración asistida: a partir de un mensaje de error y el contexto de la sesión, el modelo propone comandos de diagnóstico y corrección, útil en entornos de desarrollo integrados o terminales web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): no disponible de forma verificada; el tamaño del repositorio es de 19,3 GB, lo que orienta a un requisito de memoria en torno a esa cifra más el overhead de activaciones, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el modelo se distribuye en safetensors para la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-7 | 9B (no verificado) | 16.384 (entrenamiento) | Terminal (SFT sobre trayectorias) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Generalista multimodal | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un SFT sobre trayectorias de un modelo profesor, puede heredar sesgos de Qwen3.5-Plus y del dataset Terminal-Lego.
- Riesgo de alucinación: la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado, lo que implica riesgo de comandos incorrectos o peligrosos.
- Limitaciones de contexto e idioma: la secuencia máxima de entrenamiento es de 16.384 tokens; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint base; los pesos han sido modificados mediante SFT, pero la licencia no impone restricciones adicionales documentadas.
- Caveats para producción: el modelo está pensado para coincidir con el entrenamiento usando la plantilla de chat de Qwen3.5 con `enable_thinking=False`; el paquete excluye el estado del optimizador y los registros de entrenamiento; las épocas 1, 3 y 7 comparten ejecución, por lo que la época 7 no es un entrenamiento independiente.

## Enlaces

- Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Dataset origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
