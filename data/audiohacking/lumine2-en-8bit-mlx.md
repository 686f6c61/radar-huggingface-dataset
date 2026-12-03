# audiohacking/Lumine2-EN-8bit-mlx

## Resumen

Lumine2-EN-8bit-mlx es una conversión cuantizada a 8 bits del modelo LumineResearch/Lumine2-EN, un fine-tune de Qwen/Qwen3.5-9B orientado a tareas de agente en videojuegos y comprensión de imagen y texto. La conversión la firma el usuario audiohacking y está pensada para ejecutarse sobre Apple Silicon mediante la librería mlx-vlm, aprovechando el backend Metal de MLX. No se trata de un nuevo fine-tune, sino de una conversión de precisión del checkpoint publicado: misma arquitectura, mismos pesos, menor huella de memoria.

El modelo base pertenece a la familia Qwen3.5 con aproximadamente 9.400 millones de parámetros y una torre de visión, lo que lo sitúa en la categoría de modelos multimodales de tamaño medio. Su pipeline declarado es image-text-to-text y sus idiomas soportados son inglés y chino. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, lo que resulta relevante para equipos que quieran integrarlo en productos.

La relevancia de esta ficha concreta está en la cuantización: reduce el peso de 9.672 GiB en el repo a un formato 8-bit con grupo de 64 y esquema affine, incluyendo el tronco de lenguaje, las dos matrices de vocabulario, la torre de visión y el bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. El bloque MTP se distribuye en el subdirectorio `mtp/` con `model_type: qwen3_5_mtp` y debe cargarse por separado del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5, con torre de visión y bloque MTP para decodificación especulativa |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, group size 64, affine (MLX) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 9.672 GiB incluyendo `mtp/` |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Qwen/Qwen3.5-9B, por lo que hereda la arquitectura transformer de esa familia con un codificador visual acoplado para entrada image-text-to-text. El checkpoint incluye un bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa: predice varios tokens por paso y el modelo principal los verifica, lo que en la práctica reduce la latencia de generación. En esta conversión MLX, el MTP se separa en el directorio `mtp/` con `model_type: qwen3_5_mtp` y se carga de forma independiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el fine-tune de Lumine2-EN. La model card de esta conversión solo documenta el proceso de cuantización: 8 bits, grupo de 64, esquema affine, aplicado al tronco de lenguaje, ambas matrices de vocabulario, la torre de visión y el bloque MTP. No se introducen cambios en los pesos más allá de la reducción de precisión.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text), adecuada para entradas visuales junto a instrucciones.
- Razonamiento orientado a agentes de videojuego, según la etiqueta `game-agent` del modelo base.
- Decodificación especulativa mediante el bloque MTP incluido, que acelera la generación al predecir varios tokens por paso.
- Ejecución nativa en Apple Silicon mediante MLX y mlx-vlm, con backend Metal.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes de videojuego: el modelo base está etiquetado como `game-agent`, por lo que puede emplearse para interpretar capturas de pantalla del juego y decidir la siguiente acción en un bucle de agente, aprovechando la entrada multimodal y el bloque MTP para reducir la latencia por paso.
- Asistencia visual en escritorio Mac: con mlx-vlm sobre Apple Silicon, se puede desplegar localmente para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin enviar datos a la nube.
- Prototipado rápido en portátiles con chip Apple: la cuantización 8-bit permite cargar el modelo en memoria unificada de equipos de gama alta, lo que facilita iterar sobre prompts y flujos multimodales sin infraestructura GPU dedicada.
- Análisis de imágenes en pipelines de investigación: integrable en scripts Python con MLX para clasificar, describir o extraer texto de lotes de imágenes en entornos donde no se dispone de CUDA.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad entre el checkpoint original en bf16 y esta versión 8-bit en tareas de visión y lenguaje.
- Demos interactivas en local: al no requerir servidor externo, encaja en aplicaciones de escritorio o notebooks que necesiten un modelo multimodal con licencia Apache-2.0 y sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 9.672 GiB en pesos 8-bit, por lo que se necesita al menos esa cantidad de memoria libre más el overhead de activaciones y del bloque MTP. En la práctica, un equipo con 16 GB de memoria unificada es el mínimo razonable; 24 GB o más deja margen para contexto largo.
- GPU recomendadas: Apple Silicon exclusivamente (M1 Pro/Max/Ultra, M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). El formato MLX no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada suficiente; no aplica a GPU discretas convencionales por el backend MLX.
- Opciones de despliegue: mlx-vlm como vía principal; el bloque MTP se carga por separado desde `mtp/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la información proporcionada. La presencia del drafter MTP sugiere una mejora de latencia frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/backend | Notas |
|---|---|---|---|---|---|
| Lumine2-EN-8bit-mlx | 9,41 B | no disponible | Apache-2.0 | safetensors MLX 8-bit | Conversión de Lumine2-EN para Apple Silicon |
| LumineResearch/Lumine2-EN | no disponible | no disponible | Apache-2.0 | safetensors (bf16 presumiblemente) | Modelo base original, fine-tune de Qwen3.5-9B |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | no disponible | safetensors, GGUF (según distribución) | Modelo preentrenado del que deriva Lumine2-EN |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino de forma declarada; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización 8-bit con grupo de 64 introduce una degradación de precisión respecto al checkpoint original, no cuantificada en la model card.
- El bloque MTP debe cargarse por separado; una carga incorrecta o su omisión desactiva la decodificación especulativa y puede afectar a la latencia esperada.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores NVIDIA sin reconversión.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9 B, especialmente en tareas de razonamiento visual complejo o contextos largos.
- No se documentan sesgos específicos del fine-tune ni del modelo base en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B por si impusieran requisitos adicionales.
- El modelo tiene 37 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad, lo que aconseja evaluarla en el caso de uso concreto antes de producción.

## Enlaces

- [audiohacking/Lumine2-EN-8bit-mlx en Hugging Face](https://huggingface.co/audiohacking/Lumine2-EN-8bit-mlx)
- [LumineResearch/Lumine2-EN (modelo base)](https://huggingface.co/LumineResearch/Lumine2-EN)
- [Qwen/Qwen3.5-9B (modelo preentrenado de origen)](https://huggingface.co/Qwen/Qwen3.5-9B)
- [mlx-vlm (librería de inferencia)](https://github.com/Blaizzy/mlx-vlm)
