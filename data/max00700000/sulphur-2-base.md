# max00700000/Sulphur-2-base

## Resumen

Sulphur 2 base es un modelo de generación de vídeo texto-a-vídeo (text-to-video, t2v) e imagen-a-vídeo (i2v) desarrollado por el usuario max00700000 (conocido como FusionCow), derivado del modelo Lightricks/LTX-2.3 mediante ajuste fino. Se distribuye como un derivado "uncensored" del modelo base, orientado a la generación de vídeo sin las restricciones de contenido habituales en los modelos comerciales. El repositorio ocupa 187,4 GB e incluye pesos en formato safetensors y GGUF, lo que permite su uso tanto con la librería diffusers como con herramientas de cuantización locales.

El modelo cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) según los datos reales de los safetensors, y hereda la arquitectura del LTX-2.3 de Lightricks, un modelo de difusión para vídeo. Soporta de forma nativa tanto t2v como i2v, además de "todos los demás formatos de LTX 2.3" según la model card. Incluye además un componente separado de mejora de prompts (prompt enhancer) distribuido en formato GGUF con un archivo mmproj, pensado para ejecutarse en LM Studio.

La relevancia de este lanzamiento reside en su carácter de derivado comunitario de un modelo de vídeo reciente, con licencia no especificada y sin resultados de benchmarks publicados. El autor indica que la inferencia oficial "llegará pronto" y recomienda descargar las versiones dev (fp8mixed o bf16) junto con una LoRA de destilación (distill lora) para empezar a trabajar. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, lo que refleja su carácter muy reciente o experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo (derivada de Lightricks/LTX-2.3); detalles internos no disponibles |
| Parámetros totales | 9.197.093.888 (≈9,2 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp8mixed, bf16 (versiones dev mencionadas); GGUF (prompt enhancer y quant model en CivitAI) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors, GGUF (diffusers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de difusión para generación de vídeo derivado de Lightricks/LTX-2.3. La model card menciona que soporta t2v e i2v de forma nativa, así como "todos los demás formatos de LTX 2.3", lo que sugiere que conserva las capacidades multimodales del modelo base. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el ajuste parece haberse realizado mediante fine-tuning sobre el modelo base, con merging de modelos por parte de colaboradores (TenStrip, s1lv3rc01n).

Como innovación destacable, el modelo incluye un componente separado de mejora de prompts distribuido en GGUF con archivo mmproj, que acepta texto e imagen como entrada y se ejecuta en LM Studio. El autor recomienda el uso combinado de las versiones dev (fp8mixed o bf16) con una LoRA de destilación para acelerar la inferencia, y advierte explícitamente de no usar simultáneamente la LoRA y los modelos completos. No se dispone de información sobre técnicas de decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video, t2v).
- Generación de vídeo a partir de imagen (image-to-video, i2v) de forma nativa.
- Soporte de "todos los demás formatos de LTX 2.3" según la model card (no detallados).
- Mejora de prompts mediante un modelo auxiliar GGUF con entrada de texto e imagen (mmproj).
- Generación de contenido sin censura (modelo "uncensored").
- Compatibilidad con la librería diffusers y con herramientas de cuantización (GGUF).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Generación de vídeo promocional a partir de texto: el modelo permite crear clips de vídeo directamente desde descripciones textuales, útil para prototipos rápidos de anuncios o contenido para redes sociales sin necesidad de rodaje.
- Animación de imágenes fijas (i2v): a partir de una fotografía o ilustración, el modelo genera movimiento, lo que resulta adecuado para dar vida a material gráfico existente en proyectos creativos.
- Previsualización de storyboards: directores y guionistas pueden convertir descripciones de escenas en vídeo preliminar para evaluar ritmo y composición antes de la producción.
- Creación de contenido para videojuegos: generación de cinemáticas o fondos animados a partir de texto o arte conceptual, aprovechando la naturaleza "uncensored" para temáticas maduras.
- Investigación en generación de vídeo: al ser un derivado de LTX-2.3 con pesos abiertos y formatos GGUF, sirve como base para experimentación académica en difusión de vídeo y ajuste fino.
- Mejora de prompts para pipelines de vídeo: el componente prompt enhancer en GGUF permite refinar descripciones textuales (y de imagen) antes de pasarlas al generador, mejorando la calidad del resultado en flujos de trabajo automatizados.
- Contenido artístico sin restricciones: artistas que trabajan con temáticas que los modelos comerciales filtran pueden usar este derivado para explorar narrativas visuales no censuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 9,2 mil millones de parámetros, las versiones bf16 requerirían del orden de 18-20 GB solo para los pesos, mientras que fp8mixed reduciría esa cifra aproximadamente a la mitad (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño, una GPU con 24 GB o más (RTX 3090/4090, A100, H100) sería necesaria para las versiones de mayor precisión.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 3090/4090 con cuantizaciones fp8 o GGUF, aunque no hay confirmación oficial.
- Opciones de despliegue: diffusers (librería declarada), LM Studio para el prompt enhancer en GGUF; no se mencionan vLLM, llama.cpp, Ollama ni TGI (este último no aplica a difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur 2 base | ≈9,2 mil millones | No disponible | No disponible | Hugging Face, CivitAI |
| Lightricks/LTX-2.3 (base) | No disponible | No disponible | No disponible | Hugging Face |
| TenStrip/LTX2.3-10Eros (merge i2v) | No disponible | No disponible | No disponible | Hugging Face |

La información disponible no permite una comparación cuantitativa de rendimiento con alternativas, ya que no se han publicado benchmarks ni se detallan las especificaciones completas del modelo base.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si se permite el uso comercial; es imprescindible verificar los términos antes de usarlo en producción.
- Modelo "uncensored": puede generar contenido explícito, violento o inapropiado; requiere moderación y control de acceso en entornos productivos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Cero descargas y cero likes: proyecto muy reciente o experimental, con soporte comunitario limitado.
- Inferencia oficial "próximamente": el autor indica que las instrucciones de configuración y entrenamiento se ampliarán; la documentación actual es incompleta.
- Advertencia del autor: no usar simultáneamente la LoRA de destilación y los modelos completos.
- Idiomas no especificados: no se puede garantizar el soporte multilingüe en los prompts.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo, especialmente en secuencias largas.
- Repositorio de 187,4 GB: requiere almacenamiento considerable y ancho de banda para su descarga.
- Dependencia de un modelo base (LTX-2.3) cuyas condiciones de licencia podrían extenderse al derivado.

## Enlaces

- Hugging Face: https://huggingface.co/max00700000/Sulphur-2-base
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- CivitAI Base Model: https://civitai.red/models/2594061/sulphur-2-base
- CivitAI Quant Model: https://civitai.red/models/2630742
- Merge i2v de TenStrip: https://huggingface.co/TenStrip/LTX2.3-10Eros
- Perfil de TenStrip: https://huggingface.co/TenStrip
- Perfil de silveroxides: https://huggingface.co/silveroxides
- X (Twitter) del autor: https://x.com/FusionCow11
- Discord: https://discord.gg/C3d56f39Ah
- Ko-fi: https://ko-fi.com/fusioncow
