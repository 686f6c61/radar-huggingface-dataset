# fastforks/sam-vit-h-fp16

## Resumen

`fastforks/sam-vit-h-fp16` es una conversión a FP16 del checkpoint original SAM ViT-H (Segment Anything Model, variante ViT-Huge) de Meta AI, publicada por el usuario `fastforks` dentro de su ecosistema de herramientas de inferencia. No es un modelo nuevo ni reentrenado: se trata de una extracción de los 594 tensores del checkpoint oficial `sam_vit_h_4b8939.pth` y la conversión selectiva de pesos a FP16, manteniendo el prompt encoder y el mask decoder en FP32 para preservar la fidelidad numérica de la inferencia.

El propósito es reducir el peso en disco y en memoria del modelo de segmentación: el checkpoint original ocupa 2564,55 MB y esta copia convertida ocupa 1302,34 MB (aproximadamente la mitad), lo que facilita su despliegue en GPUs con VRAM limitada. SAM es un modelo de segmentación de imágenes guiada por prompts (puntos, cajas, máscaras o texto en variantes posteriores) que produce máscaras de alta calidad sin necesidad de fine-tuning específico por dominio.

La relevancia de esta ficha radica en que documenta una variante de cuantización concreta de SAM ViT-H para el runtime FastForks, con validación numérica publicada por el autor frente al checkpoint original, y con licencia Apache 2.0 heredada del proyecto Segment Anything de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Huge) con prompt encoder y mask decoder, estilo Segment Anything (SAM) |
| Parametros totales | No disponible (el checkpoint original pesa 2564,55 MB; 594 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos seleccionados); prompt encoder y mask decoder retenidos en FP32 |
| Idiomas soportados | No disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | Apache 2.0 (heredada de Segment Anything de Meta AI) |
| Formato de pesos | Safetensors (`sam-vit-h-fp16.safetensors`, 1302,34 MB) |

## Arquitectura y entrenamiento

SAM ViT-H es un modelo de segmentación de imágenes basado en un backbone Vision Transformer de tamaño Huge (ViT-H). Sobre el backbone se añaden dos componentes: un prompt encoder que codifica las indicaciones del usuario (puntos, cajas, máscaras) y un mask decoder que genera las máscaras de segmentación. El modelo original fue entrenado por Meta AI sobre el dataset SA-1B, con más de mil millones de máscaras y once millones de imágenes, mediante un esquema de entrenamiento que combina prompts sintéticos y supervisión de máscaras.

Esta publicación no incluye reentrenamiento ni ajuste fino: el autor extrae los 594 tensores del checkpoint oficial `sam_vit_h_4b8939.pth`, los aplana a safetensors y convierte a FP16 los pesos seleccionados, dejando el prompt encoder y el mask decoder en FP32 (`--keep mask_decoder. prompt_encoder.`). El autor reporta validación en una NVIDIA RTX 5060 Ti: en los modos CUDA FP16 `portable` (692 tensores) y `kernels` (628 tensores), los tensores materializados y las salidas de referencia son idénticos entre el checkpoint original y la copia convertida. El script de conversión está fijado a un commit concreto y se distribuye bajo Apache 2.0 (`LICENSE-conversion`).

## Capacidades

- Segmentación de imágenes guiada por prompts: puntos, cajas delimitadoras y máscaras como entrada.
- Generación de máscaras de alta calidad sin fine-tuning específico por dominio (zero-shot segmentation).
- Segmentación interactiva multi-paso (refinamiento iterativo de la máscara con nuevos prompts).
- Segmentación automática de toda la imagen (generación de máscaras para todos los objetos, en el pipeline original de SAM).
- No soporta generación de texto, razonamiento, código, matemáticas, visión descriptiva ni tool calling.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.
- Capacidad de operar en FP16 con precisión numérica equivalente al checkpoint original según la validación del autor.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el modelo recibe puntos o cajas del usuario y devuelve máscaras precisas en tiempo real, aprovechando la reducción de memoria de la versión FP16 para ejecutarse en GPUs de consumo.
- Etiquetado automático de datasets de visión por computador: el pipeline de segmentación automática de SAM permite generar máscaras pseudoetiquetadas sobre imágenes sin anotar, acelerando la creación de datasets de entrenamiento.
- Segmentación en aplicaciones médicas o de microscopía: SAM ViT-H se usa como segmentador genérico de estructuras cuando no hay un modelo específico entrenado, con la ventaja de no requerir fine-tuning.
- Integración en pipelines de análisis de imagen por lotes: la reducción de 2564,55 MB a 1302,34 MB en disco y memoria permite procesar lotes en GPUs con 8-16 GB de VRAM donde el checkpoint original no cabría cómodamente.
- Prototipado de aplicaciones de recorte y edición (background removal, selección de objetos) en entornos con recursos limitados, usando el runtime FastForks con descarga automática de la variante FP16 en CUDA.
- Investigación en segmentación zero-shot: reproducir experimentos de SAM con menor huella de memoria manteniendo salidas idénticas al checkpoint original, según la validación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor únicamente reporta una validación de equivalencia numérica en una NVIDIA RTX 5060 Ti: en los modos CUDA FP16 `portable` (692 tensores) y `kernels` (628 tensores), las salidas de referencia coinciden entre el checkpoint original y la copia convertida. No se proporcionan métricas de calidad de segmentación (mIoU, Dice, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo de pesos ocupa 1302,34 MB, por lo que se requiere al menos esa cantidad más el overhead del runtime y de las activaciones (el autor valida en una RTX 5060 Ti, GPU de 16 GB).
- GPU recomendadas: NVIDIA RTX 5060 Ti (validada por el autor); cualquier GPU CUDA con suficiente VRAM para el checkpoint FP16.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM, aunque el autor solo documenta la validación en RTX 5060 Ti.
- Opciones de despliegue: runtime FastForks (librería `fastforks`); el autor indica que una descarga CUDA FP16 selecciona automáticamente esta copia. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/sam-vit-h-fp16` | No disponible (checkpoint original 2564,55 MB, 594 tensores) | No aplica (vision) | Sin benchmarks publicados; equivalencia numérica validada frente al original | Apache 2.0 | Hugging Face (fastforks) |
| SAM ViT-H original (`sam_vit_h_4b8939.pth`) | Mismo modelo, pesos FP32 | No aplica (vision) | Referencia oficial de Meta AI | Apache 2.0 | Descarga directa de Meta AI |
| SAM ViT-L / ViT-B originales | Versiones menores de SAM | No aplica (vision) | No disponible en esta ficha | Apache 2.0 | Descarga directa de Meta AI |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversión de precisión del checkpoint oficial de SAM ViT-H; cualquier limitación del SAM original aplica aquí.
- La conversión a FP16 puede introducir diferencias numéricas en casos no cubiertos por la validación del autor (solo se validaron dos modos CUDA FP16 en una RTX 5060 Ti).
- El prompt encoder y el mask decoder permanecen en FP32, por lo que la reducción de memoria no es total.
- No incluye imágenes ni anotaciones de entrenamiento; no es un modelo de lenguaje y no tiene capacidades de texto, código ni razonamiento.
- Licencia Apache 2.0 heredada del proyecto Segment Anything de Meta AI; el autor remite a la declaración de licencia del repositorio oficial y a los archivos LICENSE y NOTICE del repo.
- Requiere un runtime FastForks compatible que liste este archivo en la model card; no se documenta compatibilidad con otros runtimes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo habitual de SAM de segmentar objetos inexistentes o de producir máscaras de baja calidad en escenas complejas.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam-vit-h-fp16
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything/sam_vit_h_4b8939.pth
- Repositorio Segment Anything (Meta AI): https://github.com/facebookresearch/segment-anything
- Licencia original: https://raw.githubusercontent.com/facebookresearch/segment-anything/dca509fe793f601edb92606367a655c15ac00fdf/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversión (commit fijado): https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
