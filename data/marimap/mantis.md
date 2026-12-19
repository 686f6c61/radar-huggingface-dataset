# marimap/mantis

## Resumen

Mantis 1.0 es un adaptador LoRA que ajusta el codificador de imagen DINOv3 ViT-L/16 de Meta (repositorio `facebook/dinov3-vitl16-pretrain-lvd1689m`) al dominio de arrecifes de coral y fotografía submarina de fondo marino. Lo desarrolla MariMap (Runhaar Ventures B.V.) y actúa como tronco visual del modelo de segmentación Cuttlefish. El repositorio no contiene los pesos base: solo incluye el adaptador LoRA y las capas entrenadas en completo (76 MB en `mantis-adapter.safetensors`), que se fusionan sobre los pesos de DINOv3 descargados del repositorio restringido de Meta.

El modelo resuelve el problema de obtener representaciones visuales específicas para tareas bentónicas (segmentación, clasificación de puntos y recuperación de imágenes) sobre fotografías tomadas cerca del arrecife, donde los modelos genéricos de visión pierden precisión. El ajuste es auto-supervisado, sin etiquetas, sobre 277.972 imágenes no etiquetadas de cinco fuentes abiertas.

La relevancia práctica es limitada pero honesta: las ganancias medidas frente al DINOv3 base son pequeñas (+0,37 mIoU en Coralscapes V2 de 95 clases, +2,05 puntos en la sonda k-NN de Seaview) y el propio autor indica que la regla interna para una adaptación completa no se cumplió. Es un adaptador ligero, reproducible y con licencia derivada de DINOv3, útil solo si el dominio de arrecifes es central en el proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) con adaptador LoRA en las matrices q y v (rango 64, alpha 128, 24 bloques), último bloque completo y todas las capas de normalización |
| Parametros totales | No disponible (el repositorio contiene 76 MB de adaptador; los pesos base ViT-L/16 se descargan aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entradas de lado múltiplo de 16 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | DINOv3 License (licencia personalizada, no open source); el adaptador es derivado de DINOv3 |
| Formato de pesos | safetensors (`mantis-adapter.safetensors`, 76 MB) + pesos base DINOv3 del repositorio restringido de Meta |

## Arquitectura y entrenamiento

Mantis parte de DINOv3 ViT-L/16 preentrenado en LVD-1689M y aplica un ajuste auto-supervisado sin etiquetas mediante destilación auto-supervisada con estudiante y profesor EMA (EMA 0,994 subiendo a 1,0), cabezas DINO e iBOT con 65.536 y 16.384 prototipos respectivamente, enmascarado de parches con probabilidad 0,5 y un ancla Gram hacia el modelo base para limitar el olvido catastrófico. El adaptador LoRA se aplica a las proyecciones q y v con rango 64 y alpha 128 en los 24 bloques, y además se entrenan en completo el último bloque y todas las capas de normalización. Los pesos del adaptador provienen del profesor EMA en el paso 6.000.

El entrenamiento usó el conjunto `pretrain-pool` de `marimap/marine-data`: 277.972 imágenes no etiquetadas de cinco fuentes abiertas (CC BY 4.0, CC BY 3.0 y CC0), con eliminación de casi duplicados y un tope del 25 % de muestras por fuente. Se ejecutaron 6.000 pasos con tamaño de lote 64, recortes globales de 256 px y locales de 112 px, precisión bf16, tasa de aprendizaje 5e-4 para LoRA y 1e-4 para los parámetros entrenados en completo, semilla 0. El cómputo fue de 4 GPU H100 durante 1 h 45 min (unos 1.300 SBU, 3,4 kWh) en Snellius (SURF). La revisión base de DINOv3 es `30c1109559f65dea34316b0d4842d35c5771fe11`.

## Capacidades

- Extracción de características visuales intermedias: `forward_intermediates` con índices de bloque seleccionables (por ejemplo 5, 11, 17 y 23), salida en formato NCHW y normalización opcional.
- Segmentación de imágenes bentónicas mediante sondas congeladas o ajuste fino sobre las características extraídas.
- Clasificación de puntos y recuperación de imágenes por similitud (sondas k-NN).
- Procesamiento de fotografías subacuáticas de arrecife tomadas cerca del fondo.
- Entrada RGB normalizada con media y desviación estándar de ImageNet; lados múltiplos de 16 píxeles.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un codificador de imagen.

## Casos de uso

- Segmentación semántica de arrecifes: usar las características intermedias del tronco como entrada de una cabeza de segmentación (como hace Cuttlefish) para delimitar sustrato, coral y otras clases bentónicas en fotografías de fondo.
- Clasificación de puntos en transectos: extraer características por parche y entrenar una sonda lineal o k-NN para etiquetar puntos concretos de una imagen de arrecife.
- Recuperación de imágenes por contenido: indexar las características de un archivo de fotografías de arrecife y recuperar imágenes visualmente similares mediante búsqueda por vecino más cercano, útil para revisar grandes volúmenes de capturas.
- Monitorización de salud del arrecife: comparar características entre campañas para detectar cambios en la composición bentónica a partir de fotografías repetidas en las mismas estaciones.
- Etiquetado asistido y control de calidad: precalcular características y agrupar imágenes para revisión humana antes de anotar, reduciendo el coste de etiquetado en proyectos de conservación.
- Línea base para investigación en visión subacuática: servir como tronco adaptado al dominio frente al que comparar otros adaptadores o métodos de ajuste en conjuntos como Coralscapes V2 o Seaview.
- Integración en pipelines de análisis de imágenes: cargar el modelo con `load_mantis` y procesar lotes de imágenes en un servicio de extracción de características, con el límite de que el rendimiento solo supera al DINOv3 base en tareas de dominio de arrecife.

## Benchmarks y rendimiento

Datos declarados por el autor (puntuación propia de MariMap, no comparable con cifras publicadas; verificación marcada como no verificada en el model-index):

| Tarea / sonda congelada | DINOv3-L base | Mantis | Diferencia |
|---|---|---|---|
| Coralscapes V2, 95 clases (472 imágenes, 5 grupos), mIoU | 28,57 | 28,94 | +0,37 |
| Benthic, 15 clases (472 imágenes, 5 grupos), mIoU | 56,66 | 57,19 | +0,53 |
| Seaview k-NN (188.053 elementos, 41 grupos), precisión | 29,57 | 31,62 | +2,05 |
| Región reservada (143.824 elementos, 17 grupos), precisión | 31,34 | 33,03 | +1,70 |

Ajuste fino de 3.000 pasos con tres semillas, mIoU semántico de validación sobre 464 imágenes: base 31,41, Mantis 34,06, diferencia +2,65 (intervalo de -0,61 a +5,90, por lo que la ganancia no queda establecida). Tras 10.000 pasos de entrenamiento de Cuttlefish con la receta completa, la ganancia baja a +0,2 mIoU (95 clases) y +0,8 (15 clases), dentro del ruido, mientras que la precisión de puntos en Seaview se mantiene 2,9 puntos por delante del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador ocupa 76 MB, pero la memoria depende de los pesos base ViT-L/16 de DINOv3, que no se detallan.
- GPU recomendadas: no disponibles. El entrenamiento se realizó con 4 GPU H100, pero no se publican requisitos de inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: librería `timm` con `load_mantis.py` del repositorio; requiere aceptar la licencia de DINOv3 en el Hub y autenticarse con `hf auth login` para descargar los pesos base restringidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un codificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en el dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mantis 1.0 | Adaptador de 76 MB sobre ViT-L/16 base | Imágenes RGB, lados múltiplos de 16 | mIoU 28,94 en Coralscapes V2 (95 clases); k-NN 31,62 en Seaview | DINOv3 License (no open source) | Hub de Hugging Face, requiere el base restringido |
| DINOv3 ViT-L/16 (base) | No disponible | Imágenes RGB, lados múltiplos de 16 | mIoU 28,57 en Coralscapes V2; k-NN 29,57 en Seaview | DINOv3 License | Repositorio restringido de Meta |
| Cuttlefish | No disponible (usa Mantis como tronco) | Imágenes de arrecife | +0,2 mIoU (95 clases) y +0,8 (15 clases) sobre el base tras 10.000 pasos | No disponible | Repositorio `cuttlefish` citado por el autor |

No se dispone de datos de otros codificadores visuales comparables en la información proporcionada.

## Limitaciones y advertencias

- La ganancia medida es pequeña; el propio autor recomienda usar el DINOv3 base si solo se necesitan características genéricas.
- La regla interna para ejecutar una adaptación completa exigía una ganancia media de sonda de al menos 2,0 en las sondas de Coralscapes y bentónica; la ganancia fue +0,45, por lo que no se realizó el entrenamiento completo.
- El ajuste se hizo sobre 277.972 imágenes de cinco fuentes; no se probaron regiones ni tipos de cámara fuera de ellas, y el Caribe falta en el conjunto.
- La adaptación más larga no se probó y las sondas se ajustaron una sola vez cada una.
- El intervalo de confianza del ajuste fino (-0,61 a +5,90) incluye el cero: la mejora no está establecida estadísticamente.
- Uso fuera de alcance: identificación de especies, imágenes aéreas o cualquier uso prohibido por la DINOv3 License.
- La licencia DINOv3 es personalizada y no open source; hay que leerla antes de cualquier uso, incluido el comercial, y el adaptador es un derivado sujeto a ella.
- Requiere acceso al modelo base restringido de Meta; sin ese acceso el adaptador no es funcional.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero las predicciones de segmentación o clasificación pueden ser erróneas en condiciones de imagen fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marimap/mantis
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Conjunto de datos: https://huggingface.co/datasets/marimap/marine-data
- Artículo arXiv citado en las etiquetas: https://arxiv.org/abs/2508.10104
- Repositorio `cuttlefish` (mencionado en la model card, sin URL en la información proporcionada)
- Licencia DINOv3: `LICENSE.md` dentro del repositorio de Hugging Face
