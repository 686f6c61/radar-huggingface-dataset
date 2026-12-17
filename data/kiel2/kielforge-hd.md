# kiel2/KielForge-HD

## Resumen

KielForge-HD (denominado Kiel-2-Image-HD en la model card) es un LoRA de Stable Diffusion XL entrenado por KielTech para la generación de personajes con acabado cinematográfico y alto nivel de detalle. Se distribuye como adaptador PEFT sobre `stabilityai/stable-diffusion-xl-base-1.0` y soporta tanto text-to-image como image-to-image, con resolución nativa de 1024×1024.

El modelo está orientado a la producción de retratos y personajes consistentes: texturas de piel realistas, iluminación dramática y coherencia estilística entre generaciones. No es un modelo de lenguaje, sino un modelo de difusión, por lo que no dispone de ventana de contexto, capacidades de razonamiento simbólico ni tool calling.

Su relevancia práctica reside en que se publica en tres formatos utilizables: pesos LoRA en safetensors para carga dinámica, un checkpoint fusionado en fp16 y una cuantización GGUF Q4_K_M pensada para inferencia local con memoria reducida en ComfyUI. La licencia CreativeML OpenRAIL-M permite uso comercial con restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet + doble codificador de texto CLIP) sobre Stable Diffusion XL Base 1.0, adaptada mediante LoRA |
| Parametros totales | No disponible (el recuento de parámetros del Hub no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; la entrada es un prompt de texto y, opcionalmente, una imagen inicial) |
| Tipos de cuantizacion | FP16 (checkpoint fusionado) y Q4_K_M (GGUF); los pesos LoRA se distribuyen en safetensors |
| Idiomas soportados | No disponible (los prompts se procesan con los codificadores CLIP de SDXL, orientados principalmente a inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (LoRA PEFT y checkpoint fusionado fp16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre SDXL Base 1.0. La arquitectura subyacente es la de SDXL: un UNet de difusión latente con bloques de atención, dos codificadores de texto CLIP (uno para el prompt y otro para el prompt negativo) y un VAE para codificar y decodificar el espacio latente. El LoRA modifica las matrices de proyección de los bloques de atención y de las capas lineales del UNet, sin alterar la arquitectura base.

La model card indica entrenamiento a resolución estándar de SDXL (1024×1024) y describe el objetivo como generación de personajes con texturas de piel ricas, iluminación dramática y consistencia estilística. No se publican detalles sobre el número de imágenes de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje, el número de pasos ni si hubo etapas de ajuste adicionales. Tampoco se documenta ningún método de alineación o refinamiento posterior.

Los parámetros de inferencia recomendados en la model card son 35 pasos de muestreo, guidance scale de 7.5 y una escala de LoRA de 0.75 mediante `cross_attention_kwargs`. Para image-to-image se recomienda una fuerza de 0.75.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a 1024×1024.
- Transformación de imágenes existentes (image-to-image) con control de la intensidad de edición mediante el parámetro `strength`.
- Generación de retratos y personajes con texturas de piel detalladas e iluminación cinematográfica.
- Consistencia estilística entre generaciones, orientada a personajes personalizados.
- Soporte de prompt negativo para excluir artefactos (por ejemplo, "blurry", "deformed face", "plastic skin").
- Carga dinámica y mezcla de pesos LoRA mediante PEFT y la librería diffusers.
- Compatibilidad con flujos de trabajo de ComfyUI a través de la cuantización GGUF Q4_K_M.
- No soporta tool calling, razonamiento multi-paso, agentes, visión por comprensión de imagen ni modo de razonamiento explícito.

## Casos de uso

- Generación de retratos para proyectos editoriales: el LoRA permite producir retratos de personajes con iluminación cinematográfica y texturas de piel realistas a 1024×1024, con un ajuste de escala de LoRA de 0.75 que mantiene el estilo sin saturar la estética base de SDXL.
- Creación de hojas de personaje consistentes: al cargarse como LoRA sobre SDXL, puede combinarse con otros adaptadores y con prompts fijos de personaje para mantener coherencia visual entre distintas poses y encuadres.
- Iteración sobre bocetos o fotografías de referencia: el pipeline image-to-image con `strength` de 0.75 permite reestilizar una imagen inicial hacia el look cinematográfico del modelo sin perder la composición de partida.
- Previsualización rápida en estudios de diseño: la cuantización GGUF Q4_K_M reduce los requisitos de memoria y permite ejecutar el modelo en equipos con GPU de gama media dentro de ComfyUI para explorar variantes antes de renderizar en fp16.
- Integración en pipelines de generación por lotes con diffusers: la carga del LoRA mediante `load_lora_weights` permite incorporar el estilo a un servicio de generación de imágenes existente sin sustituir el checkpoint base.
- Prototipado de arte conceptual para videojuegos o animación: la combinación de text-to-image para exploración inicial e image-to-image para refinar diseños aprobados encaja en un flujo de preproducción con revisiones iterativas.
- Personalización de avatares y retratos de marca: el modelo está etiquetado para personajes personalizados, por lo que puede emplearse en la generación de avatares estilizados siempre que se respete la licencia OpenRAIL-M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia general de SDXL Base 1.0 en fp16, la inferencia completa requiere del orden de 8-10 GB de VRAM, y puede reducirse con `enable_model_cpu_offload` o con la cuantización GGUF Q4_K_M.
- GPU recomendadas: no disponibles en la documentación del modelo. La model card únicamente menciona `enable_model_cpu_offload()` para aliviar la carga de memoria.
- Cabe en GPU de consumo: no confirmado por el autor. La existencia de una cuantización Q4_K_M en GGUF sugiere que el autor contempla inferencia local con memoria limitada, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline` y `StableDiffusionXLImg2ImgPipeline`) con carga de LoRA PEFT; ComfyUI mediante el archivo GGUF Q4_K_M; checkpoint fusionado fp16 para pipelines que no soporten LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| KielForge-HD (Kiel-2-Image-HD) | LoRA sobre SDXL Base 1.0 | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face, safetensors y GGUF |
| stabilityai/stable-diffusion-xl-base-1.0 | Checkpoint SDXL completo | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face, diffusers |
| stabilityai/stable-diffusion-xl-refiner-1.0 | Checkpoint SDXL refiner | 1024×1024 | CreativeML OpenRAIL-M | Hugging Face, diffusers |
| Adaptadores LoRA de terceros sobre SDXL | LoRA | 1024×1024 | Variable según autor | Hugging Face |

La comparación con otros LoRA de terceros no está disponible con datos verificables: no se han publicado métricas de calidad ni comparativas en la información proporcionada. Frente al checkpoint base de SDXL, KielForge-HD no cambia la arquitectura ni la resolución, sino que añade un ajuste de estilo y de generación de personajes; frente al refiner, cumple una función distinta (estilización frente a refinamiento de detalle).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al derivar de SDXL Base 1.0, hereda los sesgos del modelo base en la representación de personas y culturas.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de artefactos visuales (anatomía incorrecta, manos deformadas, texto ilegible), mitigable parcialmente con prompt negativo.
- Limitaciones de contexto o idioma: el modelo no tiene ventana de contexto; los prompts se procesan con los codificadores CLIP de SDXL, orientados principalmente a inglés, por lo que la calidad con prompts en castellano puede degradarse.
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial pero impone restricciones de uso (prohibición de usos dañinos, de vigilancia masiva, de generación de contenido ilegal o de desinformación). Es necesario revisar los términos completos antes de desplegar en producción.
- Caveats para producción: los parámetros de inferencia recomendados (35 pasos, guidance 7.5, escala LoRA 0.75) son específicos del autor y no han sido validados con métricas públicas; la cuantización Q4_K_M introduce pérdida de calidad frente a fp16; el tamaño del repositorio es de 31,4 GB, lo que implica un coste de almacenamiento y descarga considerable.
- El recuento de parámetros del Hub no está verificado y no debe usarse para estimar tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiel2/KielForge-HD
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Referencia de la model card a Kiel-2-Image-HD: https://huggingface.co/kiel2/Kiel-2-Image-HD
- Documentación de diffusers: no disponible en la información proporcionada
- Paper de SDXL: no disponible en la información proporcionada
- Repositorio o demo adicionales: no disponibles en la información proporcionada
