# Goar-hf-test/smolvlm-500m-descripciones-producto-qlora

## Resumen

El modelo `smolvlm-500m-descripciones-producto-qlora` es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base vision-language `HuggingFaceTB/SmolVLM-500M-Instruct` de Hugging Face. Lo desarrolla el usuario Goar-hf-test y su proposito es generar descripciones de producto en espanol a partir de fotografias de moda, con un estilo comercial breve y conciso. Resuelve un problema muy concreto: el modelo base, pese a ser capaz de entender imagenes, produce textos divagantes, repetitivos y sin anclaje en la imagen cuando se le pide una descripcion comercial en espanol.

El adaptador se entrena sobre el dataset `ashraq/fashion-product-images-small`, con descripciones objetivo generadas por plantillas a partir de los metadatos del producto (tipo de articulo, color, publico, uso y temporada). Se trata, por tanto, de un ajuste supervisado de estilo y formato mas que de un modelo de conocimiento general: aprende a mapear la imagen y la instruccion a una plantilla de descripcion corta (en torno a 16 palabras de media).

Es relevante por su caracter demostrativo: muestra como un adaptador de apenas 8,7 millones de parametros entrenables (2,797 % del total) sobre un modelo de 500 millones puede transformar por completo la calidad de salida en una tarea vertical, con un entrenamiento de 31 minutos en una Tesla T4 y un pico de memoria de 1,46 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre SmolVLM-500M-Instruct (transformer vision-language encoder-decoder) |
| Parametros totales | No disponible (modelo base de 500M; adaptador LoRA con 8.683.520 parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base cargada en 4 bits NF4 con doble cuantizacion y computo fp16 (BitsAndBytes) |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolVLM-500M-Instruct, un modelo vision-language que combina un encoder visual con un decoder de texto. El entrenamiento usa QLoRA: el modelo base se carga cuantizado en 4 bits NF4 con doble cuantizacion y computo en fp16, y se entrenan adaptadores LoRA de rango 16 y alpha 32 con dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down del decoder de texto. La optimizacion emplea paged_adamw_8bit con learning rate 0,0002, 2 epocas, batch efectivo de 8 y scheduler cosine. Las imagenes se procesan a 512 px sin division en teselas.

El dataset de entrenamiento son 3000 ejemplos de train, 200 de validacion, 100 de evaluacion ampliada y 5 de test. Las descripciones objetivo no son textos reales de vendedores, sino plantillas generadas a partir de metadatos, de modo que el modelo aprende a producir frases del tipo "Camiseta de hombre en color blanco, de estilo casual. Adecuada para la temporada de verano". No se incluyen marcas, materiales ni detalles ausentes en los metadatos. El entrenamiento completo requirio 750 pasos (2 epocas), 31,1 minutos en una Tesla T4, con perdida media de entrenamiento de 0,2716 y mejor perdida de validacion de 0,1551 en el checkpoint 750.

## Capacidades

- Generacion de descripciones de producto en espanol a partir de una imagen de moda y una instruccion textual.
- Comprension de imagen orientada a atributos de producto: tipo de prenda, color, publico (hombre, mujer, unisex) y temporada.
- Salida en estilo comercial breve y conciso, con una media de 16 palabras por descripcion.
- Pipeline image-text-to-text conversacional, heredado del modelo base.
- Capacidad multilingue limitada al espanol en la practica: el ajuste esta disenado y evaluado solo en castellano.
- No se documenta soporte de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion automatica de fichas de producto en tiendas de moda: dado un catalogo de fotos, el adaptador produce una descripcion breve en espanol lista para publicar, con una media de 16 palabras y formato consistente.
- Enriquecimiento de catalogos heredados: para productos con metadatos incompletos, el modelo puede generar un borrador de descripcion a partir de la imagen que un operador revisa y completa.
- Pre-relleno de formularios de e-commerce: integrado en un CMS, genera el campo de descripcion corta al subir la foto, reduciendo el trabajo manual de los equipos de contenido.
- Prototipado rapido de asistentes de catalogo: al ser un adaptador ligero sobre un modelo de 500M, sirve para validar flujos de vision-lenguaje en entornos con recursos limitados (una sola T4).
- Generacion de variantes de descripcion para pruebas A/B: el modelo produce textos homogeneos que permiten comparar estilos o longitudes en experimentos de conversion.
- Clasificacion y etiquetado asistido: aunque su salida es texto libre, la descripcion generada contiene tipo, color y temporada, lo que permite derivar etiquetas estructuradas con un post-procesado simple.
- Educacion y demos de QLoRA: por su bajo coste de entrenamiento (31 minutos, 1,46 GB de pico de memoria), es un caso practico para ensenar ajuste eficiente de modelos vision-language.

## Benchmarks y rendimiento

Los datos disponibles son metricas de la propia model card sobre el conjunto de test (5 fotos) y evaluacion ampliada (100 fotos), comparando el modelo base con el ajustado:

| Metrica | Test (5) original | Test (5) ajustado | Eval ampliada (100) original | Eval ampliada (100) ajustado |
|---|---|---|---|---|
| Acierto tipo (%) | 0 | 60 | 0 | 84 |
| Acierto color (%) | 0 | 80 | 2 | 74 |
| ROUGE-L | 0,151 | 0,792 | 0,103 | 0,723 |
| BLEU | 0,63 | 53,96 | 0,08 | 48,14 |
| Palabras medias | 43,6 | 16 | 40,6 | 16,1 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden fidelidad a la plantilla y acierto de atributos, no capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits NF4 ocupa del orden de 0,5-1 GB; con el adaptador y el procesador, la inferencia cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (T4, A10, A100, H100). El entrenamiento documentado se hizo en una Tesla T4 con 1,46 GB de pico de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM; tambien es viable en CPU para inferencia puntual, aunque con mayor latencia.
- Opciones de despliegue: transformers con peft y bitsandbytes (el flujo documentado), vLLM para el modelo base con adaptadores, TGI si se fusiona el adaptador en el modelo base, y llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo (500M) y la cuantizacion de 4 bits, se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvlm-500m-descripciones-producto-qlora | Base 500M + LoRA 8,7M | No disponible | Descripcion de producto en espanol | Apache 2.0 | Hugging Face |
| SmolVLM-500M-Instruct (base) | 500M | No disponible | Vision-language general | Apache 2.0 | Hugging Face |
| SmolVLM-256M-Instruct | 256M | No disponible | Vision-language general, mas ligero | Apache 2.0 | Hugging Face |
| SmolVLM2 (familia) | 256M-2,2B | No disponible | Vision-language general | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma tarea (descripcion de producto en espanol) no esta disponible: no se conocen adaptadores publicos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo ha sido evaluado en espanol y sobre un dominio muy concreto (moda del dataset de Ashraq); su comportamiento fuera de ese dominio es incierto.
- Las descripciones se generan a partir de plantillas de metadatos, por lo que el modelo tiende a producir frases formulaicas y puede ignorar detalles visuales que no encajen en la plantilla.
- Se observan errores de atribucion en los ejemplos de la model card: un calzado descrito como "mochila", o un bolso gris descrito como "marron". El acierto de color en la evaluacion ampliada es del 74 %, no del 100 %.
- Riesgo de alucinacion: el modelo puede inventar atributos (material, marca, uso) no respaldados por la imagen ni los metadatos, aunque la instruccion pide lo contrario.
- El conjunto de test es de solo 5 imagenes; las metricas de la columna de test tienen escasa significacion estadistica. La evaluacion ampliada (100 imagenes) es mas fiable.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia del dataset `ashraq/fashion-product-images-small` para el uso de las imagenes y del modelo derivado en produccion.
- Al ser un adaptador PEFT, requiere cargar el modelo base y aplicar el adaptador; no es un modelo autonomo listo para usar en formatos GGUF sin fusion previa.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset de moda con categorias de genero (hombre, mujer, unisex) puede reproducir estereotipos de genero en las descripciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Goar-hf-test/smolvlm-500m-descripciones-producto-qlora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ashraq/fashion-product-images-small
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria BitsAndBytes: https://huggingface.co/docs/bitsandbytes
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
