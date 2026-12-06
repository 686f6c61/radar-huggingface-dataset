# kaopanboonyuen/KAO-TerraMind-C

## Resumen

KAO-TerraMind-C es un checkpoint de segmentación semántica densa obtenido mediante ajuste fino del modelo fundacional geoespacial TerraMind-1.0-base de IBM y la ESA sobre datos de observación de la Tierra de GISTDA (Tailandia). Lo publica el autor independiente kaopanboonyuen como artefacto de reproducibilidad de un envío a CVPR 2027, con la idea de aislar un único factor de cambio arquitectónico respecto al modelo base: un decodificador UperNet más ancho y con taps de características más profundos.

El modelo resuelve un problema concreto de clasificación de cobertura terrestre en 10 clases (maíz, caña de azúcar, yuca, arroz, otros cultivos, agua, árboles, vegetación inundada, zona construida y otros) a partir de parches Sentinel-2 L2A de 12 bandas y 224 x 224 píxeles. Frente al TerraMind-1.0-base entrenado con la misma receta, la variante C mejora el mIoU de test en 0,30 puntos porcentuales, hasta 41,13, y ocupa el primer puesto de un conjunto de siete modelos comparados.

Con 121,74 millones de parámetros y una latencia declarada de 19,39 ms por parche en una T4 con fp16, es un modelo ligero y desplegable en hardware modesto. Su relevancia ahora es doble: por un lado demuestra que adaptaciones controladas del decodificador sobre un fundacional geoespacial aportan ganancias medibles en dominios regionales; por otro, sirve como referencia reproducible para la comunidad de teledetección que trabaja con TerraTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador TerraMind-1.0-base y decodificador UperNet (EncoderDecoderFactory de TerraTorch) |
| Parametros totales | 121,74 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión por parches, entrada fija de 12 x 224 x 224) |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch; fp16 usado en inferencia) |
| Idiomas soportados | en, th (etiquetas y documentación; la tarea es de imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `terramind_v1_kaoC_best.pt` (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo parte del codificador TerraMind-1.0-base, un transformer preentrenado con datos multiespectrales Sentinel-2 L2A y normalización por banda según las estadísticas de preentrenamiento. Sobre él se monta un decodificador UperNet que combina características multiescala del codificador. La variante C modifica tres ajustes respecto al baseline: canales del decodificador de 256 a 512, dropout de la cabeza de 0,1 a 0,2 y taps de características del codificador de [2, 5, 8, 11] a [3, 6, 9, 11], lo que añade unos 22 M de parámetros y sesga la fusión hacia capas más profundas.

El entrenamiento es idéntico al de los otros seis modelos del estudio para que cualquier diferencia sea atribuible al cambio único: optimizador AdamW con LR base 1e-4 y multiplicador del backbone 0,1, weight decay 0,01, pérdida de entropía cruzada ponderada por clase (pesos sqrt-inverse-frequency) más Dice con peso 0,5, 30 épocas con paciencia de early stopping de 8 y selección del checkpoint por mIoU de validación. El lote es de 16, con sampler balanceado por clase de 6.000 ventanas por época, aumentación de volteos horizontal y vertical más rotaciones de 90 grados, precisión fp16 y semilla 42, todo sobre una única NVIDIA Tesla T4.

Los datos de ajuste fino provienen del conjunto GISTDA Thailand, con imágenes Sentinel-2 L2A sobre unas 40.000 km² de Tailandia, pre-cortadas en chips de 224 x 224 y divididas espacialmente para evitar fuga de información entre entrenamiento y test. El autor no publica el código de entrenamiento mientras el artículo está en revisión; el repositorio incluye únicamente el helper de inferencia, la configuración exacta de arquitectura y receta, y los resultados completos de benchmark.

## Capacidades

- Segmentación semántica densa por píxel en 10 clases de cobertura terrestre sobre imágenes Sentinel-2 L2A de 12 bandas.
- Procesamiento de reflectancia superficial multiespectral (bandas B1, B2, B3, B4, B5, B6, B7, B8, B8A, B9, B11 y B12) con la normalización de preentrenamiento de TerraMind.
- Inferencia sobre parches de 224 x 224 píxeles, apta para mosaicos por ventana deslizante.
- Integración nativa con TerraTorch (versión 1.2.4 o superior) y el ecosistema de TerraMind.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente visual de predicción densa.
- Capacidades multilingües limitadas a la documentación (inglés y tailandés); no genera texto.

## Casos de uso

- Monitorización agrícola regional: clasificar parcelas de maíz, caña de azúcar, yuca y arroz en imágenes Sentinel-2 de Tailandia para estimar superficies cultivadas y apoyar estadísticas agrarias. El modelo está ajustado específicamente a las clases y fenología de la región.
- Detección de superficie de agua y vegetación inundada: la separación explícita entre las clases Water y Flooded Vegetation permite generar alertas tempranas de inundación a partir de escenas Sentinel-2, con la ventaja de que el modelo ya ha visto patrones de crecida en el dominio tailandés.
- Cartografía de zonas construidas: identificar Built Area para estudios de expansión urbana o actualización de mapas de uso del suelo, usando parches de 224 x 224 y mosaico posterior.
- Evaluación de cobertura arbórea y deforestación: la clase Trees y su distinción frente a otros cultivos facilitan el seguimiento de masas forestales en áreas tropicales.
- Reproducibilidad de investigación: servir como checkpoint de referencia para replicar los resultados del envío a CVPR 2027 y comparar variantes A, B y C del estudio KAO-TerraMind con receta idéntica.
- Prototipado rápido en GeoAI: con 121,74 M de parámetros y 19,39 ms por parche en T4, es viable desplegarlo en un servidor modesto o en una GPU de consumo para pipelines de prueba antes de escalar a modelos mayores.
- Generación de capas base para sistemas de información geográfica: exportar las predicciones por píxel como rásteres de cobertura terrestre que alimenten visores GIS o modelos posteriores de cambio de uso del suelo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de GISTDA Thailand (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mIoU (%) | 41,13 |
| Overall Accuracy (%) | 78,90 |
| Macro F1 (%) | 52,80 |
| Macro Precision (%) | 50,60 |
| Macro Recall (%) | 56,44 |

El autor indica que la variante C supera en 0,30 puntos porcentuales de mIoU al TerraMind-1.0-base entrenado con la misma receta y que ocupa el primer puesto entre siete modelos comparados. No se han publicado en la información disponible resultados de otros benchmarks estándar (por ejemplo, MMLU, HumanEval o GSM8K), que además no aplican a un modelo de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada: con 121,74 M de parámetros, en fp16 el modelo ocupa aproximadamente 0,25 GB de pesos; sumando activaciones y buffers de inferencia, un parche de 224 x 224 cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: NVIDIA Tesla T4 (hardware usado en el entrenamiento y en la medición de latencia), así como A100, H100, L4 o RTX 4090 para mayor throughput en lotes grandes.
- GPU de consumo: cabe sin problema en cualquier GPU con 4 GB o más de VRAM, incluidas RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: TerraTorch 1.2.4 o superior como vía principal; al ser un checkpoint PyTorch estándar puede servirse con TorchServe, FastAPI o un script de inferencia propio. No hay pesos GGUF ni soporte declarado para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 19,39 ms por parche de 224 x 224 en T4 con fp16 y lote de 1, según el autor. El throughput agregado no está publicado, pero escalaría de forma aproximadamente lineal con el tamaño de lote hasta saturar la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU en GISTDA Thailand | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAO-TerraMind-C | 121,74 M | 12 x 224 x 224 | 41,13 | Apache-2.0 | Hugging Face (este repo) |
| TerraMind-1.0-base (receta idéntica) | Aproximadamente 100 M (sin confirmar) | 12 x 224 x 224 | 40,83 (inferido del delta de +0,30 pp) | Apache-2.0 | Hugging Face (ibm-esa-geospatial) |
| Variantes KAO-A y KAO-B | No disponible | 12 x 224 x 224 | No disponible en esta ficha | Apache-2.0 | No disponible |

La comparación con otros fundacionales geoespaciales de la misma categoría (por ejemplo, Prithvi, SatMAE o Clay) no está disponible en la información proporcionada, ya que no se aportan resultados de esos modelos sobre el conjunto GISTDA Thailand.

## Limitaciones y advertencias

- El mIoU de 41,13 es moderado: la segmentación densa en 10 clases con clases raras sigue siendo difícil, y el rendimiento por clase puede variar mucho respecto a la media.
- El modelo está ajustado al dominio de Tailandia y a la fenología y prácticas agrícolas locales; su transferencia a otras regiones o a otras fechas sin reentrenamiento no está validada.
- Depende de la disponibilidad de imágenes Sentinel-2 L2A con las 12 bandas y la normalización exacta de preentrenamiento de TerraMind; un preprocesado distinto degradará las predicciones.
- El autor no publica el código de entrenamiento mientras el artículo está en revisión, lo que limita la reproducibilidad completa pese al objetivo declarado del repositorio.
- Los resultados de benchmark no están verificados de forma independiente (campo `verified: false` en el model-index).
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de predicciones espacialmente inconsistentes en bordes de parcela o en zonas con nubosidad, sombras o mezcla de cultivos.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base TerraMind-1.0-base y de los datos GISTDA, que pueden tener condiciones adicionales.
- El repositorio tiene un uso muy bajo (98 descargas y 2 likes en el momento de la consulta), por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaopanboonyuen/KAO-TerraMind-C
- Modelo base TerraMind-1.0-base: https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base
- Repositorio TerraTorch: https://github.com/IBM/terratorch
- Perfil del autor en Hugging Face: https://huggingface.co/kaopanboonyuen
- Artículo CVPR 2027: no disponible (en revisión según el autor)
- Dataset GISTDA Thailand: no disponible como enlace público en la información proporcionada
