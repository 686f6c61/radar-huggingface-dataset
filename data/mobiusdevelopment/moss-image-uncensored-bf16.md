# MobiusDevelopment/MOSS-Image-Uncensored-BF16

## Resumen

MOSS-Image Uncensored BF16 es un modelo de generación de imágenes texto-a-imagen derivado de OpenMOSS-Team/MOSS-Image-SFT, publicado por MobiusDevelopment. Se trata de un reempaquetado del modelo base en el formato de la librería diffusers, al que se le ha fusionado (merge) un LoRA de contenido para adultos de axiomofmind a escala 0.8. Los pesos del modelo fusionado se presentan sin modificaciones respecto al repositorio original del LoRA, y los ficheros de pipeline y scheduler son idénticos byte a byte al modelo base.

El modelo resuelve la generación de imágenes de 1024x1024 píxeles a partir de prompts de texto, con la particularidad de que se ha eliminado parcialmente el filtrado de contenido explícito mediante la fusión del LoRA mencionado. Está pensado para entornos controlados de creación de contenido adulto, no para uso general.

Con 5.082.308.624 parámetros (unos 5,08 mil millones) y un repositorio de 27,2 GB de pesos en bfloat16, es un modelo relativamente pesado que requiere offloading a CPU para caber en GPUs de 20 GB. La licencia es Apache 2.0, heredada del modelo base y del LoRA. Es relevante ahora por la proliferación de variantes "uncensored" de modelos de difusión y por las implicaciones éticas y legales que conllevan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (MOSS-Image), pipeline `MOSSImagePipeline` |
| Parámetros totales | 5.082.308.624 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout diffusers) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión texto-a-imagen de la familia MOSS-Image, empaquetado para diffusers mediante un `pipeline_moss_image.py` personalizado que requiere `trust_remote_code=True`. Los ficheros de pipeline, `model_index.json` y scheduler son idénticos byte a byte al modelo base OpenMOSS-Team/MOSS-Image-SFT, por lo que la arquitectura subyacente no se ha alterado.

El entrenamiento del modelo base no se detalla en la información disponible; lo que sí se documenta es el proceso de derivación: se parte de MOSS-Image-SFT y se fusiona el LoRA axiomofmind/Moss-image-nsfw-uncensored-lora (carpeta merged-model, commit 5f24e258ebb2a7d8aa77ee4940504dd57b54d5b9) a escala 0.8. No se especifica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la fusión de LoRA a escala 0.8, que modera la intensidad del efecto del LoRA respecto a una fusión completa.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024x1024 píxeles.
- Generación de contenido explícito para adultos mediante el prefijo de prompt `moss_xvstyle`, que activa el estilo de fotografía adulta explícita.
- Ejecución con offloading a CPU (`enable_model_cpu_offload`) para reducir requisitos de VRAM.
- Control de pasos de inferencia (`num_inference_steps`, por defecto 30) y escala de guía (`guidance_scale`, por defecto 3.0).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio (es un modelo de generación de imagen).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Creación de contenido adulto controlado: el modelo permite generar imágenes explícitas mediante el prefijo `moss_xvstyle`, adecuado para plataformas de contenido para adultos con verificación de edad y consentimiento.
- Prototipado de estilos fotográficos: la fusión del LoRA a escala 0.8 permite explorar variaciones de estilo respecto al modelo base sin reentrenar.
- Investigación sobre filtrado y seguridad en modelos de difusión: sirve como caso de estudio de cómo un LoRA puede alterar el comportamiento de un modelo base y de las dificultades de moderación.
- Generación de imágenes de referencia para ilustración: con prompts no explícitos, el pipeline base sigue funcionando para generar imágenes de 1024x1024 en 30 pasos.
- Despliegue en GPUs de consumo con offloading: al requerir unos 20 GB de VRAM con offload y 40 GB de RAM, puede ejecutarse en estaciones de trabajo con una sola GPU de gama alta.
- Evaluación comparativa de variantes uncensored: útil para medir diferencias de calidad y sesgo frente al modelo base OpenMOSS-Team/MOSS-Image-SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 20 GB con offloading a CPU activado; sin offload, los 27,2 GB de pesos en BF16 requieren más de 27 GB de VRAM.
- RAM del sistema: aproximadamente 40 GB con offload.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, ajustada con offload), A6000 (48 GB).
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 (24 GB) solo con offloading a CPU; en GPUs de 16 GB o menos no es viable sin cuantización adicional no documentada.
- Opciones de despliegue: diffusers con `DiffusionPipeline` y `custom_pipeline="pipeline_moss_image"`, `trust_remote_code=True`, `torch_dtype={"default": torch.bfloat16, "vae": torch.float32}`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Image Uncensored BF16 | 5,08 mil M | no aplica | Apache 2.0 | Hugging Face (diffusers) |
| OpenMOSS-Team/MOSS-Image-SFT (base) | no disponible | no aplica | Apache 2.0 (según modelo derivado) | Hugging Face |
| axiomofmind/Moss-image-nsfw-uncensored-lora (LoRA) | no disponible | no aplica | Apache 2.0 (según modelo derivado) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está diseñado para generar material explícito; su uso debe restringirse a mayores de edad y a entornos con verificación de edad.
- Prohibición absoluta de representar menores o personas reales sin consentimiento, según las reglas del autor.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, artefactos o composiciones incoherentes, especialmente en prompts complejos.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del LoRA; probable sesgo hacia ciertos cánones estéticos y demográficos.
- Limitaciones de idioma: no se especifican los idiomas soportados en los prompts.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a normativas locales sobre material adulto y a las políticas de las plataformas de distribución.
- Caveat para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `pipeline_moss_image.py` antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.
- El modelo no incluye mecanismos de moderación propios; cualquier filtrado debe implementarse externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MobiusDevelopment/MOSS-Image-Uncensored-BF16
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de origen: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
