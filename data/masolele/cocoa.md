# Masolele/Cocoa

## Resumen

Cocoa es un modelo de segmentación por píxel basado en una Attention U-Net con fusión tardía ("Tri-Attention U-Net"), desarrollado por Masolele para monitorizar plantaciones de cacao a escala global mediante teledetección. No es un modelo de lenguaje: procesa parches de 64x64 píxeles con 17 canales derivados de Sentinel-2 (bandas e índices NDVI, EVI y NDRE), Sentinel-1 (polarizaciones VV y VH) y variables geográficas (latitud, longitud y altitud), y devuelve un mapa de probabilidad de cultivo de cacao.

El repositorio se distribuye como pesos ONNX (formato de despliegue, no safetensors ni GGUF) con tres variantes regionales —África, Sudeste Asiático y Latinoamérica—, lo que permite aplicar el modelo adecuado según la zona geográfica. El paquete ocupa 0,5 GB en el repositorio y los pesos rondan los 150 MB, con un requisito de memoria de 16 GB de RAM para las operaciones en memoria.

Su relevancia práctica reside en que ofrece una alternativa reproducible y de bajo coste (Apache 2.0) para estimar la presencia de cacao a partir de datos satelitales abiertos, sin necesidad de GPU de gran tamaño, y con un cuaderno de Google Colab que automatiza la descarga de datos y la exportación de predicciones a GeoTIFF para análisis GIS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-Attention U-Net con fusión tardía (tres ramas: U-Net para Sentinel-2, U-Net para Sentinel-1 y red densa para variables geográficas) |
| Parametros totales | no disponible (pesos aproximados de 150 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión por píxel; entrada fija de 64x64x17) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no disponible (modelo de teledetección, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres archivos: CocoaAfrica6.onnx, CocoaSoutheastAsia23.onnx, CocoaLatinAmerica56.onnx) |

## Arquitectura y entrenamiento

El modelo es una Attention U-Net con mecanismo de fusión tardía. La entrada de 17 canales se divide en tres grupos procesados por ramas independientes: los canales 0-11 (bandas de Sentinel-2 e índices NDVI, EVI y NDRE) pasan por una estructura tipo U-Net para extracción de características y segmentación; los canales 12-13 (polarizaciones VV y VH de Sentinel-1) por una segunda U-Net simétrica; y los canales 14-16 (altitud, longitud y latitud) por una red densa que genera características empleadas como mapas de atención. El marco original de entrenamiento fue TensorFlow 2.14.0 y la conversión a ONNX se realizó con tf2onnx.

La entrada tiene forma fija `[1, 64, 64, 17]` en float32. Las bandas 0-8 se normalizan con transformación logarítmica y escalado por percentiles; VV se normaliza a [-25, 0], VH a [-30, -5], la altitud a [-400, 8000], la longitud a [-180, 180] y la latitud a [-60, 60]. La salida declarada es `[1, 64, 64, 22]` en float32, con valores de probabilidad de 0 a 100; el ejemplo de uso del autor indexa el canal 13 (`predictions[:, :, 13]`) para obtener la probabilidad de cacao, aunque la model card describe "1 clase" en la especificación de salida, lo que supone una inconsistencia documentada. No se especifican en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste fino o refuerzo.

## Capacidades

- Segmentación por píxel de plantaciones de cacao sobre parches de 64x64 píxeles.
- Fusión multimodal de datos ópticos (Sentinel-2 con índices de vegetación), radar (Sentinel-1 VV/VH) y variables geográficas (latitud, longitud, altitud).
- Tres variantes regionales especializadas: África, Sudeste Asiático y Latinoamérica.
- Salida de probabilidad por píxel en rango 0-100, exportable a GeoTIFF para análisis GIS.
- Inferencia en ONNX Runtime (versión recomendada 1.20.0 o superior) en cualquier plataforma soportada.
- Integración con Google Earth Engine y geemap para descarga y preprocesado de datos satelitales.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Monitorización de cultivos de cacao en África Occidental: usando la variante CocoaAfrica6.onnx sobre parches Sentinel-2 y Sentinel-1, se obtiene un mapa de probabilidad por píxel que permite estimar la extensión de plantaciones en países como Ghana o Costa de Marfil sin inspección de campo.
- Seguimiento de deforestación asociada al cacao: la combinación de índices NDVI/EVI/NDRE con radar VV/VH permite detectar cambios en la cubierta vegetal y distinguir cacao de bosque o de otros cultivos en series temporales.
- Planificación de cadenas de suministro y trazabilidad: las predicciones exportadas a GeoTIFF pueden cruzarse con polígonos de fincas o cooperativas para verificar el origen declarado del cacao.
- Evaluación de riesgo climático y de rendimiento agrícola: la altitud y la latitud como canales de entrada permiten que el modelo ajuste sus predicciones a gradientes ambientales, útil para estudios de aptitud del terreno.
- Investigación académica en teledetección: el modelo sirve como línea base reproducible (licencia Apache 2.0, pesos ONNX) para comparar métodos de segmentación multiespectral en cultivos arbóreos.
- Integración en pipelines GIS automatizados: el cuaderno de Colab descarga Sentinel-2, índices, Sentinel-1 y datos de elevación, selecciona automáticamente el modelo regional y exporta resultados, lo que facilita flujos batch sobre regiones de interés dibujadas en un mapa interactivo.
- Apoyo a organismos reguladores y ONG: permite priorizar zonas de inspección donde la probabilidad de cacao es alta, reduciendo el coste de las verificaciones sobre el terreno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos rondan los 150 MB y la entrada es de 1x64x64x17, por lo que la huella en GPU es pequeña (del orden de cientos de MB incluyendo activaciones).
- Memoria RAM: mínimo 16 GB según la model card para las operaciones en memoria.
- GPU recomendadas: cualquier GPU compatible con CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: sí, previsiblemente cualquier GPU con soporte CUDA y unos pocos GB de VRAM; también es viable la ejecución en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (versión 1.20.0 o superior), Google Colab mediante el cuaderno proporcionado, y entorno local con Mamba, Python >= 3.9, TensorFlow 2.14.0, tf2onnx, rasterio, earthengine-api, geemap, numpy, matplotlib, folium, pyproj y tqdm.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de segmentación semántica de cultivos con U-Net multiespectral, pero no se han encontrado en la información disponible datos de parámetros, contexto ni rendimiento de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Entrada fija de 64x64 píxeles con batch size 1: no admite lotes ni resoluciones mayores sin trocear la imagen en parches, lo que puede introducir artefactos en los bordes.
- Requiere normalización estricta de cada canal según los rangos documentados; una entrada mal escalada degrada las predicciones.
- Inconsistencia documentada en la salida: la especificación indica forma `[1, 64, 64, 22]` y "1 clase", mientras que el ejemplo de uso indexa el canal 13; conviene validar el canal correcto antes de producción.
- Dependencia de Google Earth Engine para la descarga de datos satelitales en el flujo de uso recomendado, lo que implica requisitos de cuenta y cuotas de acceso.
- Riesgo de falsos positivos y negativos en zonas con cultivos arbóreos similares (palma, café, bosque secundario) o con cobertura nubosa frecuente que degrade la señal óptica.
- Cobertura geográfica limitada a las tres regiones con modelo propio (África, Sudeste Asiático y Latinoamérica); fuera de ellas no hay variante validada.
- El modelo no proporciona estimaciones de incertidumbre ni intervalos de confianza más allá de la probabilidad por píxel.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no se documentan garantías de exactitud para decisiones regulatorias o financieras.
- Repositorio con muy pocas descargas (2) y un único like en el momento de la consulta: ecosistema de validación externa muy reducido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Masolele/Cocoa
- Modelo África (ONNX): https://huggingface.co/Masolele/Cocoa/blob/main/CocoaAfrica6.onnx
- Modelo Sudeste Asiático (ONNX): https://huggingface.co/Masolele/Cocoa/blob/main/CocoaSoutheastAsia23.onnx
- Modelo Latinoamérica (ONNX): https://huggingface.co/Masolele/Cocoa/blob/main/CocoaLatinAmerica56.onnx
- Cuaderno de Google Colab: https://colab.research.google.com/github/masolele/Global_cocoa_farms/blob/main/Global_cocoa_farmsV1.ipynb
- Repositorio GitHub asociado: https://github.com/masolele/Global_cocoa_farms
