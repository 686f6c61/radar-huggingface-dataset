# leobk/DreamDraw

## Resumen

DreamDraw v40 es un generador nativo de ilustraciones vectoriales desarrollado por leobk. A partir de un prompt en ingles produce un SVG por capas y editable, compuesto por formas vectoriales de color plano. El modelo es un transformer de 420,5 M de parametros con equivariancia a permutaciones que genera directamente las trayectorias vectoriales mediante rectified flow (flujo rectificado), sin imagen raster intermedia, sin trazado y sin plantillas de dibujo en tiempo de generacion.

Su relevancia radica en que el resultado no es un mapa de bits sino un conjunto de formas seleccionables y editables con capas de profundidad, algo que los modelos texto-a-imagen convencionales no ofrecen de forma nativa. La release v40 corresponde a la version evaluada en el articulo arXiv:2612.48847 y fue ajustada durante 20k pasos sobre datos limpios con subtitulos largos, lo que mejora los prompts detallados frente a su version padre v37-LE.

El proyecto incluye codigo abierto, un estudio web local y una demo en Hugging Face Spaces. Se publica bajo licencia CC-BY-4.0 y el modelo se distribuye en safetensors en fp32 con un repo de 3,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 bloques, ancho 1024, 16 cabezas, adaLN-single, cross-attention a tokens CLIP, sin embeddings posicionales sobre el conjunto de paths (equivariante a permutaciones) |
| Parametros totales | 420.468.811 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por tokens de prompt CLIP ViT-B/32) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp32 |
| Idiomas soportados | no disponibles (prompts en ingles segun la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (model.safetensors fp32, 1,68 GB; count_prior.safetensors; codec.npz) |

## Arquitectura y entrenamiento

DreamDraw es un transformer de 24 bloques y anchura 1024 con 16 cabezas, condicionado mediante adaLN-single y cross-attention sobre los tokens del prompt de OpenAI CLIP ViT-B/32 (`ViT-B-32-quickgelu`, `openai`). No emplea embeddings posicionales sobre el conjunto de paths, lo que le confiere equivariancia a permutaciones: el orden de las formas no afecta al resultado. Cada path se representa como un token de 75 dimensiones que codifica existencia, tipo de relleno o trazo, apertura o cierre, centro, logaritmo de tamano, logaritmo de anchura, color RGB, 64 coeficientes PCA de forma y una capa de profundidad. Un prior aprendido (`count_prior.safetensors`) decide el numero de paths, hasta 256. La generacion se realiza por rectified flow con 60 pasos Euler y classifier-free guidance 6, produciendo 4 candidatos que se ordenan por similitud CLIP de su propio render vectorial.

El entrenamiento parte de cero durante 100k pasos sobre el conjunto de datos limpio v32c-L, seguido de seis ajustes finos (100k pasos en total) sobre conceptos problematicos (personas, lugares, banderas, festividades, comida, materias escolares, oficios y redibujados). La v40 anade 20k pasos sobre datos limpios y parcialmente reetiquetados. El split de entrenamiento contiene 84.873 imagenes con hasta tres niveles de detalle: 265.580 filas con subtitulo corto y 151.427 filas con subtitulo largo generado offline por Qwen3-VL-8B. El 99,8 % de las filas proceden de imagenes generadas por Z-Image-Turbo (Apache-2.0) vectorizadas offline; el resto son 517 dibujos CC0 de Openclipart. Los ultimos ajustes muestrean el 30 % de cada lote en el ultimo 20 % de la trayectoria de denoising y, desde v37-LE, otro 10 % en el primer 10 %.

## Capacidades

- Generacion de ilustraciones vectoriales SVG por capas y editables a partir de texto en ingles.
- Salida compuesta por formas de color plano con capa de profundidad y hasta 256 paths.
- Control por prompt de partes, conteos y posiciones segun la model card (aunque la mejora en el seguimiento de partes no es medible segun la evaluacion).
- Ranking interno de candidatos mediante similitud CLIP del render vectorial.
- Ajuste de encuadre (`fit_frame`) para reescalar y recolocar dibujos que sobresalen del lienzo, sin evaluacion extra del modelo.
- Eliminacion de motas o especks dispersos.
- Modo estudio web local (`python -m dreamdraw studio`).
- No dispone de tool calling, agentes, vision de entrada ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Ilustracionespara documentacion tecnica: generar iconos y diagramas vectoriales editables que despues se ajustan manualmente en Inkscape o Illustrator, algo imposible con salidas raster.
- Creacion de assets para UI y videojuegos: la salida SVG por capas permite exportar formas individuales y recolorear directamente en pipelines de diseno.
- Prototipado rapido de infografias: a partir de prompts largos y descriptivos, obtener composiciones de formas planas como punto de partida editable.
- Generacion de material escolar o divulgativo: ilustraciones de conceptos simples (animales, objetos, comida) con color plano y bordes limpios, faciles de imprimir o escalar sin perdida.
- Automatizacion editorial en CMS: integracion en un flujo que convierta descripciones de articulos en SVG ligeros que pesan menos que imagenes raster y son responsive.
- Educacion en graficos vectoriales: usar las salidas por capas como ejemplos de composicion de formas y colores para ensenar diseno vectorial.
- Aplicaciones con restricciones de almacenamiento: los SVG generados ocupan mucho menos que sus equivalentes raster, adecuados para catalogo o apps moviles.
- Generacion local sin GPU: segun la model card, el modelo puede ejecutarse en CPU en torno a 40 s por dibujo con la configuracion por defecto (4 candidatos x 60 pasos), lo que facilita uso en entornos sin acelerador.

## Benchmarks y rendimiento

La model card incluye evaluaciones comparativas pero la tabla de benchmarks aparece truncada en la informacion disponible. Los datos explicitos son los siguientes:

| Evaluacion | DreamDraw v40 | v37-LE (padre) | OmniSVG-8B | Teacher + ... |
|---|---|---|---|---|
| Preferencia en test ciego de 180 pares | 29 preferencias | 16 preferencias | no disponible | no disponible |
| Prompts largos (120 frases no vistas), claridad segun juez Qwen3-VL-8B | 29 % claros | 17 % claros | no disponible | no disponible |
| Prompts cortos (448), claridad segun juez Qwen3-VL-8B | 40 % claros | 39 % claros | no disponible | no disponible |
| Prompts largos (40), test ciego | 14 preferencias | 3 preferencias (p = .013) | no disponible | no disponible |
| Prompts cortos (140), test ciego | 15 preferencias | 13 preferencias | no disponible | no disponible |

Ademas, la model card reporta que el ajuste de encuadre redujo los dibujos que tocan el borde del lienzo de 44 a 13 en un test ciego de 48 pares. El articulo arXiv:2612.48847 contiene los demas sistemas y los intervalos de confianza, no disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos fp32 ocupan 1,68 GB (model.safetensors); la inferencia completa requiere ademas el text encoder OpenAI CLIP ViT-B/32 descargado por `open_clip`. La cifra de VRAM total no esta publicada en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos en la model card; el codigo soporta ejecucion en CUDA con `--device cuda`.
- Consumer GPU: no hay datos publicados sobre que GPU de consumo exactas lo ejecutan; por el tamano delrepo (3,4 GB) es compatible con GPUs consumer de gama media y alta, pero no se confirma en la documentacion.
- Opciones de despliegue: el proyecto oficial ofrece el paquete `dreamdraw` con comandos `generate` y `studio` (interfaz web local). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo usa un codec y prior propios (`codec.npz`, `count_prior.safetensors`).
- Latencia y throughput: en CPU, aproximadamente 40 s por dibujo con 4 candidatos x 60 pasos (configuracion por defecto). En GPU no se indica cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamDraw v40 | 420,5 M | no disponible (condicionado por CLIP ViT-B/32) | 29 % prompts largos claros; 40 % cortos | CC-BY-4.0 | Hugging Face + GitHub + demo |
| DreamDraw v37-LE | no disponible en la informacion (revision `6106621c11a14c1c9fcd66fae58f9d9b985f4358`) | no disponible | 17 % prompts largos; 39 % cortos | CC-BY-4.0 | misma repo, revision fijada |
| OmniSVG-8B | 8 B | no disponible | no disponible en la informacion (aparece en articulo) | no disponible | no disponible |
| Z-Image-Turbo (teacher, texto-a-imagen raster) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No hay datos comparativos suficientes en la informacion proporcionada para cuantificar OmniSVG-8B ni otros modelos vectoriales de manera directa; la model card remite al articulo arXiv:2612.48847 para el resto de sistemas.

## Limitaciones y advertencias

- el modelo esta disenado y evaluado con prompts en ingles; los idiomas soportados no estan documentados.
- la claridad de los dibujos es limitada: incluso con prompts largos solo el 29 % se consideran claros por el juez, y con prompts cortos el 40 %. La mayoria de prompts no producen el resultado deseado a la primera.
- no sigue mejor de forma medible las partes, conteos y posiciones indicadas en el prompt, segun la propia model card.
- existen clases de conceptos que el modelo suele fallar (la galeria muestra una fila especifica con tipos de prompt problematicos).
- el aprendizaje se apoya en el 99,8 % de datos generados por Z-Image-Turbo y vectorizados offline, por lo que los sesgos del modelo profesor pueden heredarse; no se documentan analisis especificos de sesgo.
- los subtitulos largos fueron generados automaticamente por Qwen3-VL-8B, lo que puede introducir distorsiones en la supervision.
- la licencia CC-BY-4.0 obliga a atribucion y permite uso comercial con condiciones; el text encoder CLIP ViT-B/32 de OpenAI se descarga aparte y tiene sus propias condiciones de uso, no cubiertas aqui.
- puede haber riesgos de alucinacion en la composicion de formas, aunque el articulo no cuantifica este punto.
- es necesario usar una copia actualizada del codigo: segun la model card, copias antiguas ignoran el ajuste de encuadre de `config.json`.
- la latencia en CPU (~40 s por dibujo) puede ser excesiva para casos de uso interactivos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leobk/DreamDraw
- Demo en Spaces: https://huggingface.co/spaces/leobk/DreamDraw-demo
- Codigo y estudio: https://github.com/LBK888/DreamDraw
- Galeria de SVG de ejemplo: https://github.com/LBK888/DreamDraw/tree/main/docs/gallery
- Articulo principal: https://arxiv.org/abs/2612.48847
- Articulo adicional (tag arxiv): https://arxiv.org/abs/2505.10558
