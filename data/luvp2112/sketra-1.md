# luvp2112/sketra-1

## Resumen

Sketra-1 es un modelo generativo de grafos de trazos (vector graphics) desarrollado por Luv Patel (usuario `luvp2112` en Hugging Face) que convierte una palabra o una frase corta en un dibujo a pluma limpio, generado punto a punto sobre una rejilla de 64 × 64. A diferencia de los modelos texto-a-imagen basados en difusión, la salida es un sketch vectorial con orden de trazo, lo que permite renderizarlo a cualquier resolución, animarlo o editarlo como geometría. El modelo tiene 35,5 millones de parámetros y se apoya en un codificador de texto OpenCLIP ViT-B/32 congelado (entrenado sobre LAION-2B) para interpretar la instrucción.

La relevancia de Sketra-1 radica en su enfoque: un transformer decoder-only pequeño que aprende a predecir secuencias de posiciones de lápiz (vocabulario de 4.100 tokens: 4.096 celdas de rejilla, pen-up, start, end y padding) en lugar de píxeles. Esto lo hace extremadamente ligero (repo de 0,1 GB, inferencia en CPU en segundos) y capaz de generalizar a palabras que nunca vio dibujadas gracias al espacio semántico de CLIP. El autor publica resultados honestos sobre 192 palabras retenidas, reconociendo que no alcanza los objetivos que se marcó (90 % de dibujos limpios y 56 % top-5).

Se publica bajo licencia Apache 2.0, con código de inferencia incluido en el repositorio (`sketra/`) y una lista de 1.923 palabras (`words.json`) usada por el modo `--best-of` para seleccionar el dibujo más reconocible mediante CLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 10 capas, anchura 512, 8 cabezas, contexto de 384 tokens; RMSNorm con QK-norm, MLP con ReLU al cuadrado, sin sesgos, logits con soft-cap a ±15 |
| Parametros totales | 35.502.336 (35,5 M) más el codificador de texto OpenCLIP ViT-B/32 congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (el modelo opera sobre prompts de texto en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

Sketra-1 es un transformer decoder-only de 10 capas y anchura 512 con 8 cabezas de atención, normalización RMSNorm con QK-norm, MLP con activación ReLU al cuadrado, sin términos de sesgo y con los logits limitados (soft-cap) a ±15. El modelo genera secuencias de tokens sobre un vocabulario de 4.100 entradas: 4.096 celdas de una rejilla de 64 × 64, más los tokens especiales pen-up, start, end y padding. La condición textual se obtiene de un codificador OpenCLIP ViT-B/32 congelado (LAION-2B), que aporta el embedding agrupado y 24 estados de token. La decodificación usa temperatura 0,3, top-p 0,95, classifier-free guidance de 2,5 y un paso determinista de "tidy" posterior.

El entrenamiento se realizó sobre 189.860 dibujos de 1.558 palabras: 79.490 de Quick, Draw!, 11.598 de Drawings of THINGS, 7.424 de TU-Berlin, 82.564 dibujos de línea generados por modelos de imagen y convertidos a trazos ordenados, y 8.652 de ControlSketch. El modelo base se entrenó durante 40.000 pasos; Sketra-1 es el promedio de cuatro ejecuciones de autoentrenamiento que aprendieron de los propios dibujos limpios y reconocidos del modelo base. Se retuvieron 192 palabras en todas las etapas de entrenamiento para evaluación. El autor indica que ni los datos ni el código de entrenamiento están publicados.

## Capacidades

- Generación de dibujos a pluma (sketches) vectoriales a partir de una palabra o una frase corta, con orden de trazo explícito.
- Salida en coordenadas normalizadas (puntos [x, y] en 0..1, con el eje y hacia abajo), apta para renderizado a cualquier resolución.
- Generalización a palabras nunca vistas dibujadas, gracias al espacio semántico de CLIP.
- Soporte de nombres compuestos de varias palabras, como "hot air balloon".
- Modo `--best-of` que genera varias muestras y selecciona la más reconocible según CLIP, usando la lista de 1.923 palabras de `words.json`.
- Paso determinista de "tidy" para limpiar el resultado final.
- Inferencia en CPU en pocos segundos para cuatro dibujos.
- No dispone de tool calling, function calling, soporte de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de iconografía y bocetos para interfaces: el modelo produce trazos vectoriales limpios que pueden renderizarse como SVG a cualquier tamaño, útil para prototipado rápido de iconos o ilustraciones simples en aplicaciones.
- Animación de trazo (stroke reveal): al conservar el orden de los trazos, es posible animar el dibujo como si se estuviera dibujando a mano, algo que los modelos de difusión no ofrecen de forma nativa.
- Herramientas educativas de dibujo: el modelo puede servir para mostrar cómo esbozar objetos sencillos paso a paso, con una secuencia de puntos ordenada y reproducible.
- Generación de datos sintéticos para entrenamiento: los sketches vectoriales etiquetados por palabra pueden usarse como datos de aumento para tareas de reconocimiento de bocetos o de clasificación de trazos.
- Prototipado creativo en aplicaciones de diseño: con inferencia en CPU y un modelo de 35,5 M de parámetros, puede integrarse en herramientas de escritorio o web ligeras para generar ideas visuales rápidas.
- Exploración de generalización semántica: investigadores pueden usar el modelo para estudiar cómo un codificador CLIP congelado transfiere significado a un dominio de salida totalmente distinto (trazos en lugar de píxeles).
- Filtrado y selección automática de dibujos: el modo `--best-of` con CLIP permite construir pipelines que generan N candidatos y eligen el más reconocible, útil para generación aumentada en entornos con requisitos de calidad mínimos.

## Benchmarks y rendimiento

Evaluación sobre 192 palabras retenidas, 10 dibujos por palabra, con reconocimiento juzgado por CLIP ViT-L/14 (OpenAI) entre 1.854 palabras:

| Modelo | Clean | Broken lines | Never-seen top-1 / top-5 | Trained top-5 |
|---|---|---|---|---|
| Sketra-1 | 77 % | 17 % | 15 % / 35 % | 47 % |
| Sketra-1, best of 4 | 78 % | 15 % | 20 % / 39 % | 51 % |

El autor señala que el modelo no alcanza los objetivos fijados (90 % clean y 56 % top-5). Para 77 de las 192 palabras retenidas, ninguno de los diez dibujos fue nombrado en el top-5. Los alimentos, materiales y objetos pequeños que se distinguen por detalles obtienen los peores resultados; los objetos con contorno distintivo obtienen los mejores. Estas métricas son juicios automáticos de CLIP, no un estudio con personas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan aproximadamente 0,1 GB (35,5 M de parámetros en safetensors), más unos 600 MB del codificador OpenCLIP ViT-B/32 que se descarga en la primera ejecución.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo está diseñado para funcionar en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: el repositorio incluye código de inferencia propio (`python -m sketra.draw ...` y la clase `Artist` de `sketra.draw`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor indica que cuatro dibujos tardan "unos pocos segundos en CPU"; no se publican cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Sketra-1 pertenece a una categoría poco poblada (generación de sketches vectoriales condicionada por texto) y la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sketra-1 | 35,5 M (+ CLIP ViT-B/32 congelado) | 384 tokens | 77 % clean; 15 %/35 % top-1/top-5 en palabras nunca vistas | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El reconocimiento es la principal carencia: para 77 de las 192 palabras retenidas, ninguno de los diez dibujos apareció en el top-5 de CLIP. Alimentos, materiales y objetos pequeños con detalles distintivos fallan más; los objetos con contorno característico funcionan mejor.
- Está diseñado para palabras, incluyendo nombres compuestos como "hot air balloon". No se han probado frases más largas; el codificador de texto las interpreta casi como una bolsa de palabras, por lo que detalles como "wearing a hat" suelen perderse.
- Dibuja de forma fiable en un único estilo de línea limpia; no se documenta variabilidad estilística.
- Gran parte de su trazo se aprendió de dibujos generados por modelos de imagen, por lo que los sesgos de esos modelos pueden transferirse a sus sketches.
- No tiene filtro de contenido: dibuja lo que se le pida, en líneas simples.
- Los datos de entrenamiento provienen de conjuntos con licencias propias (Quick, Draw! es CC BY 4.0) y de modelos de generación de imágenes; conviene verificar que el uso previsto sea compatible con esas licencias.
- Los datos y el código de entrenamiento no están publicados, lo que limita la reproducibilidad.
- Las métricas de rendimiento son juicios automáticos de CLIP ViT-L/14, no evaluaciones humanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvp2112/sketra-1
- Página del proyecto, resultados y demo en vivo: https://sketra.luvvv.me
- Cita (BibTeX): Patel, L. (2026). "Introducing Sketra-1". https://sketra.luvvv.me
