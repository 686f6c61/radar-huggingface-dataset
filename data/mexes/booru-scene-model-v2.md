# Mexes/booru-scene-model-v2

## Resumen

Booru Scene Model v2 es un modelo transformer pequeño (6,4 millones de parámetros) desarrollado por el usuario Mexes que genera la parte "de escena" de un prompt de etiquetas al estilo Danbooru: ropa, objetos, lugar, iluminación, pose, expresión y encuadre. A partir de unas pocas condiciones (clasificación de contenido, personaje, serie, etiquetas fijas), dibuja etiquetas de una o dos en una hasta completar la escena. Está pensado para integrarse en aplicaciones de generación de prompts para modelos texto-a-imagen, no para describir personajes: pelo, ojos y otros rasgos identificativos quedan fuera de su vocabulario a propósito.

El modelo se distribuye en formato ONNX (int8 de 6,7 MB y float32 de 30,3 MB) y está diseñado para ejecutarse en el navegador mediante onnxruntime-web en un web worker, lo que lo hace adecuado para aplicaciones cliente sin backend. Su vocabulario cubre 4.421 etiquetas más un token END, con 6.964 tokens de personaje y 1.206 de serie. La licencia es CC-BY-4.0 y el idioma declarado es inglés. Es relevante ahora porque demuestra que la generación estructurada de prompts puede resolverse con modelos de pocos megabytes ejecutables localmente, sin depender de APIs de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm de 6 capas, ancho 256, 4 cabezas de atención, FFN de 1.024 |
| Parametros totales | 6,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada como conjunto de tokens sin embeddings posicionales) |
| Tipos de cuantizacion | int8 con una escala por fila en la tabla de etiquetas; float32 de referencia |
| Idiomas soportados | en |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (opset 20); int8 de 6,7 MB y float32 de 30,3 MB |

## Arquitectura y entrenamiento

El modelo es un transformer pre-norm de seis capas con anchura 256, cuatro cabezas de atención y una capa feed-forward de 1.024. No utiliza embeddings posicionales: cada pasada construye una secuencia de identificadores de token compuesta por un token `SUMMARY`, los tokens de condición y las etiquetas ya elegidas, y el modelo lee la secuencia como un conjunto, de modo que el orden de las etiquetas no importa. La última capa solo calcula la posición `SUMMARY`; su salida pasa por una capa de normalización final y se multiplica por la tabla de embeddings de etiquetas (con pesos atados) más un sesgo, produciendo un logit por cada una de las 4.421 etiquetas más uno para END (id 4421).

Las condiciones de entrada son: clasificación de contenido (4 valores: general, sensitive, questionable, explicit), nivel de detalle (4 niveles derivados de cuartiles del número de etiquetas descriptivas por publicación), etiquetas de personas (19 etiquetas como `1girl`, `solo`, `2boys`, `no_humans`), rasgos corporales (`futanari`, `furry`, `tail`, `animal_ears`, `horns`, `wings`), personaje (6.964 personajes más "otro personaje" y "sin personaje") y serie (1.206 series más "otra serie" y "sin serie", con `original` entre ellas). Los tokens de personaje y serie usan vectores de 64 dimensiones proyectados al ancho del modelo; sin esa proyección, 8.000 tokens adicionales habrían añadido aproximadamente un cuarto del tamaño del modelo.

El muestreo no forma parte del archivo ONNX: tanto `generate_scene.py` como el sampler de la aplicación web implementan las mismas reglas. Las etiquetas ya presentes, las que implican y los otros colores de una prenda que ya tiene color no pueden volver a sortearse; además, cada logit se reduce en `alpha × ln(frequency)` para penalizar etiquetas poco frecuentes. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de etiquetas de escena al estilo Danbooru: ropa y accesorios (incluidos los del pelo), objetos en mano y atrezo, lugar, iluminación y fondo, acción, postura y expresión, encuadre de cámara y estado visible del cuerpo.
- Condicionamiento por clasificación de contenido (`g`, `s`, `q`, `e`), nivel de detalle (0 a 3), etiquetas de personas, rasgos corporales, personaje y serie.
- Generación determinista con semilla: la misma semilla y las mismas condiciones producen la misma escena.
- Soporte de etiquetas fijas obligatorias (`--fixed`) que la escena debe contener.
- Reordenación de etiquetas según implicaciones: una etiqueta fija que otra más específica implica se desplaza a las etiquetas implicadas al final, como en una publicación de Danbooru.
- Ejecución en navegador mediante onnxruntime-web (WASM) y en CPU mediante onnxruntime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; el idioma declarado es inglés.

## Casos de uso

- Generación de prompts para modelos texto-a-imagen: el modelo produce la parte de escena del prompt a partir de condiciones de personaje y serie, y la aplicación añade los rasgos identificativos del personaje desde un pack, lo que evita mezclar rasgos de personaje con la escena.
- Aplicaciones web sin backend: el archivo int8 de 6,7 MB se carga en un web worker con onnxruntime-web, de modo que la generación de escenas ocurre íntegramente en el navegador del usuario sin enviar datos a un servidor.
- Exploración creativa con semilla reproducible: fijando una semilla y unas condiciones se obtiene siempre la misma escena, lo que permite versionar y reproducir prompts en experimentos de generación de imágenes.
- Generación con restricciones: mediante `--fixed` se pueden imponer etiquetas obligatorias (por ejemplo, `kimono`) y el modelo completa la escena respetando las implicaciones y exclusiones de color.
- Clasificación y filtrado por contenido: la condición de clasificación (`g`, `s`, `q`, `e`) permite generar escenas adaptadas a un nivel de contenido concreto, útil en aplicaciones que deben controlar la adecuación de los prompts.
- Prototipado de herramientas de prompt engineering: el ejemplo en Python (`generate_scene.py`) permite cargar el modelo y el vocabulario y generar escenas por lotes para evaluar combinaciones de condiciones.
- Integración en galerías de prompts: el modelo v2 es el que carga el interruptor "Invented scenes" del modo Pack de booru-prompt-gallery, por lo que sirve como componente de una aplicación existente de galería de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 6,4 M de parámetros y el archivo int8 ocupa 6,7 MB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU con onnxruntime y en navegador con onnxruntime-web (WASM), sin necesidad de GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU; no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime (CPU) y onnxruntime-web (WASM); el repositorio incluye `generate_scene.py` como ejemplo en Python.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no describe personas: pelo, ojos y otros rasgos identificativos de personaje quedan fuera de su vocabulario a propósito, por lo que no debe usarse para generar descripciones de personajes.
- Está etiquetado como `not-for-all-audiences` y admite la clasificación de contenido explícito (`e`), lo que exige controles de contenido en aplicaciones de producción.
- El idioma declarado es únicamente inglés; no hay soporte multilingüe.
- El muestreo no está incluido en el archivo ONNX: es necesario implementar las reglas de exclusión de etiquetas implicadas, colores alternativos y penalización por frecuencia (`alpha × ln(frequency)`) para reproducir el comportamiento esperado.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación, número de tokens de entrenamiento ni composición del dataset.
- La licencia CC-BY-4.0 permite uso comercial con atribución; deben respetarse las condiciones de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mexes/booru-scene-model-v2
- Demo Space: https://huggingface.co/spaces/Mexes/booru-scene-model-demo
- Repositorio booru-prompt-gallery: https://github.com/Mexes-GM/booru-prompt-gallery
- Sampler de la aplicación web: https://github.com/Mexes-GM/booru-prompt-gallery/blob/main/lib/scene-model/sampler.ts
