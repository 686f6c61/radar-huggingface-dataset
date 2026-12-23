# musharna/orchid-clip-v9cw05

## Resumen

`orchid-clip-v9cw05` es un codificador de imágenes (image encoder) especializado en identificación de especies de orquídeas, desarrollado por el usuario `musharna` y publicado bajo licencia MIT. Se obtiene mediante un fine-tuning contrastivo de BioCLIP 2.5 (ViT-H/14, de Imageomics) y produce características de imagen L2-normalizadas de 1024 dimensiones, pensadas para clasificación de imagen en zero-shot y para comparación por similitud coseno contra centroides o embeddings de texto.

Su relevancia práctica es doble: por un lado, mejora el rendimiento de su modelo base en un dominio de clasificación muy fina (miles de especies botánicas con diferencias morfológicas sutiles); por otro, el autor documenta de forma inusualmente rigurosa la evaluación, incluyendo un conjunto de prueba de fotos posteriores al entrenamiento y comparaciones estadísticas con intervalos de confianza. El modelo forma parte del Space `orchid-genus-id`, donde sus puntuaciones se promedian con las de `orchid-clip-v8`.

Arquitectónicamente es un CLIP estándar con torre de visión ViT-H/14 y torre de texto, en formato `open_clip`, con un checkpoint de 3,9 GB. No es un modelo generativo: su función es producir embeddings de imagen y texto comparables en un espacio común.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (torre de visión ViT-H/14 + torre de texto), formato `open_clip` |
| Parametros totales | no disponible (checkpoint de 3,9 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto generativo) |
| Tipos de cuantizacion | no disponible (se distribuye en `open_clip_pytorch_model.bin`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`open_clip_pytorch_model.bin`), diccionario envuelto bajo `state["state_dict"]` |
| Dimension de embedding | 1024 (L2-normalizado) |
| Modelo base | `imageomics/bioclip-2.5-vith14` |
| Libreria | `open_clip` |
| Pipeline | `zero-shot-image-classification` |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El modelo parte de BioCLIP 2.5 (ViT-H/14), un CLIP de dominio biológico. Sobre él se realiza un fine-tuning contrastivo con el mismo conjunto de entrenamiento que la versión v8: 1,12 millones de imágenes de 5.124 especies de orquídeas, con sinónimos de WCVP fusionados y un muestreador de especies con peso inverso a la raíz cuadrada y un tope de 2.000 imágenes por especie. El entrenamiento se hizo en dos fases: 3 épocas sobre 500.000 imágenes muestreadas con learning rate máximo de 1e-5, seguidas de 3 épocas más sobre 800.000 imágenes con learning rate máximo de 5e-6, reanudando desde la primera fase.

La innovación técnica destacable es el promediado de pesos tipo WiSE-FT (Wortsman et al., CVPR 2022): los pesos liberados son la media, parámetro a parámetro, del modelo fine-tuneado y del modelo base. El sufijo `w05` del nombre indica ese factor 0,5. Esta técnica busca conservar la generalidad del modelo base mientras se incorpora la especialización del dominio, y en la evaluación se observa que la media de pesos supera ligeramente al fine-tune puro en varias métricas.

No se documenta el uso de RLHF, DPO ni datos adicionales de preferencias; el objetivo de entrenamiento es puramente contrastivo imagen-texto.

## Capacidades

- Generación de embeddings de imagen de 1024 dimensiones, L2-normalizados, para similitud coseno.
- Clasificación zero-shot de especies de orquídeas mediante comparación contra embeddings de nombres de especie (25.284 especies evaluadas).
- Clasificación por referencia visual: comparación contra centroides por especie calculados a partir de fotos de referencia.
- Identificación a nivel de género con mayor fiabilidad que a nivel de especie (top-1 de género de 0,916 frente a 0,742 de especie en el conjunto de fotos posteriores).
- Capacidad de abstención: el autor documenta una regla de abstención basada en el margen entre la primera y la segunda coincidencia, calibrada para una precisión del 90 %.
- Torre de texto funcional, aunque con rendimiento dependiente del formato del prompt: con prompts específicos de orquídeas rinde claramente mejor que el base; con "a photo of {name}." queda a la par.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión generativa, audio o modo de pensamiento: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Identificación de orquídeas en aplicaciones de campo: el modelo permite clasificar una foto contra un catálogo de 25.284 especies usando solo nombres de especie como texto, sin necesidad de fotos de referencia, con un top-1 de 0,716 usando los prompts de orquídeas del autor.
- Sistemas de catálogo con abstención controlada: aplicando la regla de margen entre primera y segunda coincidencia, un sistema puede etiquetar automáticamente el 62-66 % de las fotos con una precisión del 90 % y derivar el resto a revisión humana, lo que encaja en flujos de curación de herbarios digitales.
- Clasificación a nivel de género en inventarios botánicos: con un top-1 de género de 0,935 en el conjunto de prueba y 0,916 en fotos posteriores, el modelo es adecuado para agregar observaciones a nivel de género cuando la identificación específica no es fiable.
- Búsqueda visual por similitud en bases de datos de imágenes: los embeddings de 1024 dimensiones permiten indexar millones de fotos y recuperar las más cercanas a una consulta, útil en plataformas de ciencia ciudadana como iNaturalist.
- Integración en el Space `orchid-genus-id`: el modelo está pensado para promediarse con `orchid-clip-v8`, lo que eleva el top-1 de especie a 0,742 y el porcentaje nombrado a 90 % de precisión al 66 %.
- Filtrado previo en pipelines de anotación: descartar o priorizar imágenes de orquídeas antes de un etiquetado manual, reduciendo el volumen de revisión humana.
- Evaluación comparativa de modelos botánicos: sirve como referencia para medir cuánto aporta el fine-tuning de dominio frente a BioCLIP 2.5, con datos públicos de evaluación y conjuntos de prueba documentados.

## Benchmarks y rendimiento

Evaluación del método del Space: ranking por coseno contra centroides por especie (media de hasta 256 fotos por especie, 24.388 especies). Conjunto de prueba de 8.837 fotos de 3.369 especies, excluidas del entrenamiento y de los centroides.

| Modelo | Especie top-1 | Género top-1 | Especies nombradas al 90 % de precisión |
|---|---|---|---|
| orchid-clip-v8 | 0,715 | 0,918 | 59 % |
| orchid-clip-v9cw05 | 0,723 | 0,935 | 62 % |
| v8 + v9cw05 promediados | 0,742 | 0,937 | 66 % |

Para 243 fotos de especies sin centroide, el top-1 de género es 0,56 (v8), 0,63 (v9cw05) y 0,63 (promediado).

Evaluación con fotos posteriores (diciembre de 2026): 1.439 fotos de iNaturalist (697 especies, 191 géneros) subidas entre el 1 y el 7 de diciembre de 2026, posteriores a los datos de entrenamiento de todos los modelos comparados. Top-1 de especie, con top-1 de género entre paréntesis:

| Modelo | Nombres, prompts de orquídeas | Nombres, "a photo of {name}." | Fotos de referencia |
|---|---|---|---|
| BioCLIP 2 | 0,488 (0,784) | 0,609 (0,863) | 0,627 (0,871) |
| orchid-clip-v8 | 0,526 (0,704) | 0,520 (0,700) | 0,673 (0,869) |
| BioCLIP 2.5 | 0,552 (0,833) | 0,726 (0,907) | 0,718 (0,912) |
| orchid-clip-v9cw05 | 0,716 (0,875) | 0,726 (0,883) | 0,742 (0,916) |

Con fotos de referencia, v9cw05 nombra 2,4 puntos más de especies que BioCLIP 2.5 (intervalo del 95 %: +1,0 a +4,0, bootstrap emparejado sobre fotos). Solo con nombres, el resultado depende del prompt: con los prompts de orquídeas v9cw05 está 16,4 puntos por delante (+13,8 a +19,0); con "a photo of {name}." ambos empatan en 0,726 (diferencia +0,1, −2,1 a +2,1). Con el nombre sin prompt, los modelos base caen mucho más (BioCLIP 2: 0,241; BioCLIP 2.5: 0,362) que los fine-tuneados (v8: 0,524; v9cw05: 0,655).

Nota del autor: el modelo se eligió entre cuatro candidatos sobre estas mismas fotos, por lo que sus cifras son algo optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un checkpoint de 3,9 GB en precisión completa, se requiere aproximadamente esa cifra de memoria más el espacio de activaciones, lo que sitúa la inferencia cómoda en GPUs de 8-16 GB o superiores.
- GPU recomendadas: no especificadas por el autor. Por tamaño del checkpoint (ViT-H/14, 3,9 GB), encaja en A100, H100, L40S, RTX 4090, RTX 3090 y GPUs consumer de gama alta con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM; el autor advierte de que la inferencia en CPU es lenta.
- Opciones de despliegue: `open_clip_torch` con PyTorch; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un CLIP de visión).
- Latencia y throughput estimados: no disponible.
- Carga: usar `pretrained=None` y cargar después el state dict; un nombre de modelo `hf-hub:` carga los pesos base de BioCLIP 2.5, no estos.

## Comparativa con modelos similares

| Modelo | Base | Especie top-1 (fotos posteriores, referencia) | Género top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orchid-clip-v9cw05 | BioCLIP 2.5 ViT-H/14 | 0,742 | 0,916 | MIT | Hugging Face |
| orchid-clip-v8 | BioCLIP 2.5 ViT-H/14 | 0,673 | 0,869 | MIT | Hugging Face |
| BioCLIP 2.5 | ViT-H/14 | 0,718 | 0,912 | MIT | Hugging Face |
| BioCLIP 2 | no disponible | 0,627 | 0,871 | no disponible | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor en el mismo conjunto de fotos; no hay datos de otros CLIP botánicos en la información disponible.

## Limitaciones y advertencias

- La torre de texto solo se ha probado en las columnas de nombres; con "a photo of {name}." no supera a BioCLIP 2.5.
- La mayoría de los errores confunden especies dentro del mismo género: un top-1 debe interpretarse como "este género, probablemente esta especie".
- Los híbridos no son objetivo del modelo; para un híbrido devuelve la especie más cercana.
- ViT-H/14 es grande: checkpoint de 3,9 GB e inferencia lenta en CPU.
- Las métricas del conjunto de prueba principal son algo optimistas porque el modelo se seleccionó entre cuatro candidatos sobre esas mismas fotos.
- El rendimiento con nombres de especie depende fuertemente del formato del prompt; sin prompt, los modelos base caen drásticamente.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de asignar una especie incorrecta con alta confianza; se recomienda la regla de abstención por margen.
- Restricciones de licencia: MIT, que cubre código y pesos; el modelo deriva de BioCLIP 2.5 (MIT), por lo que el uso comercial está permitido.
- El modelo solo está entrenado y evaluado en inglés para los nombres de especie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musharna/orchid-clip-v9cw05
- Modelo base: https://huggingface.co/imageomics/bioclip-2.5-vith14
- Modelo complementario v8: https://huggingface.co/musharna/orchid-clip-v8
- Space `orchid-genus-id`: https://huggingface.co/spaces/musharna/orchid-genus-id
- Artículo WiSE-FT (Wortsman et al., CVPR 2022): no disponible como enlace en la información proporcionada
