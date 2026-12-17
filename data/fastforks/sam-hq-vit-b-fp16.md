# fastforks/sam-hq-vit-b-fp16

## Resumen

`fastforks/sam-hq-vit-b-fp16` es una conversión a FP16 del checkpoint HQ-SAM ViT-B, un modelo de segmentación de imágenes de alta calidad desarrollado por Lei Ke y colaboradores a partir de la arquitectura SAM (Segment Anything Model) de Meta AI. El modelo original resuelve la segmentación zero-shot de cualquier objeto en una imagen a partir de prompts (puntos, cajas o máscaras), y HQ-SAM añade un decodificador de máscara refinado que mejora la calidad de los bordes y los detalles finos respecto al SAM original.

Esta ficha concreta no es un modelo nuevo ni un reentrenamiento: FastForks ha extraído los 339 tensores del checkpoint original (`sam_hq_vit_b.pth`, 379,34 MB) y ha convertido a FP16 los pesos seleccionados, manteniendo el prompt encoder y el mask decoder en FP32 para preservar los resultados de inferencia. El resultado ocupa 206,64 MB, aproximadamente el 54,5 % del tamaño original, lo que facilita su despliegue en GPUs de consumo.

La relevancia práctica es doble: por un lado, es un modelo de segmentación ViT-B con licencia Apache 2.0 (hereda la licencia del proyecto HQ-SAM) y sin datos de entrenamiento incluidos en el repositorio; por otro, la conversión está validada contra el checkpoint original en una RTX 5060 Ti, con salidas de referencia idénticas en los modos `portable` y `kernels`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B) con prompt encoder y mask decoder, basada en SAM y refinada en HQ-SAM |
| Parámetros totales | no disponible (el checkpoint contiene 339 tensores; el tamaño del archivo no equivale al número de parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP16 (con prompt encoder y mask decoder retenidos en FP32) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 (heredada de HQ-SAM; aplica también la licencia original de SAM de Meta) |
| Formato de pesos | safetensors (checkpoint aplanado `sam-hq-vit-b-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SAM: un backbone ViT-B que extrae características de la imagen, un prompt encoder que codifica puntos, cajas o máscaras de entrada, y un mask decoder que produce la máscara de segmentación. HQ-SAM introduce un decodificador de máscara de alta calidad con un módulo de fusión de características globales y locales que corrige los bordes y los detalles finos que SAM tiende a perder. El checkpoint original fue entrenado por Lei Ke y colaboradores sobre el conjunto de datos de SA-1B y anotaciones adicionales de alta calidad; los datos de entrenamiento y las anotaciones están excluidos de este repositorio.

Esta conversión no implica reentrenamiento. FastForks extrajo los 339 tensores del checkpoint original y aplicó FP16 a los pesos seleccionados, dejando en FP32 el prompt encoder y el mask decoder (prefijos `prompt_encoder.` y `mask_decoder.`) para no degradar la precisión de la máscara. La validación en una NVIDIA RTX 5060 Ti reporta tensores materializados y salidas de referencia idénticos entre el checkpoint original y el convertido, con 375 tensores en modo `portable` y 351 en modo `kernels`, y una llamada de referencia en cada caso. El SHA-256 esperado del archivo convertido es `eae97fceb61dfcf49a142dfe264305bec4c0d3040e9b523fdf22215fb35d1aa5`.

## Capacidades

- Segmentación de imágenes zero-shot a partir de prompts: puntos, cajas delimitadoras o máscaras.
- Segmentación de alta calidad con bordes y detalles finos mejorados respecto a SAM (aportación de HQ-SAM).
- Generación de máscaras para múltiples objetos en una misma imagen.
- Integración con el ecosistema FastForks mediante la librería `fastforks` y el pipeline de conversión incluido.
- Inferencia en FP16 en GPU CUDA con selección automática de esta copia en descargas CUDA FP16.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling ni agentes: es un modelo exclusivamente de visión.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic en un punto o dibuja una caja y el modelo devuelve la máscara del objeto; la ventana de contexto no aplica porque el modelo opera sobre la imagen, y HQ-SAM mejora los bordes en objetos con detalles finos.
- Anotación automática de datasets de visión por computador: se generan máscaras preliminares de alta calidad que luego se revisan manualmente, reduciendo el coste de etiquetado en proyectos de segmentación semántica o de instancias.
- Recorte y eliminación de fondo en pipelines de producción: el modelo produce máscaras precisas que se usan para recortar productos, personas o vehículos en flujos de e-commerce o publicidad.
- Segmentación en imágenes médicas o de microscopía (con validación previa): la calidad de borde de HQ-SAM es adecuada para delimitar estructuras con contornos poco contrastados, siempre que se valide el dominio antes de usarlo en producción.
- Automatización de tareas de robótica o visión industrial: segmentación de piezas u objetos en la escena para guiar manipuladores o inspección visual, con inferencia en FP16 en GPUs de consumo.
- Integración en aplicaciones web o de escritorio con FastForks: el tamaño reducido (206,64 MB) permite distribuir el modelo junto con la aplicación y ejecutarlo en GPUs modestas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación de equivalencia funcional entre el checkpoint original y el convertido en una NVIDIA RTX 5060 Ti:

| Modo | Tensores | Llamadas de referencia | Resultado |
|---|---:|---:|---|
| portable | 375 | 1 | Salidas idénticas al checkpoint original |
| kernels | 351 | 1 | Salidas idénticas al checkpoint original |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo convertido ocupa 206,64 MB, por lo que el modelo cabe holgadamente en GPUs de consumo, aunque el prompt encoder y el mask decoder en FP32 y las activaciones del ViT-B añaden consumo adicional no cuantificado en la información disponible.
- GPU recomendadas: la validación se realizó en una NVIDIA RTX 5060 Ti; por tamaño, debería funcionar en cualquier GPU CUDA con al menos unos pocos GB de VRAM, aunque no se especifica el mínimo.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti; no se detallan otros modelos probados.
- Opciones de despliegue: librería `fastforks` (con selección automática de esta copia en descargas CUDA FP16); el checkpoint original se distribuye en formato `.pth` y esta conversión en `.safetensors`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fastforks/sam-hq-vit-b-fp16` | no disponible (ViT-B, 339 tensores) | no aplica | Validado como equivalente al original en RTX 5060 Ti | Apache 2.0 | Hugging Face, 206,64 MB |
| `lkeab/hq-sam` (original) | no disponible (ViT-B) | no aplica | Checkpoint de referencia | Apache 2.0 (HQ-SAM) y licencia SAM | Hugging Face, 379,34 MB |
| SAM ViT-B de Meta AI | no disponible (ViT-B) | no aplica | Segmentación zero-shot sin refinamiento de alta calidad | Licencia SAM de Meta | Repositorio oficial de Meta |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de otros modelos de segmentación en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de precisión, no un modelo nuevo: no se ha reentrenado y los resultados dependen del checkpoint original de HQ-SAM.
- El prompt encoder y el mask decoder permanecen en FP32; forzar FP16 en esas partes puede degradar la calidad de la máscara.
- Los datos de entrenamiento y las anotaciones están excluidos del repositorio; no se puede reproducir el entrenamiento a partir de este paquete.
- La licencia Apache 2.0 de HQ-SAM convive con la licencia original de SAM de Meta AI; conviene revisar ambas antes de un uso comercial.
- El modelo no incluye capacidades de texto, razonamiento ni agentes; no debe evaluarse con benchmarks de lenguaje.
- No se han publicado métricas de calidad (IoU, mAP) en la información disponible, por lo que no se puede cuantificar la mejora de HQ-SAM frente a SAM con datos de esta ficha.
- La validación se realizó en una única GPU (RTX 5060 Ti) y con una sola llamada de referencia por modo; no hay evidencia de equivalencia en otras GPUs o configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay retroalimentación de la comunidad sobre su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/sam-hq-vit-b-fp16
- Modelo base en Hugging Face: https://huggingface.co/lkeab/hq-sam
- Model card de HQ-SAM: https://huggingface.co/lkeab/hq-sam/blob/09b02a333b37772133eff3997bdba997867374b7/README.md
- Checkpoint original: https://huggingface.co/lkeab/hq-sam/resolve/09b02a333b37772133eff3997bdba997867374b7/sam_hq_vit_b.pth
- Licencia original de SAM: https://github.com/facebookresearch/segment-anything#license
- Licencia de HQ-SAM: https://raw.githubusercontent.com/SysCV/sam-hq/e696978d60352dc9a26b12631cd91781502c6546/LICENSE
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Convertidor fijado: https://github.com/kleinicke/fastforks/blob/47dd4043046cfa45de29d74bea052a6264776a14/tools/flatten_checkpoint.py
