# dissembill/flux-3-image-klein-mflux-q4

## Resumen

flux-3-image-klein-mflux-q4 es una cuantización en 4 bits del modelo de generación de imágenes FLUX.3 Image Klein de Black Forest Labs, adaptada al formato mflux para su ejecución sobre Apple Silicon mediante MLX. El repositorio lo publica el usuario dissembill y no constituye una versión oficial del modelo original: se trata de una conversión comunitaria que empaqueta los pesos en safetensors cuantizados para aprovechar el framework MLX de Apple.

El modelo base, FLUX.3 Image Klein, es un generador texto-a-imagen de la familia FLUX, sucesora de FLUX.1, orientada a la síntesis de imágenes de alta fidelidad a partir de descripciones en lenguaje natural. La variante "klein" hace referencia a una versión compacta de la familia, aunque no se dispone de datos oficiales sobre su número exacto de parámetros en la información proporcionada.

La relevancia de esta ficha radica en que permite ejecutar un modelo de imagen de última generación en hardware de consumo Apple (chips M-series) sin necesidad de GPUs dedicadas de gran VRAM, a costa de una pérdida de calidad asociada a la cuantización a 4 bits y de la dependencia de un formato (mflux/MLX) con menor ecosistema que GGUF o diffusers. El acceso está restringido y requiere aceptar la licencia flux-3-image-klein-license en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión texto-a-imagen de la familia FLUX.3) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantización | 4 bits (q4) sobre formato mflux/MLX |
| Idiomas soportados | no disponible (prompts probablemente en inglés; sin datos oficiales) |
| Licencia | flux-3-image-klein-license (acceso restringido, requiere aceptación) |
| Formato de pesos | safetensors cuantizados para mflux/MLX |
| Tamaño del repositorio | 5,3 GB |
| Librería | mflux |
| Plataforma objetivo | Apple Silicon (MLX) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base FLUX.3 Image Klein en los datos proporcionados. Por la familia a la que pertenece (FLUX), cabe esperar un modelo de difusión con bloques transformer (DiT, Diffusion Transformer) y un text encoder acoplado, pero no se confirma en la información disponible ni el número de parámetros, ni la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o ajuste por preferencias.

La contribución específica de este repositorio es la conversión a mflux con cuantización a 4 bits, que reduce el peso en disco y en memoria a 5,3 GB, permitiendo la inferencia en equipos Apple Silicon con memoria unificada moderada. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal u otras) más allá de la propia cuantización.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image), pipeline declarado en la model card.
- Ejecución nativa en Apple Silicon mediante MLX y la librería mflux.
- Cuantización a 4 bits para reducir requisitos de memoria respecto al modelo original en precisión completa.
- Compatibilidad con el ecosistema mflux para scripts de inferencia en macOS.
- No se documentan capacidades de edición de imagen, inpainting, controlnet ni generación de vídeo en la información disponible.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de imagen).
- Capacidades multilingües de prompt: no disponibles oficialmente; se recomienda asumir prompts en inglés.

## Casos de uso

- Prototipado rápido de ilustraciones en un Mac: un desarrollador puede generar bocetos conceptuales directamente en su portátil Apple Silicon sin GPU dedicada, gracias a los 5,3 GB del checkpoint cuantizado.
- Generación de assets para videojuegos indie: creación de sprites, fondos o texturas preliminares en un flujo de trabajo local sobre macOS, integrable en scripts Python con mflux.
- Diseño de mockups y material de marketing: generación de variaciones visuales de un concepto a partir de prompts descriptivos, con la ventaja de la ejecución offline y la privacidad de no enviar prompts a la nube.
- Investigación en generación de imágenes: experimentación con cuantización a 4 bits y su impacto en la calidad frente al modelo base, útil para estudios de eficiencia en inferencia.
- Educación y demos: ejecución de un modelo de imagen de última generación en entornos docentes con hardware Apple, sin necesidad de infraestructura GPU.
- Automatización de contenido visual en pipelines locales: generación por lotes de imágenes para blogs o catálogos en un Mac mini o Mac Studio, con control total sobre los datos.
- Pruebas de concepto de aplicaciones creativas: integración del modelo en apps macOS nativas mediante MLX, aprovechando la memoria unificada del chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 5,3 GB en disco; en inferencia sobre memoria unificada de Apple Silicon se requiere previsiblemente algo más (no disponible la cifra exacta). Se recomienda un mínimo de 16 GB de memoria unificada para margen operativo.
- GPU recomendadas: chips Apple M1/M2/M3/M4 (Pro, Max o Ultra). No aplica a GPUs NVIDIA o AMD en este formato, ya que mflux/MLX es específico de Apple Silicon.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon de gama consumer con memoria unificada suficiente; no en GPUs discretas convencionales con este formato.
- Opciones de despliegue: mflux (librería nativa), scripts Python sobre MLX. Para GPUs NVIDIA habría que recurrir a otras conversiones del modelo base (diffusers, GGUF) no incluidas en este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| flux-3-image-klein-mflux-q4 (este) | no disponible | no aplica | safetensors mflux q4 | flux-3-image-klein-license (gated) | Apple Silicon |
| black-forest-labs/flux-3-image-klein (base) | no disponible | no aplica | safetensors | flux-3-image-klein-license | GPU NVIDIA/AMD, Apple |
| FLUX.1 [dev] (familia anterior) | ~12B (dato de la familia FLUX.1, no confirmado para FLUX.3) | no aplica | safetensors, GGUF | licencia FLUX.1 no comercial | GPU y Apple Silicon |
| Stable Diffusion 3.5 (referencia de categoría) | no disponible en esta ficha | no aplica | safetensors, GGUF | Stability Community License | GPU y Apple Silicon |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a formato, licencia y plataforma.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de calidad respecto al modelo base en precisión completa; no se documenta la magnitud de la degradación.
- El repositorio es una conversión comunitaria no oficial de dissembill; no hay garantías de mantenimiento ni de fidelidad al modelo original.
- Acceso restringido: es necesario aceptar la licencia flux-3-image-klein-license en Hugging Face, lo que condiciona el uso comercial según los términos de dicha licencia (no detallados en la información disponible).
- Formato específico para Apple Silicon (mflux/MLX): no es portable a GPUs NVIDIA o AMD sin reconversión.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base; no se documentan mitigaciones en esta ficha.
- Idiomas de prompt no confirmados; se recomienda usar inglés para maximizar la calidad.
- Sin benchmarks publicados: no es posible evaluar objetivamente la calidad frente a alternativas.
- El número de descargas (14) y likes (0) indica una adopción muy baja; soporte comunitario limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dissembill/flux-3-image-klein-mflux-q4
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Librería mflux: no disponible en la información proporcionada
- Paper o blog de FLUX.3: no disponible en la información proporcionada
- Repositorio de MLX (Apple): no disponible en la información proporcionada
