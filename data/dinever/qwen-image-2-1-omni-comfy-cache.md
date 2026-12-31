# dinever/qwen-image-2.1-omni-comfy-cache

## Resumen

Este repositorio, `dinever/qwen-image-2.1-omni-comfy-cache`, no es un modelo entrenado desde cero, sino un paquete ("bundle") de archivos de pesos destinado a pruebas de modelos en caché dentro de RunPod Serverless. Reúne únicamente cuatro ficheros empleados por un flujo de trabajo de ComfyUI: un modelo de difusión en formato FP8, un LoRA de aceleración de 8 pasos, un codificador de texto Qwen3-VL de 8 mil millones de parámetros en INT8 y un VAE en bf16.

El peso está en el modelo base subyacente, Qwen-Image-2.1, un modelo de generación de imágenes de la familia Qwen, más la variante "omni" cuantizada y "uncensored" publicada por chatrlabs, y los archivos oficiales de Comfy-Org. El repositorio ocupa 17,8 GB y está orientado explícitamente a uso personal de investigación, según indica su propia model card.

Su relevancia es de tipo práctico: sirve como caché preempaquetada de un pipeline de inferencia de imagen con ComfyUI, lo que simplifica el despliegue en infraestructura serverless sin tener que localizar y descargar los cuatro componentes por separado. No se trata de un modelo con ficha técnica propia completa: la información disponible es escasa y casi toda relativa al empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el bundle contiene un modelo de difusion, un LoRA, un codificador de texto Qwen3-VL y un VAE; no se detalla la arquitectura interna) |
| Parametros totales | no disponible (el codificador de texto es Qwen3-VL de 8B; el resto de componentes no declara parametros) |
| Parametros activos | no disponible (no se indica si alguna de las piezas es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (diffusion model), FP32 (LoRA), INT8 (text encoder), BF16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License para el modelo base Qwen/Qwen-Image-2.1; el bundle se declara para uso personal de investigacion |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo ni su proceso de entrenamiento. El repositorio agrupa cuatro artefactos: un `qwen-image-2.1-omni-v0.2-FP8-comfy.safetensors` en `diffusion_models/`, un LoRA `chatrlabs-omni-turbo-v0.2-8step-fp32.safetensors` en `loras/`, un codificador de texto `qwen3vl_8b_int8_convrot.safetensors` en `text_encoders/` y un `qwen_image_2.1_vae_bf16.safetensors` en `vae/`. El nombre del LoRA indica que su funcion es reducir el numero de pasos de muestreo a 8 ("8step"), con lo que se acelera la generacion.

Las fuentes citadas son `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized` (carpeta `omni_v0.2/`) y `Comfy-Org/Qwen-Image-2.1`, y el modelo base es `Qwen/Qwen-Image-2.1`. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ajuste con RLHF/DPO ni innovaciones tecnicas de decodificacion o atencion.

## Capacidades

- Generacion de imagenes a partir de texto en un pipeline de ComfyUI, usando el modelo de difusion FP8 junto al VAE bf16.
- Aceleracion de la inferencia mediante el LoRA de 8 pasos ("turbo"), que reduce el numero de pasos de muestreo necesarios.
- Codificacion de instrucciones y prompts mediante un codificador de texto Qwen3-VL de 8B en INT8, con la capacidad multimodal que el nombre del componente sugiere, aunque no se documenta explicitamente fuera del propio nombre.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales.
- No se documentade forma explicita el soporte multilingue, mas alla de lo que pueda proporcionar Qwen3-VL como codificador, dato que no esta en la informacion proporcionada.

## Casos de uso

- Laboratorio de pruebas en RunPod Serverless: el bundle actua como modelo en cache, de modo que un endpoint puede cargar los cuatro ficheros sin descargarlos desde fuentes externas y sin ensamblar rutas de forma manual.
- Prototipado de flujos de ComfyUI en maquina local o en nodo puntual: la estructura estandar de carpetas (`diffusion_models/`, `loras/`, `text_encoders/`, `vae/`) permite apuntar los nodos del workflow directamente al repositorio.
- Investigacion personal sobre generacion de imagenes: el uso declarado es de investigacion personal, por lo que encaja en entornos de experimentacion de un desarrollador o investigador individual sin necesidad de un montaje de licencias complejo.
- Experimentacion con cuantizacion mixta: al combinar FP8 en difusion, INT8 en el codificador de texto y BF16 en el VAE, resulta util para medir el impacto de la cuantizacion en calidad y consumo de VRAM.
- Evaluacion de aceleracion con LoRA turbo de 8 pasos: permite comparar calidad y tiempo de generacion frente al modelo base sin el LoRA, en un entorno reproducible.
- Reproduccion de resultados: al fijar una version concreta (`omni_v0.2/`) de los cuatro ficheros, sirve para repetir experimentos sobre el mismo material de polpesos.
- Despliegue de endpoints de generacion de imagen a pequena escala: el tamaño de 17,8 GB y la presencia de FP8/INT8 sugieren una huella de VRAM moderada, aunque no se han publicado cifras concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia aproximada por cuantizacion, el fichero FP8 del modelo de difusion ronda los 8-10 GB, el codificador Qwen3-VL 8B en INT8 ronda los 8-9 GB y el VAE bf16 es de pocos cientos de MB; el total combinado se situaria en torno a 18-20 GB si todos los componentes residen simultaneamente en memoria, cifra que es una estimacion, no un dato publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el formato FP8, las GPUs con soporte nativo para FP8 (generacion Hopper o superior) serian las mas adecuadas.
- Capacidad en GPU de consumo: no confirmada en la informacion proporcionada. El tamaño combinado de los pesos sugiere que puede requerir GPUs de gama alta o solenoid de memoria unificada, pero no hay datos publicados.
- Opciones de despliegue: ComfyUI (el bundle esta formado por el layout que consume ComfyUI) y RunPod Serverless con modelos en cache. No se indican otras opciones como vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinever/qwen-image-2.1-omni-comfy-cache (este bundle) | no disponible (codificador 8B + difusion + VAE) | no disponible | no disponible | Qwen Research License (base), personal research | Hugging Face, 0 descargas |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | no disponible | no disponible | no disponible | no disponible | Hugging Face (fuente citada) |
| Comfy-Org/Qwen-Image-2.1 | no disponible | no disponible | no disponible | Qwen Research License | Hugging Face (fuente citada) |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | no disponible | Qwen Research License | Hugging Face (modelo base) |

No se dispone de datos comparativos de rendimiento ni de parametros concretos para los modelos de la tabla; la comparativa se limita a la relacion de procedencia y licencia.

## Limitaciones y advertencias

- El repositorio no es un modelo de proposito general, sino un cache bundle para pruebas en RunPod Serverless; no debe esperarse de el una model card tecnica completa.
- La licencia del modelo base es la Qwen Research License, que el autor restringe a uso personal de investigacion. El uso comercial no esta autorizado segun esta indicacion.
- La variante se denomina "uncensored" y proviene de una fuente de terceros (chatrlabs); conviene revisar su procedencia y sus implicaciones antes de desplegarla.
- No hay informacion sobre sesgos, riesgo de alucinacion, contextos maximos, idiomas soportados ni requisitos de VRAM oficiales.
- El repo tiene 0 descargas y 0 likes y fue creado el 2026-12-31, por lo que casi no existe comunidad ni validacion externa.
- No se incluyen capacidades de tool calling, agentes ni modo de razonamiento.
- Los componentes tienen cuantizaciones distintas (FP8, INT8, FP32, BF16); cualquier evaluacion de calidad debe tener en cuenta que no se ha publicado la perdida asociada a la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dinever/qwen-image-2.1-omni-comfy-cache
- Fuente de los componentes omni cuantizados: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Componentes de Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
