# iuf26/spike-driven-transformer-satellite-streak-segmentation

## Resumen

SDT-SatStreak es un modelo de segmentación de imágenes basado en una red neuronal de impulsos (spiking neural network, SNN) desarrollado por Iulia Maria Istrate y Danescu Radu Gabriel, publicado en el artículo «Energy-Efficient Spike-driven Transformer for Satellite-Streak Segmentation in Space Surveillance» (2026). Su propósito es detectar y segmentar a nivel de píxel las estelas de satélites y basura espacial en imágenes astronómicas de campo amplio, un problema recurrente en la vigilancia del espacio cercano a la Tierra.

El modelo combina un backbone Spike-Driven Transformer V3 (SDT-V3) de 10 millones de parámetros con un cuello y una cabeza FPN cuantizados, sumando 11,5 millones de parámetros totales. Ejecuta 4 pasos temporales internos por inferencia con codificación de latencia en la entrada y está diseñado para despliegue entre sensores sin anotaciones del sensor destino: se entrena una vez con datos etiquetados de un telescopio y se aplica a imágenes de otro instrumento.

Su relevancia actual radica en la eficiencia energética: el artículo reporta 1878 ± 20 mJ por inferencia en una RTX 5070 Ti, frente a 0,63-1,38 mJ por fotograma en hardware neuromórfico Akida AKD1000 para una carga comparable. Además, el pipeline incluye una técnica de coherencia temporal de impulsos (TSC) que fusiona predicciones bajo perturbaciones de gamma para suprimir ruido de sensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDT-V3 10M backbone + QFPN neck + QFPNHead |
| Parametros totales | 11,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada por mosaicos de 512 x 512 con stride 384) |
| Tipos de cuantizacion | No disponible (el cuello y la cabeza son FPN cuantizados según la model card) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repositorio de 0,0 GB según Hugging Face) |

## Arquitectura y entrenamiento

El backbone es un Spike-Driven Transformer V3 de 10 millones de parámetros inicializado desde un checkpoint preentrenado en ImageNet, sobre el que se añade un cuello FPN cuantizado y una cabeza QFPNHead. La entrada se codifica mediante codificación de latencia y el modelo ejecuta 4 pasos temporales (T = 4) por pasada hacia delante. El framework es PyTorch puro, sin mmseg, mmcv ni CUDA personalizado.

El ajuste fino se realizó sobre recortes de 512 x 512 del conjunto de datos MeerLicht de estelas, con destilación de conocimiento desde un profesor U-Net ResNet-34. Se empleó AdamW, tamaño de lote 8, precisión mixta y una función de pérdida que combina un término focal con un término Dice, motivada porque la clase de primer plano cubre menos del 0,5 % de los píxeles. Todo el entrenamiento se llevó a cabo en una única NVIDIA RTX 5070 Ti de 16 GB de VRAM.

El pipeline de inferencia liberado incluye cuatro componentes: coincidencia de histogramas por canal (solo para uso entre sensores, usando la CDF de referencia `asta_reference_cdf.npy`), particionado en mosaicos solapados de 512 x 512 con stride 384, perturbación de gamma con codificación de latencia en cuatro pasadas (gamma en {0,7, 0,9, 1,0, 1,2}) y fusión mediante coherencia temporal de impulsos (TSC), que combina los mapas de probabilidad como `p * (0,5 + 0,5 * coherencia)`, donde la coherencia es 1 menos la desviación estándar normalizada entre las pasadas de gamma. Finalmente se aplica un umbral de 0,5 y componentes conectados con un mínimo de 16 píxeles.

## Capacidades

- Segmentación binaria a nivel de píxel de estelas de satélites y basura espacial en imágenes astronómicas.
- Clasificación en dos clases: fondo y estela.
- Procesamiento de imágenes de cualquier resolución mediante particionado en mosaicos de 512 x 512 con solapamiento (stride 384).
- Despliegue entre sensores sin anotaciones del sensor destino, gracias a la coincidencia de histogramas con la CDF de referencia.
- Supresión de ruido de sensor mediante coherencia temporal de impulsos (TSC) a través de perturbaciones de gamma.
- Modo de una sola pasada (`use_tsc=False`) aproximadamente 4 veces más rápido, con menor F1.
- Salida en máscara binaria, mapa de probabilidad fusionado y cajas delimitadoras en JSON.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia del espacio cercano a la Tierra: detección automática de estelas de satélites en imágenes de campo amplio de telescopios de seguimiento, sustituyendo la inspección manual de fotogramas.
- Despliegue entre instrumentos: un observatorio que cambia de telescopio o cámara puede aplicar el modelo entrenado en otro sensor sin reanotar datos, usando la coincidencia de histogramas con la CDF de referencia incluida.
- Reducción de contaminación en pipelines astronómicos: generar máscaras de estelas para enmascarar o restar satélites antes de la fotometría o la detección de fuentes débiles.
- Monitorización de basura espacial: catalogación de trazas de objetos orbitales a partir de secuencias de imágenes de campo amplio, con salida en cajas delimitadoras JSON apta para alimentar un sistema de seguimiento.
- Procesamiento en el borde con hardware neuromórfico: el argumento energético del artículo (1878 mJ en RTX 5070 Ti frente a 0,63-1,38 mJ por fotograma en Akida AKD1000) apunta a despliegues en estaciones remotas o plataformas con presupuesto energético limitado.
- Procesamiento por lotes de archivos históricos: el particionado permite tratar imágenes de cualquier resolución, de modo que se pueden reprocesar archivos de telescopios con mosaicos de 512 x 512 y umbralización posterior.
- Control de calidad de datos: filtrar automáticamente imágenes contaminadas por estelas antes de incluirlas en catálogos o entrenamientos de otros modelos.

## Benchmarks y rendimiento

Evaluación entre sensores sobre 363 imágenes, F1 a nivel de caja tras conversión a componentes conectados, con coincidencia de histogramas:

| Configuracion | F1 @ IoU 0,10 | F1 @ IoU 0,25 | F1 @ IoU 0,50 |
|---|---|---|---|
| SDT-SatStreak (sin TSC) | 0,324 | 0,230 | 0,139 |
| SDT-SatStreak + TSC | 0,328 | 0,240 | 0,176 |

En la partición de validación del dominio fuente, el F1 a nivel de píxel con umbral 0,5 es 0,564. La línea base U-Net ResNet-34 alcanza 0,613 en el mismo dominio, pero su F1 entre sensores cae a 0,099 con IoU 0,50 (precisión 0,729, recall 0,186).

Consumo energético: 1878 ± 20 mJ por inferencia medido en una RTX 5070 Ti. La cifra publicada para hardware neuromórfico Akida AKD1000 en una carga comparable es de 0,63-1,38 mJ por fotograma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 11,5 millones de parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU con unos pocos GB. El entrenamiento se realizó en una RTX 5070 Ti de 16 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la RTX 5070 Ti es la referencia medida por los autores. No se han publicado requisitos para A100, H100 u otras.
- Cabe en GPU de consumo: sí, con gran margen dado el tamaño de 11,5 M de parámetros.
- Opciones de despliegue: PyTorch (script `predict.py` o API de Python con `pipeline.load_model`, `load_reference_cdf` y `predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no se publican cifras de latencia; sí el consumo energético por inferencia (1878 ± 20 mJ en RTX 5070 Ti) y la indicación de que desactivar TSC es aproximadamente 4 veces más rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDT-SatStreak | 11,5 M | Mosaicos 512 x 512, stride 384 | F1 entre sensores 0,176 @ IoU 0,50; F1 píxel en dominio fuente 0,564 | Apache 2.0 | Hugging Face |
| U-Net ResNet-34 (línea base del artículo) | No disponible | No disponible | F1 píxel en dominio fuente 0,613; F1 entre sensores 0,099 @ IoU 0,50 | No disponible | No disponible |
| Otros modelos SNN de segmentación astronómica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la línea base reportada en el propio artículo; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo acepta imágenes de 8 bits por canal. Las imágenes FITS de 16 bits o coma flotante deben estirarse previamente; convertir directamente con Pillow satura los valores por encima de 255 y elimina las estelas débiles. La función `prepare_image()` lanza un `ValueError` en lugar de fallar en silencio.
- El estiramiento de intensidad elegido afecta a los resultados: el modelo se entrenó con una distribución descrita por la CDF de referencia incluida, por lo que conviene aplicar un recorte por percentiles y mantener `--histogram-match` en uso entre sensores.
- La escala angular no es libre: el modelo se entrenó con recortes de 512 x 512 a una escala de píxel concreta, y las estelas mucho más anchas o finas en píxeles que las de entrenamiento quedan fuera de su dominio.
- El rendimiento entre sensores es bajo en términos absolutos: F1 de 0,176 a IoU 0,50, con recall especialmente reducido en la línea base comparada.
- La información de color no se usa de forma significativa: el modelo se entrenó con fotogramas astronómicos de aspecto en escala de grises almacenados como RGB.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos, pero el dominio de entrenamiento (un único conjunto, MeerLicht, y un único telescopio fuente) limita la generalización a otros instrumentos y condiciones de observación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no se documentan cláusulas adicionales sobre datos de entrenamiento.
- El repositorio de Hugging Face ocupa 0,0 GB según la plataforma, lo que puede indicar que los pesos no están incluidos o que el tamaño reportado es incorrecto; conviene verificarlo antes de integrarlo en producción.
- El modelo liberado es solo un componente del pipeline del artículo; la coincidencia de histogramas, el particionado y la fusión TSC deben implementarse o reutilizarse desde el código incluido.

## Enlaces

- Hugging Face: https://huggingface.co/iuf26/spike-driven-transformer-satellite-streak-segmentation
- Artículo: «Energy-Efficient Spike-driven Transformer for Satellite-Streak Segmentation in Space Surveillance» (Iulia Maria Istrate, Danescu Radu Gabriel, 2026); no se proporciona URL en la información disponible.
- Repositorio de código: no disponible como enlace independiente; el código (`predict.py`, `pipeline.py`, `requirements.txt`, `asta_reference_cdf.npy`) se distribuye dentro del repositorio de Hugging Face.
