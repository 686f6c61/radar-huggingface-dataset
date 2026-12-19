# aabnassim/spectral-earth

## Resumen

SpectralEarth es una familia de modelos fundacionales de visión por computador diseñados específicamente para imágenes hiperespectrales de observación de la Tierra. Lo desarrolla un equipo de investigación liderado por Nassim Ait Ali Braham (Universidad Grenoble Alpes, INRIA, DLR y TU Munich) y se publicó en IEEE JSTARS en 2025. El modelo resuelve el problema de la falta de modelos preentrenados de gran escala para datos hiperespectrales: entrena backbones ResNet-50 y Vision Transformers sobre 538.974 parches de imagen hiperespectral del sensor EnMAP, cada uno con 202 bandas espectrales.

La innovación central es un adaptador espectral que proyecta las 202 bandas de cada píxel a un vector de 128 características, permitiendo que arquitecturas estándar de visión (ResNet-50, ViT-Tiny/S/B/L/H) procesen datos hiperespectrales sin modificar su estructura interna. El preentrenamiento es auto-supervisado con tres métodos distintos (MoCo-v2, DINO y MAE), lo que produce representaciones genéricas reutilizables para tareas posteriores de clasificación, segmentación y detección sobre imágenes de satélite.

La familia cubre un rango amplio de tamaños, desde 6,0M parámetros (ViT-Tiny) hasta 633,7M (ViT-H), lo que permite elegir el compromiso entre precisión y coste computacional. El repositorio ocupa 5,2 GB e incluye pesos en formato PyTorch (.pth) listos para extracción de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) y ResNet-50 con adaptador espectral (202 bandas → 128 características) |
| Parametros totales | 6,0M (ViT-Tiny) a 633,7M (ViT-H); RN50: 24,2M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada fija de parches 128×128×202) |
| Tipos de cuantizacion | No disponible (pesos en float32 PyTorch; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pth) |

## Arquitectura y entrenamiento

SpectralEarth utiliza backbones estándar de visión (ResNet-50 y Vision Transformers de tamaños Tiny, Small, Base, Large y Huge) adaptados a entrada hiperespectral mediante un adaptador espectral que transforma las 202 bandas de cada píxel en 128 características. La entrada típica es un parche de 128×128 píxeles con 202 bandas, es decir, un tensor de forma (202, 128, 128). El adaptador permite que los mecanismos de atención y convolución de las arquitecturas originales operen sobre representaciones de dimensionalidad manejable.

El preentrenamiento es auto-supervisado sobre SpectralEarth, un dataset de 538.974 parches EnMAP. Se emplean tres paradigmas: MoCo-v2 (contrastivo con memoria), DINO (destilación auto-supervisada sin etiquetas) y MAE (masked autoencoding). No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de ajuste supervisado o RLHF. La normalización de entrada se realiza con estadísticas precalculadas (media y desviación típica por banda, almacenadas en `mu.npy` y `sigma.npy`).

## Capacidades

- Extracción de características de imágenes hiperespectrales (pipeline `image-feature-extraction`).
- Generación de representaciones densas por parche: para una entrada de 128×128, el ViT-S produce features de forma [1, 384, 32, 32] y un token CLS de dimensión 384.
- Soporte de múltiples métodos de preentrenamiento (MoCo-v2, DINO, MAE) según el backbone elegido.
- Representaciones reutilizables para tareas downstream: clasificación de uso del suelo, segmentación semántica, detección de cambios, regresión de variables biofísicas.
- No es un modelo generativo de texto ni multimodal texto-imagen; no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no aplicables (sin componente lingüístico).

## Casos de uso

- Clasificación de cultivos y uso del suelo: extraer el token CLS o los mapas de características del ViT-S/B y entrenar un clasificador ligero (regresión logística o MLP) sobre las representaciones; el preentrenamiento auto-supervisado sobre 538.974 parches EnMAP reduce la necesidad de etiquetas.
- Segmentación semántica de imágenes de satélite: usar los mapas de características espaciales [384, 32, 32] como entrada a un decodificador tipo U-Net o FPN para delimitar parcelas, masas forestales o zonas urbanas.
- Detección de cambios multitemporales: comparar representaciones extraídas de parches de la misma zona en fechas distintas para identificar deforestación, crecimiento urbano o daños por incendios.
- Monitorización agrícola: estimar variables biofísicas (índices de vegetación, humedad del suelo) a partir de las características espectrales extraídas, aprovechando las 202 bandas del sensor EnMAP.
- Detección de anomalías y contaminación: usar la distancia entre representaciones de parches para señalar zonas con firmas espectrales atípicas (vertidos, minería ilegal, estrés hídrico).
- Investigación en teledetección: servir como backbone congelado de referencia para comparar métodos de aprendizaje auto-supervisado en datos hiperespectrales, dado que se publican pesos para tres paradigmas distintos.
- Búsqueda y recuperación de imágenes: indexar los vectores CLS de grandes colecciones de parches EnMAP para recuperación por similitud espectral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enumera los backbones, sus recuentos de parámetros y los tamaños de los ficheros de pesos; no incluye métricas de precisión, mAP ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el ViT-Tiny (6,0M parámetros) cabe en menos de 1 GB; el ViT-S (22,5M) requiere aproximadamente 1-2 GB; el ViT-B (87,5M) unos 2-4 GB; el ViT-L (305,5M) unos 4-8 GB; el ViT-H (633,7M) unos 8-12 GB, dependiendo del tamaño de lote y de la resolución del parche.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para ViT-Tiny, Small y Base; para ViT-L y ViT-H se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, todos los backbones hasta ViT-B con comodidad; ViT-L y ViT-H caben en GPU consumer de gama alta con cuantización o lotes pequeños.
- Opciones de despliegue: el código de referencia usa PyTorch, torchvision y timm; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje). El repositorio oficial incluye scripts de extracción de características.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectralEarth (ViT-S) | 22,5M | Parches 128×128×202 | No disponible | No disponible | Hugging Face |
| SpectralEarth (ViT-H) | 633,7M | Parches 128×128×202 | No disponible | No disponible | Hugging Face |
| Otros backbones hiperespectrales (p. ej. modelos preentrenados sobre EnMAP o PRISMA) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos suficientes para comparar numéricamente con alternativas concretas. La comparativa interna entre los propios backbones de SpectralEarth (RN50, ViT-Tiny, ViT-S, ViT-B, ViT-L, ViT-H) se limita a sus recuentos de parámetros y tamaños de fichero.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del modelo ni de los pesos, lo que impide confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor antes de desplegarlo en producción.
- Dominio restringido: el modelo está entrenado exclusivamente sobre datos EnMAP; su rendimiento en otros sensores hiperespectrales (PRISMA, EMIT, Hyperion) no está documentado y puede degradarse.
- Entrada fija: los ejemplos asumen parches de 128×128×202; no se documenta cómo manejar resoluciones o números de bandas distintos.
- Sin benchmarks públicos: no hay métricas de precisión ni comparaciones con líneas base, por lo que no es posible evaluar su calidad sin reproducir experimentos propios.
- Riesgo de sesgo geográfico: el dataset EnMAP tiene una cobertura espacial concreta; las representaciones pueden estar sesgadas hacia las regiones y tipos de superficie presentes en el conjunto de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de soporte activo.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento simbólico ni tareas multimodales texto-imagen.

## Enlaces

- Hugging Face: https://huggingface.co/aabnassim/spectral-earth
- Artículo IEEE JSTARS 2025: https://doi.org/10.1109/JSTARS.2025.3581451
- arXiv: https://arxiv.org/abs/2408.08447
- Código: https://github.com/AABNassim/spectral_earth
- Dataset EnMAP SpectralEarth: https://geoservice.dlr.de/web/datasets/enmap_spectralearth
