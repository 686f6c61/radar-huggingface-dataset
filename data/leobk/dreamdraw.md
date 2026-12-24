# leobk/DreamDraw

## Resumen

DreamDraw es un generador nativo de ilustraciones vectoriales desarrollado por leobk (LBK888). A partir de una instrucción en inglés produce un SVG por capas y editable, compuesto por formas vectoriales de color plano. El modelo genera los trazados (paths) vectoriales directamente mediante rectified flow, sin emplear en ningún momento imágenes raster, trazado automático ni plantillas de dibujo.

Se trata de un transformer de 420,5 millones de parámetros con simetría de permutación sobre el conjunto de trazados y 24 bloques, condicionado mediante adaLN-single y atención cruzada a los tokens de texto de CLIP ViT-B/32. La versión publicada, v40, es la evaluada en el paper asociado (arXiv:2505.10558) y se obtuvo afinando la versión de desarrollo v37-LE durante 20.000 pasos adicionales sobre datos depurados y parcialmente reetiquetados. El repositorio ocupa 3,4 GB y se distribuye bajo licencia CC-BY-4.0.

Su relevancia actual radica en que propone una alternativa a los pipelines habituales de «texto a SVG» (generar raster y vectorizar offline), que dependen de un modelo de difusión pesado más un trazador. DreamDraw resuelve la generación en un único modelo de 420 M de parámetros que cabe en CPU (unos 40 segundos por dibujo con la configuración por defecto) y que produce SVG estructurado y editable en lugar de trazados fruto de un vectorizador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 24 bloques con simetría de permutación, anchura 1024, 16 cabezas, condicionamiento adaLN-single y atención cruzada a tokens CLIP; sin embeddings posicionales sobre el conjunto de trazados |
| Parámetros totales | 420.468.811 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionado por los tokens de prompt de CLIP ViT-B/32; no se especifica ventana numérica) |
| Tipos de cuantización | No disponible (los pesos se publican en fp32) |
| Idiomas soportados | No disponible (la model card indica prompts en inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`model.safetensors`, EMA en fp32, 1,68 GB; `count_prior.safetensors`; `codec.npz`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 24 bloques y anchura 1024 con 16 cabezas que opera sobre un conjunto de tokens de trazado. Cada token tiene 75 dimensiones: existencia, relleno o trazo, abierto o cerrado; centro, logaritmo del tamaño, logaritmo del ancho y color RGB; 64 coeficientes de forma en espacio PCA y una capa de profundidad. Un prior aprendido (`count_prior.safetensors`) decide el número de trazados, hasta un máximo de 256, y un códec PCA de 64 puntos y 64 modos reconstruye la forma de cada trazado. La generación se realiza por rectified flow con 60 pasos Euler y classifier-free guidance 6; por defecto se muestrean 4 candidatos y se elige el de mayor similitud CLIP tras renderizar sus propios vectores.

El entrenamiento se hizo desde cero durante 100.000 pasos sobre un conjunto limpio (v32c-L), seguido de seis ajustes finos con 100.000 pasos en total sobre imágenes añadidas de conceptos dibujados mal o no dibujados (personas, lugares, banderas, festividades y comida; asignaturas escolares; oficios y lugares de trabajo; redibujados de conceptos incorrectos), lo que produjo v37-LE. La versión v40 añade 20.000 pasos sobre una versión depurada y parcialmente reetiquetada de esos datos, con algunas imágenes revisadas de temas taiwaneses. En los últimos ajustes, el 30 % de cada lote se extrajo del último 20 % de la trayectoria de denoising y, desde v37-LE, otro 10 % del primer 10 %. El split de entrenamiento contiene 84.873 imágenes con hasta tres niveles de detalle, 265.580 filas con leyenda corta y 151.427 filas con leyenda larga ampliada («título, con ...») generada offline por Qwen3-VL-8B. El 99,8 % de las filas corresponde a imágenes generadas por Z-Image-Turbo (Apache-2.0) y vectorizadas offline; el resto son 517 dibujos CC0 de Openclipart. Cada fila registra profesor, prompt, semilla y licencia.

## Capacidades

- Generación de texto a SVG: produce ilustraciones vectoriales por capas y editables con formas de color plano a partir de prompts en inglés.
- Generación directa de trazados: no se apoya en imágenes raster, trazado automático ni plantillas en tiempo de generación.
- Control del número de trazados mediante un prior aprendido (hasta 256).
- Muestreo con múltiples candidatos y selección por similitud CLIP del render vectorial propio.
- Encuadre automático: si el dibujo se sale del lienzo se reduce (hasta un mínimo del 80 %) y se desplaza sin evaluación extra del modelo (`"fit_frame": true`); se puede desactivar con `--no-fit-frame`.
- Eliminación de motas o elementos extraviados.
- Prompts largos y detallados: la versión v40 obtiene mejores resultados que v37-LE con descripciones largas, con un 29 % de dibujos claros frente al 17 % en 120 frases no vistas.
- Temáticas cubiertas: animales, objetos y comida, lugares, asuntos escolares, oficios y lugares de trabajo, banderas, festividades y temas taiwaneses revisados.
- Tool calling, agentes, razonamiento multi-paso, visión, audio y modo de razonamiento: no disponibles (el modelo es exclusivamente generativo de SVG).

## Casos de uso

- Generación de ilustraciones para documentación técnica y blogs: el modelo entrega SVG por capas y editable, de modo que un equipo de diseño puede recolorear, mover o eliminar trazados sin volver a pasar por un vectorizador.
- Iconografía y pictogramas bajo demanda: los prompts del tipo icono de MMSVG-Bench alcanzan un 30 % de dibujos claros, suficiente para generar variantes y filtrarlas manualmente en catálogos de iconos internos.
- Prototipado de logotipos y marcas: el formato vectorial y los colores planos permiten iterar sobre bocetos rápidos antes de llevar la idea a una herramienta de diseño vectorial.
- Generación de material gráfico en pipelines de contenido: al ejecutarse en CPU en unos 40 segundos por dibujo con la configuración por defecto, se puede integrar en procesos batch nocturnos sin GPU dedicada.
- Aplicaciones educativas y de material didáctico: los ajustes finos cubren asignaturas escolares, oficios y lugares de trabajo, lo que permite ilustrar fichas y presentaciones con SVG ligeros y escalables.
- Redibujado y corrección de conceptos: el historial de ajustes finos sobre conceptos mal dibujados permite usar el modelo como base para mejoras dirigidas mediante fine-tuning con datos propios etiquetados.
- Herramientas de edición vectorial asistida: al exponer trazados, capas de profundidad y coeficientes PCA, se puede integrar en editores que permitan modificar partes concretas del SVG generado.

## Benchmarks y rendimiento

Porcentaje de dibujos juzgados claros por un juez de visión-lenguaje (Qwen3-VL-8B):

| Conjunto | DreamDraw v40 | v37-LE (parent) | OmniSVG-8B | Teacher + vectorizer (offline) |
|---|---|---|---|---|
| Suite propia de 174 imágenes de temas cotidianos | 86 % | 86 % | 18 % | 91 % |
| Prompts de MMSVG-Bench (300) | 32 % | 27 % | 15 % | 70 % |
| – 150 prompts de ilustración | 34 % | 27 % | 3 % | 67 % |
| – 150 prompts de icono | 30 % | 28 % | 27 % | 73 % |

Prueba ciega por pares de v40 frente a v37-LE: 180 pares, preferencia por v40 en 29 casos frente a 16 para v37-LE (p = 0,07); 135 pares fueron «igual» o «ninguno». En 40 prompts largos, 14 frente a 3 (p = 0,013); en 140 prompts cortos, 15 frente a 13. Con 448 prompts cortos, el juez consideró claros el 40 % de los dibujos de v40 frente al 39 % de v37-LE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos se publican en fp32 (1,68 GB para `model.safetensors`), por lo que la huella en memoria se sitúa en ese orden más las activaciones y el codificador de texto CLIP ViT-B/32.
- GPU recomendadas: la model card solo indica que se puede ejecutar con `--device cuda`; no detalla modelos concretos (A100, H100, RTX 4090, etc.).
- Ejecución en CPU: sí, alrededor de 40 segundos por dibujo con la configuración por defecto (4 candidatos × 60 pasos). No se indica si cabe en GPU de consumo, aunque el tamaño del modelo lo hace plausible.
- Opciones de despliegue: el repositorio oficial (`python -m dreamdraw studio` para un estudio web local y `python -m dreamdraw generate "prompt" -o salida.svg` para la línea de comandos). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 40 segundos por dibujo en CPU con 4 candidatos y 60 pasos; no se han publicado cifras de latencia en GPU ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamDraw v40 | 420,5 M | No disponible | 86 % claros (suite propia); 32 % en MMSVG-Bench | CC-BY-4.0 | Hugging Face y GitHub |
| v37-LE (parent de DreamDraw) | Misma familia | No disponible | 86 % claros (suite propia); 27 % en MMSVG-Bench | CC-BY-4.0 | Revisión específica en Hugging Face |
| OmniSVG-8B | 8.000 M (aproximado, según nomenclatura) | No disponible | 18 % claros (suite propia); 15 % en MMSVG-Bench | No disponible | No disponible en la información proporcionada |
| Teacher + vectorizer (Z-Image-Turbo, offline) | No disponible | No disponible | 91 % claros (suite propia); 70 % en MMSVG-Bench | Apache-2.0 (Z-Image-Turbo) | No disponible como pipeline publicado |

## Limitaciones y advertencias

- Con prompts largos, v40 mejora el porcentaje de dibujos claros (29 % frente a 17 %), pero no sigue de forma medible las partes, los recuentos y las posiciones indicadas en el texto.
- Los prompts cortos apenas mejoran entre versiones (40 % frente a 39 % de dibujos claros en 448 prompts), por lo que un 60 % de los dibujos no se consideran claros con ese criterio.
- En conjuntos externos como MMSVG-Bench el rendimiento es bajo (32 % claros), muy por debajo del pipeline de profesor más vectorizador (70 %).
- La model card no especifica los idiomas soportados; las instrucciones se describen en inglés.
- Sesgos conocidos no documentados de forma explícita, si bien el conjunto de entrenamiento depende en un 99,8 % de imágenes generadas por Z-Image-Turbo y vectorizadas offline, con 517 dibujos de Openclipart y algunos temas taiwaneses revisados, lo que puede sesgar el estilo y la cobertura temática.
- Licencia CC-BY-4.0: permite uso comercial con atribución obligatoria; conviene verificar el cumplimiento de atribución en productos derivados.
- Requiere `open_clip` y la descarga separada de OpenAI CLIP ViT-B/32, lo que añade una dependencia de licencia y de red.
- La configuración de encuadre (`fit_frame`) no se respeta en copias antiguas del código; la model card recomienda usar una versión actualizada del repositorio.
- No se especifican tipos de cuantización ni soporte para motores de inferencia estándar (vLLM, llama.cpp, TGI, Ollama), lo que limita las opciones de despliegue a código propio.

## Enlaces

- Hugging Face: https://huggingface.co/leobk/DreamDraw
- Repositorio de código: https://github.com/LBK888/DreamDraw
- Galería SVG: https://github.com/LBK888/DreamDraw/tree/main/docs/gallery
- Paper (referencia arXiv en los tags): https://arxiv.org/abs/2505.10558
- Revisión v37-LE: `6106621c11a14c1c9fcd66fae58f9d9b985f4358` (en el repositorio de Hugging Face)
