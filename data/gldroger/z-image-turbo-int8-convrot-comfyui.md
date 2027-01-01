# gldroger/Z-Image-Turbo-INT8-ConvRot-ComfyUI

## Resumen

Z-Image-Turbo-INT8-ConvRot-ComfyUI es una cuantización a INT8 con escalado por filas (ConvRot) del modelo de difusión Z-Image-Turbo de Tongyi-MAI, empaquetada para su uso directo en ComfyUI. Lo publica el usuario gldroger y deriva de los pesos BF16 oficiales distribuidos por Comfy-Org, sin ningún entrenamiento adicional: se trata exclusivamente de una conversión de precisión del modelo de difusión.

El paquete ocupa 6,3 GB en formato safetensors y se integra en el flujo de trabajo de ComfyUI mediante el nodo Load Diffusion Model, siempre que la instalación soporte INT8 ConvRot. No incluye el codificador de texto ni el VAE: hay que descargar aparte `qwen_3_4b.safetensors` (cargado con tipo CLIP `lumina2`) y `ae.safetensors` desde los repositorios de Comfy-Org.

Su relevancia es práctica: permite ejecutar un modelo de generación de imagen de alta calidad con menor huella de memoria que la versión BF16, y el autor indica que la conversión se probó en Apple Silicon con ComfyUI 0.50.0 y ComfyUI-AppleSilicon-Optimized, lo que lo hace interesante para equipos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (text-to-image), cuantizado a INT8 con ConvRot y escalado por filas; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot con row scaling (preset Z-Image) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamano del repo 6,3 GB, libreria `comfyui`, pipeline `text-to-image`, modelo base `Tongyi-MAI/Z-Image-Turbo` con relacion `quantized`, checksum disponible en `SHA256SUMS` y aviso de procedencia en `NOTICE` y en los metadatos del archivo.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino una conversión de precisión del modelo de difusión de Z-Image-Turbo. La conversión se realizo con la herramienta `convert-to-quant` aplicando cuantizacion INT8, esquema ConvRot, escalado por filas y el preset Z-Image, partiendo de los pesos BF16 publicados por Comfy-Org en `split_files/diffusion_models`. No se realizo ningun tipo de entrenamiento, ajuste fino ni destilado adicional durante la conversion.

La model card no detalla la arquitectura interna del difusor (tipo de backbone, numero de bloques, mecanismo de atencion ni datos de entrenamiento del modelo original, como numero de tokens o uso de RLHF/DPO). Tampoco se documenta el impacto numerico de la cuantizacion frente a la version BF16. El archivo incluye un aviso de cambio en sus metadatos, y el autor proporciona el archivo NOTICE para la procedencia y SHA256SUMS para verificar la integridad.

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image).
- Ejecucion dentro de ComfyUI mediante el nodo Load Diffusion Model con el dtype de pesos por defecto.
- Flujo de inferencia rapido: el autor propone como punto de partida 1024 x 1024 con 9 pasos, CFG 1.0, sampler Euler y scheduler simple, y sugiere 6 pasos para un borrador mas rapido.
- Uso combinado con el codificador de texto Qwen 3 4B (`qwen_3_4b.safetensors`, tipo CLIP `lumina2`) y el VAE `ae.safetensors` de Comfy-Org.
- Compatibilidad declarada con instalaciones de ComfyUI que soporten INT8 ConvRot; la conversion se probo en Apple Silicon con ComfyUI 0.50.0 y ComfyUI-AppleSilicon-Optimized.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; no disponibles.

## Casos de uso

- Generacion de imagenes en local con ComfyUI: el modelo se coloca en `models/diffusion_models/` y se usa con el nodo Load Diffusion Model para producir imagenes 1024 x 1024 con 9 pasos, lo que encaja en flujos creativos iterativos donde importa la memoria disponible.
- Equipos con Apple Silicon: al estar cuantizado a INT8 y haberse probado con ComfyUI-AppleSilicon-Optimized, es una opcion para Mac con memoria unificada, donde los pesos BF16 de un difusor pueden resultar demasiado grandes.
- Prototipado rapido de prompts: con 6 pasos en modo borrador se pueden generar varias candidatas por prompt antes de lanzar la generacion final a 9 pasos, reduciendo el coste de cada iteracion.
- Pipelines de generacion por lotes en servidor: al reducir el peso del difusor a 6,3 GB en INT8, se libera memoria para el codificador de texto y el VAE en la misma GPU, permitiendo mayor concurrencia o modelos auxiliares en paralelo.
- Integracion en flujos de trabajo existentes de ComfyUI: al mantener el formato safetensors y la estructura `diffusion_models/`, se puede sustituir la version BF16 por esta cuantizada sin rehacer el grafo.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad y el ahorro de memoria de INT8 ConvRot frente a BF16 con el mismo prompt, semilla y parametros de muestreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparaciones con la version BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El archivo del difusor pesa 6,3 GB, por lo que el pico de memoria debe cubrir ese peso mas las activaciones, el codificador de texto Qwen 3 4B y el VAE.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que la conversion se probo en Apple Silicon con ComfyUI 0.50.0 y ComfyUI-AppleSilicon-Optimized.
- Cabe en GPU de consumo: no confirmado; dado el tamano de 6,3 GB del difusor, es plausible en tarjetas con 12 GB o mas, pero no hay mediciones publicadas en esta ficha.
- Opciones de despliegue: ComfyUI (unica libreria declarada, con soporte para INT8 ConvRot); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un difusor de este formato.
- Latencia y throughput: no disponibles; el autor solo recomienda 9 pasos (o 6 como borrador) con sampler Euler y scheduler simple a 1024 x 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gldroger/Z-Image-Turbo-INT8-ConvRot-ComfyUI | no disponible | 1024 x 1024 (configuracion recomendada) | INT8 ConvRot | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Tongyi-MAI/Z-Image-Turbo | no disponible | no disponible | BF16 (modelo original) | no disponible en esta informacion | Hugging Face (modelo base) |
| Comfy-Org/Z-Image-Turbo (split_files) | no disponible | no disponible | BF16 | no disponible en esta informacion | Hugging Face (repositorio de pesos de Comfy)**

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un modelo de difusion aislado: no incluye el codificador de texto ni el VAE, que deben descargarse por separado (`qwen_3_4b.safetensors` con tipo CLIP `lumina2` y `ae.safetensors`).
- Requiere una version de ComfyUI con soporte para INT8 ConvRot; en instalaciones sin ese soporte el archivo no se cargara correctamente.
- La cuantizacion INT8 con ConvRot puede introducir diferencias de calidad frente a la version BF16; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- El autor no documenta sesgos, idiomas soportados ni comportamiento con prompts en castellano; la informacion de idiomas figura como no disponible.
- No hay datos sobre riesgo de alucinacion visual, artefactos o degradacion en resoluciones distintas de 1024 x 1024.
- El repositorio tiene 0 descargas y 0 likes y se publico el 2027-01-01, por lo que no existe validacion de la comunidad.
- La procedencia y la integridad deben verificarse con `NOTICE` y `SHA256SUMS` antes de usar el archivo en produccion.
- La licencia declarada es apache-2.0 sobre la conversion, pero no se detalla la licencia del modelo base en la informacion proporcionada; conviene confirmarla antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/gldroger/Z-Image-Turbo-INT8-ConvRot-ComfyUI
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Pesos BF16 de Comfy-Org (diffusion_models): https://huggingface.co/Comfy-Org/Z-Image-Turbo/tree/main/split_files/diffusion_models
- Codificador de texto y VAE de Comfy-Org: https://huggingface.co/Comfy-Org/Z-Image-Turbo/tree/main/split_files
- Archivo NOTICE (procedencia): https://huggingface.co/gldroger/Z-Image-Turbo-INT8-ConvRot-ComfyUI/blob/main/NOTICE
- Archivo SHA256SUMS (checksum): https://huggingface.co/gldroger/Z-Image-Turbo-INT8-ConvRot-ComfyUI/blob/main/SHA256SUMS
