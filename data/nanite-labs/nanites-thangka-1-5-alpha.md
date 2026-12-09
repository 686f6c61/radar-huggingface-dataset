# Nanite-Labs/nanites-thangka-1.5-alpha

## Resumen

Nanites-thangka-1.5-alpha es un adaptador LoRA para Stable Diffusion 1.5 especializado en la generacion de imagenes con estetica de thangka tibetano, la pintura religiosa tradicional sobre tela que combina campos de color planos, pigmentos minerales, figuras frontales y composiciones con multiples deidades. Lo desarrolla Nanite-Labs y se distribuye como release alfa bajo licencia OpenRAIL, con la etiqueta de disparo `thangka painting` para activar el estilo.

El modelo no es un modelo de lenguaje ni un generador de texto: es un adaptador de difusion de rango 16 (alpha 16) entrenado durante 1200 pasos a resolucion 512 sobre un conjunto de solo 46 imagenes de referencia de dominio publico procedentes de museos y Wikimedia Commons. Se apoya en los pesos del UNet de Stable Diffusion 1.5, por lo que hereda sus limitaciones de resolucion y composicion, y el propio autor reconoce que la figura central aun queda blanda respecto a las referencias.

Su relevancia es acotada pero concreta: cubre un nicho estilistico poco representado en los modelos generalistas y demuestra un flujo de trabajo reproducible de bajo coste (40 minutos en una RTX 4070 de 8 GB con offload a CPU). Es util para ilustracion editorial, prototipado de arte sacro y experimentacion con estilos no occidentales, no para produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre UNet de Stable Diffusion 1.5 (difusion latente, text-to-image) |
| Parametros totales | No disponible (el adaptador LoRA, rango 16, es una fraccion del UNet base; no se publica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; resolucion de entrenamiento 512 px) |
| Tipos de cuantizacion | No disponible en la model card; al ser LoRA se combina con los pesos base en fp16/fp32 y admite los formatos del ecosistema diffusers |
| Idiomas soportados | Ingles (etiqueta `en`); los prompts se interpretan con el text encoder de SD 1.5 |
| Licencia | OpenRAIL (hereda CreativeML Open RAIL-M de SD 1.5) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El adaptador se inyecta en las capas de atencion del UNet de Stable Diffusion 1.5 mediante LoRA de rango 16 y alpha 16, sin modificar el VAE ni el text encoder CLIP. El entrenamiento consistio en 1200 pasos a resolucion 512, learning rate 1e-4, sobre 46 imagenes de referencia con estetica thangka, con una perdida media de 0,179 en los ultimos 50 pasos. El proceso completo tardo 2382 segundos (unos 40 minutos) en una RTX 4070 de 8 GB con offload a CPU.

No se documenta el optimizador, el scheduler de ruido ni si se aplicaron tecnicas de regularizacion como captions aleatorios o dropout de texto. Tampoco hay informacion sobre aumentos de datos ni sobre el preprocesado de las imagenes fuente. El conjunto de datos es muy reducido, lo que explica la suavidad de la figura central que el autor senala como limitacion conocida y que motiva la hoja de ruta hacia una v0.2 con mas datos.

## Capacidades

- Generacion de imagenes text-to-image con estetica thangka tibetano: campo rojo, estandartes laterales, composicion multifigura y paleta de pigmentos minerales.
- Transferencia de estilo activada por la etiqueta de disparo `thangka painting` en el prompt.
- Composicion de deidades frontales con atributos iconograficos como corona de calaveras, pan de oro, mandorla y detalle intricado.
- Compatible con el ecosistema diffusers y con pipelines de Stable Diffusion 1.5 (incluye ControlNet, img2img e inpainting si se combinan adaptadores).
- Soporte de prompts negativos recomendados por el autor para evitar resultados borrosos, texto, marcas de agua, estilo cartoon, 3D o fotografia.
- No soporta tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es exclusivamente un generador de imagenes.
- Capacidad multilingue limitada al ingles por el text encoder de SD 1.5.

## Casos de uso

- Ilustracion editorial de tematica budista: generar portadas y cabeceras para articulos sobre hinduismo o budismo tibetano usando prompts con `thangka painting` y la composicion multifigura del adaptador.
- Prototipado rapido de arte sacro para estudios de diseno: producir variantes de una deidad con distintos atributos (corona, mandorla, color de fondo) en segundos, sin encargar ilustraciones preliminares.
- Docencia y divulgacion: crear material visual de apoyo en asignaturas de historia del arte o religion comparada, siempre que se revise la fidelidad iconografica.
- Generacion de assets para videojuegos y narrativa interactiva: fondos y cartas de tematica tibetana en proyectos indie, combinando el LoRA con ControlNet para fijar la silueta de la figura.
- Experimentacion en investigacion sobre sesgo estilistico: estudiar como un dataset de 46 imagenes condiciona la diversidad de salidas y la deriva hacia una paleta concreta.
- Base para fine-tuning posterior: servir como punto de partida para un adaptador v0.2 con mas datos o para mezclar con otros LoRA de estilo mediante tecnicas de merge.
- Pruebas de pipelines de difusion en hardware de consumo: validar flujos de entrenamiento e inferencia en una RTX 4070 antes de escalar a GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la perdida de entrenamiento (0,179 de media en los ultimos 50 pasos) y el tiempo de entrenamiento (2382 s), que no son metricas comparables de calidad de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade un coste marginal sobre SD 1.5; con el UNet base en fp16 se puede ejecutar en torno a 4-6 GB, y con offload a CPU en menos de 8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 8 GB (la usada para entrenar), RTX 4090 para lotes grandes; A100 o H100 solo si se generan muchas imagenes en paralelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas, incluida la RTX 4070 de 8 GB con la que se entreno.
- Opciones de despliegue: diffusers (pipeline `StableDiffusionPipeline` con `load_lora_weights`), Automatic1111 WebUI, ComfyUI, Fooocus y cualquier frontend compatible con LoRA de SD 1.5. No es compatible con llama.cpp, Ollama, vLLM ni TGI, que son herramientas de modelos de lenguaje.
- Latencia y throughput: no disponible en la model card; en una RTX 4070 a 512 px y 20-30 pasos se espera del orden de 2-4 segundos por imagen, aunque es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano de dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanites-thangka-1.5-alpha | LoRA de estilo | SD 1.5 | 46 imagenes | OpenRAIL | Hugging Face |
| Modelos base SD 1.5 sin adaptador | Difusion generalista | SD 1.5 | Miles de millones de pares imagen-texto | CreativeML Open RAIL-M | Amplia |
| SDXL + LoRA de estilo | Difusion de mayor resolucion | SDXL | Variable segun adaptador | OpenRAIL++ | Amplia |
| Flux.1 con adaptadores de estilo | Difusion de nueva generacion | Flux.1 | Variable | Apache 2.0 / no comercial segun variante | Amplia |

La comparacion con alternativas concretas de estilo thangka no esta disponible: no se han identificado en la informacion proporcionada otros adaptadores publicos especializados en esta estetica. Frente a SD 1.5 sin adaptador, la diferencia es la activacion del estilo mediante la etiqueta de disparo; frente a SDXL o Flux, la ventaja es el coste computacional y la desventaja, la resolucion nativa de 512 px y la menor fidelidad anatomica.

## Limitaciones y advertencias

- Release alfa: el propio autor advierte que la figura central queda blanda respecto a las referencias; no es apta para produccion de alta fidelidad sin retoque posterior.
- Dataset muy pequeno (46 imagenes): alta probabilidad de sobreajuste al estilo y baja diversidad de composiciones y deidades.
- Resolucion nativa de 512 px heredada de SD 1.5; generar a resoluciones mayores requiere upscaling y puede introducir artefactos.
- Riesgo de alucinacion iconografica: el modelo puede mezclar atributos de distintas deidades o inventar simbolos sin base tradicional; requiere revision por un especialista si el uso es religioso o academico.
- Sesgo estilistico: la paleta mineral y el campo rojo dominan las salidas, lo que puede limitar variantes cromaticas.
- Idioma: los prompts deben redactarse en ingles; el text encoder de SD 1.5 no comprende bien el castellano.
- Licencia OpenRAIL-M: permite uso comercial con restricciones de uso (no generar contenido ilegal, dano, desinformacion); conviene revisar los terminos completos antes de integrarlo en un producto.
- Las imagenes de referencia conservan sus licencias originales (museos y Wikimedia Commons, tipicamente CC-BY-SA 4.0); la procedencia esta en el manifest del repositorio fuente, pero la atribucion de las salidas generadas no esta resuelta en la model card.
- Sin garantias de soporte: 32 descargas y 0 likes en el momento de la consulta, lo que indica una comunidad practicamente inexistente y nulo mantenimiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-thangka-1.5-alpha
- Modelo base Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Libreria diffusers: https://github.com/huggingface/diffusers
- Wikimedia Commons (fuente de imagenes de referencia): https://commons.wikimedia.org
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales del modelo.
