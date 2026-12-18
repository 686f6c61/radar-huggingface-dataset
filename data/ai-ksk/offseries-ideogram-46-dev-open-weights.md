# AI-KSK/offseries-ideogram-46-dev-open-weights

## Resumen

Ideogram 4.6 Dev es un modelo de generación y edición de imágenes de pesos abiertos cuyo interfaz de prompting se basa en un documento JSON estructurado: la composición espacial (cajas), la asignación de color y la tipografía en chino e inglés se expresan como campos explícitos en lugar de texto libre. El modelo se distribuye con soporte nativo en ComfyUI y con dos mecanismos nuevos en esta versión: Magic Prompt, un paso de expansión que convierte un prompt corto en lenguaje natural en un prompt estructurado, y Snapback, un paso de restauración de píxeles para ediciones que compara la imagen antes y después de una edición y devuelve a sus píxeles originales las regiones que no deberían haber cambiado.

La ficha se basa en un registro de campo publicado por AI-KSK, una serie de producción en chino sobre pipelines abiertos de imagen y vídeo. AI-KSK no ha entrenado el modelo ni redistribuye sus pesos: el repositorio contiene únicamente el registro escrito, la portada y las direcciones verificadas de la imagen de despliegue y del paquete de modelos del autor. La relevancia actual del modelo reside en que cambia el comportamiento de la edición de imágenes multi-turno, un punto históricamente débil por la deriva de rostros y la pérdida de detalle en ediciones encadenadas.

No se dispone de datos sobre arquitectura interna, número de parámetros ni longitud de contexto: la información proporcionada es un informe de pruebas de uso, no una model card técnica del autor original del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (incluye tipografía bilingüe chino/inglés en el prompt JSON) |
| Licencia | apache-2.0 en los metadatos del repositorio; la documentación del autor original cita una licencia de modelo no comercial (`model_licenses/LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL`) |
| Formato de pesos | no disponible (no se incrustan nombres de ficheros de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento, número de tokens ni proceso de alineación (RLHF/DPO) en la información disponible. El modelo se describe como un modelo de generación y edición de imágenes de pesos abiertos con una interfaz de prompt basada en JSON estructurado, donde la composición espacial mediante cajas, el control de color y la colocación de texto bilingüe son campos explícitos.

Las innovaciones técnicas documentadas son dos mecanismos de inferencia, no de entrenamiento. Magic Prompt es un paso de expansión de prompt que transforma una instrucción corta en lenguaje natural en un prompt estructurado; puede activarse o desactivarse dentro del flujo de trabajo, o sustituirse por un modelo de lenguaje externo que escriba el JSON. Snapback es un paso de restauración de píxeles para edición: compara la imagen previa y posterior a una edición y restaura las regiones que no debían cambiar, lo que reduce la deriva de rostros, la pérdida de detalle y la degradación de calidad en ediciones repetidas. En ediciones de área grande, Snapback se omite (Ctrl+B en ComfyUI).

## Capacidades

- Generación de imágenes texto-a-imagen con control de relación de aspecto y presupuesto de megapíxeles.
- Edición de imágenes a partir de una imagen fuente y una instrucción: cambio de color, cambio de material, sustitución de fondo, adición o eliminación de objetos, iluminación y expresión.
- Prompting estructurado en JSON con composición espacial mediante cajas, asignación de color y tipografía en chino e inglés.
- Magic Prompt: expansión automática de un prompt corto a un prompt estructurado, con interruptor de activación.
- Snapback: restauración de píxeles en regiones no editadas para mantener consistencia entre ediciones encadenadas.
- Edición multi-referencia (varias imágenes de referencia en una misma edición).
- Edición encadenada de múltiples rondas (el informe prueba 15 rondas consecutivas para localizar el punto de ruptura de la consistencia de personaje).
- Soporte nativo en ComfyUI con dos flujos de trabajo: texto-a-imagen y edición de imágenes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Edición iterativa de producto en comercio electrónico: cambiar color, material o fondo de una foto de producto en varias rondas sucesivas sin degradar el resto de la imagen, usando Snapback activado en ediciones pequeñas para conservar los píxeles originales de las zonas intactas.
- Diseño gráfico con texto bilingüe: generar carteles o banners con tipografía en chino e inglés colocada en posiciones concretas, aprovechando que el prompt JSON permite fijar la ubicación del texto como campo explícito en lugar de describirlo en lenguaje natural.
- Composición con control espacial: definir mediante cajas la posición de cada elemento en la imagen, útil para maquetas de interfaz, ilustraciones editoriales o layouts con requisitos de disposición estrictos.
- Retoque fotográfico por instrucción: sustituir fondos, ajustar iluminación o cambiar expresiones en retratos, con Snapback para evitar que el rostro o la ropa se alteren cuando la edición se limita a una región.
- Prototipado rápido de conceptos visuales: usar la ruta rápida con Magic Prompt activado para pasar de una idea breve a una imagen estructurada sin escribir el JSON a mano.
- Consistencia de personaje en series ilustradas: encadenar ediciones sobre un mismo personaje y medir el punto de ruptura de la consistencia; el informe documenta 15 rondas encadenadas como prueba de estrés.
- Automatización de pipelines de imagen en ComfyUI: integrar los dos flujos nativos (texto-a-imagen y edición) en un grafo mayor, con los interruptores de Magic Prompt y Snapback controlables por nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El informe de AI-KSK es una prueba de campo cualitativa (batería de texto-a-imagen, comparación de tres rutas de escritura de prompt, ediciones simples, ediciones multi-referencia y una edición encadenada de 15 rondas), sin métricas numéricas publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con soporte nativo de Ideogram 4.6 Dev; imagen de despliegue preparada en compshare (优云智算) con ComfyUI y los flujos precargados. Para la ruta local de Magic Prompt se usa un Qwen3-VL 8B, aunque el autor señala que un modelo de 8B no es suficiente para escribir bien el prompt JSON y recomienda uno mayor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (generación y edición de imágenes con pesos abiertos).

## Limitaciones y advertencias

- La licencia es ambigua en la documentación: los metadatos del repositorio declaran apache-2.0, pero la documentación del autor original cita una licencia de modelo no comercial (`LICENSE-IDEOGRAM-4-6-NON-COMMERCIAL`). Verificar antes de cualquier uso comercial.
- El repositorio no redistribuye los pesos del modelo ni los grafos de ComfyUI: solo contiene el registro escrito, `episode.json` y la portada. Los flujos viven en el paquete del autor.
- La ruta de Magic Prompt con un modelo de lenguaje local de 8B produce prompts JSON de calidad insuficiente según el propio informe; se recomienda un modelo mayor o escribir el JSON con un modelo externo potente.
- Snapback debe omitirse en ediciones de área grande (Ctrl+B), por lo que la protección contra deriva no aplica en esos casos.
- La consistencia de personaje se degrada en ediciones encadenadas largas; el informe prueba hasta 15 rondas para localizar el punto de ruptura.
- Idiomas soportados limitados a inglés y chino; no se documenta soporte de otros idiomas.
- No hay información sobre sesgos, tasa de alucinación visual ni comportamiento en dominios sensibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el registro corresponde a una publicación no numerada de la serie, no a una model card oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/offseries-ideogram-46-dev-open-weights
- Índice de la serie AI-KSK: https://AIKSK.cc
- Imagen de despliegue en compshare (优云智算): enlazada en la model card del repositorio (dirección no incluida en la información proporcionada)
- Serie original en Bilibili: enlazada en la model card del repositorio (dirección no incluida en la información proporcionada)
