# issoufzousko07/Universal_IA_svg_Omni

## Resumen
Universal_IA_svg_Omni es un modelo multimodal open source desarrollado por el usuario issoufzousko07, orientado a la generación de gráficos vectoriales SVG puros a partir de un prompt de texto (en frances o ingles) o de una imagen raster. Resuelve un nicho concreto: producir codigo `` editable, con capas semanticas (`<g id="...">`) preparadas para animacion 2D y rigging de personajes, en lugar de mapas de bits. Su relevancia radica en que combina generacion de texto a SVG con vectorizacion de imagen a SVG en un unico modelo bajo licencia MIT, algo poco habitual en el ecosistema open source.

La arquitectura se basa en el modelo DeepSeek-OCR en configuracion MoE, con un codificador de vision dual (SAM ViT-B y CLIP-L) y un decodificador MoE de aproximadamente 3,3 mil millones de parametros totales y unos 0,5 mil millones activos. El pipeline declarado en el Hub es `image-text-to-text` y los pesos completos suman 3.336.106.240 parametros, con un tamano de repositorio de 6,7 GB en formato safetensors.

El modelo se publica con etiquetas de tipo `text-to-svg`, `image-to-svg`, `character-rigging` y `visual-dpo`, e incluye un Space de demostracion en ZeroGPU. La model card reporta 40,0 tokens por segundo en una NVIDIA RTX PRO 6000 Blackwell en bfloat16 y una tasa de validez XML del 100 % sobre su suite de evaluacion en frances e ingles. No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-OCR MoE (decodificador MoE) con vision dual SAM ViT-B + CLIP-L |
| Parametros totales | 3.336.106.240 (~3,3B) |
| Parametros activos | ~0,5B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Frances, ingles, multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `transformers`, `custom_code`) |

Datos adicionales del Hub: pipeline `image-text-to-text`, tamano del repositorio 6,7 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-28.

## Arquitectura y entrenamiento
El modelo parte de la familia DeepSeek-OCR en variante Mixture of Experts. El codificador visual es dual: SAM ViT-B para la segmentacion y estructura de la imagen y CLIP-L para la representacion semantica, con soporte declarado de hasta 2048 px de resolucion en el modo imagen a SVG. El decodificador es un MoE de aproximadamente 3,3B parametros totales con unos 0,5B activos por token, lo que explica el repositorio de 6,7 GB y una velocidad de inferencia relativamente alta para su tamano en ZeroGPU.

El entrenamiento se describe en tres fases segun la model card: SFT multimodal, SFT especifico de texto a SVG y rigs de personajes, y finalmente un alineamiento Visual DPO sobre pares de renderizados rasterizados. Esta ultima etapa optimiza por preferencias visuales el resultado rasterizado del SVG generado, con el objetivo declarado de maximizar la validez XML, el cierre de formas y la limpieza de trazos. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset.

La especialidad funcional es la generacion de SVG estructurado con capas semanticas separadas (`#shadow`, `#left-leg`, `#right-leg`, `#left-arm`, `#torso`, `#head`, `#right-arm`, `#prop-*`) y pivotes anatomicos, pensadas para animacion 2D a 30 FPS. El model card hace referencia a etiquetas think como parte de su operativa de razonamiento, sin detallar su formato.

## Capacidades
- Generacion de texto a SVG en frances e ingles con `viewBox="0 0 1024 1024"` y validacion XML declarada del 100 % sobre la suite de evaluacion.
- Generacion de personajes 2D articulados con capas `<g id="...">` y pivotes para rigging y animacion a 30 FPS.
- Generacion de logos, ilustraciones y escenas vectoriales editables en Illustrator, Figma, Inkscape o Remotion.
- Vectorizacion de imagen raster a SVG (modo omni), con soporte declarado hasta 2048 px mediante SAM ViT-B + CLIP-L.
- Capacidad multimodal de tipo `image-text-to-text`.
- Razonamiento guiado con etiquetas think (mencionadas en la model card, sin detalle de formato).
- Multilingue declarado, con foco operativo en frances e ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni vision generativa fuera del pipeline de vectorizacion.

## Casos de uso
- Creacion de activos vectoriales con IA: un disenador introduce un prompt en frances o ingles y obtiene codigo SVG editable, evitando la reconstruccion manual en Inkscape o Figma.
- Rigging y animacion 2D: el modelo genera capas separadas por miembro y pivotes anatomicos, de modo que un pipeline de animacion a 30 FPS (por ejemplo, con Remotion o Spine) puede animar extremidades sin redibujar.
- Vectorizacion de escenas para fondos 16:9: la model card documenta ejemplos con 352 y 265 primitivas SVG; util para fondos de interfaz, ilustracion editorial o escenografia ligera que debe escalar sin perdida.
- Prototipado de logos y marcas: la generacion rapida de SVG con formas cerradas permite iterar variantes antes de la revision humana, dado el compromiso MIT para uso comercial.
- Educacion y materiales didacticos: generacion de diagramas y esquemas vectoriales para apuntes o presentaciones, con salida directamente en un formato compatible con herramientas ofimaticas.
- Generacion de codigo de grafico en desarrollo web: el SVG generado puede integrarse en componentes front-end y animarse con CSS o JavaScript sin dependencias de imagen.
- Vectorizacion de bocetos o fotos de mapa a SVG: el modo imagen a SVG convierte instantaneas en ilustraciones vectoriales limpias, aunque la propia model card advierte de que para densidades superiores a 300 primitivas en decorados complejos de 2048 px es preferible la familia Universal_IA_svg.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card unicamente reporta metricas propias:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de inferencia | 40,0 tokens/s | Hugging Face ZeroGPU, NVIDIA RTX PRO 6000 Blackwell, bfloat16 |
| Tiempo por rig completo | ~28 s (1 148 tokens) | Generacion de un rig 2D completo |
| Validez XML SVG | 100 % | Suite de evaluacion FR/EN, vista 1024x1024 |
| SSIM (imagen a SVG) | 0.663 | Ejemplo "Pont General de Gaulle — Nuit", 265 primitivas |

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 7 GB de pesos, mas overhead de KV cache y activaciones; con un decodificador de ~0,5B activos, el rango razonable en fp16/bf16 se situa alrededor de 8-12 GB, aunque el fabricante no publica cifras oficiales.
- GPU recomendada por el autor: NVIDIA RTX PRO 6000 Blackwell, con 40,0 tokens/s medidos en ZeroGPU en bfloat16.
- Cabe en GPU de consumo: un modelo de ~3,3B parametros en bf16 o cuantizacion de 8 bits puede ejecutarse en GPUs de consumo de gama alta (por ejemplo, 16-24 GB de VRAM), aunque no hay cifras publicadas por el autor para RTX 4090, 3090 u otras.
- Opciones de despliegue: `transformers` con `custom_code` y safetensors es la via documentada; no se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: un rig completo de 1 148 tokens en aproximadamente 28 s sobre ZeroGPU; no hay datos de latencia por peticion en otros entornos.

## Comparativa con modelos similares
No se dispone de datos publicados de modelos comparables con la misma especialidad exacta (texto e imagen a SVG con rigging de personajes en un solo modelo). A continuacion se recogen referencias del propio ecosistema y de modelos de tarea proxima, con la salvedad de que la mayoria de datos de los comparadores no estan verificados en esta informacion.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Universal_IA_svg_Omni | Multimodal MoE para texto e imagen a SVG | ~3,3B totales / ~0,5B activos | no disponible | MIT | Hugging Face, Space ZeroGPU |
| Universal_IA_svg (v5) | Vectorizacion imagen a SVG | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-OCR | Modelo OCR multimodal en el que se basa | no disponible en esta informacion | no disponible | no disponible | Hugging Face |
| Modelos generales texto a codigo (por ejemplo, Qwen-Coder o Llama) | Generacion de codigo | 1B-70B segun variante | no disponible en esta informacion | variable | Hugging Face |

La diferenciacion del modelo radica en la especializacion SVG y en las capas semanticas de rigging; no obstante, no hay resultados comparativos de benchmarks que permitan afirmar superioridad frente a alternativas.

## Limitaciones y advertencias
- El autor admita explicitamente que el modelo esta optimizado para texto a SVG (FR/EN, rigs 2D e ilustraciones); para vectorizacion de imagen a SVG con mas de 300 primitivas en decorados complejos de 2048 px recomienda la familia Universal_IA_svg, lo que sugiere menor fidelidad en ese rango.
- No se publican detalles del dataset de entrenamiento, lo que impide evaluar sesgos o cobertura. No hay datos sobre sesgos conocidos.
- Riesgo de alucinacion no cuantificado; los prompts ambiguos pueden producir SVG mal formados o figuras simplificadas, aunque la validez XML declarada sea del 100 % en su suite propia de evaluacion.
- Limitacion linguistica: el soporte detallado se circunscribe a frances e ingles; el resto de idiomas esta declarado como "multilingual" sin evaluacion.
- No se ha publicado informacion sobre el contexto maximo, por lo que no se garantiza manejo de prompts largos o imagenes de alta resolucion en una misma sesion.
- Bajo reconocimiento en el momento de la consulta (0 descargas, 0 likes), lo que implica poca validacion independiente por parte de la comunidad.
- El codigo del modelo depende de `custom_code`, por lo que se requiere confiar en el codigo custom que incluye el repositorio; conviene revisarlo antes de ejecutarlo en produccion.
- Licencia MIT: uso comercial y redistribucion permitidos; sin embargo, no constan terminos adicionales ni garantias del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni
- Space de demostracion ZeroGPU: https://huggingface.co/spaces/issoufzousko07/Universal-IA-SVG-Omni
- Modelo companion Image-to-SVG: https://huggingface.co/issoufzousko07/Universal_IA_svg
- Repositorio de activos (logo): https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni/resolve/main/assets/logo-lockup-dark.jpg
- Video de presentacion 1080p: https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni/resolve/main/assets/omni/universal-ia-svg-omni-presentation.mp4
- Poster del video: https://huggingface.co/issoufzousko07/Universal_IA_svg_Omni/resolve/main/assets/omni/omni_poster.png
- Licencia MIT: https://opensource.org/licenses/MIT
