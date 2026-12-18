# maxexcloo/minimax-h3-image-radiance

## Resumen

MiniMax-H3-Image (8-bit) for Radiance es una conversión cuantizada a 8 bits del modelo de generación y edición de imágenes MiniMax-H3-Image de MiniMaxAI, empaquetada en el contenedor `.rad` que utiliza la librería Radiance para servir el endpoint `/v1/images/*`. La conversión la ha realizado el usuario maxexcloo con la herramienta `rad-convert` (Radiance 2.9.0) a partir de la receta `data/recipes/minimax-h3-image-i8.recipe` publicada en la release de Diffusers, y dos ejecuciones de la conversión produjeron ficheros idénticos byte a byte.

El interés de esta ficha radica en que permite ejecutar el modelo original en un formato optimizado para el runtime Radiance con pesos de 8 bits, reduciendo el tamaño del repositorio a 62,2 GB (62 162 506 752 bytes para el fichero `minimax-h3-image-i8.rad`). Se trata de una versión modificada del modelo base: los pesos están cuantizados, por lo que la fidelidad respecto al original no es exacta. La licencia es la MiniMax-H3-Image Community License Agreement, que impone restricciones territoriales, de uso comercial y de entrenamiento de terceros.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados en la documentación proporcionada; esta ficha refleja únicamente los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión text-to-image; detalles internos no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 8 bits (cuantización i8 aplicada mediante la receta `minimax-h3-image-i8.recipe`) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (license: other) |
| Formato de pesos | contenedor `.rad` (Radiance); fichero `minimax-h3-image-i8.rad` de 62 162 506 752 bytes, SHA-256 `cb5291d0e1dad183c8c21185f6be03bb77e540251fd504a7142941761147cfde` |
| Modelo base | MiniMaxAI/MiniMax-H3-Image |
| Libreria | radiance (Radiance 2.9.0 para la conversión) |
| Tamano del repositorio | 62,2 GB |
| Pipeline | text-to-image (con capacidades de edición de imagen según los tags) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base MiniMax-H3-Image ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Los metadatos indican que se trata de un modelo de difusión para generación de imágenes a partir de texto (pipeline `text-to-image`) con capacidades adicionales de edición de imagen, según los tags `text-to-image` e `image-editing`.

La innovación técnica documentada en esta ficha es la conversión a 8 bits realizada con `rad-convert` (Radiance 2.9.0) usando la receta `data/recipes/minimax-h3-image-i8.recipe` procedente de la release de Diffusers. La conversión se verificó ejecutándola dos veces y comprobando que los ficheros resultantes eran idénticos byte a byte, lo que aporta reproducibilidad. El resultado es un contenedor `.rad` pensado para servir peticiones en el endpoint `/v1/images/*` de Radiance. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de pensamiento.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline declarado.
- Edición de imágenes, según el tag `image-editing` de la model card.
- Servicio de inferencia a través del endpoint `/v1/images/*` de Radiance.
- Ejecución en formato cuantizado a 8 bits para reducir el tamaño de los pesos respecto al modelo original.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta soporte multilingüe ni de idiomas concretos.

## Casos de uso

- Generación de ilustraciones y recursos gráficos para prototipos: el modelo puede producir imágenes a partir de descripciones textuales mediante el pipeline text-to-image, útil para maquetas de producto o material de marketing preliminar.
- Edición de imágenes existentes: gracias al tag `image-editing`, puede emplearse para retoques o modificaciones guiadas por texto en flujos de diseño, siempre que el uso cumpla con la licencia.
- Servicio interno de generación de imágenes vía API: al empaquetarse como contenedor `.rad` para el endpoint `/v1/images/*` de Radiance, encaja en despliegues que ya utilicen ese runtime y quieran ofrecer generación de imágenes sin integrar Diffusers.
- Evaluación de cuantización a 8 bits: investigadores pueden comparar la calidad de las salidas de esta versión i8 frente al modelo original MiniMax-H3-Image para medir la pérdida de fidelidad introducida por la cuantización.
- Reproducción de pipelines: la conversión es reproducible byte a byte con la receta publicada, lo que permite auditar el proceso de cuantización en entornos de investigación.
- Generación de material visual para entornos controlados: en aplicaciones donde la licencia comunitaria lo permita (dentro del territorio aplicable y con las salvaguardas exigidas), puede integrarse en herramientas creativas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 62 162 506 752 bytes (aproximadamente 57,9 GiB), por lo que se requiere al menos esa cantidad de memoria para cargar los pesos completos en GPU, más el overhead de activaciones y del runtime.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del fichero, GPUs con 80 GB de VRAM (A100 80GB, H100) son las candidatas razonables, aunque no se confirma en la documentación.
- Cabe en GPU de consumo: no consta; el tamaño de 62,2 GB excede la VRAM de las GPU de consumo habituales (RTX 4090 con 24 GB), por lo que no cabría en una sola unidad sin técnicas adicionales no documentadas.
- Opciones de despliegue: runtime Radiance (versión 2.9.0 para la conversión), sirviendo el endpoint `/v1/images/*`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que además no aplican a modelos de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base o de alternativas en la información proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maxexcloo/minimax-h3-image-radiance (esta versión, 8 bits) | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License Agreement | Hugging Face, contenedor `.rad` |
| MiniMaxAI/MiniMax-H3-Image (original) | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License Agreement | Hugging Face |
| MiniMaxAI/MiniMax-H3-Image-PE (T2I PE) | no disponible | no disponible | no disponible | MiniMax-H3-Image Community License Agreement | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo text-to-image, son aplicables los riesgos habituales de sesgo en datos de entrenamiento no detallados.
- Riesgo de alucinación: no se cuantifica; en generación de imágenes el equivalente es la producción de contenido visual no fiel al prompt, no evaluado en la documentación.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni límites de longitud de prompt.
- Restricciones de licencia: la MiniMax-H3-Image Community License Agreement impone límites territoriales (uso fuera del "Applicable Territory" no autorizado), exige salvaguardas técnicas y organizativas a quien ofrezca productos o servicios basados en el modelo, prohíbe usar el modelo o sus salidas para mejorar otros modelos de IA distintos de MiniMax-H3-Image o sus derivados, y exige autorización escrita adicional mediante formulario para ciertos usos. La conversión no concede derechos adicionales respecto al original.
- Política de uso aceptable: la Exhibit A prohíbe, entre otros, usos ilegales, daño a menores, desinformación, manipulación de elecciones, reseñas falsas, difamación y generación de malware.
- Caveat de cuantización: al ser una versión modificada con pesos a 8 bits, la calidad de las salidas puede diferir del modelo original; no se han publicado métricas de esa degradación.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validación por parte de terceros.
- Dependencia de runtime: el formato `.rad` está ligado a Radiance; no se documenta compatibilidad con otros runtimes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/minimax-h3-image-radiance
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Modelo T2I PE: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Formulario de autorización de licencia: https://platform.minimax.io/console/license
- Radiance (repositorio): https://codeberg.org/StillDeadcode/radiance
