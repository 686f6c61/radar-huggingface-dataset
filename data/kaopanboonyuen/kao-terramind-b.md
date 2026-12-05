# kaopanboonyuen/KAO-TerraMind-B

## Resumen

KAO-TerraMind-B es un modelo de segmentación semántica de imágenes de satélite desarrollado por kaopanboonyuen como adaptación del modelo fundacional geoespacial TerraMind-1.0-base de IBM y la ESA. Resuelve un problema concreto: la clasificación densa de coberturas del suelo (10 clases, incluyendo cultivos como maíz, caña de azúcar, yuca y arroz) sobre datos Sentinel-2 L2A de Tailandia, empleando un conjunto de datos de GISTDA (agencia geoespacial tailandesa) que cubre aproximadamente 40.000 km².

El modelo parte del backbone TerraMind-1.0-base y le añade un decodificador UperNet mediante TerraTorch, con 99,37 millones de parámetros totales. La variante B se distingue por un único cambio controlado en la receta de entrenamiento: duplicar el peso del término Dice (de 0,5 a 1,0) junto a la entropía cruzada ponderada por clase, con el objetivo de mejorar la detección de clases pequeñas o poco frecuentes.

Es relevante ahora porque se publica como checkpoint de inferencia completamente especificado para reproducir un envío a CVPR 2027, con la receta de entrenamiento documentada y resultados de benchmark declarados. La entrada es un parche de 12 bandas Sentinel-2 de 224x224 píxeles y la salida son logits por píxel sobre 10 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone TerraMind-1.0-base (terramind_v1_base) con decodificador UperNet (EncoderDecoderFactory de TerraTorch) |
| Parametros totales | 99,37 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 12 x 224 x 224 píxeles) |
| Tipos de cuantizacion | no disponible (checkpoint .pt en fp16 durante entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | en, th |
| Licencia | Apache-2.0 |
| Formato de pesos | .pt (checkpoint `terramind_v1_kaoB_best.pt`) |
| Modalidad de entrada | S2L2A, 12 bandas Sentinel-2 L2A (B1, B2, B3, B4, B5, B6, B7, B8, B8A, B9, B11, B12), reflectancia x10000 |
| Salida | Logits por píxel sobre 10 clases |
| Libreria | TerraTorch >= 1.2.4 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura combina el backbone fundacional geoespacial TerraMind-1.0-base, inicializado desde `ibm-esa-geospatial/TerraMind-1.0-base`, con un decodificador UperNet construido mediante `EncoderDecoderFactory` de TerraTorch. La entrada es un parche Sentinel-2 L2A de 12 bandas y 224x224 píxeles, normalizado con las estadísticas de preentrenamiento S2L2A de TerraMind (escala de reflectancia bruta por banda). La salida son logits por píxel para 10 clases de cobertura del suelo.

El entrenamiento sigue una receta compartida idéntica a la de las otras seis variantes comparadas: optimizador AdamW con LR base 1e-4 y multiplicador de backbone 0,1, weight decay 0,01, 30 épocas con paciencia de early-stopping de 8 (checkpoint elegido por mIoU de validación), batch size 16, muestreador balanceado por clase con 6.000 ventanas por época, aumentación de flips horizontales y verticales más rotaciones de 90°, precisión fp16 con grad-clip 1,0 y semilla 42, todo sobre una única NVIDIA Tesla T4. La única diferencia de la variante B es el peso del término Dice: 1,0 frente a 0,5 en la referencia, junto a la entropía cruzada ponderada por clase con pesos de frecuencia inversa en raíz cuadrada. El particionado de datos es espacial (no aleatorio a nivel de píxel), separando regiones de entrenamiento, validación y test.

## Capacidades

- Segmentación semántica densa por píxel sobre imágenes Sentinel-2 L2A de 12 bandas.
- Clasificación en 10 clases de cobertura del suelo: maíz, caña de azúcar, yuca, arroz, otros cultivos, agua, árboles, vegetación inundada, área construida y otros.
- Procesamiento de parches pre-cortados de 224x224 píxeles.
- Inferencia en fp16 con latencia declarada de 19,65 ms por parche de 224x224 en una T4 con batch 1.
- Capacidad multilingüe limitada a inglés y tailandés según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de razonamiento extendido; se trata de un modelo de visión por satélite para una única tarea de segmentación.

## Casos de uso

- Monitorización agrícola de cultivos tailandeses: el modelo clasifica maíz, caña de azúcar, yuca y arroz sobre parches Sentinel-2, permitiendo estimar superficies cultivadas por región y detectar cambios de uso del suelo entre campañas.
- Cartografía de cobertura del suelo a escala regional: con parches de 224x224 y 19,65 ms por parche en T4, se pueden procesar mosaicos de aproximadamente 40.000 km² de forma sistemática para generar mapas de 10 clases.
- Seguimiento de superficies de agua y vegetación inundada: las clases de agua y vegetación inundada permiten monitorizar inundaciones estacionales en el delta del Chao Phraya y otras cuencas tailandesas.
- Detección de expansión urbana: la clase de área construida sobre series temporales de Sentinel-2 facilita el seguimiento de la huella urbana y la planificación territorial.
- Investigación reproducible en modelos fundacionales geoespaciales: al ser un checkpoint de inferencia con receta y particionado espacial documentados, sirve como referencia para estudios controlados de ablación (variantes A, B y C) sobre TerraMind.
- Evaluación comparativa de decodificadores y funciones de pérdida: la variante B aísla el efecto del peso Dice, útil para experimentos metodológicos en segmentación con clases raras.
- Integración en pipelines de TerraTorch: el checkpoint `terramind_v1_kaoB_best.pt` se carga directamente con la librería TerraTorch >= 1.2.4, lo que facilita su incorporación a flujos de inferencia existentes basados en IBM TerraTorch.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de GISTDA Thailand (métricas no verificadas, `verified: false`):

| Metrica | Valor |
|---|---|
| mIoU (%) | 40,97 |
| Overall Accuracy (%) | 78,31 |
| Macro F1 (%) | 52,74 |
| Macro Precision (%) | 50,61 |
| Macro Recall (%) | 56,27 |

Según la model card, la variante B mejora en +0,14 pp la mIoU respecto a TerraMind-1.0-base entrenado con receta idéntica, ocupando la posición 2 de 7 entre las variantes comparadas. No se han publicado en la información disponible resultados de benchmarks estándar externos (por ejemplo, sobre otros conjuntos de segmentación remota) ni comparaciones numéricas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: con 99,37 M de parámetros, el checkpoint en fp16 ocupa aproximadamente 0,2 GB; la inferencia completa con activaciones cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: NVIDIA Tesla T4 (hardware usado en el entrenamiento y en la medición de latencia declarada), así como cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo y del repositorio (0,4 GB).
- Opciones de despliegue: TerraTorch >= 1.2.4 como vía principal de carga del checkpoint `.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo de visión).
- Latencia y throughput: 19,65 ms por parche de 224x224 en T4 con fp16 y batch 1, según el autor. El throughput agregado depende del tamaño de batch y del hardware; no se publican más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KAO-TerraMind-B | 99,37 M | 12 x 224 x 224 (Sentinel-2 L2A) | mIoU 40,97 en GISTDA Thailand | Apache-2.0 | Hugging Face (inferencia) |
| TerraMind-1.0-base (referencia) | no disponible en la informacion | misma entrada S2L2A | mIoU inferior en 0,14 pp según el autor (rank 3/7) | Apache-2.0 (modelo base de IBM/ESA) | Hugging Face |
| KAO-TerraMind-A (variante) | mismo backbone | misma entrada | no disponible en detalle | Apache-2.0 | Hugging Face (familia KAO) |
| KAO-TerraMind-C (variante) | mismo backbone, UperNet mas ancho | misma entrada | no disponible en detalle | Apache-2.0 | Hugging Face (familia KAO) |

Las variantes A y C forman parte de la misma familia de adaptaciones controladas de TerraMind-1.0-base, por lo que la comparación más directa es con ellas y con el modelo base. No se dispone de datos numéricos de benchmarks de otros modelos de segmentación remota en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en Tailandia: el entrenamiento y la evaluación se limitan a datos GISTDA sobre Tailandia (~40.000 km²); su generalización a otras regiones geográficas o condiciones atmosféricas no está documentada.
- Entrada restringida a Sentinel-2 L2A de 12 bandas y parches de 224x224; no admite otras modalidades (SAR, imágenes ópticas de alta resolución) ni resoluciones arbitrarias sin adaptación.
- Métricas no verificadas: todos los resultados del model-index están marcados como `verified: false` y proceden del propio autor.
- Rendimiento moderado: una mIoU de 40,97 indica margen de mejora, especialmente en clases raras, que es precisamente el objetivo de la variante B.
- Código de entrenamiento no incluido: la model card indica que el código se omite mientras el artículo está en revisión; solo se distribuye el helper de inferencia, la configuración y los resultados.
- Riesgo de alucinación en el sentido de clasificaciones erróneas por píxel, especialmente en clases minoritarias y en píxeles fronterizos o mixtos.
- Sesgos potenciales derivados de la distribución de clases del conjunto GISTDA y de la ponderación por frecuencia inversa, que puede favorecer clases raras a costa de las mayoritarias.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base TerraMind-1.0-base y las dependencias de TerraTorch deben revisarse por separado.
- Sin soporte documentado de texto, agentes ni tool calling; no debe emplearse fuera de tareas de segmentación de imágenes de satélite.
- La latencia declarada (19,65 ms) corresponde a una T4 con fp16 y batch 1; en otros hardware o precisiones puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/kaopanboonyuen/KAO-TerraMind-B
- Modelo base TerraMind-1.0-base: https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-base
- Repositorio TerraTorch: https://github.com/IBM/terratorch
- GISTDA (Geo-Informatics and Space Technology Development Agency): https://www.gistda.or.th
