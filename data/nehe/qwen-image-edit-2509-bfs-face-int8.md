# NeHe/Qwen-Image-Edit-2509-BFS-Face-int8

## Resumen

NeHe/Qwen-Image-Edit-2509-BFS-Face-int8 es una copia no oficial, modificada y cuantizada a 8 bits de Qwen-Image-Edit-2509, el modelo de edicion de imagen a imagen de la familia Qwen (unos 20.441 millones de parametros segun los metadatos del Hub). El autor, NeHe, ha fusionado el LoRA BFS Face V1 (face swap) de Alissonerdx dentro de los pesos del transformer a escala 1.0 y ha convertido tanto el transformer como el text encoder a int8 weight-only mediante torchao, con el objetivo de que el conjunto quepa en una unica GPU de consumo.

El problema que resuelve es de memoria: en bf16 el transformer ocupa unos 41 GB y el text encoder (Qwen2.5-VL) unos 15,5 GB, lo que obliga a hacer streaming de pesos desde RAM a GPU en cada paso de denoising y eleva el tiempo por imagen a unos 4 minutos en una RTX 5090. Esta version reduce el transformer a 19,1 GB y el text encoder a 8,2 GB, con una descarga total de unos 27 GB frente a unos 57 GB del original, y permite mantener los pesos residentes en GPU.

Es relevante porque elimina dos fricciones de despliegue: no hay que descargar el modelo completo ni ejecutar la conversion (unos 100 segundos en cada arranque) y no hace falta descargar un LoRA aparte. El pipeline es image-to-image, con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para edicion de imagen (Qwen-Image-Edit-2509) con text encoder Qwen2.5-VL; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 20.441.497.280 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 weight-only (torchao `Int8WeightOnlyConfig`); el original esta en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformer y text encoder en int8; VAE, tokenizer y scheduler cargados desde Qwen/Qwen-Image-Edit-2509) |

## Arquitectura y entrenamiento

El modelo es un derivado del transformer de difusion de Qwen-Image-Edit-2509, un modelo de unos 20.000 millones de parametros para edicion de imagen condicionada por texto. El repositorio no reentrena el modelo base: parte de los pesos bf16 de Qwen/Qwen-Image-Edit-2509, carga el LoRA BFS Face V1 (`bfs_face_v1_qwen_image_edit_2509.safetensors`) y lo fusiona en el transformer a escala 1.0, y despues cuantiza a int8 tanto el transformer como el text encoder Qwen2.5-VL con torchao en modo weight-only.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica del repositorio es de despliegue, no de modelado: la cuantizacion int8 permite que el transformer (19,1 GB) permanezca completamente en GPU, con un pico medido de 20,4 GB usados y 21,7 GB reservados por PyTorch, y reduce el coste por imagen de unos 4 minutos a entre 1 y 2,5 minutos en una RTX 5090 con 15 pasos y aproximadamente 1 megapixel. El text encoder pasa de 15,5 GB a 8,2 GB; en una prueba la imagen resultante fue casi identica (diferencia media de pixel de 0,6 sobre una escala de 0 a 255).

## Capacidades

- Edicion de imagen a imagen condicionada por prompt de texto, con el pipeline `image-to-image` de diffusers.
- Face swap: intercambio de la cara de una imagen de referencia (Image 1) sobre una imagen objetivo (Image 2), con prompt especifico del LoRA BFS Face V1.
- Conservacion de pose e iluminacion de la imagen objetivo y ajuste del tono de piel, segun el prompt recomendado.
- Entrada multimodal de dos imagenes simultaneas (cara de referencia y cuerpo/escena objetivo).
- Control del numero de pasos de inferencia (`num_inference_steps`) y del `true_cfg_scale` (valor usado en el ejemplo: 15 pasos y 1.0).
- Reproducibilidad mediante semilla del generador de PyTorch.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: el modelo es exclusivamente de imagen.

## Casos de uso

- Prototipado de face swap en una sola GPU de consumo: con 20,4 GB de pico de VRAM, el pipeline se ejecuta integramente en una tarjeta de 24 GB sin streaming de pesos, lo que reduce el tiempo por imagen de unos 4 minutos a entre 1 y 2,5 minutos.
- Aplicaciones de edicion fotografica con interfaz propia: el repositorio incluye `load_pipeline.py`, de modo que una app puede descargar unos 27 GB una sola vez y cachear los pesos, sin ejecutar la conversion de 100 segundos en cada arranque.
- Generacion de retratos y avatares: la combinacion de una cara de referencia recortada y una foto objetivo permite sustituir el rostro manteniendo pose e iluminacion, util en flujos de creacion de contenido.
- Pruebas de concepto de investigacion sobre face swap: al estar ya fusionado el LoRA BFS Face V1 a escala 1.0, se puede evaluar el comportamiento del add-on sin gestionar dos artefactos separados (modelo base y LoRA).
- Pipelines de CI o entornos de demostracion: el repositorio se puede cargar desde cero con `huggingface_hub` y un script de carga, lo que simplifica la reproduccion de resultados con una semilla fija.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de int8 weight-only frente a bf16 en tareas de edicion de imagen, ya que el autor reporta una diferencia media de pixel de 0,6 en el text encoder y resultados visualmente equivalentes en una comparacion lado a lado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones del autor en una unica RTX 5090, 15 pasos y aproximadamente 1 megapixel:

| Metrica | Valor |
|---|---|
| Tiempo por imagen (int8, RTX 5090) | 1 a 2,5 minutos |
| Tiempo por imagen (bf16 con streaming, RTX 5090) | aproximadamente 4 minutos |
| VRAM pico medida | 20,4 GB usados, 21,7 GB reservados por PyTorch |
| Prueba con limite simulado de 22,9 GB | completada con el mismo resultado |
| Diferencia media de pixel (text encoder int8) | 0,6 sobre escala 0-255 |
| Tamano del transformer | 19,1 GB (frente a unos 41 GB en bf16) |
| Tamano del text encoder | 8,2 GB (frente a 15,5 GB en bf16) |
| Descarga total | unos 27 GB (frente a unos 57 GB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,4 GB de pico medidos con el transformer y el text encoder en int8; 21,7 GB reservados por PyTorch.
- GPU recomendadas: RTX 5090 (32 GB) es la tarjeta usada en las mediciones; el autor indica que una tarjeta de 24 GB deberia funcionar, aunque la prueba se hizo con un limite de memoria simulado de 22,9 GB y no en una tarjeta real de 24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; no cabe en tarjetas de 16 GB con esta configuracion.
- Opciones de despliegue: diffusers (probado con `diffusers 0.44.0.dev0` instalado desde git), torch 2.11.0+cu128, transformers 5.26.0, torchao 0.18.0, accelerate 1.16.0, safetensors 0.8.0 y huggingface_hub 2.6.0; el script `load_pipeline.py` del repositorio gestiona la carga. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entre 1 y 2,5 minutos por imagen a 15 pasos y aproximadamente 1 megapixel en una RTX 5090.
- Almacenamiento: unos 27 GB de descarga inicial y 29,3 GB de tamano de repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeHe/Qwen-Image-Edit-2509-BFS-Face-int8 | 20.441.497.280 | no disponible | 1-2,5 min/imagen en RTX 5090, 20,4 GB de pico | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen-Image-Edit-2509 (original, bf16) | no disponible en la informacion proporcionada | no disponible | transformer de unos 41 GB; requiere streaming en 32 GB, unos 4 min/imagen | apache-2.0 (segun el repositorio derivado) | Hugging Face |
| Alissonerdx/BFS-Best-Face-Swap (LoRA BFS Face V1) | no disponible | no disponible | add-on sobre Qwen-Image-Edit-2509; no se reportan metricas propias | no disponible | Hugging Face |

La comparativa se limita a estos tres elementos porque son los unicos referenciados en la informacion disponible. No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una copia no oficial y modificada de la comunidad: no esta hecha, respaldada ni soportada por el equipo de Qwen ni por el autor de BFS. Para los originales hay que acudir a Qwen/Qwen-Image-Edit-2509 y Alissonerdx/BFS-Best-Face-Swap.
- La cuantizacion int8 weight-only es una API prototipo en torchao; el autor recomienda fijar torchao en la version 0.18.0.
- La comparacion de calidad frente al modelo sin cuantizar se hizo con un numero pequeno de imagenes y no constituye un benchmark.
- El soporte para tarjetas de 24 GB se valido con un limite de memoria simulado, no en hardware real.
- Orden de imagenes obligatorio: la cara de referencia debe ir primero y la imagen objetivo despues. Una foto de referencia amplia con mucho fondo hace que el modelo conserve la referencia en lugar de la objetivo; se recomienda un recorte ajustado de la cara.
- Riesgo de alucinacion y de artefactos propios de modelos de difusion: no se documentan evaluaciones de fidelidad, sesgos ni tasas de fallo.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del prompt en idiomas distintos del usado en el ejemplo (ingles).
- Restricciones de licencia: el repositorio declara apache-2.0, pero el modelo base y el LoRA fusionado tienen sus propias condiciones; conviene verificar la licencia del LoRA BFS Face V1 antes de uso comercial, dato que no esta disponible en la informacion proporcionada.
- Uso de face swap: existe riesgo de uso indebido (suplantacion, contenido no consentido); no se documentan salvaguardas tecnicas en el repositorio.
- Dependencias fragiles: requiere diffusers desde git (Qwen-Image-Edit-Plus necesita una version reciente) y versiones concretas de transformers, torchao, accelerate y huggingface_hub.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeHe/Qwen-Image-Edit-2509-BFS-Face-int8
- Modelo base Qwen-Image-Edit-2509: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- LoRA BFS - Best Face Swap (Alissonerdx): https://huggingface.co/Alissonerdx/BFS-Best-Face-Swap
- diffusers (instalacion desde git): https://github.com/huggingface/diffusers
- PyTorch con CUDA 12.8: https://download.pytorch.org/whl/cu128
