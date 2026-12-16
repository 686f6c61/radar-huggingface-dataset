# codeyang123/WorldExpand

## Resumen

WorldExpand es un adaptador LoRA (junto con un codificador de máscaras y un proyector de máscaras) entrenado sobre el modelo base Qwen/Qwen-Image-Edit-2509 para generar panoramas de forma conjunta y dispersa, orientado a la expansión de mundos 3D. Lo desarrolla un equipo mixto de la Beijing Jiaotong University y Tencent Hunyuan, y se publica en Hugging Face bajo el identificador `codeyang123/WorldExpand` con licencia Apache 2.0.

El problema que resuelve es la expansión de una imagen o escena existente hacia un panorama de mayor campo de visión manteniendo coherencia geométrica y visual, algo relevante para pipelines de reconstrucción 3D, generación de entornos y aumento de datos. La propuesta técnica es una generación conjunta y dispersa (sparse joint panorama generation), con dos variantes de atención: una mixta local y global (`default/`) y una global en todas las capas (`full-attention/`).

Es relevante ahora porque se apoya en un modelo de edición de imagen reciente de Qwen y porque la expansión panorámica coherente es un cuello de botella en la generación de mundos 3D y en la creación de escenas ampliables. El repositorio ocupa 1,3 GB y no incluye el modelo base, que debe descargarse aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen-Image-Edit-2509, con codificador de máscaras y proyector de máscaras; dos variantes de atención (mixta local/global y global en todas las capas) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA, codificador de máscaras y proyector de máscaras) |

## Arquitectura y entrenamiento

WorldExpand no es un modelo completo, sino un conjunto de pesos adaptadores que se montan sobre Qwen/Qwen-Image-Edit-2509. El repositorio contiene dos directorios con pesos: `default/`, que usa atención mixta local y global, y `full-attention/`, que aplica atención global en todas las capas. Cada directorio incluye el adaptador LoRA, un codificador de máscaras, un proyector de máscaras y metadatos de inferencia. La generación es "joint" y "sparse": se generan de forma conjunta las regiones del panorama y se usan máscaras para controlar qué zonas se expanden, lo que evita recomputar toda la escena.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se detalla si el entrenamiento del adaptador incluyó datos sintéticos o reconstruidos. La innovación destacable es la combinación de generación panorámica conjunta con control por máscaras dispersas y la doble configuración de atención, que permite elegir entre un compromiso local/global o una atención global completa.

## Capacidades

- Generación y expansión de panoramas de forma conjunta a partir de una imagen o escena de entrada.
- Control espacial mediante máscaras: el codificador y el proyector de máscaras permiten delimitar las regiones a expandir.
- Edición de imagen heredada del modelo base Qwen/Qwen-Image-Edit-2509.
- Dos modos de atención seleccionables: mixta local/global (`default/`) y global en todas las capas (`full-attention/`).
- Orientado a expansión de mundos 3D y reconstrucción de escenas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni de texto; el foco es la generación de imagen.

## Casos de uso

- Expansión de panoramas para realidad virtual: a partir de una imagen equirectangular o de una vista parcial, el modelo genera las regiones faltantes de forma coherente, lo que permite construir entornos 360 grados utilizables en visores de VR.
- Generación de entornos para videojuegos: se parte de una captura de una escena y se expande el campo de visión para obtener fondos y skyboxes coherentes con la geometría existente.
- Aumento de datos para reconstrucción 3D: se generan vistas panorámicas adicionales de una escena para alimentar pipelines de fotogrametría o de reconstrucción neuronal, aprovechando el control por máscaras para respetar la parte ya observada.
- Creación de escenas para robótica y simulación: se amplían capturas de entornos reales para construir mapas visuales más completos que sirvan de base a simuladores.
- Edición y ampliación de imágenes de producto o arquitectura: se extiende el encuadre de una imagen manteniendo la coherencia de la escena, útil para material de marketing o visualización arquitectónica.
- Investigación en generación de mundos: el repositorio sirve como punto de partida para experimentar con atención local/global y generación dispersa, comparando las dos variantes publicadas.
- Prototipado de pipelines de imagen a panorama: al ser un LoRA sobre un modelo base de edición, se integra en flujos existentes de Qwen-Image-Edit sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Qwen/Qwen-Image-Edit-2509, que debe descargarse aparte, y del modo de atención elegido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la información disponible; el repositorio indica seguir la guía de instalación del código de WorldExpand para obtener el modelo base fijado y ejecutar la inferencia o la reconstrucción.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar WorldExpand con alternativas concretas en parámetros, contexto, rendimiento o licencia. Como referencia estructural, se trata de un adaptador LoRA sobre Qwen/Qwen-Image-Edit-2509, por lo que su comparación natural sería con otros adaptadores de expansión panorámica sobre el mismo modelo base, de los que no se aportan datos.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el modelo base Qwen/Qwen-Image-Edit-2509 y seguir la guía de instalación del repositorio de código.
- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinación visual en las regiones expandidas: al generar contenido no observado, puede inventar geometría o detalles incoherentes con la escena original.
- No se especifican limitaciones de contexto, resolución máxima ni idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen-Image-Edit-2509 tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- No se han publicado benchmarks, por lo que no hay garantías cuantitativas de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/codeyang123/WorldExpand
- Código e instalación: https://github.com/YuyangYin/WorldExpand
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
