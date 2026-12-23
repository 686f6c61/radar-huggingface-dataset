# locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-3

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-3` es un ajuste fino supervisado (SFT) de `Qwen/Qwen3.5-27B` orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `glm` de un conjunto de datos emparejado derivado de `Lego-X/Terminal-Lego-Traj-8k`, con trayectorias generadas por el profesor GLM-5.

El modelo parte de una arquitectura multimodal image-text-to-text de Qwen3.5 (27B) y actualiza únicamente los parámetros de texto y la cabeza de salida, dejando intactos los pesos de visión y de predicción multi-token. El entrenamiento cubrió 3 épocas sobre 5.296 tareas por época, con 76,6 millones de tokens de entrada y 27,6 millones de tokens supervisados, y una secuencia máxima de 16.384 tokens.

Su relevancia es acotada: es un experimento de ajuste para ejecución de comandos y flujos de terminal, con licencia Apache 2.0 heredada del checkpoint base, pero sin métricas de evaluación publicadas ni datos de idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de Qwen3.5 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27B (según el nombre del checkpoint base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia máxima de entrenamiento: 16.384 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado de `Qwen/Qwen3.5-27B`, un modelo multimodal de la familia Qwen3.5 con pipeline `image-text-to-text`. El ajuste actualizó todos los parámetros del modelo de texto y la cabeza de salida; los pesos de visión y de predicción multi-token permanecieron sin cambios. La pérdida se calculó únicamente sobre el contenido del asistente y los tokens de fin de turno.

El entrenamiento usó 5.296 tareas por época durante 3 épocas completas, con 1.986 pasos de optimizador, 76.630.422 tokens de entrada y 27.632.178 tokens supervisados acumulados. Se empleó AdamW con β = (0,9; 0,95), sin decaimiento de peso, 34 pasos de calentamiento hasta una tasa de 1e-5 y decaimiento coseno por época, con un tamaño de lote global de 8 trayectorias. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento con el estado del optimizador arrastrado entre ellos. El paquete publicado incluye pesos de inferencia y activos del tokenizador, pero excluye el estado del optimizador y los registros de entrenamiento.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Qwen3.5.
- Ejecución de tareas de terminal basadas en texto, entrenadas sobre trayectorias de GLM-5.
- Uso recomendado con `enable_thinking=False` en la plantilla de chat para coincidir con las condiciones de entrenamiento.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque los pesos de visión no se ajustaron.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede generar secuencias de comandos para operaciones de sistema de archivos, gestión de paquetes o diagnóstico, aprovechando el ajuste sobre trayectorias de terminal.
- Asistente de línea de comandos en entornos de desarrollo: integrado en una CLI que propone comandos a partir de una descripción en lenguaje natural y deja la ejecución bajo confirmación del usuario.
- Generación de scripts de administración: para tareas repetitivas de despliegue o mantenimiento, con revisión humana previa a la ejecución en un entorno aislado.
- Depuración asistida de errores de shell: el modelo puede interpretar mensajes de error y proponer comandos correctivos, dado su entrenamiento en trayectorias de terminal.
- Pipelines de agentes de terminal: como componente de generación de acciones dentro de un bucle de agente que ejecuta comandos y retroalimenta la salida.
- Evaluación de ajustes SFT: como checkpoint de referencia para comparar el efecto de distintas épocas (1, 3 y 7) sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 55,6 GB, pero no se detalla el formato ni la cuantización de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints compatibles (`endpoints_compatible` en las etiquetas); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-3 | 27B (no verificado) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B | no disponible | no disponible | apache-2.0 | Hugging Face |
| locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-1 | 27B (no verificado) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (misma ejecución de entrenamiento) |
| locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-7 | 27B (no verificado) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (misma ejecución de entrenamiento) |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni evaluaciones de rendimiento; no hay evidencia cuantitativa de mejora frente al modelo base.
- El modelo está ajustado para generar comandos de terminal; el propio autor recomienda revisar los comandos generados antes de ejecutarlos y hacerlo en un entorno aislado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado; en tareas de terminal, comandos incorrectos pueden tener efectos destructivos.
- Idiomas soportados: no declarados.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante SFT.
- Los pesos de visión y de predicción multi-token no se ajustaron, por lo que las capacidades multimodales no se han adaptado a las tareas de terminal.
- El paquete excluye el estado del optimizador y los registros de entrenamiento, lo que limita la reproducibilidad completa del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Conjunto de datos de origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88
