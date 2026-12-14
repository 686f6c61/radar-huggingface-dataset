# cokeadrink/minimax-h3-fl2va-lightning-4step

## Resumen

`cokeadrink/minimax-h3-fl2va-lightning-4step` es un repositorio de ComfyUI que empaqueta los pesos de inferencia de MiniMax H3 en la variante FL2VA (image-to-video con audio nativo), cuantizados en INT8 con la técnica ConvRot y sin los pesos Turbo fusionados. El autor del repositorio es `cokeadrink`, pero el modelo subyacente es MiniMax H3, y los ficheros base coinciden con el repositorio oficial `Comfy-Org/MiniMax-H3` en un commit concreto, por lo que se trata de un espejo de pesos con metadatos propios más un LoRA opcional de aceleración.

El pipeline declarado es `image-to-video`: el modelo genera vídeo a partir de una imagen de referencia y, además, produce audio nativo mediante un VAE de audio dedicado. La relevancia práctica del repositorio es que ofrece una configuración lista para ComfyUI con dos modos de muestreo documentados: un modo base de 20 pasos y un modo Turbo de 8 pasos fijos que requiere un LoRA entrenado a 768p.

El nombre del repositorio menciona "4step", pero la propia model card aclara que el nombre no obliga a muestrear en cuatro pasos y que la configuración Turbo documentada es de 8 pasos. El tamaño total del repositorio es de 67,3 GB, de los cuales 42,47 GB corresponden a los cuatro ficheros base y 1,956 GB al LoRA opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para image-to-video con VAE de audio y VAE de video separados; checkpoint pruned INT8 ConvRot FL2VA |
| Parametros totales | no disponible (el repo no publica recuento de parametros; el text encoder es Qwen3-VL 32B segun el nombre del fichero) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ConvRot) en el checkpoint de difusion; NVFP4/AWQ en el text encoder; FP32 en el VAE de audio; FP16 en el VAE de video; BF16 en el LoRA Turbo |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe el checkpoint de difusión como "pruned INT8 ConvRot FL2VA", es decir, un modelo de difusión podado y cuantizado a INT8 con la transformación ConvRot, en la variante FL2VA, que incorpora generación de audio nativo junto al vídeo. El repositorio separa explícitamente los componentes: un checkpoint de difusión, un text encoder basado en Qwen3-VL 32B en NVFP4/AWQ, un VAE de audio en FP32 y un VAE de video en FP16. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación operativa documentada es la doble configuración de muestreo. El modo base usa 20 pasos con sampler `res_multistep` y scheduler `simple`, con shifts de vídeo/audio de 12/3 y sin LoRA. El modo Turbo usa 8 pasos fijos con sampler `Euler` y scheduler `simple`, shifts de 6/3 y un LoRA de 8 pasos entrenado a 768p con fuerza 1.0. La model card advierte de que la calidad de audio, la velocidad y el uso del LoRA entrenado a 768p cuando se genera a 480p requieren validación.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) mediante pipeline de difusión.
- Generación de audio nativo asociado al vídeo, mediante un VAE de audio dedicado en FP32.
- Dos modos de muestreo: base de 20 pasos y Turbo de 8 pasos fijos con LoRA opcional.
- Integración nativa con ComfyUI como librería declarada (`library_name: comfyui`).
- Soporte de cuantización mixta por componente: INT8 en difusión, NVFP4/AWQ en el text encoder, FP16/FP32 en los VAE.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta soporte multilingüe explícito ni lista de idiomas.

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen de producto: el modelo toma una foto fija y produce un clip con movimiento, y el VAE de audio permite añadir una pista sonora en la misma pasada sin pipeline externo.
- Creación de contenido para redes sociales: el modo Turbo de 8 pasos reduce el coste de inferencia frente a los 20 pasos del modo base, lo que facilita iterar sobre variaciones de un mismo prompt en una sesión de trabajo.
- Prototipado de storyboards animados: a partir de ilustraciones o keyframes, el modelo genera transiciones animadas que el equipo de producción puede revisar antes de pasar a un pipeline de render final.
- Efectos de audio sincronizados en postproducción ligera: el VAE de audio en FP32 permite generar ambiente o acompañamiento sonoro junto al vídeo, útil para maquetas y previsiones.
- Flujos de trabajo en ComfyUI para artistas técnicos: al estar empaquetado como nodos de ComfyUI con ficheros separados por componente, se puede integrar en grafos existentes y sustituir solo el text encoder o el LoRA según el caso.
- Evaluación comparativa de cuantizaciones: el repositorio permite medir el impacto de INT8 ConvRot frente a los pesos originales de `Comfy-Org/MiniMax-H3`, así como la diferencia entre muestreo base y Turbo a 480p y 768p.
- Generación de clips cortos con audio para demos de producto: la combinación de vídeo y audio nativo en un único checkpoint simplifica el despliegue en entornos con recursos limitados frente a pipelines de vídeo más TTS por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 42,47 GB para los cuatro ficheros base en decimal; 44,43 GB si se añade el LoRA Turbo de 1,956 GB. El repositorio completo ocupa 67,3 GB.
- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia de orden de magnitud, los pesos base suman 42,47 GB, por lo que la inferencia requiere una GPU con al menos esa capacidad de memoria más el overhead de activaciones y del VAE de audio en FP32.
- GPU recomendadas: no disponibles en la información proporcionada. Por el volumen de pesos, el despliegue encaja en GPUs de centro de datos con 48 GB o más (A100 80 GB, H100, L40S 48 GB); no cabe en GPUs de consumo de 24 GB sin cuantización adicional no documentada.
- Cabe en consumer GPU: no hay datos que lo confirmen; con 42,47 GB de pesos base no es viable en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en la configuración publicada.
- Opciones de despliegue: ComfyUI es la librería declarada y el formato de referencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modo Turbo de 8 pasos es la alternativa rápida frente a los 20 pasos del modo base, sin cifras de tiempo por clip.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cokeadrink/minimax-h3-fl2va-lightning-4step` | Image-to-video con audio, INT8 ConvRot | no disponible | no disponible | minimax-h3-community | Hugging Face, 0 descargas, 0 likes |
| `Comfy-Org/MiniMax-H3` | Image-to-video con audio, pesos base | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (origen de los pesos de este repo) |
| `lightx2v/Minimax-h3-Turbo` | LoRA de aceleración para MiniMax H3 | no disponible (LoRA de 1,956 GB) | no disponible | MiniMax H3 Community License | Hugging Face (origen del LoRA de 8 pasos) |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría. Los dos modelos listados no son alternativas independientes, sino las fuentes de procedencia de los ficheros que empaqueta este repositorio.

## Limitaciones y advertencias

- El nombre del repositorio ("4step") es engañoso: la model card aclara que el checkpoint base no fuerza cuatro pasos y que la configuración Turbo documentada es de 8 pasos fijos.
- La calidad de audio, la velocidad y el comportamiento del LoRA entrenado a 768p cuando se usa a 480p están sin validar según el propio autor.
- El repositorio tiene 0 descargas y 0 likes, y el autor (`cokeadrink`) no es el desarrollador original de MiniMax H3; se trata de un espejo de pesos con metadatos propios.
- La licencia es `minimax-h3-community` (etiquetada como `other` en Hugging Face); las restricciones de uso comercial deben consultarse en el fichero `LICENSE` y en `NOTICE`, que no se reproducen en la información disponible.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de difusión de vídeo, el riesgo relevante es de artefactos visuales y desincronización de audio, no de alucinación textual.
- El text encoder es Qwen3-VL 32B en NVFP4/AWQ, lo que añade requisitos de memoria y de soporte de cuantización NVFP4 en el entorno de ejecución.
- Los pesos están podados y cuantizados a INT8 ConvRot, por lo que la fidelidad respecto al modelo original no está cuantificada en la información disponible.
- No hay información sobre longitud de contexto, resolución máxima de vídeo, duración máxima de clip ni número de frames por generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cokeadrink/minimax-h3-fl2va-lightning-4step
- Repositorio de pesos base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Repositorio del LoRA Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Especificaciones del autor para esta variante: https://github.com/ModelTC/Minimax-H3-Turbo#1-model-specs
