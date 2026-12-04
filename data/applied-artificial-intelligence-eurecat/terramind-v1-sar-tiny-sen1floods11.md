# Applied-Artificial-Intelligence-Eurecat/TerraMind-v1-SAR-Tiny-Sen1Floods11

## Resumen

TerraMind v1 SAR Tiny Sen1Floods11 es un modelo de segmentación binaria de superficies de agua derivado de TerraMind V1 Tiny, el encoder multimodal de observación de la Tierra desarrollado por IBM Research junto con la ESA. Sobre ese backbone se ha entrenado un decodificador de segmentación supervisado con el conjunto de datos Sen1Floods11, de modo que el modelo final recibe imágenes de radar de apertura sintética (S1GRD, bandas VV y VH) e imágenes ópticas Sentinel-2 (S2L1C, 13 bandas) y devuelve una máscara por píxel con dos clases: Others (0) y Flood/Water (1).

El modelo lo publica el grupo Applied Artificial Intelligence de Eurecat, un centro tecnológico catalán, y se distribuye como checkpoint de PyTorch para la librería TerraTorch. Su interés práctico reside en que combina un backbone preentrenado multimodal con un decodificador específico para detección de inundaciones, lo que permite obtener una máscara de agua a partir de datos satelitales co-registrados en chips de 512 × 512 píxeles, sin necesidad de reentrenar desde cero.

Se trata de un modelo de investigación, no de un producto operativo de respuesta a emergencias: la propia model card advierte que no distingue agua de nueva inundación de agua permanente y que no se han publicado métricas de test verificadas, solo resultados de validación (mIoU del 81,83 %). El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone TerraMind V1 Tiny (encoder multimodal de observación de la Tierra) con decodificador de segmentación binaria; configuración definida en el YAML de entrenamiento |
| Parametros totales | no disponible (el checkpoint es `epoch=99-step=3100.ckpt`; no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imágenes de 512 × 512 píxeles por chip |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de texto) |
| Licencia | no disponible (la model card pide confirmar el derecho de redistribución y elegir licencia antes de publicar) |
| Formato de pesos | `.ckpt` (PyTorch), acompañado de `config.yaml`, `requirements.txt` y un módulo Python de registro (`modeling_terramind_flood.py`) |

## Arquitectura y entrenamiento

El modelo parte de TerraMind V1 Tiny, un encoder tipo transformer multimodal diseñado para fusionar productos de observación de la Tierra (Sentinel-1, Sentinel-2, DEM, RGB) mediante un esquema de agregación por media. Sobre ese encoder se acopla un decodificador de segmentación entrenado de forma supervisada en Sen1Floods11, con dos clases (Others y Flood/Water). La configuración guardada en `config.yaml` es la fuente de verdad para arquitectura, modalidades y normalización por banda.

El entrenamiento se prolongó durante 300 épocas; el checkpoint publicado corresponde al paso 3100 de la época 99, y los resultados de validación reportados corresponden a la última época de validación de esa ejecución. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset más allá de Sen1Floods11, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de segmentación). Una innovación destacable es el cargador experimental de transferencia zero-shot de modalidades: para backbones congelados y agregación por media, permite instanciar embeddings de entrada preentrenados adicionales (S2L2A, S1RTC, DEM, RGB) desde el checkpoint original de IBM manteniendo los pesos de segmentación entrenados, siempre que las estadísticas de normalización estén en `config.yaml`.

## Capacidades

- Segmentación binaria de agua/inundación por píxel a partir de imágenes Sentinel-1 (VV, VH en dB) y Sentinel-2 L1C (13 bandas).
- Entrada multimodal conjunta o con subconjunto de modalidades (por ejemplo, solo SAR o solo óptico) mediante agregación por media del encoder TerraMind.
- Salida configurable: máscara uint8 (0/1), probabilidades por píxel (`return_probabilities=True`) o logits (`return_logits=True`).
- Umbral de decisión ajustable (0,5 por defecto; la model card sugiere 0,7 para una máscara más conservadora), aunque no calibrado empíricamente.
- Transferencia experimental zero-shot a otros productos (S2L2A, S1RTC, DEM, RGB) para backbones congelados con agregación por media.
- Normalización por banda automática desde `config.yaml` (desactivable con `standardize=False`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión por segmentación.

## Casos de uso

- Cartografía rápida de láminas de agua tras episodios de lluvia intensa: el modelo genera una máscara binaria de agua a partir de chips de 512 × 512 co-registrados de Sentinel-1 y Sentinel-2, útil para obtener una primera estimación de extensión inundada en gabinetes de crisis.
- Monitorización de zonas húmedas y cuerpos de agua permanentes: al clasificar agua frente a "otros", permite seguir la evolución estacional de lagunas, embalses y marismas con series temporales de Sentinel-1, que no depende de la nubosidad.
- Detección con radar en condiciones de nubosidad: la combinación de S1GRD (VV/VH) permite operar cuando la imagen óptica está contaminada por nubes, un escenario frecuente durante inundaciones; el modelo admite entrada solo SAR.
- Validación cruzada de productos de inundación existentes: las probabilidades por píxel y los logits permiten comparar con mapas de agencias (Copernicus EMS, etc.) y aplicar umbrales conservadores para reducir falsos positivos.
- Investigación en teledetección: sirve como baseline reproducible para experimentar con transferencia de modalidades (S2L2A, S1RTC, DEM, RGB) sin reentrenar el decodificador, evaluando mIoU por combinación de modalidades.
- Preprocesado en pipelines de TerraTorch: al registrarse en `FULL_MODEL_REGISTRY`, se puede integrar en flujos de inferencia por lotes sobre mosaicos satelitales y exportar máscaras georreferenciadas para su uso en SIG.
- Docencia y prototipado: su tamaño reducido (repositorio de 0,1 GB) y su API sencilla permiten desplegarlo en entornos con GPU modesta para demostrar segmentación semántica multimodal.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (última época de validación de la ejecución de 300 épocas):

| Metrica | Valor |
|---|---:|
| Mean IoU | 81,83 % |
| Flood IoU | 64,76 % |
| Others IoU | 95,24 % |

No se han publicado métricas de test verificadas ni comparaciones con otros modelos en la información disponible. La model card recomienda reportar por separado el IoU de inundación, el IoU de la clase Others y el mIoU para cada combinación de modalidades.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al ser un modelo Tiny con entrada de 512 × 512 y un decodificador de segmentación, es plausible que quepa en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el código de ejemplo selecciona automáticamente CUDA, MPS (Apple Silicon) o CPU.
- Cabe en GPU de consumo: probablemente sí por el tamaño del backbone Tiny, aunque no verificado en la documentación.
- Opciones de despliegue: TerraTorch (`FULL_MODEL_REGISTRY.build`), PyTorch nativo con `torch.inference_mode()`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TerraMind v1 SAR Tiny Sen1Floods11 (este) | no disponible (Tiny) | chips 512 × 512, multimodal S1/S2 | mIoU validación 81,83 %; Flood IoU 64,76 % | no disponible | Hugging Face (Eurecat) |
| TerraMind V1 Tiny (IBM/ESA, backbone base) | no disponible (Tiny) | multimodal S1/S2/DEM/RGB | no disponible | según repositorio IBM | GitHub IBM/terramind |
| Otros modelos Sen1Floods11 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No distingue agua de nueva inundación de agua permanente: la clase 1 agrupa ambas.
- No se han publicado métricas de test verificadas; los resultados son de validación y pueden no generalizar.
- El umbral de 0,5 es el valor por defecto y no está calibrado empíricamente; la model card sugiere 0,7 para una máscara conservadora.
- El rendimiento con subconjuntos de modalidades (solo SAR o solo óptico) no está garantizado si no se valida por separado.
- La transferencia a otros productos (S2L2A, S1RTC, DEM, RGB) es experimental y no garantiza una precisión equivalente.
- Es imprescindible respetar el orden de bandas y la escala radiométrica del entrenamiento; no se debe reetiquetar L2A como L1C ni RTC como GRD.
- La licencia no está definida: la model card pide confirmar el derecho de redistribución de los pesos y elegir licencia antes de publicar; el uso comercial queda por tanto sin aclarar.
- Es un modelo de investigación, no un producto validado de respuesta a emergencias; no debe usarse como única fuente en decisiones operativas.
- El repositorio incluye un módulo Python de registro que se ejecuta al importarlo: debe revisarse su código antes de cargarlo y solo confiar en fuentes verificadas.
- No hay datos sobre sesgos, alucinación (no aplica en el sentido generativo) ni cobertura geográfica del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Applied-Artificial-Intelligence-Eurecat/TerraMind-v1-SAR-Tiny-Sen1Floods11
- TerraMind (IBM/ESA): https://github.com/IBM/terramind
- TerraTorch: https://github.com/torchgeo/terratorch
- Sen1Floods11: https://github.com/cloudtostreet/Sen1Floods11
