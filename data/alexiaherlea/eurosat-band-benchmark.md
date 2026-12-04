# alexiaherlea/eurosat-band-benchmark

## Resumen

`alexiaherlea/eurosat-band-benchmark` no es un modelo único, sino un paquete de 18 clasificadores ResNet-18 para imágenes Sentinel-2 del dataset EuroSAT, organizados como un banco de pruebas controlado sobre configuraciones de bandas espectrales. El autor, alexiaherlea, parte de los pesos preentrenados de TorchGeo `ResNet18_Weights.SENTINEL2_ALL_MOCO` (SSL4EO-S12) y entrena con una receta idéntica tres variantes de entrada: RGB (3 bandas), RGB+NIR (4 bandas) y las 13 bandas completas de Sentinel-2 L1C. La matriz se completa con dos particiones de datos (aleatoria estratificada y oeste-este por longitud) y tres semillas (42, 43, 44), lo que permite aislar el efecto de las bandas de entrada frente al ruido de entrenamiento.

El interés del artefacto es metodológico más que de producto: ofrece una comparación limpia y reproducible de cuánto aporta la información espectral adicional en una tarea de clasificación de cobertura terrestre en 10 clases (AnnualCrop, Forest, HerbaceousVegetation, Highway, Industrial, Pasture, PermanentCrop, Residential, River, SeaLake). Los resultados muestran una mejora monótona al añadir bandas, especialmente en la partición geográfica, donde el salto de RGB a 13 bandas es de más de dos puntos de exactitud.

Técnicamente es una CNN ResNet-18 estándar de timm con la primera capa adaptada al número de canales de entrada, entrenada sobre parches de 64×64 píxeles reescalados a 224×224, con reflectancia normalizada dividiendo por 10.000. El repositorio ocupa 0,8 GB y se distribuye como `state_dict` de PyTorch, no como pesos en formato de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN, timm) con primera capa adaptada a 3, 4 o 13 canales |
| Parametros totales | no disponible (ResNet-18 estándar ronda 11,2 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 px tras reescalado) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en fp32 como `state_dict`) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin componente de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch `state_dict` (`model.pt`), un fichero por modelo y semilla |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 convencional importada de timm, con `in_chans` ajustado a 3, 4 o 13 según la configuración de bandas y `num_classes=10`. La inicialización proviene de los pesos SSL4EO-S12 de TorchGeo, preentrenados con aprendizaje autosupervisado MoCo sobre Sentinel-2. Para las variantes RGB y de 4 bandas, el autor conserva únicamente los filtros de la primera capa correspondientes a las bandas seleccionadas y los reescala por el factor 13/k para preservar la magnitud de activación.

El preprocesado reordena las bandas desde el orden del GeoTIFF (con B8A al final) al orden declarado, divide la reflectancia por 10.000, aplica un reescalado bilineal de 64 a 224 píxeles y no añade normalización posterior. El entrenamiento usa AdamW con lr 1e-4 y weight decay 1e-4, scheduler coseno, 10 épocas, batch de 64, label smoothing de 0,1 y precisión mixta, con aumentación de volteos horizontal y vertical y rotaciones de 90 grados. La selección del checkpoint se hace por exactitud de validación. La partición `westeast` ordena los parches por longitud dentro de cada clase y reserva el 15 % más oriental para test, con longitud media de 4,1°E en entrenamiento frente a 24,4°E en test, lo que convierte la evaluación en una prueba de generalización geográfica.

## Capacidades

- Clasificación de cobertura terrestre en 10 clases sobre parches Sentinel-2 de 64×64 píxeles.
- Tres modos de entrada: RGB (B04, B03, B02), RGB+NIR (B04, B03, B02, B08) y 13 bandas (B01, B02, B03, B04, B05, B06, B07, B08, B8A, B09, B10, B11, B12).
- Inferencia por lotes con salida de 10 logits y probabilidades vía softmax.
- Evaluación reproducible con particiones y semillas publicadas en el repositorio de GitHub.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Monitorización de cobertura terrestre a escala regional: el modelo clasifica parches Sentinel-2 en 10 categorías y sirve como línea base para mapas de uso del suelo en Europa, aprovechando la mejora de exactitud de las variantes de 13 bandas.
- Estudio de ablación espectral: investigadores que necesiten cuantificar el valor marginal de NIR o de las bandas SWIR pueden usar la matriz de 18 modelos como referencia controlada, ya que todos parten de los mismos pesos y receta.
- Validación de generalización geográfica: la partición `westeast` permite medir la degradación del modelo al trasladarlo a longitudes distintas, útil para decidir si un clasificador es desplegable fuera de su región de entrenamiento.
- Prototipado rápido en teledetección: con `timm.create_model("resnet18", in_chans=n, num_classes=10)` y una descarga de `model.pt` se obtiene un clasificador funcional en pocas líneas, adecuado para pruebas de concepto.
- Filtrado previo en pipelines de anotación: usar el modelo para preetiquetar parches y priorizar la revisión humana en tareas de etiquetado de imágenes satelitales.
- Docencia y benchmarks internos: la combinación de tres configuraciones de bandas y tres semillas permite ilustrar la varianza de entrenamiento y el efecto de la entrada espectral en cursos de aprendizaje profundo aplicado a observación de la Tierra.
- Comparación de productos L1C frente a L2A: dado que las variantes de 13 bandas requieren B10 (ausente en L2A), el banco sirve para evaluar el coste de exactitud de trabajar con productos corregidos atmosféricamente.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test, media ± desviación estándar sobre 3 semillas:

| Particion | Bandas | Exactitud | F1 macro |
|---|---|---|---|
| random | RGB | 98,56 ± 0,09 % | 98,50 % |
| random | 4 bandas | 99,11 ± 0,04 % | 99,06 % |
| random | 13 bandas | 99,28 ± 0,05 % | 99,26 % |
| westeast | RGB | 94,72 ± 0,00 % | 94,50 % |
| westeast | 4 bandas | 96,04 ± 0,11 % | 95,84 % |
| westeast | 13 bandas | 96,78 ± 0,29 % | 96,54 % |

No se han publicado en la información disponible comparaciones directas con otros modelos sobre las mismas particiones.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un batch pequeño; el modelo es una ResNet-18 con entrada de 224×224, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de datacenter están sobredimensionadas para esta carga.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna, incluidas GTX 1650 o superiores.
- Opciones de despliegue: PyTorch nativo con timm, exportación a TorchScript u ONNX, o servicio con FastAPI/TorchServe. No se distribuyen pesos GGUF ni hay soporte documentado para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño de la red se espera del orden de milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Exactitud EuroSAT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexiaherlea/eurosat-band-benchmark (13 bandas) | no disponible (ResNet-18) | 224×224, 13 canales | 99,28 % (random), 96,78 % (westeast) | CC-BY-4.0 | Hugging Face, `state_dict` |
| torchgeo/resnet18_sentinel2_all_moco | no disponible (ResNet-18) | 224×224, 13 canales | no disponible (pesos preentrenados sin fine-tuning a EuroSAT) | CC-BY-4.0 | Hugging Face |
| ResNet-50 preentrenada en ImageNet adaptada a Sentinel-2 | no disponible | 224×224, 3-13 canales | no disponible en la información | variable | múltiples repositorios |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el valor del banco reside en la comparación interna entre configuraciones de bandas bajo receta idéntica.

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre EuroSAT: Europa, 10 clases, parches Sentinel-2 L1C de fecha única. La exactitud en otras regiones, clases o productos L2A no está establecida.
- Los modelos de 13 bandas requieren B10, banda ausente en los productos Sentinel-2 L2A, lo que limita su uso en pipelines que trabajen con reflectancia corregida atmosféricamente.
- Los parches de EuroSAT fueron seleccionados para contener una clase dominante única; el rendimiento en teselas arbitrarias con cobertura mixta será previsiblemente inferior.
- La partición `westeast` muestra una caída de exactitud de entre 2,5 y 3,8 puntos respecto a la aleatoria, indicio de que la generalización geográfica es limitada.
- Riesgo de sesgo geográfico y de clases: el dataset cubre un conjunto restringido de paisajes europeos y no representa la diversidad global de usos del suelo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y respetar la licencia de los pesos base de TorchGeo.
- No es un modelo generativo: no hay riesgo de alucinación textual, pero sí de clasificaciones erróneas confiadas en parches fuera de distribución.
- El repositorio contiene 18 checkpoints y logs; conviene seleccionar explícitamente la configuración y semilla adecuadas en lugar de asumir un único modelo canónico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexiaherlea/eurosat-band-benchmark
- Código, particiones y análisis: https://github.com/airam-18/Dream-Shield-Duo
- Pesos base TorchGeo: https://huggingface.co/torchgeo/resnet18_sentinel2_all_moco
- Paper EuroSAT: https://arxiv.org/abs/1709.00029
- Paper SSL4EO-S12: https://arxiv.org/abs/2211.07044
- Repositorio TorchGeo: https://github.com/microsoft/torchgeo
- Dataset EuroSAT en TorchGeo: https://huggingface.co/datasets/torchgeo/eurosat
