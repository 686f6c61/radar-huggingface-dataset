# aliRafik/sam3.1_pet_merged_16bit_Segment_Cats

## Resumen

SAM 3.1 Pet Segmentation (Cats & Dogs) es un modelo de segmentación semántica de imagen guiada por texto, desarrollado por Ali Rafik como un ajuste fino del modelo base `unsloth/sam3.1`. Resuelve un problema muy concreto: segmentar gatos y perros en imágenes a partir de un prompt textual simple (`"cat"` o `"dog"`), devolviendo una máscara binaria del animal. El modelo está pensado para tareas de recorte automático, eliminación de fondo y pipelines de visión por computador centrados en mascotas.

Técnicamente es un modelo visión-lenguaje de la familia SAM 3.1 con 840.376.374 parámetros (unos 840 M), sobre el que se aplicó un adaptador LoRA (`r=8`, `lora_alpha=16`) que posteriormente se fusionó en los pesos base, dando lugar a un checkpoint único en precisión de 16 bits (bfloat16/float16) publicado en formato safetensors. El repositorio ocupa 1,7 GB y se carga con la librería `transformers` mediante `Sam3Model` y `Sam3Processor`.

Su innovación principal no es arquitectónica sino de entrenamiento: una estrategia de pares negativos (50 % de las muestras con prompt incorrecto y máscara vacía) que reduce drásticamente los falsos positivos. Si se le pide "dog" en una imagen de un gato, el modelo tiende a devolver una máscara vacía en lugar de alucinar una segmentación. Es relevante ahora porque demuestra cómo un ajuste fino pequeño y barato (10 épocas, batch 4, 2.944 imágenes) sobre un modelo fundacional de segmentación puede especializarse con un comportamiento controlado ante prompts erróneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de segmentación semántica (SAM 3.1) con adaptador LoRA fusionado |
| Parametros totales | 840.376.374 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (publicado en 16 bits: bfloat16/float16) |
| Idiomas soportados | inglés (prompts de texto) |
| Licencia | Apache 2.0 (según model card; el campo de licencia del repo HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/sam3.1`, un modelo fundacional de segmentación guiada por texto, y añade un adaptador LoRA con rango 8, `lora_alpha=16` y dropout 0,05 aplicado a las capas de atención de la torre de visión (Q/V). El adaptador se fusionó en los pesos base, por lo que el checkpoint final es un modelo denso de 840 M de parámetros sin capas adicionales en tiempo de inferencia. La precisión usada es bfloat16 en entrenamiento con precisión mixta.

El entrenamiento se realizó sobre el Oxford-IIIT Pet Dataset (unas 2.944 imágenes de entrenamiento, 37 razas), convirtiendo los trimaps en máscaras binarias (primer plano = 1, fondo = 0). La innovación clave es la estrategia de pares negativos: el 50 % de las muestras emparejan la imagen con el prompt correcto y la máscara real, y el otro 50 % emparejan la imagen con el prompt incorrecto (por ejemplo, "dog" para una imagen de gato) y una máscara vacía. Se entrenó durante 10 épocas, batch size 4, learning rate 1e-4, optimizador AdamW y función de pérdida BCE + Dice. La evaluación se hizo sobre un 10 % de holdout (150 imágenes) con métricas IoU y coeficiente Dice.

## Capacidades

- Segmentación semántica de imagen guiada por texto con prompts simples (`"cat"` o `"dog"`).
- Generación de máscaras binarias de primer plano del animal, redimensionables a la resolución original de la imagen.
- Supresión de falsos positivos ante prompts incorrectos: devuelve máscara vacía cuando la clase pedida no está presente.
- Recorte automático y eliminación de fondo centrados en gatos y perros.
- Integración con la API de `transformers` (`Sam3Model`, `Sam3Processor`) y salida en el campo `semantic_seg`.
- Capacidades multilingües: no disponibles; los prompts están pensados en inglés.
- Tool calling, agentes, razonamiento multi-paso, thinking mode, audio o visión general: no disponibles (el modelo es específico de segmentación).

## Casos de uso

- Recorte automático de mascotas para apps de fotografía: se pasa la imagen y el prompt `"cat"` o `"dog"` y se obtiene la máscara para recortar al animal, aprovechando la salida `semantic_seg` redimensionada a la resolución original.
- Eliminación de fondo en e-commerce de artículos para mascotas: la máscara binaria permite separar al animal del fondo y generar imágenes de catálogo con fondo transparente o uniforme.
- Moderación y clasificación de contenido en plataformas de adopción: segmentar y verificar la presencia de gato o perro en fotos subidas por usuarios, con la ventaja de que el modelo devuelve máscara vacía si la clase no está presente.
- Preprocesado en pipelines de visión por computador: generar máscaras de mascotas como paso previo a modelos de reconocimiento de raza, estimación de pose o análisis de condición corporal.
- Automatización de edición fotográfica por lotes: procesar carpetas de imágenes con prompts fijos y aplicar recortes o desenfoques de fondo de forma desatendida.
- Investigación en segmentación guiada por texto: servir como punto de partida o referencia para estudiar el efecto de estrategias de pares negativos en la calibración de modelos de segmentación.
- Filtrado de imágenes en datasets: descartar o etiquetar imágenes que no contienen gatos ni perros mediante la detección de máscaras vacías.

## Benchmarks y rendimiento

La model card menciona evaluación sobre un 10 % de holdout del Oxford-IIIT Pet Dataset (150 imágenes) con métricas IoU y coeficiente Dice, pero el texto proporcionado se interrumpe en la sección de resultados ("By fi") y no incluye las cifras. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible.

| Metrica | Resultado |
|---|---|
| IoU (holdout 150 imágenes) | no disponible |
| Coeficiente Dice (holdout 150 imágenes) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en 16 bits, los 840 M de parámetros ocupan aproximadamente 1,7 GB de pesos; con activaciones y buffers de imagen, se puede estimar un uso de 3-5 GB de VRAM para resoluciones habituales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en 16 bits; con cuantización a 8 bits o inferior el requisito bajaría, aunque no se publican checkpoints cuantizados.
- Opciones de despliegue: `transformers` con PyTorch (ruta oficial mostrada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además están orientadas a modelos de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliRafik/sam3.1_pet_merged_16bit_Segment_Cats | 840 M | imagen + prompt de texto | Gatos y perros (Oxford-IIIT Pet) | Apache 2.0 | Hugging Face, 25 descargas |
| unsloth/sam3.1 (modelo base) | no disponible | imagen + prompt de texto | Segmentación general guiada por texto | no disponible | Hugging Face |
| SAM 2 (Meta) | no disponible en la información | imagen/vídeo + prompts | Segmentación general de imagen y vídeo | no disponible en la información | Hugging Face / Meta |
| SAM original (Meta) | no disponible en la información | imagen + puntos/cajas | Segmentación general de imagen | no disponible en la información | Hugging Face / Meta |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de raza: aunque se entrenó con 37 razas, el Oxford-IIIT Pet Dataset tiene representación desigual, lo que puede degradar el rendimiento en razas raras.
- Dependencia extrema del prompt: la estrategia agresiva de pares negativos hace que el modelo sea muy sensible al texto; prompts descriptivos largos pueden dar resultados subóptimos.
- Supresión de fondo: si el animal ocupa una fracción muy pequeña de la imagen o está muy ocluido, el modelo puede devolver una máscara completamente vacía.
- Fuera de dominio: el rendimiento en otras especies u objetos puede ser peor que el del modelo base `unsloth/sam3.1`.
- Riesgo de alucinación: reducido por diseño para prompts incorrectos, pero no eliminado; conviene validar las máscaras en producción.
- Idiomas: los prompts están pensados en inglés; no se documenta soporte de otros idiomas.
- Licencia: la model card indica Apache 2.0, pero el campo de licencia del repositorio de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Contexto: no aplica ventana de texto; la limitación relevante es la resolución de imagen y la simplicidad del prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliRafik/sam3.1_pet_merged_16bit_Segment_Cats
- Modelo base: https://huggingface.co/unsloth/sam3.1
- Dataset Oxford-IIIT Pet: https://www.robots.ox.ac.uk/~vgg/data/pets/
- Paper de SAM 3.1: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
