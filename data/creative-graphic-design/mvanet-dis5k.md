# creative-graphic-design/mvanet-dis5k

## Resumen

MVANet (Multi-View Aggregation Network) es una red de segmentación de imágenes publicada en CVPR 2024 que recibe una imagen RGB y predice una máscara de alta resolución que separa el primer plano del fondo. Lo desarrollan Qian Yu, Xiaoqi Zhao, Youwei Pang, Lihe Zhang y Huchuan Lu, y el repositorio `creative-graphic-design/mvanet-dis5k` publica los pesos convertidos (checkpoint `Model_80.pth` entrenado sobre DIS5K) para poder cargarlos directamente con `transformers`.

El modelo está pensado para tareas de *dichotomous image segmentation* (DIS) y detección de saliencia: es capaz de apreciar a la vez la imagen completa y recortes de detalle mediante un mecanismo de agregación multi-vista, lo que le permite localizar el objeto y conservar bordes finos. Su caso de uso natural es la eliminación o sustitución de fondo en imágenes y su integración como canal alfa en flujos de diseño gráfico.

Es relevante ahora porque el paquete ofrece una pipeline de inferencia reproducible con paridad verificada frente al código original de los autores, con una ventana de trabajo fijada en 1024 × 1024 y una estratégia de inferencia con seis pasadas (tres escalas con y sin volteo horizontal) que se promedian para producir una máscara con las mismas dimensiones que la imagen de entrada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MVANet (Multi-View Aggregation Network, CVPR 2024); no se detalla en la información disponible el tipo concreto de bloques internos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada redimensionada a 1024 × 1024) |
| Tipos de cuantizacion | no disponible (checkpoint `Model_80.pth` en precisión completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | no aplica (tarea de visión; el tag de idioma es `en` pero la tarea no es lingüística) |
| Licencia | MIT (el código de los autores; la model card indica que no se declara licencia para los pesos `Model_80.pth`) |
| Formato de pesos | safetensors (repo de 0,4 GB; checkpoint original `Model_80.pth`) |

## Arquitectura y entrenamiento

MVANet combina en una única red la visión de la imagen completa y de recortes ampliados, de modo que el modelo puede ubicar el objeto con contexto global y refinar los bordes con detalle local. La inferencia del paquete redimensiona la entrada a 1024 × 1024 y ejecuta el modelo seis veces: tres escalas, cada una con y sin volteo horizontal. Las seis salidas se promedian y se devuelven como una probabilidad de primer plano por píxel, reescalada al tamaño original de la imagen.

Los autores entrenaron sobre DIS5K y evaluaron en DIS-TE1, DIS-TE2, DIS-TE3, DIS-TE4 y DIS-VD, aunque la model card no especifica qué split de DIS5K se usó para `Model_80.pth`. El paquete publicado no incluye código de entrenamiento: solo ejecuta los pesos liberados por los autores. No se documenta información sobre datos exactos de entrenamiento (número de tokens o imágenes, composición, RLHF/DPO, etc.).

## Capacidades

- Segmentación de primer plano a partir de una imagen RGB, con salida de una máscara de la misma altura y anchura que la entrada.
- Detección de saliencia orientada a recorte (cutout) y eliminación de fondo.
- Refinamiento de bordes finos gracias a la agregación multi-vista.
- Inferencia determinista con media de seis pasadas (tres escalas, con y sin volteo horizontal).
- No realiza reconocimiento ni etiquetado de objetos, ni separa varios objetos del primer plano entre sí.
- No dispone de capacidades de texto, tool calling, agentes ni razonamiento multilingüe (es un modelo exclusivamente de visión).

## Casos de uso

- Eliminación de fondo en fotografías de producto: se obtiene una máscara de primer plano que puede usarse como canal alfa para recortar el producto y recolocarlo sobre un fondo nuevo.
- Generación de cutouts para diseño gráfico: la máscara sirve directamente como alpha channel en flujos de composición; la resolución de trabajo a 1024 × 1024 preserva bordes finos.
- Preparación de activos para publicidad y catálogos: inserción automatizada de objetos recortados sobre plantillas de diseño sin intervención manual.
- Segmentación de primer plano en contenido generado o ilustraciones: separar sujeto y fondo para variaciones de composición.
- Pipelines de diseño asistido por modelos generativos: alimentar generadores de layout con máscaras de foreground reales o sintéticas.
- Investigación en dichotomous image segmentation: punto de partida reproducible frente a DIS5K y los splits de test DIS-TE1–DIS-TE4 y DIS-VD.
- Verificación de paridad de implementaciones: el paquete sirve como referencia para comprobar que una portación reproduce las máscaras del código original (tolerancia `atol=1e-4` y ≥ 99,99% de acuerdo binario).

## Benchmarks y rendimiento

La model card solo declara una prueba de paridad frente al código original, no una evaluación de precisión sobre DIS5K.

| Tarea | Dataset / fixture | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Saliency detection / DIS | MVANet fixed-image fixture (DIS5K, split test) | Mask parity (máximo error y acuerdo binario, `atol=1e-4`, ≥ 99,99% acuerdo binario) | tolerance-verified | No |

No se han publicado resultados de benchmarks de precisión (por ejemplo mIoU, F-measure o MAE sobre DIS5K) en la información disponible.

## Requisitos de hardware

- El checkpoint publicado ocupa aproximadamente 0,4 GB en el repo, por lo que la inferencia es ligera en memoria comparada con modelos fundacionales.
- En la model card la prueba de paridad se ejecutó en CPU, de modo que el modelo puede correr sin GPU, aunque a mayor latencia.
- Ejemplo oficial disponible para `.to("cuda")` con una GPU estándar de consumo; no se especifican VRAM exacta, GPU mínima recomendada (A100, H100, RTX 4090, etc.) ni umbral consumer.
- El pipeline ejecuta seis pasadas por imagen (tres escalas, con y sin flip), lo que multiplica el coste de inferencia frente a una pasada única.
- Opciones de despliegue: paquete `mvanet` sobre `transformers` (instalable desde `design-generators`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporciona en la información disponible una comparación con otros modelos de segmentación; los splits DIS-TE1–DIS-TE4 y DIS-VD son puntos de referencia del dataset, pero no hay cifras publicadas para contrastar.

## Limitaciones y advertencias

- Entrenado únicamente sobre DIS5K; el comportamiento en otros tipos de imagen no está medido y podría degradarse.
- No etiqueta objetos ni separa múltiples objetos del primer plano: solo dicotomiza primer plano y fondo.
- La licencia MIT cubre el código de los autores; la model card advierte de que no se declara licencia explícita para los pesos liberados `Model_80.pth`, lo que es un riesgo jurídico para uso comercial.
- La evaluación de precisión sobre DIS5K no se ha medido: la prueba publicada solo verifica paridad numérica frente al código original en tres imágenes (dos de ruido y una fotografía de bosque).
- La inferencia consume seis pasadas por imagen, por lo que es más lenta que un pase único y conviene tenerlo en cuenta en producción.
- La entrada se redimensiona a 1024 × 1024; en imágenes muy grandes o con detalles muy finos conviene revisar los bordes antes de publicar el recorte.
- No es un modelo de lenguaje: no tiene capacidades de conversación, tool calling ni generación de texto, y el tag de idioma `en` no debe interpretarse como soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/creative-graphic-design/mvanet-dis5k
- Paper: https://arxiv.org/abs/2404.07445
- Repositorio de los autores: https://github.com/qianyu-dlut/MVANet
- Repositorio del paquete: https://github.com/creative-graphic-design/design-generators
- Instrucciones de reproducción: https://github.com/creative-graphic-design/design-generators/blob/main/models/mvanet/REPRODUCING.md
- Pesos originales (`Model_80.pth`): https://drive.google.com/file/d/1_gabQXOF03MfXnf3EWDK1d_8wKiOemOv/view?usp=sharing
- Imagen de prueba (bosque, CC0 1.0): https://commons.wikimedia.org/wiki/File:Image_of_a_forest.jpg
