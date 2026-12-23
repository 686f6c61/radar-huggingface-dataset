# diffusers-modular/minimax-h3-face-expression

## Resumen

MiniMax-H3 Face Expression es un pipeline de edición de imagen basado en bloques de Modular Diffusers que reproduce la transferencia de expresión facial y pose de cabeza de una fotografía de referencia sobre una fotografía de identidad, y permite además editar manualmente gestos concretos (labios, cejas, párpados) y generar una escena nueva alrededor de la persona. El repo, publicado por diffusers-modular, contiene únicamente código: los pesos (unos 59 GB) se cargan desde los repositorios de créditos (MiniMax-H3, P-Image-OSS, Face Motion LoRA, GNM, YuNet y BiRefNet).

Técnicamente no es un modelo único de parámetros fijos, sino una composición de componentes: un transformer MiniMax-H3 Ref2VA (con LoRAs fundidos en la primera llamada), encoders de texto e imagen y un VAE de P-Image-OSS, más el modelo de cabeza GNM de Google para representar la forma craneal, la expresión y la pose. El pipeline dibuja una malla azul que fija la geometría del rostro y genera automáticamente el caption que se condiciona al denoising, de modo que texto y guía geométrica coinciden. Es relevante porque convierte un flujo de trabajo de edición facial con volcado de puntos (el Space GNM Face Expression Editor) en un pipeline reproducible en Python con salida bit a bit idéntica a la del Space en los casos de prueba declarados.

El modelo está orientado a la edición de retratos (image-to-image) con pasos muy bajos (4 por defecto, rango 2-8) y resolución configurable en megapíxeles (1.0 por defecto). No dispone de idiomas ni benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline Modular Diffusers sobre transformer MiniMax-H3 Ref2VA (un solo frame) + LoRAs (Face Motion, image LoRA, turbo LoRA) + text encoder y VAE de P-Image-OSS + modelo de malla facial GNM |
| Parámetros totales | No disponible (pesos totales aproximados: 59 GB entre todos los componentes) |
| Parámetros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No aplica (pipeline image-to-image); captions generados a partir de la malla y del campo `scene` |
| Tipos de cuantización | No disponible; la carga de componentes se documenta en `torch.bfloat16` |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax-H3 Community License Agreement (licencia "other", enlazada en el README); componentes y renderers con Apache-2.0 (MFM_LICENSE, GNM_LICENSE) |
| Formato de pesos | No disponible en el repositorio (este repo solo contiene código; los pesos se descargan de los repos de créditos) |

## Arquitectura y entrenamiento

El pipeline encadena los bloques en este orden: `loras` > `fit_head` > `pull_face` > `draw_guide` > `prepare_identity` > `describe_person` > `write_prompt` > `encode_prompt` > `encode_images` > `prepare_latents` > `denoise` > `decode`. Ambas fotografías se ajustan al modelo de cabeza GNM de Google: la forma craneal de la identidad se combina con la expresión, pose y encuadre de la referencia y se dibuja como una malla azul que se sitúa en las coordenadas propias de la imagen dentro de MiniMax-H3 Ref2VA, ejecutado para un único frame. El caption se mide a partir de la misma malla, lo que garantiza coherencia entre la condición textual y la geométrica.

La generación emplea los LoRAs de MiniMax-H3 (Face Motion LoRA de Alissonerdx, además de la image LoRA y el turbo LoRA) que se fusionan en el transformer en la primera llamada; el parámetro `head_strength` controla la intensidad del Face Motion LoRA y, por encima de ~1.4, la imagen deriva. La edición manual se realiza con "pulls": un punto de la malla y un desplazamiento `(x, y, z)` en milímetros (x hacia la izquierda de la persona, y hacia arriba, z hacia fuera del rostro), con un máximo de 22 mm, y las acumulaciones se suman entre llamadas. También se acepta `expression_offset` de 383 valores añadidos a los coeficientes de expresión de GNM, o índices de vértice GNM arbitrarios. No se documentan datos sobre el entrenamiento de los componentes (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Transferencia de expresión facial y pose de cabeza de una foto de referencia a una foto de identidad (operación de "swap").
- Cambio de encuadre y pose de cámara heredados de la referencia.
- Edición manual de gestos mediante pulls en puntos concretos: `lower_lip`, `left_mouth_corner`, `left_upper_eyelid`, `left_eyebrow` y sus equivalentes `right_`, o cualquier índice de vértice GNM; los pulls entre llamadas se acumulan.
- Generación de escena nueva: si se indica `scene`, la persona se recorta previamente con un separador de fondo (se documenta BiRefNet como `background_remover`) y se compone en el nuevo entorno descrito.
- Descripción automática del sujeto (`subject`) y de la expresión (`expression`) a partir de la foto y de la malla, con la posibilidad de sobrescribir todo con `prompt`.
- Control de resolución mediante `megapixels` (1.0 por defecto) y de pasos de inferencia (`num_inference_steps`, 4 por defecto, 2-8).
- Reproducibilidad con `generator` CPU y control de semilla.
- Salida en formato imagen (`images`), además de artefactos intermedios reutilizables (`guide_image`, `head`, `subject`, `prompt`).
- Generación de captions orientada a la propia edición, no pensada para texto libre multilingüe ni para tool calling.

## Casos de uso

- Retoque fotográfico de retratos: transferir la sonrisa o la mirada de una foto de referencia a la foto de identidad del cliente en una única llamada de 4 pasos, manteniendo la forma del rostro del sujeto, sin reentrenar nada.
- Corrección de gestos concretos en postproducción: levantar una ceja o entreabrir los labios con pulls de pocos milímetros (por ejemplo `("lower_lip", (0, 12, 0))`) y volver a inferir, conservando `head` y `subject` de llamadas anteriores para que la edición se acumule.
- Reencuadre de fotografía de producto o moda: pasar de un primer plano a un plano distinto copyendo pose de cabeza y framing de una referencia mientras la identidad se mantiene, gracias a que la malla GNM se reubica en las coordenadas de la imagen.
- Cambio de contexto o fondo para catálogo: con `scene` y BiRefNet como `background_remover`, mover al sujeto de un retrato a una biblioteca iluminada u otro entorno descrito en texto, reutilizando el campo `prompt` autogenerado si se desea.
- Pruebas de maquillaje, prótesis o cirugía maxilofacial: aplicar desplazamientos controlados en puntos faciales y coeficientes de expresión (383 coeficientes GNM) para simular variaciones realistas sin salir del dominio de ediciones de hasta 22 mm por punto.
- Investigación en animación facial y malla a imagen: usar la malla azul de guía (`guide_image`) y los pulls como interfaz geométrica para estudiar la fidelidad entre condición de malla y salida del transformer, y para generar datasets de pares identidad-expresión.
- Prototipado de aplicaciones interactivas de edición facial: integrar el pipeline de Modular Diffusers en una backend Python que recibe foto de identidad y referencia y devuelve imagen editada, con semilla fija para reproducir resultados del Space.
- Replicación de resultados de un Space en un entorno propio: el README declara que en cuatro casos de prueba (swap simple, pulls, `head_strength` 1.2 con 8 pasos y escena nueva) la salida es bit a bit la del código del Space en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El README únicamente declara equivalencia bit a bit con el Space de origen en cuatro casos de prueba y que la compilación ahead-of-time en ejecución introduce diferencias menores de detalle; no hay cifras de MMLU, HumanEval, GSM8K ni métricas de imagen (FID, SSIM, latencia).

## Requisitos de hardware

- VRAM estimada: aproximadamente 55 GB en pico a 1024x1024 con los componentes cargados en `bfloat16` y pesos totales de unos 59 GB.
- GPU recomendadas: por el pico de 55 GB, placas de clase A100 80 GB o H100; no cabe completo en consumer GPU de 24 GB (RTX 4090) sin técnicas de descarga o cuantización no documentadas en la información disponible.
- Cabe en consumer GPU: no en el rango de 24 GB con el uso declarado; no se documentan recetas de cuantización ni de offloading.
- Opciones de despliegue: Modular Diffusers (`ModularPipeline.from_pretrained` con `trust_remote_code=True`, `load_components(dtype=torch.bfloat16)`, `pipe.to("cuda")`), con dependencias instaladas vía `requirements.txt` del repo; para el cambio de escena se requiere además un separador de fondo (`AutoModelForImageSegmentation` con BiRefNet). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un pipeline de difusión).
- Latencia y throughput: no disponibles. La única referencia de coste es el rango de pasos de inferencia (2-8, por defecto 4) y que la primera llamada incluye la fusión de tres LoRAs en el transformer.
- La reproducción bit a bit del Space se documenta "en la misma GPU", por lo que el hardware condiciona la comparación exacta.

## Comparativa con modelos similares

| Aspecto | MiniMax-H3 Face Expression | Edición facial con GNM en el Space GNM Face Expression Editor | MiniMax-H3 Ref2VA sin bloques de edición |
|---|---|---|---|
| Tipo | Pipeline Modular Diffusers image-to-image | Implementación de referencia del Space | Transformer base (video/imagen condicionado) |
| Entrada | Identidad + referencia + pulls/scene opcionales | Identidad + referencia + edición | Referencia y condición de prompt |
| Edición manual de gestos | Sí, pulls GNM en milímetros (máx. 22 mm) y 383 coeficientes de expresión | Sí, es la implementación de referencia | No documentado |
| Pesos en el repo | No (código solo; ~59 GB desde repos de créditos) | No aplica | Sí, en MiniMax-H3 y variantes pruned |
| Licencia | MiniMax-H3 Community License Agreement, con componentes Apache-2.0 | Apache-2.0 en componentes GNM y MFM | MiniMax-H3 Community License Agreement |
| Equivalencia de salida | Bit a bit con el Space en 4 casos de prueba | Referencia | N/A |
| VRAM pico | ~55 GB a 1024x1024 | No disponible | No disponible |

Otras alternativas comparables en la misma categoría (editores faciales con control geométrico) no aparecen documentadas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al tratarse de edición de rostros, la calidad puede variar según demografía, iluminación y calidad de las fotos de entrada.
- Riesgo de alucinación: no se cuantifica; al ser un modelo de difusión guiado por malla, la fidelidad de identidad depende del ajuste GNM y de la fuerza del LoRA.
- `head_strength` por encima de ~1.4 provoca que la imagen derive ("pictures start to drift"), según el README.
- Los pulls pequeños pueden ser difíciles de apreciar en la imagen resultante.
- El desplazamiento por punto está limitado a 22 mm por componente, y el resto del rostro se deforma de forma coherente, no independiente.
- El cambio de escena requiere instalar un separador de fondo adicional (BiRefNet) y recorta antes de componer; sin `scene`, se conserva el fondo de la foto de identidad.
- Restricciones de licencia: la licencia principal es la MiniMax-H3 Community License Agreement, no una licencia abierta estándar; hay que revisar sus términos antes de uso comercial. Los componentes GNM/GMR y el renderer MFM son Apache-2.0.
- El repositorio no contiene pesos: la instalación requiere descargar ~59 GB desde varios repos de créditos, y el pipeline necesita `trust_remote_code=True`.
- Rendimiento no reproducible fuera de la misma GPU: el README señala diferencias de detalle entre el Space compilado ahead-of-time y la ejecución directa.
- Requisito de VRAM alto (~55 GB pico a 1024x1024) que excluye GPUs de consumo sin recetas de optimización documentadas.
- Idiomas y contexto: no aplica texto libre multilingüe; los captions se generan automáticamente y se recomienda usar `generator` CPU con semilla fija para reproducibilidad.
- No usa etiquetas think; no se documenta razonamiento ni modo thinking en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/diffusers-modular/minimax-h3-face-expression
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Versión pruned: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- P-Image-OSS: https://huggingface.co/PrunaAI/P-Image-OSS
- Image LoRA: https://huggingface.co/PrunaAI/P-H3-Image-Comfy
- Face Motion LoRA (Alissonerdx): https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI
- Turbo LoRA (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3
- GNM de Google: https://huggingface.co/google/gnm-v4
- GMR de Google: https://huggingface.co/google/gmr-v4
- YuNet (detección facial): https://huggingface.co/opencv/face_detection_yunet
- BiRefNet (separación de fondo): https://huggingface.co/ZhengPeng7/BiRefNet
- Space de referencia: https://huggingface.co/spaces/linoyts/gnm-face-expression-editor
- Documentación de Modular Diffusers: https://huggingface.co/docs/diffusers/modular_diffusers/overview
