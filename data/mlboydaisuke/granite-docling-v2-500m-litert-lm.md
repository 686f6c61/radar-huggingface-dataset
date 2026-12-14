# mlboydaisuke/granite-docling-v2-500m-LiteRT-LM

## Resumen

Granite-docling-v2-500m-LiteRT-LM es una conversión del modelo ibm-granite/granite-docling-v2-500m de IBM al formato LiteRT-LM, empaquetada en un único fichero `.litertlm` de 988.353.440 bytes (aproximadamente 0,92 GiB) por el usuario mlboydaisuke. El modelo original es un sistema image-text-to-text especializado en convertir imágenes de páginas de documentos en DocLang, el lenguaje de marcado de página propietario de la familia Docling. Esta conversión no altera la tarea del modelo: sigue leyendo una imagen de página y devolviendo su representación estructurada en DocLang.

La relevancia de esta ficha concreta está en el formato y el objetivo de despliegue: LiteRT-LM es el runtime de Google para ejecutar modelos de lenguaje en dispositivos (Android, principalmente), y esta conversión está verificada en un Pixel 8a con LiteRT-LM v0.19.0, con el decodificador en GPU y el codificador visual en CPU. El modelo base tiene 500 millones de parámetros, lo que lo sitúa en la gama de modelos pequeños aptos para inferencia en móvil.

La información disponible sobre el modelo original (arquitectura interna, datos de entrenamiento, benchmarks) no se detalla en la model card de esta conversión; los datos técnicos que se recogen a continuación provienen de lo declarado en dicha card y de las etiquetas del repositorio. Cualquier dato no cubierto se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base image-text-to-text con codificador visual y decodificador; detalles internos no especificados) |
| Parámetros totales | 500 millones (según el nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la conversión limita la salida a 128 tokens en la prueba documentada; el contexto de entrada no se especifica) |
| Tipos de cuantización | receta `int8`: decodificador int8, adaptador visual int8, codificador visual fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero `granite-docling-v2-500m-VL_int8.litertlm` de 988.353.440 bytes, sha256 `124a596822b84e1ecce9c607737adac468af5974d773c582c079f32d1113e818` |

## Arquitectura y entrenamiento

Esta ficha describe una conversión, no un entrenamiento. El modelo base es ibm-granite/granite-docling-v2-500m, un modelo image-text-to-text de 500 millones de parámetros que combina un codificador visual con un decodificador de lenguaje y cuya salida es DocLang, el marcado de página de Docling. La conversión se realizó con la herramienta hf-to-litertlm a partir de la revisión `5c755096c2bd` del modelo base, aplicando la receta `int8`: decodificador y adaptador visual en int8, codificador visual en fp16.

La model card de la conversión no proporciona datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Lo que sí documenta es una diferencia funcional relevante respecto al original: el fichero LiteRT-LM lee la página como un único mosaico de 512 × 512 con 64 tokens de imagen, mientras que el modelo original dispone de una ruta adicional para páginas densas con 256 tokens de imagen por mosaico. Esta conversión no incluye esa ruta, por lo que la resolución efectiva de entrada es menor que la del modelo de referencia.

## Capacidades

- Conversión de imagen de página a DocLang: dado un prompt con una imagen y la etiqueta `<doclang>`, genera el marcado de página estructurado.
- Procesamiento de documentos con tablas, listas, fórmulas y párrafos: las comprobaciones documentadas cubren estos cuatro tipos de contenido.
- Inferencia en dispositivo: el fichero está pensado para LiteRT-LM en Android, con decodificador en GPU y codificador visual en CPU.
- Generación greedy: la prueba documentada usa `--sampler_top_k=1`.
- Salida limitada: la prueba verificada usa `--max_output_tokens=128`; salidas más largas requieren aumentar ese parámetro.
- Una pregunta por conversación: a partir del segundo turno, LiteRT-LM v0.19.0 introduce el token de parada de la respuesta anterior en la caché KV con embedding cero, lo que desvía el contexto respecto al modelo original.
- Capacidades multilingües, tool calling, agentes y modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados en móvil: la conversión está verificada en un Pixel 8a y permite convertir una imagen de página en DocLang directamente en el dispositivo, sin enviar el documento a un servidor. Es adecuada por su tamaño de 500 millones de parámetros y su empaquetado en un único fichero de menos de 1 GB.
- Extracción de tablas en aplicaciones de campo: la comprobación documentada incluye una página con tabla y produce la misma salida que el modelo original en float32, lo que la hace utilizable para capturar tablas en flujos de trabajo móviles.
- Procesamiento de fórmulas en contextos educativos o técnicos: la prueba con una página de fórmula reproduce la salida del original, lo que permite integrar la conversión en aplicaciones de digitalización de apuntes o documentación técnica.
- Preprocesado de documentos para pipelines de recuperación: el DocLang generado puede alimentar etapas posteriores de indexación o extracción, ejecutando la conversión en el dispositivo antes de enviar solo el texto estructurado.
- Aplicaciones Android con LiteRT-LM: cualquier proyecto que ya use el runtime LiteRT-LM v0.19.0 puede integrar el fichero con el comando documentado (`litert_lm_advanced_main` con `--backend=gpu` y `--vision_backend=cpu`).
- Prototipado y evaluación de Docling en movilidad: al ser una conversión con licencia Apache-2.0 y verificada contra el original, sirve para comparar la calidad de DocLang en dispositivo frente a la inferencia en servidor con el modelo de IBM.
- Escenarios con restricciones de privacidad: al ejecutarse localmente, evita el envío de páginas con datos sensibles a servicios externos, siempre que se respete la limitación de una pregunta por conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta comprobaciones cualitativas en cuatro páginas pequeñas (párrafo, tabla, lista y fórmula) con decodificación greedy, comparadas con la salida del modelo original en float32 usando la misma ruta de 64 tokens:

| Página | Resultado en Pixel 8a (decodificador GPU, visión CPU) |
|---|---|
| Tabla, lista, fórmula | misma salida que el modelo original |
| Párrafo | mismo texto; dos coordenadas de caja desviadas una unidad sobre 512 (180 en lugar de 181, 208 en lugar de 209) |

No se proporcionan métricas de latencia ni de throughput; la card indica que la velocidad «sigue ajustándose».

## Requisitos de hardware

- VRAM/RAM estimada: el fichero ocupa 988.353.440 bytes (unos 0,92 GiB); el consumo en ejecución no se especifica, pero al ser un modelo de 500 millones en int8 es compatible con memoria de dispositivo móvil.
- GPU recomendadas: la verificación documentada usa un Google Pixel 8a con el decodificador en GPU y el codificador visual en CPU. No se documentan GPU de escritorio ni de servidor para este formato.
- GPU de consumo: no hay datos sobre RTX 4090 u otras GPU de escritorio; LiteRT-LM está orientado a dispositivos, no a servidores.
- Codificador visual: debe mantenerse en CPU (`--vision_backend=cpu`); el README del conversor reporta salidas incorrectas del codificador visual en la GPU de un Pixel 11 Pro con LiteRT-LM v0.19.0.
- Opciones de despliegue: LiteRT-LM v0.19.0 en Android arm64, con los binarios `litert_lm_advanced_main` y sus bibliotecas `.so`; el comando documentado usa `--backend=gpu`, `--vision_backend=cpu`, `--sampler_top_k=1`, `--max_output_tokens=128`, `--num_cpu_threads=8`, `--disable_cache=true` y `--async=true`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-docling-v2-500m-LiteRT-LM (esta ficha) | 500 M | no disponible | `.litertlm` (int8) | Apache-2.0 | Hugging Face, verificado en Pixel 8a |
| ibm-granite/granite-docling-v2-500m (modelo base) | 500 M | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos de la familia Granite de IBM | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría (conversión de documentos a marcado estructurado) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato de despliegue (LiteRT-LM en dispositivo frente a los pesos originales) y la ausencia de la ruta de 256 tokens de imagen por mosaico para páginas densas.

## Limitaciones y advertencias

- Resolución de entrada reducida: lee la página como un único mosaico de 512 × 512 con 64 tokens de imagen; no incluye la ruta de 256 tokens por mosaico del modelo original, por lo que las páginas densas pueden perder detalle.
- Codificador visual en CPU obligatorio: usar la GPU para la visión produce salidas incorrectas según el README del conversor (observado en un Pixel 11 Pro con LiteRT-LM v0.19.0).
- Límite de salida en la prueba: solo se verificó el prompt `<doclang>` con hasta 128 tokens de salida; páginas con salidas más largas requieren aumentar `--max_output_tokens` y no están verificadas.
- Conversaciones multiturno: a partir del segundo turno, LiteRT-LM v0.19.0 introduce el token de parada de la respuesta anterior en la caché KV con embedding cero, lo que altera el contexto; la corrección llega en la v0.20.0. La medición se hizo con otros modelos (WeVisOne-VL-2B y Qwen2.5-Coder-1.5B-Instruct), no con este fichero.
- Desviación de coordenadas: en la página de párrafo, dos coordenadas de caja difieren en una unidad sobre 512 respecto al original; puede ser relevante en tareas que dependan de la posición exacta.
- Idiomas soportados: no disponibles; no se puede confirmar el comportamiento multilingüe.
- Sesgos y alucinación: no hay información específica en la model card; al ser una conversión de un modelo de 500 millones, la fiabilidad en documentos complejos debe validarse por caso de uso.
- Licencia: Apache-2.0, según declara la card del modelo base; el texto completo está en el fichero `LICENSE` del repositorio. No se documentan restricciones adicionales para uso comercial.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la velocidad de inferencia sigue en ajuste según el autor.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/mlboydaisuke/granite-docling-v2-500m-LiteRT-LM
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Sección del README del conversor sobre los bundles de imagen de granite-docling-v2: https://github.com/john-rocky/hf-to-litertlm#granite-docling-v2-image-bundles
