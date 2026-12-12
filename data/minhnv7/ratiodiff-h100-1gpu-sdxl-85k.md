# minhnv7/ratiodiff-h100-1gpu-sdxl-85k

## Resumen

RatioDiff SDXL es un ajuste fino (fine-tuning) del UNet de Stable Diffusion XL base 1.0 desarrollado por el usuario minhnv7, entrenado mediante el método RatioDiff sobre 85.000 pares de preferencia del dataset Pick-a-Pic v2. El modelo se distribuye como un checkpoint de difusión para la librería diffusers y está pensado como material de investigación sobre alineamiento de modelos generativos de imagen mediante preferencias humanas, no como un modelo de propósito general listo para producción.

El repositorio contiene el UNet final ajustado, estados de entrenamiento reanudables de Accelerate, una cabeza de confianza (`confidence_head.pt`), un fichero de calibración y los logs del entrenamiento. El entrenamiento se realizó en una única GPU H100, según indica el autor, y el script de referencia está publicado en el repositorio de GitHub `Vinhable/ratiodiff-h100-1gpu`.

La relevancia del modelo es acotada: se trata de un experimento de alineamiento con preferencias sobre SDXL que puede interesar a investigadores que quieran reproducir o extender el método RatioDiff, pero no cuenta con descargas ni validación externa, y su model card no documenta benchmarks, composición del dataset ni detalles de hiperparámetros más allá de los ficheros incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (Stable Diffusion XL base 1.0), ajustado con RatioDiff |
| Parametros totales | 2.567.463.684 (solo UNet, según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; resolución nativa SDXL de 1024x1024) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp16/fp32 presumiblemente; el autor no lo especifica) |
| Idiomas soportados | no disponible (modelo texto-a-imagen; el codificador de texto es el de SDXL base) |
| Licencia | openrail++ |
| Formato de pesos | safetensors (carpeta `unet/`), además de estados de entrenamiento de Accelerate y `confidence_head.pt` |

## Arquitectura y entrenamiento

El modelo parte del UNet de Stable Diffusion XL base 1.0, un transformer convolucional con bloques de atención cruzada que constituye el componente de difusión del pipeline SDXL. Sobre esta base se aplica un ajuste fino con el método RatioDiff, que según la nomenclatura del autor emplea pares de preferencia (imágenes generadas con el mismo prompt y distinta aceptación) para alinear el UNet hacia salidas preferidas por anotadores humanos. El dataset utilizado son 85.000 pares de Pick-a-Pic v2, un conjunto público de comparaciones humanas sobre imágenes generadas.

El entrenamiento se ejecutó en una sola GPU H100, con estados reanudables de Accelerate incluidos en el repositorio (`checkpoints/checkpoint-*/`). El autor publica además una cabeza de confianza (`confidence_head.pt`) y un fichero de calibración (`calibration.json`), lo que sugiere que el método RatioDiff incorpora un componente de estimación de confianza o de calibración de recompensas, aunque la model card no detalla la formulación matemática ni los hiperparámetros (learning rate, batch size, número de pasos, schedule). No se documenta si hubo etapas de RLHF, DPO u otra optimización posterior, ni la composición exacta del subconjunto de Pick-a-Pic v2 utilizado.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, heredando las capacidades del pipeline SDXL base 1.0.
- Ajuste orientado a preferencias humanas: el UNet está entrenado para favorecer salidas que anotadores de Pick-a-Pic v2 puntuaron mejor, lo que puede traducirse en mejoras subjetivas de estética o adherencia al prompt.
- Estimación de confianza mediante `confidence_head.pt` y calibración asociada, útil para filtrar o puntuar generaciones en pipelines de investigación.
- Compatibilidad con la librería `diffusers` y, por tanto, con el ecosistema de schedulers, LoRAs y técnicas de optimización de SDXL.
- No se documentan capacidades de edición de imagen, inpainting, controlnet, tool calling, agentes ni multilingüismo más allá del codificador de texto de SDXL.

## Casos de uso

- Investigación en alineamiento con preferencias: el modelo sirve como checkpoint de referencia para reproducir el método RatioDiff sobre SDXL y comparar curvas de entrenamiento con los logs incluidos en el repositorio.
- Estudio de calibración de recompensas: la cabeza de confianza y el fichero `calibration.json` permiten analizar cómo se correlaciona la confianza estimada con la preferencia humana en Pick-a-Pic v2.
- Generación de imágenes de concepto en entornos de investigación: al estar ajustado sobre preferencias, puede producir imágenes con estética más alineada con los criterios de anotadores, útil para prototipado visual interno.
- Base para nuevos fine-tunings: al conservar la arquitectura SDXL, puede servir como punto de partida para LoRAs o ajustes específicos de dominio en proyectos académicos.
- Evaluación comparativa de métodos de alineamiento: permite contrastar RatioDiff frente a DPO, RLHF u otros métodos sobre el mismo dataset y la misma base SDXL.
- Docencia y divulgación: el repositorio incluye logs y estados de entrenamiento, lo que facilita explicar el flujo completo de un ajuste fino de difusión en una sola GPU H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el UNet tiene aproximadamente 2.570 millones de parámetros; en fp16 requiere en torno a 5 GB solo para los pesos del UNet, y el pipeline SDXL completo (UNet + VAE + dos codificadores de texto) ronda los 10-12 GB en fp16.
- GPU recomendadas: H100 o A100 para el pipeline completo sin optimizaciones; RTX 4090 (24 GB) para inferencia cómoda en fp16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y, con cuantización o `enable_model_cpu_offload`, en GPUs de 8-12 GB.
- Opciones de despliegue: `diffusers` con `StableDiffusionXLPipeline`, `Diffusers` + `torch.compile`, ComfyUI o Automatic1111 si se exporta el UNet al formato esperado; llama.cpp y Ollama no aplican a modelos de difusión.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros (UNet) | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RatioDiff SDXL (este modelo) | 2.567 M | 1024x1024 | sin benchmarks publicados | openrail++ | Hugging Face, 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | ~2.567 M | 1024x1024 | benchmarks públicos de SDXL | openrail++ | Hugging Face, ampliamente usado |
| SDXL ajustado con DPO (variantes comunitarias) | ~2.567 M | 1024x1024 | variable, sin benchmarks estandarizados | openrail++ | Hugging Face, disponibilidad variable |

No se dispone de datos de rendimiento del modelo como para establecer una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, resolución y licencia.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones humanas independientes; el rendimiento real del ajuste frente a SDXL base es desconocido.
- El modelo se distribuye como UNet suelto más artefactos de entrenamiento; no es un pipeline completo listo para usar sin montarlo con los componentes de SDXL base.
- El repositorio ocupa 195,1 GB, en gran parte por los estados de entrenamiento de Accelerate; la descarga completa es costosa y puede no ser necesaria para inferencia.
- Riesgo de sesgos heredados de SDXL base y del dataset Pick-a-Pic v2, que no está caracterizado en la model card.
- Posible sobreajuste a la distribución de prompts y estilos de Pick-a-Pic v2, con degradación en dominios no representados.
- Riesgo de alucinación visual y de adherencia imperfecta al prompt, inherente a los modelos de difusión.
- La licencia openrail++ impone restricciones de uso; conviene revisar sus términos antes de cualquier uso comercial.
- No hay información sobre el codificador de texto ni sobre si el ajuste afecta a los componentes de texto; solo se publica el UNet.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/minhnv7/ratiodiff-h100-1gpu-sdxl-85k
- Repositorio del método: https://github.com/Vinhable/ratiodiff-h100-1gpu
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
