# abliter8-ai/ruin-image-2.1-uc

## Resumen

Ruin Image 2.1 UC es un modelo de generacion de imagenes a partir de texto (text-to-image) derivado de Qwen-Image 2.1, desarrollado por abliter8-ai. Se trata de un merge de cuatro LoRAs aplicados con fuerza 1.0 sobre pesos BF16 de Qwen-Image 2.1 sin censura, de modo que el usuario no necesita cargar ficheros LoRA en tiempo de ejecucion.

El modelo se distribuye en dos formatos: un GGUF Q8_0 de 7,56 GB para ComfyUI-GGUF y otros runtimes compatibles con GGUF de Qwen-Image, y un motor NVFP4 TensorFold de 4,20 GB orientado a GPUs NVIDIA Blackwell (RTX 50-series). El peso total reportado en metadatos es de 7.115.124.736 parametros y el repositorio ocupa 11,8 GB.

Su relevancia radica en que el motor NVFP4 reduce el espacio en GPU frente a la ruta estandar en bf16, que requiere unos 13 GB solo para los pesos y no cabe en tarjetas de 16 GB junto al codificador de texto, ademas de una generacion 1024x1024 en 25 pasos de aproximadamente 8 segundos en una RTX 5070 Ti. Es un modelo explicitamente etiquetado como not-for-all-audiences y solo para mayores de 18 anos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion text-to-image basada en Qwen-Image 2.1 (detalles de backbone no disponibles) |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y motor NVFP4 TensorFold; la tarjeta menciona comparativa con GGUF Q6_K del modelo base sin mergear |
| Idiomas soportados | no disponible |
| Licencia | qwen-research-licence (campo `license: other` en la model card) |
| Formato de pesos | safetensors (motor NVFP4 TensorFold) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: parte de los pesos BF16 sin censura de Qwen-Image 2.1 (fuente atribuida a `abenzerps/Qwen-Image-2.1-Uncensored-GGUF`, fichero `qwen-image-2.1-UC-BF16.gguf`) y aplica un merge de cuatro LoRAs a fuerza 1.0, cada uno verificado por hash frente a su origen. Los LoRAs son: ruinroo v1 en el paso 2500, entrenado por abliter8; Qwen-Image-2.1 Consistency LoRA de ausboss (`qwen-image-2.1-consistency-2000.safetensors`); Qwen-Image-2.1 Uncensored LoRA de JoyFusionAI; y un cuarto LoRA no detallado en la informacion disponible.

El procedimiento de conversion consistio en fusionar los LoRAs sobre los pesos BF16, escribir el resultado como Q8_0 y, a partir de ese Q8_0, generar el motor NVFP4 con los pesos preparados en RAM del sistema y posteriormente calibrado. El GGUF emplea nombres de tensor estandar que ComfyUI-GGUF puede cargar. El motor NVFP4 requiere TensorFold 0.6.1 y el codigo de `jayleaton/qwen-image21-tensorfold-rtx` en el commit `f918455` (formato de motor tfimage 1), para NVIDIA Blackwell sm_120.

En el pipeline de inferencia el modelo se acompana de un codificador de texto Qwen3-VL 8B (variante `qwen3vl_8b_int8_convrot.safetensors` o bf16, cargado con CLIPLoader de tipo `qwen_image`) y del VAE `qwen_image_2.1_vae_bf16.safetensors`. El nodo de condicionamiento de texto es TextEncodeQwenImage21, disponible en ComfyUI 0.37 o posterior. Ajustes de muestreo documentados: KSampler con euler/simple, 25 pasos y cfg 1.0.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) con el nodo TextEncodeQwenImage21 de ComfyUI.
- Generacion en resolucion 1024x1024 en 25 pasos, medido en RTX 5070 Ti 16 GB.
- Modelo sin censura orientado a contenido para adultos; la propia tarjeta advierte de que produce contenido adulto y es solo para mayores de 18 anos.
- Trigger word `ruinroo`, que incorpora el personaje de marca Roo; para el texto exacto del tatuaje pectoral conviene aportar una imagen de referencia, ya que el LoRA fusionado dibuja el tatuaje pero el texto puede derivar.
- Compatibilidad con ComfyUI mediante ComfyUI-GGUF (Unet Loader GGUF) y con el nodo TensorFold Qwen-Image 2.1 Loader.
- Ejecucion en formato NVFP4 para GPUs NVIDIA Blackwell con el motor TensorFold.
- No hay informacion disponible sobre soporte de tool calling, agentes, vision, audio, capacidades multilingues o modo de razonamiento; se trata de un modelo de imagen y no de texto con herramientas.

## Casos de uso

- Generacion de imagenes 1024x1024 en flujos de ComfyUI: cargando el GGUF con Unet Loader (GGUF), Qwen3-VL 8B como codificador de texto y el VAE de Qwen-Image 2.1, con euler/simple a 25 pasos y cfg 1.0, se obtiene una imagen en aproximadamente 8 segundos en una RTX 5070 Ti usando el motor NVFP4.
- Prototipado rapido en tarjetas de 16 GB: el motor NVFP4 evita la ruta bf16 estandar que requiere unos 13 GB solo para pesos y no cabe junto al codificador de texto en una GPU de 16 GB.
- Ilustracion de contenido para adultos con marca propia: el trigger `ruinroo` reproduce el personaje Roo de abliter8 sin cargar LoRAs adicionales, util para series coherentes de imagenes de marca.
- Generacion con menor numero de pasos: el merge incluye el LoRA de consistencia de ausboss, pensado para mantener coherencia entre pasos de muestreo y acelerar la convergencia a 25 pasos.
- Flujos de produccion sin gestion de LoRAs: al estar los cuatro LoRAs fusionados a fuerza 1.0, se simplifica el despliegue en servidores de generacion al eliminar la carga y el ajuste de LoRAs en tiempo de ejecucion.
- Integracion en nodos TensorFold de ComfyUI: el nodo TensorFold Qwen-Image 2.1 Loader acepta un GGUF y cachea su propio motor en el primer uso, lo que permite reutilizar el GGUF del repositorio para generar el motor NVFP4 sin Conversion manual.
- Exploracion creativa con contenido sin filtros: la variante sin censura permite prompts que otros modelos rechazan, con la advertencia de que el contenido generado es responsabilidad del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion documentada es de velocidad, y la propia model card indica que las cifras se arrastran de una revision anterior y no se han vuelto a medir para esta revision:

| Modelo y formato | GPU | Tiempo (1024x1024, 25 pasos, en caliente, una imagen) |
|---|---|---|
| NVFP4 TensorFold | RTX 5070 Ti 16 GB | ~8 s |
| GGUF Q6_K (base sin mergear, comparativa) | RTX 5070 Ti 16 GB | ~32 s |

## Requisitos de hardware

- Tamano de descarga: 10,95 GiB en total (11.757.891.872 bytes) entre dos ficheros grandes; el GGUF Q8_0 ocupa 7,56 GB y el motor NVFP4 TensorFold 4,20 GB. La tarjeta advierte de que el tamano de descarga no es el requisito de memoria: la cache de contexto y los buffers del motor se suman.
- GPU NVIDIA Blackwell (sm_120, RTX 50-series) es requisito para el formato NVFP4 TensorFold; en la RTX 5070 Ti 16 GB se miden ~8 s por imagen a 1024x1024 y 25 pasos.
- El GGUF Q8_0 se puede cargar con ComfyUI-GGUF en equipos compatibles con GGUF de Qwen-Image; no hay datos de rendimiento medido para esta variante concreta.
- No hay informacion disponible sobre requisitos de VRAM para A100, H100 u otras GPUs de centro de datos, ni sobre si cabe en GPUs de consumo distintas de la RTX 5070 Ti.
- Opciones de despliegue documentadas: ComfyUI con ComfyUI-GGUF (Unet Loader GGUF), y el motor TensorFold con `tfimage.store.load(path)` o el nodo TensorFold Qwen-Image 2.1 Loader. No se documenta vLLM, Ollama ni TGI, que no son aplicables a un pipeline de difusion de imagen.
- El motor NVFP4 no admite cargar LoRAs adicionales en tiempo de ejecucion; para anadir mas LoRAs hay que usar el GGUF.
- Codificador de texto y VAE son ficheros aparte (Qwen3-VL 8B y `qwen_image_2.1_vae_bf16.safetensors`) y su consumo de memoria se suma al del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ruin Image 2.1 UC (este) | 7.115.124.736 | no disponible | qwen-research-licence | GGUF Q8_0 y motor NVFP4 TensorFold | Cuatro LoRAs fusionados, incluido LoRA de contenido adulto |
| Qwen-Image 2.1 (base) | no disponible | no disponible | licencia Qwen (research) segun la informacion disponible | no disponible en los datos proporcionados | Modelo base del que deriva |
| Qwen-Image-2.1-Uncensored (abenzerps) | no disponible | no disponible | no disponible | GGUF BF16 | Pesos BF16 sin censura usados como punto de partida del merge |
| Qwen-Image 2.1 + LoRAs sueltos (ausboss / JoyFusionAI) | no disponible | no disponible | no disponible | ficheros LoRA safetensors | Requiere cargar LoRAs y fijar su fuerza en tiempo de ejecucion; este modelo los incorpora a fuerza 1.0 |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con otras alternativas.

## Limitaciones y advertencias

- Contenido explicito: el modelo genera contenido para adultos y esta marcado como not-for-all-audiences; la tarjeta indica explicitamente que es solo para mayores de 18 anos.
- Licencia qwen-research-licence: es una licencia de investigacion, por lo que debe revisarse el fichero LICENSE antes de cualquier uso comercial; no hay confirmacion de permisos comerciales en la informacion disponible.
- Sesgos y alucinacion propios de un modelo de difusion: no hay documentacion sobre sesgos especificos ni evaluaciones de fidelidad al prompt en los datos proporcionados.
- El texto generado dentro de las imagenes puede derivar; la propia tarjeta recomienda aportar una imagen de referencia para lograr la tipografia exacta del tatuaje pectoral de Roo.
- El motor NVFP4 esta ligado a NVIDIA Blackwell (sm_120) y a TensorFold 0.6.1; no funciona en arquitecturas anteriores y no admite LoRAs adicionales.
- La tarjeta indica que no hay ejecuciones registradas en el registro del autor para esta revision y que las cifras y capacidades proceden de una revision anterior, por lo que deben tratarse como no re-verificadas.
- No hay datos de idiomas soportados, longitud de contexto ni requisitos de memoria pormenorizados; el tamano de descarga no equivale al uso de VRAM.
- Es un modelo de merge de LoRAs a fuerza fija 1.0, sin posibilidad de ajustar su peso relativo salvo usando los LoRAs originales por separado.
- No es un modelo de lenguaje: no tiene soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc
- Ficheros en la revision `60e9767f22eb`: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/tree/60e9767f22eb7be30d4574d8d739e25d49eff8e9
- Model card de la revision anterior: https://huggingface.co/abliter8-ai/ruin-image-2.1-uc/blob/60e9767f22eb7be30d4574d8d739e25d49eff8e9/README.md
- Origen de los pesos BF16 sin censura: https://huggingface.co/abenzerps/Qwen-Image-2.1-Uncensored-GGUF
- LoRA de consistencia: https://huggingface.co/ausboss/Qwen-Image-2.1-Consistency-LoRA
- LoRA sin censura: https://huggingface.co/JoyFusionAI/Qwen-Image-2.1-Uncensored-LoRA
- Motor TensorFold para Qwen-Image 2.1: https://github.com/jayleaton/qwen-image21-tensorfold-rtx
