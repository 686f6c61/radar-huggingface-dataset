# hdae/karume-lucida

## Resumen

Karume-Lucida es una conversión no oficial del modelo de segmentación de imágenes y eliminación de fondo `egeorcun/lucida` al formato de contenedor del runtime de inferencia WebGPU Karume (`.krm`, una secuencia de partes donde la primera incluye el grafo y los descriptores del modelo). El modelo subyacente es un fine-tune de BiRefNet, una arquitectura de segmentación de imagen de alta resolución descrita en el paper arXiv:2401.03407, especializada en objetos camuflados, materiales transparentes (cristal), texto y logotipos, brillos de VFX e ilustraciones.

La relevancia de esta distribución radica en que permite ejecutar el modelo directamente en el navegador, en Node (con una implementación WebGPU inyectada) y en Deno, sin dependencia de PyTorch ni de `transformers`. El pipeline integra el preprocesado (redimensionado a 1024 × 1024 y normalización) y el postprocesado (sigmoide sobre los logits, reescalado de la máscara a la resolución original y redondeo a 8 bits), de modo que una única llamada devuelve una máscara alfa de 8 bits del mismo tamaño que la imagen de entrada.

El repositorio ocupa 6,8 GB e incluye varios presets de cuantización (f32 y f16). La licencia es MIT, heredada de los pesos base, y el modelo no es legible por `transformers`: requiere un pipeline que implemente el formato `birefnet/2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentación de imagen de alta resolución, arXiv:2401.03407) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | f32 y f16 (f16 con pesos lineales, convoluciones y embeddings en f16; sesgos, parámetros de normalización y pesos de muestreo de convoluciones deformables en f32) |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes; primera parte con grafo y descriptores); manifiesto `karume.json` (versión `karume/6`) |

## Arquitectura y entrenamiento

La arquitectura es BiRefNet, una red de segmentación de imagen de alta resolución. El modelo base es `ZhengPeng7/BiRefNet_HR` (licencia MIT), sobre el que se realizó un fine-tune para obtener `egeorcun/lucida`. Los datos de entrenamiento incluyen ilustraciones de ToonOut (CC-BY 4.0) y datasets como P3M-10k, COD10K y DIS5K, distribuidos para fines de investigación; la model card upstream remite a su README de GitHub para la tabla completa de datasets y licencias.

La conversión a Karume no implica reentrenamiento ni fine-tuning. El grafo es el `forward` original con reescrituras que solo afectan al layout (windowing, roll de ventana desplazada, padding espacial y patch merges plegados en operaciones equivalentes, bit-exactas), más tres reescrituras equivalentes salvo redondeo en coma flotante: `BatchNorm2d` en inferencia convertido en afín por canal, el pooling de nivel de imagen del ASPP convertido en suma en dos etapas, y la convolución 1×1 de la cola del decodificador intercambiada con el upsampling bilineal que la seguía (ambas lineales, conmutan, eliminando dos intermedios a resolución completa). El exportador utilizado es `karume/0.14.0`.

Una particularidad destacable es que la resolución está fijada en el grafo (máscaras de ventana y constantes de padding son por resolución), por lo que se elige con el parámetro `model` y no en tiempo de llamada. El modelo por defecto `1024` redimensiona a 1024 × 1024; existe una variante mayor con más detalle en los bordes a costa de más memoria y tiempo de GPU.

## Capacidades

- Eliminación de fondo y segmentación de imagen: devuelve una máscara alfa de 8 bits del mismo tamaño que la imagen de entrada.
- Especialización en casos difíciles: objetos camuflados, materiales transparentes (cristal), texto y logotipos, brillos de VFX e ilustraciones.
- Preprocesado y postprocesado integrados: redimensionado a 1024 × 1024, normalización, sigmoide sobre logits, reescalado a la resolución original y redondeo a 8 bits.
- Ejecución en navegador (WebGPU), Node (con implementación WebGPU inyectada) y Deno.
- El pipeline devuelve la máscara, no el recorte: la composición (canal alfa en RGBA, composición sobre color plano, descontaminación de color) queda a cargo del usuario.
- No incluye decodificación de PNG/JPEG: debe usarse `createImageBitmap` en el navegador o cualquier decodificador en Deno.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión sin componente lingüístico).

## Casos de uso

- Eliminación de fondo en herramientas web: el modelo se ejecuta en el navegador vía WebGPU, por lo que puede integrarse en editores de imagen o generadores de stickers sin enviar la imagen a un servidor, reduciendo latencia y costes de privacidad.
- Procesado de ilustraciones y arte digital: el fine-tune está entrenado específicamente para ilustraciones, texto y logotipos, lo que lo hace adecuado para separar personajes o elementos gráficos de fondos complejos en flujos de diseño.
- Recorte de productos con materiales transparentes: la especialización en cristal y transparencias permite generar máscaras más limpias que modelos genéricos en fotografía de producto con vasos, botellas o envases.
- Extracción de logotipos y texto: al manejar texto y logotipos como casos de interés, puede usarse para aislar marcas o tipografías de carteles y capturas para su reutilización.
- Efectos visuales y composición: la capacidad sobre brillos de VFX permite generar mates para integrar elementos con emisión o resplandor en pipelines de composición, dejando la descontaminación de color al paso posterior del usuario.
- Segmentación de objetos camuflados en imagen científica o de campo: el modelo está ajustado para objetos que se confunden con el fondo, útil en tareas de conteo o recorte donde los modelos generales fallan.
- Procesado por lotes en Node o Deno: al ejecutarse fuera del navegador con una implementación WebGPU, puede integrarse en servicios backend para generar máscaras alfa de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,8 GB, lo que da una cota superior del espacio en disco necesario para todos los presets; el peso en VRAM depende del preset elegido (f32 o f16) y de la resolución del grafo.
- La inferencia requiere una implementación de WebGPU: navegador con WebGPU, Node con implementación WebGPU inyectada o Deno.
- No se dispone de datos concretos de VRAM por preset ni de GPU recomendadas en la información proporcionada.
- El modelo por defecto `1024` redimensiona a 1024 × 1024; la variante de mayor resolución consume más memoria de GPU y más tiempo, según la model card.
- No se indican opciones de despliegue con vLLM, llama.cpp, Ollama o TGI: el formato `.krm` no es compatible con `transformers` y requiere un pipeline que implemente `birefnet/2`.
- No se dispone de estimaciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hdae/karume-lucida | BiRefNet (fine-tune) | 1024 × 1024 (por defecto) | MIT | `.krm` (Karume) | Hugging Face |
| egeorcun/lucida | BiRefNet (fine-tune) | no disponible | MIT | safetensors (no confirmado en la información) | Hugging Face |
| ZhengPeng7/BiRefNet_HR | BiRefNet | alta resolución | MIT | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal de `hdae/karume-lucida` frente a `egeorcun/lucida` es el formato: el primero es un contenedor Karume con grafo embebido para WebGPU, mientras que el segundo son los pesos originales. `ZhengPeng7/BiRefNet_HR` es el modelo base sobre el que se hizo el fine-tune.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por `egeorcun`; los cambios respecto al original se limitan a la conversión de formato y reescrituras equivalentes del grafo.
- No es legible por `transformers`: requiere un pipeline que implemente el formato `birefnet/2`; no puede cargarse con las herramientas habituales de Hugging Face.
- La resolución está fijada en el grafo: debe elegirse el modelo adecuado en tiempo de carga; no se puede cambiar la resolución de entrada en tiempo de llamada.
- El pipeline devuelve solo la máscara alfa, no el recorte compuesto; la composición y la descontaminación de color son responsabilidad del usuario.
- No incluye decodificación de PNG/JPEG; hay que aportar el decodificador (`createImageBitmap` en navegador u otro en Deno).
- Los datos de entrenamiento incluyen datasets distribuidos solo para fines de investigación (P3M-10k, COD10K, DIS5K); aunque la licencia del modelo es MIT, conviene evaluar la idoneidad para uso comercial según la tabla de licencias del README upstream.
- La variante `lucida-m35-comfy.safetensors` no está incluida en este repositorio; esa variante tiene la normalización plegada en la primera convolución y no es compatible con el preprocesado de este pipeline.
- No se dispone de información sobre sesgos, tasas de error ni evaluación cuantitativa en la información proporcionada; la model card upstream es la referencia para capacidades, limitaciones y evaluaciones.
- El preset f16 redondea los pesos a f16 antes de la exportación, lo que puede introducir diferencias numéricas frente al f32.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hdae/karume-lucida
- Modelo base (fine-tune): https://huggingface.co/egeorcun/lucida
- Modelo base de arquitectura: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Paper de BiRefNet: https://arxiv.org/abs/2401.03407
- Dataset ToonOut: https://huggingface.co/datasets/joelseytre/toonout
