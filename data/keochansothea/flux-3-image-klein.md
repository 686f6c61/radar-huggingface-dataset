# keochansothea/flux-3-image-klein

## Resumen

FLUX 3 Image Klein es un modelo de generación y edición de imágenes de código abierto (open weights) desarrollado por Black Forest Labs, con 5,6 mil millones de parámetros en el transformer de imagen y un codificador de texto separado basado en Qwen3-VL-4B-Instruct. Resuelve tres tareas con un único modelo: edición de imágenes a partir de una instrucción, generación texto-a-imagen y composición multi-referencia con hasta 10 imágenes de entrada, devolviendo siempre una imagen de salida.

La versión publicada en este repositorio (keochansothea/flux-3-image-klein) es un espejo del checkpoint destilado oficial de Black Forest Labs, diseñado para inferencia autoalojada con 16 pasos de muestreo y sin guidance. El modelo destaca por su capacidad para colocar elementos mediante cajas delimitadoras (bounding boxes) en una rejilla de 0 a 1000 dentro del prompt, por el renderizado de texto legible dentro de las imágenes generadas y por requerir obligatoriamente un "prompt upsampler" que expanda instrucciones cortas a descripciones completas de escena.

Es relevante ahora porque combina edición, generación y composición multi-referencia en un solo modelo de pesos abiertos, con variantes cuantizadas (FP8 y NVFP4) que reducen los requisitos de memoria, y porque su licencia FLUX Kommunity permite uso no comercial con una excepción de salida comercial para usuarios cualificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (flow-map sampling) con codificador de texto Qwen3-VL-4B-Instruct y autoencoder de imagen |
| Parametros totales | 5.548.681.984 (transformer de imagen; el codificador de texto es adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el codificador de texto admite hasta 10 imágenes de referencia) |
| Tipos de cuantizacion | BF16 (raíz), FP8 (variants/fp8r), NVFP4 (variants/nvfp4) |
| Idiomas soportados | Inglés (en) |
| Licencia | FLUX Kommunity License (license: other, con acceso restringido por gate) |
| Formato de pesos | safetensors (diffusers) |
| Pasos de muestreo | 16 (checkpoint destilado); 50 en la versión Base no destilada |
| Guidance | Ninguno en el checkpoint destilado; 3,5 en Base |
| Tamano del repositorio | 43,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para imágenes que emplea muestreo mediante flow-map y se distribuye en dos checkpoints: Klein (destilado, bfloat16, 16 pasos, sin guidance), orientado a edición y generación autoalojada y que es el que sirve la API de BFL; y Klein Base (no destilado, bfloat16, 50 pasos, guidance 3,5), pensado para fine-tuning, entrenamiento de LoRA e investigación. El pipeline incluye un codificador de texto Qwen3-VL-4B-Instruct y un autoencoder de imagen (ae.safetensors), ambos separados del transformer de 5,6B.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Sí se indica que el modelo está entrenado con descripciones completas de escena ("full scene captions") para edición, texto-a-imagen y disposición con cajas, y que por ello requiere un prompt upsampler (flux-3-image-klein-pup, 18,8 GB) que expanda las instrucciones cortas antes de la inferencia. Las cajas delimitadoras se expresan en una rejilla de 0 a 1000 y guían la colocación y la escala de los elementos, sin imponer una máscara dura sobre los píxeles.

## Capacidades

- Edición de imágenes a partir de una instrucción en lenguaje natural.
- Generación texto-a-imagen.
- Composición multi-referencia con hasta 10 imágenes de entrada en una sola pasada.
- Colocación de elementos mediante bounding boxes en el prompt (rejilla 0-1000), con capacidad de recolorear, mover, reemplazar o eliminar esos elementos.
- Renderizado de texto legible dentro de las imágenes generadas.
- Integración con Diffusers y con flujos de trabajo de ComfyUI.
- Compatibilidad con el prompt upsampler oficial y con cualquier LLM que expanda la petición a una descripción completa de escena.
- Capacidad de conversión a FP8 y NVFP4 para reducir memoria.
- Soporte de fine-tuning y entrenamiento de LoRA a través del checkpoint Klein Base.
- No se documentan capacidades de tool calling, agentes, audio o visión más allá del codificador de texto multimodal Qwen3-VL-4B-Instruct.

## Casos de uso

- Edición de producto para comercio electrónico: el modelo permite cambiar el color, el fondo o la posición de un artículo mediante instrucciones, manteniendo la composición original gracias a la edición guiada por referencia.
- Composición publicitaria con múltiples referencias: se pueden combinar hasta 10 imágenes (producto, modelo, escenario) en una sola escena coherente, lo que reduce el trabajo de montaje manual.
- Diseño de maquetas y wireframes con layout controlado: las bounding boxes en la rejilla 0-1000 permiten especificar dónde debe aparecer cada elemento y su escala, útil para generar variantes de un diseño.
- Generación de carteles y materiales con texto integrado: la capacidad de renderizar texto legible dentro de la imagen permite producir banners, etiquetas o portadas sin postprocesado tipográfico.
- Prototipado rápido de conceptos visuales: con 16 pasos de muestreo y sin guidance, el checkpoint destilado ofrece iteraciones rápidas para explorar ideas antes de una producción final.
- Sustitución de fondos y retoque automatizado en flujos de contenido: se puede indicar qué elemento eliminar o reemplazar y el modelo reconstruye la escena a partir de la instrucción.
- Investigación y ajuste fino: la versión Base, con 50 pasos y guidance 3,5, está pensada para entrenar LoRA y adaptar el modelo a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el transformer BF16 de 5,6B ocupa aproximadamente 11 GB en pesos, pero el paquete completo (transformer, codificador de texto Qwen3-VL-4B y autoencoder) y las variantes cuantizadas deben tenerse en cuenta. El aviso de la model card indica que el tamaño de fichero de las variantes cuantizadas no equivale al uso total de memoria GPU.
- Variantes cuantizadas: FP8 (variants/fp8r) y NVFP4 (variants/nvfp4), que reducen el espacio de pesos del transformer; requieren un loader compatible con su formato.
- Prompt upsampler: 18,8 GB adicionales si se usa el oficial (flux-3-image-klein-pup), activado por defecto.
- Clasificador de seguridad: Falconsai/nsfw_image_detection, siempre cargado en el código de referencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabida en GPU de consumo: no disponible; el tamaño del repositorio (43,3 GB) y la presencia de codificador de texto y autoencoder sugieren que no cabe íntegro en GPUs de consumo sin cuantización y descarga selectiva.
- Opciones de despliegue: código de referencia de Black Forest Labs (scripts/cli.py), Diffusers y flujos de ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencias | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Image Klein (destilado) | 5,6B (transformer) | Hasta 10 imagenes de referencia | 16, sin guidance | FLUX Kommunity License | Pesos abiertos con gate; API de BFL |
| FLUX 3 Image Klein Base | 5,6B (transformer) | Hasta 10 imagenes de referencia | 50, guidance 3,5 | FLUX Kommunity License | Pesos abiertos; orientado a fine-tuning |
| Otros modelos de la familia FLUX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos de otros fabricantes para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo entrenado con descripciones de escena en inglés, puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación visual: no cuantificado; la generación de texto dentro de imágenes puede producir errores tipográficos o contenido inexacto.
- Idioma: solo inglés; las instrucciones en otros idiomas pueden degradar la calidad.
- Requisito de prompt upsampler: enviar un prompt corto tal cual produce resultados genéricos; es obligatorio expandirlo a una descripción completa de escena.
- Restricciones de licencia: la FLUX Kommunity License permite uso no comercial y ofrece una excepción de salida comercial para usuarios cualificados sujeta a sus términos; el acceso requiere aceptar la licencia y la política de uso aceptable, con posible contacto comercial por parte de BFL.
- Gate de acceso: la descarga está condicionada a la aceptación de la licencia y a datos de contacto.
- Formato de pesos: las variantes cuantizadas requieren loaders específicos; el tamaño de fichero no refleja el consumo total de GPU.
- Dependencias de inferencia: el código de referencia carga siempre un clasificador NSFW y, por defecto, el prompt upsampler de 18,8 GB.
- Uso en producción: no se han publicado métricas de latencia, throughput ni benchmarks que permitan estimar el rendimiento en despliegues reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keochansothea/flux-3-image-klein
- Repositorio oficial del checkpoint: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Checkpoint Base para fine-tuning: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Prompt upsampler oficial: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
- System prompts del upsampler: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup/blob/main/system_prompts.json
- Código de referencia en GitHub: https://github.com/black-forest-labs/flux-3-image-klein
- Licencia FLUX Kommunity: https://huggingface.co/black-forest-labs/flux-3-image-klein/blob/main/LICENSE.md
- Política de uso aceptable: https://bfl.ai/legal/usage-policy
- Política de privacidad: https://bfl.ai/legal/privacy-policy
- API de BFL: https://bfl.ai
- Clasificador de seguridad NSFW: https://huggingface.co/Falconsai/nsfw_image_detection
