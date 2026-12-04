# changh95/Nemotron-3.5-Parse

## Resumen

Nemotron-3.5-Parse es un modelo de visión-lenguaje especializado en el análisis y parseo de documentos a partir de imágenes de página. Desarrollado originalmente por NVIDIA, esta ficha corresponde a un port de terceros publicado por el usuario changh95 para hardware Tenstorrent p150, con pesos sin modificar descargados del repositorio oficial de NVIDIA. El modelo resuelve el problema de convertir una imagen de página (PDF renderizado, escaneo, diapositiva, formulario o informe) en texto estructurado en orden de lectura, con clases semánticas (título, encabezado, texto, elemento de lista, tabla, gráfico, imagen, pie, fórmula, cabecera/pie de página, nota al pie) y cajas delimitadoras, además de tablas en LaTeX, datos de gráficos como tablas y la página completa en Markdown.

El modelo tiene 0,63 mil millones de parámetros y combina un codificador visual C-RADIOv4-SO400M (27 bloques ViT sobre parches de 16 x 16 píxeles, con un máximo de 2048 x 1664 píxeles = 13.312 parches) con un cuello que fusiona 4 parches en un token (hasta 3.329 tokens visuales) y un decodificador mBART de 10 capas que lee los tokens visuales como prefijo causal y genera el parseo token a token. Incluye una cabeza de predicción multi-token (MTP) entrenada de un token que redacta el siguiente token.

Su relevancia actual radica en que ofrece parseo documental de alta calidad en un solo dispositivo Tenstorrent p150, con decodificación greedy exacta (la especulación MTP solo se conserva cuando coincide con la elección greedy), lo que permite pipelines de extracción de datos, curación de datasets y procesamiento offline sin depender de GPUs de gran tamaño. El paquete expone el servidor HTTP nativo del modelo en el puerto 20000, no una API de chat compatible con OpenAI (aunque incluye una ruta `/v1/chat/completions` compatible para los helpers `DocumentParser` de NVIDIA).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador visual C-RADIOv4-SO400M (ViT, 27 bloques) + cuello de fusión 4:1 + decodificador mBART de 10 capas con cabeza MTP |
| Parámetros totales | 0,63 mil millones (630 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 3.329 tokens visuales de prefijo (máximo 13.312 parches visuales); longitud de texto de salida no disponible |
| Tipos de cuantización | decodificador en bfp8, cabeza en bf16 (en el port Tenstorrent); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | checkpoint de 2,4 GB (safetensors presumiblemente, no confirmado); flujos de pesos del decodificador empaquetados de 0,6 GB; kernels compilados de 2,4 GB |
| Hardware objetivo | Tenstorrent p150 (malla P150) |
| Pipeline | image-to-text |
| Tamaño del repo | 0,9 GB |
| Revisión de pesos | `ea2e1fe486bea3e7d0d505df9bafa4ad562407a0` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline visión-lenguaje de dos etapas. El codificador visual C-RADIOv4-SO400M procesa la página a su relación de aspecto nativa (máximo 2048 x 1664 píxeles) mediante 27 bloques ViT sobre parches de 16 x 16 píxeles, generando hasta 13.312 parches. Un cuello de fusión agrupa 4 parches en un único token visual, reduciendo la secuencia a un máximo de 3.329 tokens. El decodificador mBART de 10 capas consume estos tokens visuales como prefijo causal y genera el parseo token a token, con una cabeza MTP entrenada de un token que redacta el siguiente token para decodificación especulativa.

En el port para Tenstorrent p150, el codificador visual y el prefill se ejecutan como grafos tt-nn trazados (uno por cada bucket de tamaño de página), mientras que el decodificador escribe tokens mediante un megakernel (un lanzamiento por token, con pesos bfp8, cabeza bf16, decodificación greedy en dispositivo, muestreo, penalización de repetición y regla de parada). Para peticiones greedy, cada lanzamiento verifica el borrador MTP y solo lo conserva cuando coincide con la elección greedy, garantizando la misma salida que la decodificación greedy simple. La decodificación de imagen, el redimensionado y el post-procesado se ejecutan en la CPU del host. No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; la model card remite a la tarjeta del modelo original de NVIDIA para los detalles de entrenamiento.

## Capacidades

- Parseo de documentos: devuelve el texto de la página en orden de lectura como bloques con clase semántica (título, encabezado de sección, texto, elemento de lista, tabla, gráfico, imagen, pie, fórmula, cabecera/pie de página, nota al pie) y caja delimitadora.
- Conversión de tablas: extrae tablas como LaTeX (convertido en este port a HTML, Markdown, CSV o JSON).
- Extracción de datos de gráficos: convierte los datos de gráficos en tablas.
- Salida de página completa en Markdown.
- Tres tareas de petición: `parse` (cajas, clases y texto Markdown), `detect` (solo cajas y clases de layout) y `text` (texto plano sin cajas).
- Post-procesado oficial: Markdown, bloques con cajas en píxeles, formatos de tabla y doble/triple pasada que re-parsea recortes de tablas y gráficos.
- Servidor HTTP nativo con rutas `/parse` (alias `/ocr`), `/v1/chat/completions` compatible con OpenAI, `/health`, `/info` y `/v1/models`.
- Soporte de streaming SSE del resultado según se decodifica.
- Muestreo, penalización de repetición y regla de parada en dispositivo.
- Soporte de formatos de imagen PNG, JPEG, WebP, BMP, TIFF y GIF (primer fotograma).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo thinking, visión o audio adicionales: no disponible.

## Casos de uso

- Digitalización de PDFs y escaneos: el modelo recibe cada página renderizada (por ejemplo, a 150 dpi) y devuelve el texto en orden de lectura con clases y cajas, adecuado para pipelines de OCR estructurado en archivística y gestión documental.
- Extracción de tablas a formatos estructurados: mediante la tarea `parse` y el post-procesado de tablas, convierte tablas de informes y formularios en HTML, Markdown, CSV o JSON para su carga en bases de datos o hojas de cálculo.
- Curación de datasets: al procesar lotes de páginas una a una en un solo p150, permite generar corpus estructurados (texto, layout, tablas) para entrenamiento de otros modelos sin depender de GPUs.
- Pipelines de recuperación (RAG): el Markdown de página completa con orden de lectura y bloques semánticos sirve como base para fragmentar documentos y alimentar índices de búsqueda y sistemas de preguntas y respuestas sobre documentación técnica.
- Procesamiento de diapositivas y presentaciones: la detección de layout (`task=detect`) identifica títulos, gráficos e imágenes, útil para convertir presentaciones en resúmenes estructurados o para inventariar su contenido.
- Análisis de gráficos en informes: la doble/triple pasada re-parsea recortes de gráficos y devuelve sus datos como tablas, lo que permite extraer series numéricas de figuras en informes financieros o científicos.
- Procesamiento offline en el borde: al ejecutarse en un único dispositivo Tenstorrent p150 con unos 10 GB de disco, encaja en entornos con requisitos de privacidad o sin conectividad, como digitalización in situ de documentos sensibles.
- Integración en aplicaciones existentes: la ruta `/v1/chat/completions` compatible con OpenAI permite que los helpers `DocumentParser` de NVIDIA llamen al servidor sin reescribir la lógica de cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (malla P150); no se ejecuta en GPU convencional según esta ficha.
- Disco: aproximadamente 10 GB libres (checkpoint de 2,4 GB, imagen de contenedor de 4,2 GB y cachés de tt-model de unos 3 GB: 2,4 GB de kernels compilados y 0,6 GB de flujos de pesos del decodificador empaquetados).
- VRAM: no aplica (el modelo se ejecuta en el acelerador Tenstorrent, no en GPU); memoria del dispositivo no disponible.
- GPU recomendadas: no disponible para este port; el modelo original de NVIDIA puede tener otros requisitos, no especificados aquí.
- ¿Cabe en GPU de consumo? No disponible para este port; el despliegue descrito es exclusivamente en p150.
- Opciones de despliegue: `tt serve changh95/Nemotron-3.5-Parse` (Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve changh95/Nemotron-3.5-Parse`; requiere Docker. El servidor HTTP nativo escucha en el puerto 20000 (o el siguiente libre).
- Perfiles de servicio: `default` (megakernel del decodificador con especulación MTP exacta para peticiones greedy y muestreo en dispositivo) y `ttnn` (pasos de decodificación tt-nn con muestreo en host, más lento).
- Latencia y throughput: no disponibles; la primera puesta en marcha compila kernels para el dispositivo, lo que tarda varios minutos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el modelo original `nvidia/Nemotron-3.5-Parse` comparte arquitectura y pesos con este port (los pesos son idénticos, revisión `ea2e1fe4`), diferenciándose únicamente en el backend de ejecución (Tenstorrent p150 frente a la implementación original de NVIDIA). Otras alternativas de parseo documental no se detallan en la información disponible.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por NVIDIA; para detalles de entrenamiento debe consultarse la tarjeta del modelo original.
- Procesa una sola imagen de página por petición; las páginas de PDF deben renderizarse a imagen previamente (el ejemplo de la model card usa 150 dpi).
- Resolución máxima de entrada de 2048 x 1664 píxeles (13.312 parches); páginas mayores deben redimensionarse, lo que puede degradar la legibilidad de texto pequeño.
- El servidor expone la API nativa del modelo, no una API de chat compatible con OpenAI completa; la ruta `/v1/chat/completions` devuelve la salida cruda con tokens de clase y coordenadas (equivalente a `skip_special_tokens: false` en vLLM).
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; las condiciones concretas de explotación comercial no se detallan en la información disponible.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en documentos en castellano.
- Riesgo de alucinación en la transcripción de texto, tablas y datos de gráficos no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- El perfil `ttnn` es más lento que el `default`; la primera ejecución requiere compilación de kernels de varios minutos.
- El despliegue está atado al hardware Tenstorrent p150; no se describe soporte para GPU, CPU u otros aceleradores en esta ficha.

## Enlaces

- Repositorio Hugging Face del port: https://huggingface.co/changh95/Nemotron-3.5-Parse
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Revisión de pesos original: https://huggingface.co/nvidia/Nemotron-3.5-Parse/tree/ea2e1fe486bea3e7d0d505df9bafa4ad562407a0
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Muestra de ejemplo (tabla): https://huggingface.co/changh95/Nemotron-3.5-Parse/resolve/main/code/tt_nemoparse/samples/table/sample.png
