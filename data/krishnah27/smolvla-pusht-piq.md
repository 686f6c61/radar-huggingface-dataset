# krishnah27/smolvla-pusht-piq

## Resumen

`krishnah27/smolvla-pusht-piq` es un experimento de aprendizaje publicado en Hugging Face por el usuario krishnah27 que implementa una política robótica de tipo vision-language-action (VLA) construida manualmente sobre un adaptador LoRA de SmolLM2-135M-Instruct. Combina el modelo de lenguaje congelado con un codificador de visión también congelado, una proyección multimodal y una pequeña cabeza MLP que predice acciones continuas (7 valores por paso), entrenada mediante aprendizaje por imitación sobre la tarea PushT.

El autor advierte explícitamente de que **no** se trata de la arquitectura oficial SmolVLA pese al nombre del repositorio: es un proyecto didáctico pensado para estudiar el flujo de código de un pipeline VLA, no para controlar un robot real. El repositorio ocupa 1,7 GB y contiene el adaptador LoRA, los pesos del codificador de visión, la proyección y la cabeza de acción.

Su relevancia actual es acotada pero ilustrativa: muestra cómo montar un VLA mínimo con un LLM de 135 millones de parámetros y PEFT/LoRA, un patrón cada vez más común para prototipado de robótica de bajo coste en hardware de consumo. No publica tasas de éxito ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en LoRA sobre SmolLM2-135M-Instruct + codificador de visión congelado + proyección + cabeza MLP |
| Parametros totales | 135 M en el modelo base; parámetros del adaptador y de las cabezas no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | carga en 4 bits (según `config.json`); no se detallan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`) y archivos PyTorch `.bin` (`vision_encoder.bin`, `vision_proj.bin`, `action_head.bin`) |
| Entrada de imagen | 224 píxeles (según `config.json`) |
| Cabeza de acción | MLP con tamaño oculto 128, 7 valores de acción, una acción por paso |
| Tasa de aprendizaje de entrenamiento | 5e-5 |
| Librería | PEFT |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje manual de tres piezas: un adaptador LoRA entrenado sobre SmolLM2-135M-Instruct (el LLM permanece congelado salvo el adaptador), un codificador de visión congelado que procesa imágenes de 224 px, y una proyección (`vision_proj`) que alinea las características visuales con el espacio del LLM. La cabeza de acción es una MLP con tamaño oculto 128 que emite 7 valores continuos, un vector de acción por paso de control.

El entrenamiento se realizó mediante aprendizaje por imitación (imitation learning) sobre la tarea PushT, con el adaptador LoRA inicializado sobre SmolLM2-135M-Instruct y una tasa de aprendizaje de 5e-5 según la configuración incluida. No se documentan el número de tokens, la composición del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Predicción de acciones continuas: emite un vector de 7 valores por paso a partir de observaciones visuales de 224 px.
- Procesamiento multimodal: integra un codificador de visión congelado con un modelo de lenguaje mediante una proyección entrenada.
- Aprendizaje por imitación: ajuste mediante LoRA (PEFT) sobre el modelo base, sin modificar los pesos originales del LLM.
- Uso en pipelines VLA: sirve como referencia para estudiar el camino de inferencia de un VLA mínimo.
- Capacidades generativas y de reasoning del LLM base: heredadas solo de forma parcial y no evaluadas en este adaptador.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es el objetivo del adaptador).
- Capacidades multilingües: no documentadas; dependen del modelo base y no han sido evaluadas.

## Casos de uso

- Estudio de pipelines VLA mínimos: usar el repositorio para inspeccionar cómo se conectan un LLM LoRA, un codificador de visión congelado y una cabeza MLP que emite acciones, con 135 M de parámetros y un adaptador reutilizable.
- Docencia en robótica con LLM de bajo coste: emplearlo como laboratorio guiado donde el alumnado reproduce el flujo de proyección visual y acción continua sobre PushT sin necesidad de GPUs de gran capacidad.
- Prototipos de reproducción de la tarea PushT: ejecutar el pipeline sobre el dataset PushT para validar integración de observaciones visuales de 224 px y salidas de 7 dimensiones, teniendo en cuenta que no hay tasa de éxito publicada.
- Validación de una cabeza MLP de acción: usar el módulo `action_head.bin` (hidden size 128, 7 valores) como punto de partida para experimentar con tamaños de capa o funciones de pérdida alternativas.
- Integración con herramientas PEFT: comprobar compatibilidad de adaptadores LoRA creados manualmente con `peft` y `transformers` para flujos de carga en 4 bits.
- Referencia de configuraciones de entrenamiento: reutilizar la configuración (LR 5e-5, 224 px, 4 bits) como línea base reproducible en tareas de imitación similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica tasa de éxito y que el modelo no debe emplearse para controlar un robot real.

## Requisitos de hardware

- VRAM estimada: el modelo base de 135 M en 4 bits cabe en menos de 1 GB; el repositorio ocupa 1,7 GB en disco, pero el tamaño en VRAM de las cabezas y el codificador de visión no está documentado.
- GPU recomendadas: cualquier GPU de consumo reciente es suficiente; no se documentan requisitos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, con amplio margen, al ser un modelo de 135 M con adaptador LoRA y carga en 4 bits.
- Opciones de despliegue: PEFT + `transformers` según la librería declarada; vLLM, llama.cpp, Ollama o TGI no están documentados en el repositorio.
- Latencia y throughput estimados: no disponibles.
- Advertencia de carga: los archivos `.bin` y `.pt` son PyTorch y deben cargarse con `weights_only=True`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Razón |
|---|---|---|---|---|
| krishnah27/smolvla-pusht-piq | 135 M (base) | no disponible | no disponible | Proyecto didáctico de VLA, sin benchmarks |
| SmolLM2-135M-Instruct | 135 M | no disponible en esta ficha | no disponible | Modelo base subyacente; no es VLA |
| SmolVLA oficial | no disponible | no disponible | no disponible | Arquitectura oficial referenciada por el autor; este repo no la implementa |

No se dispone de más alternativas comparables en la información proporcionada. No hay tasas de éxito ni métricas publicadas para comparar.

## Limitaciones y advertencias

- No es la arquitectura oficial SmolVLA: el autor advierte que el nombre del repositorio puede inducir a confusión.
- No se publica tasa de éxito; la model card recomienda explícitamente usarlo para estudiar el código y no para controlar un robot real.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de alucinación no evaluado; el adaptador no fue entrenado para tareas de chat o generación abierta.
- Idiomas no documentados; el comportamiento multilingüe depende de SmolLM2-135M-Instruct y no ha sido validado.
- Los archivos `.bin` y `.pt` son PyTorch y requieren cargarse con `weights_only=True` por seguridad.
- Modelo con un único dominio (PushT); la transferencia a otras tareas robóticas no está demostrada.
- Repositorio con pocas descargas (20) y ningún "like": no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/krishnah27/smolvla-pusht-piq
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
