# chibifire/moge3

## Resumen

MoGe-3 ViT-L es un modelo de estimación de geometría monocular que, a partir de una única imagen RGB, predice un mapa de puntos métrico, mapa de profundidad, normales de superficie, una máscara de validez y los parámetros intrínsecos de la cámara. Está desarrollado por el equipo de investigación de Microsoft (repositorio `microsoft/MoGe`) y el modelo card de esta ficha corresponde a una copia no oficial de los pesos publicados por los autores el 18 de agosto de 2026, subida por el usuario `chibifire` con el identificador `chibifire/moge3`.

El modelo emplea un backbone ViT-L (Vision Transformer Large) con aproximadamente 1.480 millones de parámetros en pesos (fichero `model.pt` de 1.481.333.394 bytes), por lo que se sitúa en la gama de modelos de visión de gran tamaño. La innovación principal descrita en el paper es un mecanismo de refinamiento volumétrico disperso auto-guiado (*self-guided sparse volumetric refinement*) orientado a mejorar el detalle fino en la reconstrucción geométrica. Es relevante porque aborda una tarea clave para pipelines de 3D, robótica, realidad aumentada y generación de latentes 3D a partir de imágenes, y lo hace con licencia MIT, lo que facilita su integración en productos comerciales.

La información disponible no detalla la longitud de contexto (el modelo opera sobre imágenes, no sobre secuencias de texto), los idiomas soportados ni datos de entrenamiento o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Large (ViT-L) con refinamiento volumetrico disperso auto-guiado |
| Parametros totales | 1.481 millones (aprox., segun tamano de `model.pt` de 1.481.333.394 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision sobre imagen unica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

MoGe-3 ViT-L se basa en un backbone Vision Transformer de escala Large (ViT-L) que procesa una imagen de entrada y produce de forma conjunta varios mapas geometrically consistentes: mapa de puntos métrico (point map), profundidad, normales de superficie, máscara de validez e intrínsecos de cámara. La contribución técnica destacada en el paper es el refinamiento volumétrico disperso auto-guiado, que permite recuperar detalle fino en la geometría estimada sin necesidad de múltiples vistas ni de información de profundidad adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras técnicas de alineación. Tampoco se detallan estrategias de decodificación especulativa ni mecanismos de atención lineal. El modelo se distribuye como un único fichero `model.pt` sin cambios respecto al original de `Ruicheng/moge-3-vitl` (commit `a96e58bad16a94c9a3c193a5d4cd75b4b6906c94`, SHA-256 `9b41b7b9f65ad80aab7ad686f5e9cc0d1fd33f1964022618dfbcd52fc1fb7925`).

## Capacidades

- Estimación de mapa de puntos métrico (point map) a partir de una sola imagen RGB.
- Predicción de mapa de profundidad (depth estimation) con escala métrica.
- Estimación de normales de superficie.
- Generación de máscara de validez para indicar regiones fiables.
- Predicción de parámetros intrínsecos de cámara (intrinsics).
- Uso como componente en pipelines de conversión de imágenes a latentes 3D, según indica la model card.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general o multilingüismo.

## Casos de uso

- Reconstrucción 3D a partir de una foto: el modelo produce un mapa de puntos métrico y normales que pueden alimentar un pipeline de mallado o de generación de mallas a partir de una única imagen, útil en escaneo de objetos y escenas.
- Realidad aumentada en móvil: la estimación de profundidad métrica y de intrínsecos permite colocar objetos virtuales de forma físicamente coherente sobre la imagen de la cámara sin sensores de profundidad dedicados.
- Robótica y navegación: la predicción de profundidad y point map métrico sirve como entrada para planificación de trayectorias y evitación de obstáculos en robots con una sola cámara monocular.
- Generación de latentes 3D para modelos generativos: tal como indica la model card, el modelo se mantiene para investigación en la conversión de imágenes a latentes 3D, sirviendo como extractor de geometría previo a modelos de difusión 3D.
- Efectos de post-procesado en fotografía y vídeo: el mapa de profundidad y las normales permiten aplicar desenfoque de fondo sintético, reiluminación o cambios de punto de vista en post-producción.
- Digitalización de patrimonio o producto: con una sola imagen de un objeto se obtiene geometría métrica utilizable para visores 3D, catálogos interactivos o impresión 3D preliminar.
- Análisis de escenas en inspección industrial: la máscara de validez y las normales permiten detectar superficies y orientaciones en imágenes de cámaras fijas para control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.481 millones de parámetros en precisión FP32 se requieren aproximadamente 6 GB solo para pesos; en FP16/BF16 alrededor de 3 GB; en cuantizaciones de 8 bits o 4 bits no documentadas por el autor, el requisito sería menor, pero no hay datos oficiales.
- GPU recomendadas: para FP16 caben en RTX 4090 (24 GB), A100 (40/80 GB) y H100; para FP32 se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 y en GPUs con 8 GB o más en FP16, aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: el modelo se carga con `MoGeModel.from_pretrained("chibifire/moge3")` desde el paquete `moge` (repositorio `microsoft/MoGe`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoGe-3 ViT-L (esta ficha) | ~1.481 M | No aplica (imagen) | MIT | Hugging Face (`chibifire/moge3`) |
| MoGe-3 (upstream, `Ruicheng/moge-3-vitl`) | ~1.481 M | No aplica (imagen) | MIT | Hugging Face |
| Otros modelos de depth estimation monocular | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la documentación proporcionada para comparar con alternativas concretas como Depth Anything, MiDaS o Metric3D. La única comparación directa posible es con el repositorio upstream `Ruicheng/moge-3-vitl`, del que esta ficha es una copia sin modificar de los pesos.

## Limitaciones y advertencias

- Copia no oficial: el modelo es una réplica subida por un tercero (`chibifire`) de los pesos originales de `Ruicheng/moge-3-vitl`; para producción se recomienda usar el repositorio oficial o verificar el SHA-256 indicado.
- Modelo de visión: no procesa texto ni mantiene conversaciones; no debe emplearse para tareas de lenguaje.
- Riesgo de alucinación geométrica: como todo estimador monocular, puede producir geometría plausible pero incorrecta en escenas ambiguas, oclusiones fuertes o superficies reflectantes.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con datasets de imágenes no especificados puede heredar sesgos de dominio (por ejemplo, peor rendimiento en escenas no representadas en el conjunto de entrenamiento).
- Limitaciones de idioma: no aplica, ya que no hay componente textual.
- Licencia MIT: permite uso comercial y modificación siempre que se preserve el aviso de copyright y la licencia; no obstante, al ser una copia no oficial, conviene revisar el fichero `LICENSE` del repositorio upstream.
- Caveat para producción: el rendimiento en GPUs concretas y bajo cuantización no está documentado; se requiere validación empírica antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/chibifire/moge3
- Repositorio upstream de pesos: https://huggingface.co/Ruicheng/moge-3-vitl/tree/a96e58bad16a94c9a3c193a5d4cd75b4b6906c94
- Paper: https://arxiv.org/abs/2607.17967
- Código: https://github.com/microsoft/MoGe
