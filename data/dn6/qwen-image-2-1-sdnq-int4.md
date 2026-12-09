# dn6/qwen-image-2.1-sdnq-int4

## Resumen

Qwen-Image-2.1 SDNQ INT4 es una versión cuantizada del modelo de generación de imágenes texto-a-imagen Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario dn6. El checkpoint aplica cuantización SDNQ (SVD-based quantization) para reducir el peso del transformer y del text encoder, con el objetivo explícito de poder servir el modelo desde un portátil Apple Silicon (MacBook con backend MPS) sin GPU dedicada. El resultado empaqueta el transformer en uint4 (con rango SVD 32) y el codificador de texto en uint4 más un vision tower en int8.

El modelo base es un pipeline de difusión texto-a-imagen de aproximadamente 3.790 millones de parámetros (dato real del safetensors) que, sin cuantizar, ocupa 14,2 GB solo en el transformer y 17,5 GB en el text encoder. Tras la cuantización, el repo completo ocupa 12,1 GB, con el transformer reducido a 4,27 GB y el codificador de lenguaje a 7,19 GB. El VAE no se cuantiza y se guarda en bf16.

La relevancia de este checkpoint es práctica: demuestra que un modelo de difusión de escala media puede ejecutarse en hardware de consumo con memoria unificada limitada (32 GB) usando el backend MPS de PyTorch, y ofrece un LoRA DMD2 de 2 pasos que reduce la inferencia de 40 pasos a 2. Está pensado para desarrolladores que quieren probar generación de imágenes de calidad en local sin infraestructura de datacenter, aceptando los compromisos de velocidad y estabilidad del hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (pipeline QwenImage21Pipeline); transformer con cuantización SDNQ |
| Parámetros totales | 3.786.551.296 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | uint4 (transformer y text encoder, SVD rank 32), int8 (vision tower), bf16 (VAE) |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (licencia "other", enlazada al LICENSE del modelo base) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

Se trata de un pipeline de difusión texto-a-imagen basado en el modelo Qwen-Image-2.1, que combina un transformer de difusión con un text encoder multimodal (lenguaje más vision tower). La innovación de este checkpoint no está en la arquitectura del modelo base, sino en el proceso de cuantización: se aplica SDNQ con `weights_dtype="uint4"`, `use_svd=True` y rango SVD 32 sobre el transformer y el codificador de lenguaje, y cuantización int8 sobre el vision tower del text encoder. El VAE se mantiene sin cuantizar en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card solo describe el proceso de cuantización y el uso del checkpoint. El repo incluye un `modular_model_index.json` que permite cargarlo con `ModularPipeline` con los flujos `text2image` e `image_conditioned`. Además, se documenta compatibilidad con un LoRA DMD2 de 2 pasos que se carga sobre el transformer cuantizado sin fusionarse, y el scheduler del repo está preconfigurado con `use_dynamic_shifting=False`, `shift=1.0` y `shift_terminal=None` para que el LoRA funcione correctamente.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) mediante el pipeline de difusión.
- Generación condicionada por imagen (image-conditioned), útil para edición o transformación de imágenes de entrada.
- Carga del LoRA DMD2 de 2 pasos para reducir la inferencia de 40 pasos a 2 pasos.
- Compatibilidad con `ModularPipeline` mediante `modular_model_index.json`, con flujos `text2image` e `image_conditioned`.
- Servicio HTTP mediante `diffusers-cli serve`, con endpoints para generar, consultar estado, descargar resultados y cancelar generaciones.
- Ejecución en backend MPS de Apple Silicon (MacBook) y en CUDA según la model card.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode, ya que es un modelo de imagen.

## Casos de uso

- Prototipado local de generación de imágenes: un desarrollador puede levantar el servidor con `diffusers-cli serve` en un MacBook de 32 GB y generar imágenes de 512x512 en unos 16 segundos con el LoRA DMD2, sin necesidad de GPU dedicada.
- Edición de imágenes por prompt: usando el flujo `image_conditioned`, se puede pasar una imagen de entrada y un prompt de transformación (por ejemplo, convertir una foto en un personaje de plastilina) para obtener una versión editada.
- Pruebas de concepto en investigación de difusión: el checkpoint permite experimentar con cuantización SDNQ y LoRAs de pocos pasos sobre un modelo base de escala media en hardware de consumo.
- Generación de ilustraciones para documentación o blogs: con resoluciones de 512x512 y 2 pasos, es viable generar bocetos o ilustraciones de forma iterativa en un portátil.
- Integración en pipelines de CI/CD o demos internas: el servidor HTTP sin autenticación en `127.0.0.1:8000` permite conectar scripts de generación por lotes mediante peticiones `curl` o clientes HTTP.
- Evaluación comparativa de cuantizaciones: al ser un checkpoint uint4 con SVD, sirve para medir el impacto de la cuantización en calidad y velocidad frente al modelo base sin cuantizar.
- Experimentación con LoRAs de destilación: el repo ya está adaptado para cargar el LoRA DMD2 de 2 pasos, lo que facilita probar variantes de destilación rápida.

## Benchmarks y rendimiento

La model card proporciona mediciones de tiempo y memoria en un MacBook Pro con M2 Pro y 32 GB, con 2 pasos y el LoRA DMD2:

| Resolución | `--dtype` | Tiempo | Memoria pico |
|---|---|---|---|
| 512x512 | `fp16` | 15,8 s (1 ejecución) | 15,8 GB |
| 512x512 | no definido | 18,9–20,6 s (3 ejecuciones) | 16,9 GB |
| 1024x1024 | no definido | 68–107 s (3 ejecuciones) | 27,1 GB |

Las ejecuciones a 1024x1024 provocaron swap en la máquina y cada ejecución fue más lenta que la anterior. No se midió 1024x1024 con `--dtype fp16`. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 15,8 GB de memoria pico a 512x512 con `fp16`; 16,9 GB sin `--dtype`; 27,1 GB a 1024x1024 sin `--dtype`, con riesgo de swap en máquinas de 32 GB.
- GPU recomendadas: no se especifican GPU dedicadas en la model card; el foco es el backend MPS de Apple Silicon (M2 Pro, 32 GB). La model card menciona que `sample.png` se generó en CUDA, pero sin detallar la GPU.
- Cabe en GPU de consumo: sí, en equipos con memoria unificada de 32 GB o más (MacBook Pro M2 Pro). Para GPUs dedicadas de consumo no se aportan datos de VRAM ni pruebas.
- Opciones de despliegue: `diffusers-cli serve` y `diffusers-cli run` (rama `main` de diffusers), con `DIFFUSERS_SDNQ_TRANSFORMERS=1` obligatorio; backend MPS o CUDA; soporte de LoRA DMD2 mediante `--lora`.
- Latencia y throughput: 15,8 s por imagen a 512x512 con `fp16` y 2 pasos en M2 Pro; 68–107 s a 1024x1024 sin `--dtype`. No se documenta throughput por lotes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación rigurosa con otros modelos de la misma categoría. Se puede comparar únicamente contra su modelo base:

| Modelo | Parámetros | Cuantización | Tamaño transformer | Licencia |
|---|---|---|---|---|
| Qwen-Image-2.1 (base) | No disponible | Sin cuantizar | 14,2 GB | qwen-research |
| dn6/qwen-image-2.1-sdnq-int4 | 3.786.551.296 | uint4 + SVD 32 (int8 vision tower) | 4,27 GB | qwen-research |

Para el resto de alternativas de la misma categoría, no disponible.

## Limitaciones y advertencias

- Licencia qwen-research: restricciones de uso comercial según el LICENSE del modelo base; es necesario revisar los términos antes de usarlo en producción.
- El checkpoint está pensado para backend MPS; el rendimiento en CUDA no está medido en la model card más allá de mencionar que se generó una muestra en CUDA.
- A 1024x1024 en un MacBook de 32 GB se produce swap y degradación progresiva del tiempo de ejecución; no se recomienda para producción a esa resolución en ese hardware.
- El servidor HTTP escucha en `127.0.0.1:8000` sin autenticación; no debe exponerse a redes no confiables.
- Es necesario definir `DIFFUSERS_SDNQ_TRANSFORMERS=1`; sin ello, los pesos del text encoder se cargan incorrectamente.
- El LoRA DMD2 requiere que el scheduler no aplique dynamic shifting; el scheduler del repo está preconfigurado para ello, pero difiere del scheduler del modelo base.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas del modelo base en la información disponible.
- La cuantización uint4 con SVD puede degradar la calidad de imagen frente al modelo sin cuantizar; no se aportan métricas de calidad comparativas.
- `diffusers serve` y `QwenImage21Pipeline` solo están en la rama `main` de diffusers, lo que implica dependencia de una versión no estable.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/dn6/qwen-image-2.1-sdnq-int4
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Repositorio SDNQ: https://github.com/Disty0/sdnq
- LoRA DMD2 de 2 pasos: https://huggingface.co/linoyts/Qwen-Image-2.1-DMD2-2steps
- Diffusers (rama main): https://github.com/huggingface/diffusers
