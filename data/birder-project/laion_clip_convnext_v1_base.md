# birder-project/laion_clip_convnext_v1_base

## Resumen

`laion_clip_convnext_v1_base` es un modelo vision-lenguaje de doble codificador (CLIP) con backbone ConvNeXt v1 Base, entrenado por LAION con OpenCLIP sobre el subconjunto LAION-Aesthetic (unos 900 millones de pares imagen-texto derivados de LAION-2B, con deduplicacion y filtrado por puntuacion estetica). La ficha corresponde a la conversion de esos pesos al formato de la libreria Birder CLIP, publicada por el proyecto birder-project el 26 de diciembre de 2026.

El modelo resuelve dos tareas principales: clasificacion de imagenes zero-shot (emparejando la imagen con descripciones textuales de clases) y recuperacion imagen-texto mediante embeddings en un espacio comun de 640 dimensiones. Frente a los CLIP de backbone ViT, la variante ConvNeXt ofrece una alternativa convolucional moderna que suele serializar y desplegar con mas facilidad en entornos con restricciones de memoria o requisitos de latencia estables.

Es relevante por su licencia MIT, su reducido tamano (unos 179,4 millones de parametros y un repositorio de 0,7 GB) y porque permite clasificacion abierta sin reentrenamiento. La resolucion de entrada es de 320 x 320 y la longitud de contexto textual es de 77 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP de doble codificador: codificador de imagen ConvNeXt v1 Base y codificador de texto transformer; embedding de 640 dimensiones |
| Parametros totales | 179,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto; entrada de imagen de 320 x 320 |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el campo de idiomas de la ficha esta vacio) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repositorio de 0,7 GB, libreria `birder-clip`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de dos torres de CLIP: una torre de vision basada en ConvNeXt v1 Base, que procesa imagenes de 320 x 320 pixeles, y una torre de texto tipo transformer con ventana de 77 tokens. Ambas proyectan a un espacio comun de 640 dimensiones, de modo que la similitud coseno entre el embedding de imagen y el del texto actua como puntuacion de alineamiento. La salida para clasificacion zero-shot es un `softmax` sobre los logits imagen-texto de las descripciones de clase.

El entrenamiento original lo realizo LAION con OpenCLIP sobre LAION-Aesthetic, un subconjunto de aproximadamente 900 millones de muestras de LAION-2B con deduplicacion y filtrado por puntuacion estetica. El modelo base es `laion/CLIP-convnext_base_w_320-laion_aesthetic-s13B-b82K`; esta publicacion es una conversion de esos pesos al formato Birder CLIP, no un reentrenamiento. No se documentan en la informacion disponible detalles de RLHF, DPO, numero exacto de tokens vistos ni composicion fina del dataset mas alla de lo citado.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna probabilidades a clases descritas en lenguaje natural sin entrenamiento adicional.
- Recuperacion imagen-texto y texto-imagen mediante embeddings normalizados de 640 dimensiones.
- Generacion de embeddings de imagen y de texto por separado, utiles para indexacion y busqueda semantica.
- Calculo de similitud coseno entre modalidades para ranking de candidatos.
- Etiquetado abierto de imagenes y filtrado por conceptos definidos en texto.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo de pensamiento: es un modelo discriminativo de alineamiento, no generativo.

## Casos de uso

- Organizacion de bibliotecas fotograficas: generar embeddings de imagen y recuperar fotos por consultas textuales mediante similitud coseno, sin etiquetas previas.
- Moderacion y clasificacion de contenido: definir taxonomias de categorias en texto y obtener probabilidades por clase para triage automatico.
- Catalogacion de productos en comercio electronico: clasificar imagenes de articulos en categorias descritas textualmente y enlazarlas con descripciones de catalogo.
- Deteccion de fauna y flora en proyectos de ciencia ciudadana: el modelo base y su ejemplo de model card con clases como "European robin" o "red fox" lo hacen adecuado para clasificacion rapida de avistamientos.
- Busqueda visual en archivos internos: indexar imagenes con el codificador ConvNeXt y responder consultas en lenguaje natural con el codificador de texto.
- Filtrado de datasets para entrenamiento: puntuar pares imagen-texto por alineamiento y descartar muestras mal emparejadas antes de entrenar otros modelos.
- Clasificacion de bajo coste en el borde: con 179,4 M de parametros y entrada de 320 x 320, es viable en GPU de consumo para lotes pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,7 GB de pesos mas activaciones; en fp16/bf16 alrededor de 0,35 GB de pesos, con margen para lotes de imagen de 320 x 320.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para inferencia en precision reducida; A100, H100 o L4 para servicio por lotes.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares; tambien es ejecutable en CPU con latencias mayores.
- Opciones de despliegue: la libreria `birder-clip` con PyTorch es la via documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `birder-project/laion_clip_convnext_v1_base` | 179,4 M | 77 tokens de texto; imagen 320 x 320 | Sin benchmarks publicados en la ficha | MIT | Hugging Face, libreria `birder-clip` |
| `laion/CLIP-convnext_base_w_320-laion_aesthetic-s13B-b82K` | No disponible en la informacion | Imagen 320 x 320 | No disponible | No disponible en la informacion | Hugging Face, OpenCLIP |
| CLIP ViT-B/32 original (Radford et al., 2021) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Disponible via OpenCLIP |
| Otros modelos Birder CLIP | No disponible | No disponible | No disponible | No disponible | Hugging Face, organizacion birder-project |

Datos comparativos adicionales: no disponible.

## Limitaciones y advertencias

- El filtrado por puntuacion estetica de LAION-Aesthetic introduce sesgo hacia imagenes consideradas atractivas y puede penalizar contenido tecnico, documental o de baja calidad visual.
- Los modelos CLIP presentan sesgos conocidos por el sesgo de los datos web de LAION; no se documenta una evaluacion de sesgos para esta conversion.
- Riesgo de alucinacion en el sentido de asignar alta probabilidad a clases incorrectas cuando la imagen no pertenece a ninguna categoria candidata: no hay clase de rechazo explicita.
- La ventana de texto es de 77 tokens; descripciones de clase largas se truncan.
- Los idiomas soportados no estan documentados en la ficha; el rendimiento multilingue no esta garantizado.
- Es un modelo de alineamiento y clasificacion, no un generador de texto ni un asistente conversacional.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datos de entrenamiento de origen (LAION-2B) antes de despliegues de produccion.
- Conversión de terceros: esta publicacion es una conversion al formato Birder CLIP de pesos de LAION/OpenCLIP; no se documenta validacion numérica frente al modelo original.
- Repositorio recien creado (26 de diciembre de 2026) con 0 descargas y 0 likes: sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/laion_clip_convnext_v1_base
- Modelo base: https://huggingface.co/laion/CLIP-convnext_base_w_320-laion_aesthetic-s13B-b82K
- OpenCLIP: https://github.com/mlfoundations/open_clip
- Paper ConvNeXt (A ConvNet for the 2020s): https://arxiv.org/abs/2201.03545
- Paper CLIP (Learning Transferable Visual Models From Natural Language Supervision): https://arxiv.org/abs/2103.00020
- Paper LAION-5B: https://arxiv.org/abs/2210.08402
