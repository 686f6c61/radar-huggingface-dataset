# deharo5/lfm25-vl-descripciones-tienda

## Resumen

El modelo `deharo5/lfm25-vl-descripciones-tienda` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `LiquidAI/LFM2.5-VL-450M`, un modelo multimodal de tipo image-text-to-text de 450 millones de parámetros desarrollado por Liquid AI. Lo publica el usuario de Hugging Face `deharo5` como resultado de un ejercicio práctico del Máster AI Engineer de thePower (sesión 13), y su propósito es muy concreto: generar descripciones de producto para una tienda online a partir de la fotografía, el nombre y la categoría del artículo.

No se trata, por tanto, de un modelo de propósito general, sino de un ajuste fino especializado que imita el estilo editorial de una tienda (descripciones de unas 35 palabras, titular con exclamación y cierre con "Shop now!"). El interés actual del artefacto es doble: por un lado, demuestra lo accesible que resulta hoy adaptar un modelo visión-lenguaje pequeño a una tarea de negocio con recursos mínimos (una única GPU T4 de Google Colab, 400 ejemplos y una época de entrenamiento); por otro, sirve como referencia didáctica de un pipeline completo de QLoRA multimodal con PEFT.

El repositorio ocupa 0,1 GB y contiene solo los pesos del adaptador, no el modelo base. La licencia declarada es `lfm1.0` (la del modelo base de Liquid AI), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal image-text-to-text (modelo base LFM2.5-VL-450M) |
| Parametros totales | 450M en el modelo base; el adaptador LoRA tiene un numero de parametros no disponible (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Entrenado con QLoRA (modelo base en 4 bits); no se documentan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `LiquidAI/LFM2.5-VL-450M`, un modelo de 450 millones de parámetros que procesa imagen y texto y genera texto (pipeline `image-text-to-text`). Sobre esa base se aplica un ajuste LoRA con r=16 y alpha=32, entrenado en modalidad QLoRA con el modelo base cuantizado a 4 bits. El conjunto de entrenamiento son 400 ejemplos del dataset `philschmid/amazon-product-descriptions-vlm`, con una sola época de entrenamiento ejecutada en una GPU T4 de Google Colab. No se documentan detalles sobre la composición exacta del dataset, el número de tokens vistos, ni si hubo etapas de RLHF o DPO (en un ajuste LoRA supervisado de este tipo, lo habitual es que no las haya).

La innovación técnica aquí no está en la arquitectura, sino en el enfoque: adaptar un modelo visión-lenguaje pequeño y de código abierto a una tarea editorial concreta con un coste de cómputo mínimo. El resultado es un adaptador ligero (repo de 0,1 GB) que se carga junto al modelo base mediante PEFT y `transformers`.

## Capacidades

- Generación de descripciones de producto en inglés a partir de una imagen, el nombre del producto y su categoría.
- Comprensión de imagen y texto combinados (image-text-to-text).
- Imitación de un estilo editorial concreto: descripciones de unas 35 palabras, titular con exclamación y cierre con "Shop now!".
- Conversacional: la model card declara la tag `conversational`, por lo que admite formato de diálogo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas ni otras capacidades especiales.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Generación automática de fichas de producto en un catálogo de e-commerce: dado el nombre, la categoría y la foto de un artículo, el adaptador produce una descripción breve y con el tono de la tienda, lo que permite poblar catálogos grandes con un coste de inferencia muy bajo.
- Prototipado rápido de asistentes de contenido para marketing: al ser un adaptador ligero sobre un modelo de 450M, se puede desplegar en entornos de desarrollo con recursos modestos para validar el flujo antes de escalar a un modelo mayor.
- Enseñanza y formación en IA: sirve como ejemplo reproducible de un pipeline QLoRA multimodal completo (carga del modelo base, montaje del adaptador con PEFT, inferencia con `AutoProcessor`), útil en cursos y talleres.
- Experimentación con ajuste fino eficiente: el adaptador puede usarse como punto de partida o referencia para comparar hiperparámetros (r, alpha, épocas) en tareas de generación de texto a partir de imagen.
- Generación de variantes de copy para pruebas A/B: permite producir varias descripciones del mismo producto para testear qué estilo convierte mejor, revisando siempre el resultado antes de publicar.
- Clasificación y enriquecimiento de catálogos: combinado con la imagen y la categoría, puede ayudar a redactar metadatos descriptivos de productos en flujos internos de gestión de inventario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB; el modelo base LFM2.5-VL-450M es pequeño (450M de parámetros) y cabe con holgura en GPUs de consumo.
- Entrenamiento realizado en una GPU T4 (16 GB) de Google Colab con QLoRA a 4 bits; la inferencia puede ejecutarse en GPUs de gama media e incluso en CPU con cuantización adecuada, aunque no se documentan cifras de latencia ni throughput.
- Despliegue mediante `transformers` y `peft` (carga del modelo base con `AutoModelForImageTextToText` y del adaptador con `PeftModel.from_pretrained`).
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- No se dispone de estimaciones de VRAM exactas por cuantización ni de métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deharo5/lfm25-vl-descripciones-tienda | 450M (base) + adaptador LoRA | no disponible | Adaptador LoRA multimodal especializado | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-450M | 450M | no disponible | Modelo base multimodal image-text-to-text | lfm1.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con otros adaptadores o modelos de la misma tarea (generación de descripciones de producto a partir de imagen).

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede repetir muletillas y equivocarse sobre el uso real del producto; es necesario revisar el texto generado antes de publicarlo.
- Riesgo de alucinación: al describir productos a partir de una imagen, puede inventar características o usos que no se corresponden con el artículo.
- Entrenado con solo 400 ejemplos y una época, por lo que su generalización a categorías de producto no vistas es limitada.
- Idioma restringido al inglés según la model card; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Licencia `lfm1.0` (license: other): conviene revisar los términos del modelo base antes de un uso comercial, ya que pueden imponer restricciones.
- Es un adaptador, no un modelo autónomo: requiere descargar y cargar el modelo base `LiquidAI/LFM2.5-VL-450M`.
- No hay información sobre sesgos, evaluación de calidad ni métricas objetivas de rendimiento.
- Al ser un proyecto didáctico (Máster AI Engineer de thePower), no debe tratarse como un producto listo para producción sin una validación adicional.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/deharo5/lfm25-vl-descripciones-tienda
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/philschmid/amazon-product-descriptions-vlm
