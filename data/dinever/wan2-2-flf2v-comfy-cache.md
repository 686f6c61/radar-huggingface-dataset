# dinever/wan2.2-flf2v-comfy-cache

## Resumen

`dinever/wan2.2-flf2v-comfy-cache` es un bundle de pesos de Wan 2.2 FLF2V (first-last-frame to video) preparado para cacheo en RunPod Serverless y para su uso en ComfyUI. No se trata de un modelo entrenado por el autor del repositorio (`dinever`): los pesos se copian del repositorio `Comfy-Org/Wan-2.2`, en concreto del directorio `split_files`, y se reorganizan en un layout esperado por ComfyUI (`diffusion_models/`, `loras/`, `text_encoders/`, `vae/`).

El paquete agrupa los expertos de ruido alto y bajo del modelo Wan 2.2 14B de image-to-video en precisión FP8, los LoRA LightX2V de 4 pasos, el codificador de texto UMT5-XXL en FP8 y el VAE de Wan 2.1. Es relevante para desarrolladores que despliegan generación de vídeo en entornos serverless, porque reduce el trabajo de descarga y organización de pesos en cada arranque de instancia.

El repositorio ocupa 38,0 GB y se publica bajo licencia Apache 2.0. No incluye información sobre benchmarks, idiomas ni pipeline declarado en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (expertos de ruido alto/bajo, tipo Mixture of Experts de dos ramas) |
| Parametros totales | 14B en el backbone de difusion (Wan 2.2 14B I2V); total del bundle no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (codificador de texto UMT5-XXL) |
| Tipos de cuantizacion | FP8 para los expertos de difusion y el codificador de texto; pesos originales en otro formato no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout de ComfyUI: `diffusion_models/`, `loras/`, `text_encoders/`, `vae/`); confirmacion del formato no disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El modelo base es Wan 2.2 14B en su variante image-to-video, con dos expertos de ruido (alto y bajo) que se emplean en fases distintas del proceso de difusion. El bundle incluye ambos expertos en FP8, junto con dos LoRA de LightX2V para destilación a 4 pasos, lo que permite reducir el número de pasos de muestreo respecto a la inferencia estándar. El codificador de texto es UMT5-XXL en FP8 y el VAE es el de Wan 2.1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en Wan 2.2. El repositorio tampoco documenta innovaciones técnicas adicionales más allá de la organización de los pesos para cacheo en RunPod Serverless y su compatibilidad con ComfyUI. La variante FLF2V indica que el modelo acepta un fotograma inicial y uno final para interpolar la secuencia de vídeo.

## Capacidades

- Generación de vídeo a partir de un fotograma inicial y uno final (first-last-frame to video).
- Generación de vídeo condicionada por texto mediante el codificador UMT5-XXL.
- Muestreo acelerado a 4 pasos mediante los LoRA LightX2V incluidos.
- Uso de expertos de ruido alto y bajo para cubrir distintas fases de la difusión.
- Integración directa con ComfyUI mediante el layout de carpetas del bundle.
- Carga optimizada en RunPod Serverless Cached Models.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso

- Interpolación de vídeo entre dos fotogramas clave: el modelo recibe un primer y un último fotograma y genera los intermedios, útil para animar transiciones en postproducción.
- Generación de vídeo en serverless con RunPod: el bundle está pensado para cacheo de modelos, de modo que las instancias arrancan con los pesos ya disponibles y se evita la descarga de 38 GB en cada inicio.
- Flujos de trabajo en ComfyUI: los pesos se organizan en las carpetas que ComfyUI espera, por lo que se pueden cargar directamente en grafos de generación de vídeo.
- Prototipado rápido de vídeo con 4 pasos: los LoRA LightX2V permiten reducir el coste de muestreo, adecuado para iterar sobre prompts y fotogramas en entornos de desarrollo.
- Automatización de pipelines de contenido: integración en un servicio que recibe dos imágenes y devuelve un clip, con el modelo cargado en una GPU con suficiente VRAM.
- Evaluación comparativa de modelos de vídeo: el bundle facilita reproducir experimentos con Wan 2.2 14B en FP8 sin gestionar manualmente los ficheros de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repositorio es de 38,0 GB, por lo que se requiere una GPU con memoria suficiente para cargar los expertos FP8, el codificador de texto y el VAE.
- GPU recomendadas: no disponible; por el tamaño del bundle, se intuye que no cabe en GPUs de consumo de gama media, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ComfyUI y RunPod Serverless Cached Models son los entornos mencionados en la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinever/wan2.2-flf2v-comfy-cache | 14B (backbone) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Comfy-Org/Wan-2.2 | 14B (backbone) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones suficientes para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo original: es una copia reorganizada de pesos de `Comfy-Org/Wan-2.2`; la calidad y el comportamiento dependen del modelo base.
- No se documentan sesgos conocidos ni evaluación de alucinación en la información disponible.
- No se especifican idiomas soportados ni limitaciones de contexto del codificador de texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Wan 2.2 y de los LoRA LightX2V incluidos.
- El repositorio no incluye benchmarks ni métricas de calidad; no hay evidencia publicada de su rendimiento frente a otras variantes.
- El tamaño de 38,0 GB implica requisitos de almacenamiento y de VRAM que deben validarse antes de desplegar en producción.
- El pipeline no está declarado en los metadatos de Hugging Face, por lo que la integración debe hacerse a través del layout de ComfyUI documentado.

## Enlaces

- Hugging Face: https://huggingface.co/dinever/wan2.2-flf2v-comfy-cache
- Repositorio de origen de los pesos: https://huggingface.co/Comfy-Org/Wan-2.2
- RunPod Serverless Cached Models: no disponible
- ComfyUI: no disponible
