# latentdivergence/comic-diffusion-onnx

## Resumen

Comic Diffusion (ONNX) es una exportación a formato ONNX del modelo de difusión texto-a-imagen Comic Diffusion, un ajuste fino de Stable Diffusion 1.5 especializado en ilustración de estilo cómic y arte secuencial. El modelo original fue desarrollado por ogkalu y esta versión concreta es un rehost realizado por latentdivergence, que a su vez copia la conversión ONNX publicada por TheyCallMeHex. No se trata, por tanto, de un modelo nuevo ni de un entrenamiento propio, sino de una redistribución byte a byte de pesos ya existentes, pensada para que las descargas de la aplicación Latent Studio no dependan de que una cuenta de terceros permanezca activa.

Técnicamente es un UNet de difusión latente de Stable Diffusion 1.5 (aproximadamente 860 millones de parámetros en el UNet, con un text encoder CLIP ViT-L/14 y un VAE estándar), exportado a ONNX en precisión fp32. El repositorio ocupa 4,3 GB e incluye los grafos separados de UNet, text encoder, encoder y decoder del VAE, junto con el tokenizador CLIP. La longitud de contexto del text encoder es de 77 tokens, la habitual en la familia SD 1.5.

Su relevancia es acotada: no aporta mejoras de arquitectura ni de rendimiento, pero sí ofrece una vía de despliegue en CPU mediante ONNX Runtime y OnnxStack, lo que facilita la integración en aplicaciones de escritorio y pipelines sin GPU dedicada. La licencia CreativeML Open RAIL-M permite uso comercial y redistribución, con las restricciones de uso de su anexo A.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet de difusión latente + text encoder CLIP + VAE), exportado a ONNX |
| Parámetros totales | no disponible de forma explícita; UNet de SD 1.5 con ~860 M de parámetros, más text encoder y VAE |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (text encoder CLIP de SD 1.5) |
| Tipos de cuantización | fp32 en el repositorio; no se publican variantes cuantizadas |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizador CLIP de SD 1.5, predominantemente inglés) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | ONNX (unet/model.onnx + model.onnx_data, text_encoder, vae_decoder, vae_encoder) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Stable Diffusion 1.5, un modelo de difusión latente compuesto por un UNet que predice el ruido en el espacio latente, un text encoder CLIP ViT-L/14 que condiciona la generación mediante embeddings de texto y un VAE que codifica y decodifica entre píxeles y latentes. La exportación a ONNX separa cada componente en un grafo independiente, lo que permite ejecutar la inferencia con ONNX Runtime y con librerías como OnnxStack, tanto en CPU como en GPU.

No se dispone de información sobre el dataset de entrenamiento del ajuste fino original, el número de tokens o imágenes utilizadas, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El autor del rehost indica explícitamente que no ha creado, entrenado ni convertido el modelo, y que la revisión upstream del ajuste fino no quedó registrada por el conversor. No hay innovaciones técnicas destacables: se trata de una exportación estándar, sin decodificación especulativa ni mecanismos de atención alternativos.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con estética de cómic, ilustración y arte secuencial.
- Generación imagen a imagen (image-to-image) mediante el encoder y decoder del VAE incluidos.
- Estilización y variación de bocetos o ilustraciones existentes dentro del dominio visual del ajuste fino.
- Ejecución en CPU mediante ONNX Runtime, sin requerir GPU dedicada.
- Integración con OnnxStack y con la aplicación Latent Studio, que aplica un filtro de contenido sobre prompts y resultados en su build Play.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión, audio ni procesamiento de lenguaje natural más allá del condicionamiento por prompt.

## Casos de uso

- Ilustración de cómic y viñetas: el ajuste fino está orientado a este dominio, por lo que se usa para generar paneles, personajes y escenas con estilo de arte secuencial a partir de descripciones textuales.
- Prototipado de arte conceptual en estudio pequeño: al ejecutarse en CPU con ONNX Runtime, permite iterar bocetos en equipos sin GPU dedicada antes de pasar a un pipeline de producción.
- Aplicaciones de escritorio offline: la distribución ONNX y la licencia permisiva facilitan empaquetar el modelo dentro de una app local que genere imágenes sin conexión.
- Estilización de imágenes existentes: mediante image-to-image se pueden aplicar acabados de cómic a fotografías o ilustraciones previas para portadas, fanzines o material promocional.
- Generación de assets para juegos indie: creación de retratos, iconos y fondos con estética dibujada para prototipos y vertical slices.
- Docencia y demostraciones de difusión latente: el repositorio separa UNet, text encoder y VAE en grafos ONNX independientes, lo que resulta útil para explicar y depurar cada etapa del pipeline de difusión.
- Integración en Latent Studio: el modelo se ofrece como entrada de catálogo (Comic Diffusion, categoría Art/Comic) para generación en dispositivo con filtro de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, el conjunto de pesos ronda los 4,3 GB; con overhead de activaciones y memoria de trabajo conviene disponer de al menos 6-8 GB de VRAM para ejecución en GPU, y de 8-10 GB de RAM si se ejecuta en CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 6 GB de VRAM puede ejecutar el modelo en fp32.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM; en CPU es viable pero con latencias notablemente mayores.
- Opciones de despliegue: ONNX Runtime, OnnxStack, Latent Studio; también puede convertirse a otros formatos, aunque el repositorio solo publica ONNX fp32.
- Latencia y throughput: no disponibles; dependen del hardware y de los pasos de muestreo configurados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (tokens de prompt) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comic Diffusion (ONNX, este rehost) | UNet SD 1.5 (~860 M) + CLIP + VAE | 77 | ONNX fp32 | CreativeML Open RAIL-M | Hugging Face (rehost) |
| ogkalu/Comic-Diffusion (original) | UNet SD 1.5 (~860 M) + CLIP + VAE | 77 | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face |
| TheyCallMeHex/Comic-Diffusion-ONNX (conversión fuente) | UNet SD 1.5 (~860 M) + CLIP + VAE | 77 | ONNX | CreativeML Open RAIL-M | Hugging Face |
| Stable Diffusion 1.5 (base) | UNet SD 1.5 (~860 M) + CLIP + VAE | 77 | safetensors / ONNX | CreativeML Open RAIL-M | Hugging Face |

Las diferencias entre estas variantes son de empaquetado y formato, no de arquitectura ni de capacidad: todas comparten el mismo UNet de SD 1.5 y el mismo text encoder. El valor de este repositorio frente al original es la disponibilidad en ONNX y su independencia de la cuenta del conversor original; frente a la conversión de TheyCallMeHex, es una copia idéntica.

## Limitaciones y advertencias

- Hereda los sesgos de Stable Diffusion 1.5 y del ajuste fino original: sesgos de representación en personas, culturas y estilos, con posible infrarepresentación de grupos diversos.
- Riesgo de alucinación visual: puede generar anatomía incorrecta, texto ilegible en las imágenes y detalles incoherentes, especialmente con prompts ambiguos.
- Ventana de prompt limitada a 77 tokens del text encoder CLIP, lo que restringe la complejidad de las descripciones.
- El tokenizador CLIP de SD 1.5 está orientado al inglés; el rendimiento con prompts en castellano u otros idiomas no está documentado y previsiblemente es inferior.
- Licencia CreativeML Open RAIL-M: permite uso comercial y redistribución, pero las restricciones de uso del anexo A vinculan a todo usuario y deben transmitirse junto con los pesos.
- El autor del rehost no ha entrenado ni convertido el modelo; no se registra la revisión upstream del ajuste fino, lo que dificulta la trazabilidad exacta del origen.
- Solo se publican pesos en fp32 ONNX; no hay variantes cuantizadas oficiales, lo que limita el despliegue en hardware muy restringido.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Repositorio de este rehost: https://huggingface.co/latentdivergence/comic-diffusion-onnx
- Conversión ONNX fuente: https://huggingface.co/TheyCallMeHex/Comic-Diffusion-ONNX
- Modelo original de ogkalu: https://huggingface.co/ogkalu/Comic-Diffusion
- Stable Diffusion (CompVis, Stability AI, Runway): no disponible en la información proporcionada
- OnnxStack: no disponible en la información proporcionada
- Latent Studio: no disponible en la información proporcionada
