# gatilin/molmoweb2-4b-sft1-vision-encoder

## Resumen

MolmoWeb 2 4B SFT stage 1 vision encoder es un componente extraido de forma no oficial del modelo multimodal `allenai/molmoweb2_4B_stage1`, publicado por el usuario `gatilin`. No se trata de un modelo completo, sino de un export independiente del codificador visual y del merger (297 tensores `model.visual.*`) que forman parte de la arquitectura multimodal de MolmoWeb 2. El componente conserva nombres y valores de los tensores originales y se carga mediante la clase oficial `Qwen3_5VisionModel` de Transformers.

Su relevancia es acotada: sirve para investigadores que quieran reutilizar el codificador visual de MolmoWeb 2 de forma aislada (extraccion de caracteristicas de imagen, analisis de pesos entre etapas de entrenamiento) sin descargar el modelo completo. Con 333.514.240 parametros en pesos y un tamano de repositorio de 0,7 GB, es un componente ligero orientado a `image-feature-extraction`, no a inferencia generativa.

Al no incluir el modelo de lenguaje ni el pipeline multimodal completo, el componente no responde preguntas ni reproduce el comportamiento del modelo original: solo produce embeddings visuales a partir de la imagen procesada con el procesador y la configuracion del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual tipo transformer (clase `Qwen3_5VisionModel`) con patch embedder, bloques transformer y merger visual |
| Parametros totales | 333.514.240 (solo componente visual; el modelo base completo tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-feature-extraction |
| Modelo base | allenai/molmoweb2_4B_stage1 (revision 734667a9932b4b2ed649ef81c605401d0d61b83c) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El componente corresponde al submodulo visual de MolmoWeb 2 4B en su primera etapa de SFT (stage 1). Incluye 297 tensores bajo el prefijo `model.visual.*`: el patch embedder, los bloques transformer del codificador y el merger que proyecta las caracteristicas visuales al espacio del modelo de lenguaje. La clase de referencia es `Qwen3_5VisionModel` de Transformers, lo que indica que el codificador sigue el diseno visual de la familia Qwen 3.5.

Los pesos se almacenan en BF16 y se extrajeron de la revision fijada del modelo base. El autor documenta una comparacion entre etapas de entrenamiento (Qwen3.5-4B base, SFT stage 1, SFT stage 2 y RL): los cuatro exports tienen los mismos 297 nombres y formas de tensor, con 24 tensores identicos entre base y SFT1, 37 entre SFT1 y SFT2, y 51 entre SFT2 y RL; las diferencias absolutas medias ponderadas por elemento son aproximadamente 0,00018431, 0,00005905 y 0,00000986 respectivamente. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo fuente.

Como innovacion tecnica destacable, el loader reconstruye buffers RoPE no persistentes que no forman parte del checkpoint. La validacion publicada es un smoke test en CPU FP32 con una imagen de COCO128 redimensionada a 64x64 usando los ajustes de patch, normalizacion y merge del modelo fuente, con salidas finitas; no cubre el presupuesto de pixeles por defecto del procesador de imagen, video, modelo de lenguaje ni calidad end-to-end.

## Capacidades

- Extraccion de caracteristicas visuales (embeddings) a partir de imagenes procesadas con el procesador del modelo fuente.
- Codificacion de imagenes mediante patch embedder, bloques transformer y merger visual.
- Integracion con la clase oficial `Qwen3_5VisionModel` de Transformers mediante el helper `load_visual`.
- No incluye generacion de texto, razonamiento, codigo ni matematicas (requiere el modelo de lenguaje, no incluido).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues propias (es un componente de vision).
- No incluye modo thinking, audio ni video en el pipeline validado.
- No realiza recuperacion multimodal ni responde preguntas por si mismo.

## Casos de uso

- Extraccion de embeddings visuales para recuperacion de imagenes: el componente puede generar representaciones vectoriales de imagenes para indexarlas en un motor de busqueda vectorial, usando el procesador del modelo fuente para preprocesar las entradas.
- Analisis de pesos entre etapas de entrenamiento: investigadores pueden comparar los 297 tensores del codificador visual entre checkpoints (base, SFT1, SFT2, RL) para estudiar que partes del encoder cambian durante el ajuste, como documenta el propio autor.
- Reutilizacion del codificador visual en pipelines propios: equipos que quieran combinar el encoder de MolmoWeb 2 con otro modelo de lenguaje pueden cargar este componente como modulo de vision independiente y conectar su salida al LLM de su eleccion.
- Investigacion sobre representaciones visuales: permite estudiar las activaciones del merger y de los bloques transformer visuales sin cargar los 4B parametros del modelo completo, reduciendo el coste computacional del experimento.
- Prototipado de sistemas multimodal en CPU: el smoke test en CPU FP32 con imagenes de 64x64 demuestra que es viable ejecutar el encoder en entornos sin GPU para pruebas de integracion y validacion de forma de tensores.
- Auditoria de provenance y reproducibilidad: el repositorio incluye `extraction.json`, `tensor_mapping.json` y `validation.json` con hashes SHA-256 y mapeo de tensores, util para verificar la integridad de pesos en entornos regulados.
- Base para fine-tuning del encoder visual: al ser un componente aislado con licencia Apache 2.0, puede servir como punto de partida para ajustar el codificador visual en tareas especificas de vision sin arrastrar el resto del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es un smoke test en CPU FP32 con una imagen de COCO128 a 64x64 cuyas salidas fueron finitas; no se reportan metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en BF16 para los 333,5 M de parametros del componente; en FP32 el uso rondaria 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el componente aislado; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas reducidas.
- Opciones de despliegue: carga directa con Transformers mediante `Qwen3_5VisionModel` y el helper `load_visual`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo completo.
- Latencia y throughput estimados: no disponibles. El unico dato es que el smoke test en CPU FP32 proceso una imagen de 64x64 con salidas finitas, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/molmoweb2-4b-sft1-vision-encoder | 333,5 M (solo encoder visual) | no aplica | Componente visual extraido | apache-2.0 | Hugging Face |
| allenai/molmoweb2_4B_stage1 | 4B (modelo completo) | no disponible | Modelo multimodal completo | apache-2.0 | Hugging Face |
| Qwen3.5-4B (referencia visual) | no disponible | no disponible | Modelo multimodal | no disponible | no disponible |

La comparativa directa con otros codificadores visuales aislados no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es que este componente omite el modelo de lenguaje y el pipeline multimodal, por lo que no es funcionalmente equivalente.

## Limitaciones y advertencias

- No es un modelo completo: no genera texto, no responde preguntas y no reproduce el comportamiento del modelo fuente.
- Export no oficial: no esta publicado por los autores originales (AllenAI) y carece de soporte oficial.
- Validacion limitada: el unico test publicado usa una imagen de 64x64 en CPU FP32; no cubre el presupuesto de pixeles por defecto, video, modelo de lenguaje ni calidad de tarea end-to-end.
- Riesgo de alucinacion: no aplica directamente al componente (no genera texto), pero cualquier pipeline que lo combine con un LLM heredara los riesgos de ese LLM.
- Sesgos conocidos: no disponibles; dependen del dataset de entrenamiento del modelo fuente, no documentado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no aplica al ser un componente de vision; no se documentan idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la model card y la LICENSE del modelo fuente para los terminos completos.
- Caveat de produccion: el autor advierte que las diferencias de parametros entre etapas dependen de la precision almacenada y no establecen comportamiento de atencion, efectos causales de un paso de entrenamiento concreto ni rendimiento en tareas.
- Los buffers RoPE no persistentes se reconstruyen en el loader, por lo que la reproducibilidad depende de la implementacion de `Qwen3_5VisionModel` en Transformers.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/molmoweb2-4b-sft1-vision-encoder
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B_stage1
- Revision fijada del modelo base: https://huggingface.co/allenai/molmoweb2_4B_stage1/tree/734667a9932b4b2ed649ef81c605401d0d61b83c
- Comparativa de pesos entre etapas: comparisons/molmoweb_stage_weight_comparison.json y comparisons/molmoweb_stage_weight_comparison.png (incluidos en el repositorio del componente)
- Metadatos de extraccion y validacion: extraction.json, tensor_mapping.json, validation.json (incluidos en el repositorio del componente)
