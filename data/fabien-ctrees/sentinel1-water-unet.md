# Fabien-Ctrees/sentinel1-water-unet

## Resumen

sentinel1-water-unet es un modelo de segmentación semántica binaria especializado en la detección de agua superficial a partir de imágenes de radar de apertura sintética (SAR) del satélite Sentinel-1. Lo desarrolla Fabien H. Wagner en el marco de CTrees, y se distribuye como pesos PyTorch derivados del modelo original en R/Keras empleado en el artículo de Wagner et al. (2024) sobre la sequía extrema del río Negro durante 2023, publicado en *Remote Sensing*.

El modelo resuelve un problema concreto de observación de la Tierra: la delimitación automática de masas de agua en la cuenca amazónica a partir de escenas Sentinel-1 IW GRDH en polarizaciones VV y VH a 10 m de resolución. Frente a la teledetección óptica, el SAR penetra la cobertura nubosa, lo que resulta crítico en una región con persistente nubosidad convectiva. La arquitectura es una U-Net clásica de 34,6 millones de parámetros, sin mecanismos de atención ni componentes transformer.

La relevancia actual del modelo reside en su carácter operativo y reproducible: incluye el pipeline completo de preprocesado con ESA SNAP, un ejemplo de escena preprocesada y una validación numérica del port a PyTorch (diferencia máxima de probabilidad de 4,8 × 10⁻⁶ frente a Keras). No es un modelo de lenguaje ni un modelo fundacional; es una herramienta de segmentación de dominio específico, con licencia CC BY 4.0 para los pesos y MIT para el código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (Ronneberger et al. 2015), encoder 32-64-128-256-512 filtros, centro 1024, decoder con 3 convoluciones por nivel |
| Parametros totales | 34,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de cualquier tamano multiplo de 32 px (entrenamiento con parches de 256 × 256 px) |
| Tipos de cuantizacion | float32 y float16 (validados); no se documentan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY 4.0 para los pesos; MIT para el codigo del repositorio GitHub |
| Formato de pesos | safetensors (`s1_water_unet.safetensors`, recomendado) y PyTorch state dict (`s1_water_unet.pt`) |
| Entrada | 4 bandas VV, VH, VV, VH (imagen de 2 bandas repetida), valores 8 bits / 255 |
| Salida | mascara de probabilidad de agua (1 canal), agua si prob >= 0,5; valor 255 = sin datos |
| Preprocesado | ESA SNAP: Apply-Orbit-File, Remove-GRD-Border-Noise, ThermalNoiseRemoval, Calibration (sigma0), Terrain-Correction (GETASSE30, bilineal, WGS84, 10 m), dB, 8 bits |
| Inferencia | teselas de 4224 × 4224 px cada 4096 px, recorte de 64 px por lado (`crop=64`), float16 en GPU |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es una U-Net convencional con cinco niveles de profundidad en el encoder (32, 64, 128, 256 y 512 filtros), cada uno compuesto por dos convoluciones 3×3 con batch normalization y ReLU, seguidas de max pooling y dropout de 0,5. El nivel central emplea 1024 filtros y el decoder aplica tres convoluciones por nivel con conexiones de salto. La capa final es una convolución 1×1 con activación sigmoide. El epsilon de batch normalization se fija en 1e-3 para replicar el comportamiento de Keras. No hay atención, ni bloques transformer, ni mecanismos de decodificación especulativa.

El entrenamiento se realizó con 59.387 parches de entrenamiento y 6.057 de validación de 256 × 256 px, extraídos de imágenes Sentinel-1A de la cuenca amazónica correspondientes a 2021-2022. Cada parche se empareja con una máscara de agua de referencia de alta resolución adquirida con una diferencia máxima de 25 días, e incluye parches adicionales con bancos de arena de la estación seca. Se optimizó con Adam (learning rate 1e-4) y una pérdida combinada de entropía cruzada binaria más Dice, con batch de 32 y volteos aleatorios como aumento de datos. El entrenamiento original se ejecutó en R con Keras y TensorFlow 2.10; los pesos publicados corresponden al checkpoint `unet_wgth_S1_waterNsand_256_008`.

La innovación técnica principal no está en la arquitectura, sino en la cadena de preprocesado y en la portabilidad: el autor ha portado los pesos de Keras a PyTorch con validación numérica explícita (diferencia máxima de 4,8 × 10⁻⁶ en float32 y 99,998 % de píxeles idénticos en float16 sobre 2.379 parches de validación) y ha empaquetado el pipeline SNAP completo en el paquete `s1water`.

## Capacidades

- Segmentación binaria de agua superficial (agua / no agua) a partir de imágenes Sentinel-1 SAR en polarizaciones VV y VH.
- Procesamiento de escenas de gran tamaño mediante teselado con solapamiento y recorte de bordes, lo que permite inferencia sobre mosaicos completos.
- Preprocesado integrado de productos Sentinel-1 GRDH: corrección de órbita precisa, eliminación de ruido de borde, eliminación de ruido térmico, calibración a sigma0, corrección topográfica y conversión a 8 bits.
- Máscara opcional de sombras de montaña basada en pendiente SRTM (>= 20°), desactivada por defecto.
- Máscara de borde de escena para marcar como sin datos las zonas fuera de la huella de adquisición.
- Inferencia en GPU con float16 y en CPU con float32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de una sola tarea.

## Casos de uso

- Monitorización de la extensión de inundaciones en la cuenca amazónica: el modelo genera máscaras de agua a 10 m sobre escenas Sentinel-1 completas, lo que permite comparar la superficie inundada entre fechas y detectar crecidas estacionales sin depender de imágenes ópticas libres de nubes.
- Seguimiento de la contracción de ríos durante sequías: tal como se documenta en el artículo de origen, el modelo cuantifica la reducción del cauce del río Negro y puede alimentar series temporales de anchura fluvial para informes hidrológicos.
- Cartografía de bancos de arena y llanuras de inundación: el entrenamiento incluye parches específicos de bancos de arena de estación seca, lo que permite delimitar estas formas efímeras en llanuras aluviales.
- Alimentación de sistemas de alerta temprana hidrológica: las máscaras binarias pueden integrarse en pipelines que comparen la extensión de agua actual con una línea base histórica y disparen avisos cuando se superen umbrales.
- Generación de capas de referencia para otros modelos de teledetección: las máscaras predichas pueden servir como pseudoetiquetas o como capa de enmascaramiento para modelos ópticos (Sentinel-2) o de humedad del suelo.
- Investigación en dinámica de humedales y ecosistemas ribereños: la máscara de agua es una variable de entrada habitual en estudios de hábitat, biomasa o emisiones de carbono en zonas húmedas tropicales.
- Validación cruzada de productos globales de agua: las salidas a 10 m permiten comparar y auditar productos de menor resolución como el JRC Global Surface Water en la región amazónica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Muestra | Parches | Precision | Recall | F1 |
|---|---|---|---|---|
| Entrenamiento (artículo) | 59.387 | 0,935 | 0,926 | 0,930 |
| Validación (artículo) | 6.057 | 0,934 | 0,926 | 0,930 |

Validación del port PyTorch frente a Keras:

| Comparación | Métrica | Resultado |
|---|---|---|
| PyTorch vs Keras, float32 | Diferencia máxima de probabilidad | 4,8 × 10⁻⁶ |
| PyTorch vs Keras, float32 | Máscaras idénticas | 100 % |
| PyTorch float16 vs predicciones originales | Píxeles idénticos | 99,998 % (2.379 parches) |
| PyTorch float16 vs predicciones originales | F1 | idéntico |

No se han publicado resultados de benchmarks en otros conjuntos de datos ni en otros biomas en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 34,6 M de parámetros, lo que supone aproximadamente 138 MB en float32 y 69 MB en float16 solo para los pesos. El consumo real depende del tamaño de la tesela: una tesela de 4224 × 4224 px con 4 canales en float16 ocupa unos 143 MB por tensor de entrada, y las activaciones intermedias de la U-Net a esa resolución elevan el pico de memoria a varios GB.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM puede procesar teselas de 4224 × 4224 px en float16; se recomiendan RTX 3090, RTX 4090, A100 o H100 para procesar escenas completas con rapidez. Para teselas menores, una GPU consumer de gama media es suficiente.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más para teselas estándar; para teselas muy grandes conviene reducir el tamaño o procesar por bloques.
- Opciones de despliegue: el paquete `s1water` (instalable desde GitHub) con PyTorch; también es posible cargar los pesos directamente con `huggingface_hub` y `s1water.model.load_model`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sentinel1-water-unet | U-Net | 34,6 M | Parches de 256 px en entrenamiento; inferencia sobre teselas de 4224 px | Segmentación de agua en SAR Sentinel-1 | CC BY 4.0 (pesos), MIT (código) | Hugging Face + GitHub |
| Modelos de segmentación de agua Sentinel-1 basados en deep learning (literatura) | Diversas (U-Net, DeepLab, transformers) | no disponible | no disponible | Segmentación de agua en SAR | variable | variable |
| Productos globales de agua (JRC Global Surface Water) | Basados en Landsat óptico | no aplica | 30 m | Cartografía de agua superficial | abierta | Abiertos |

No se dispone de datos comparativos verificables con modelos de la misma categoría en la información proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El modelo se entrenó y evaluó exclusivamente en la cuenca amazónica; no ha sido validado en otros biomas, regiones áridas ni entornos urbanos, por lo que su generalización geográfica es incierta.
- El entrenamiento utilizó Sentinel-1A; las escenas de Sentinel-1C y Sentinel-1D (posteriores a 2025) comparten diseño instrumental pero no formaron parte de los datos de entrenamiento.
- Los ríos de 1-2 píxeles (10-20 m) a menudo no se detectan, lo que subestima la red fluvial de menor orden.
- La vegetación inundada no se cartografía como agua abierta, lo que puede infravalorar la extensión de humedales boscosos.
- Las celdas convectivas de lluvia pueden incrementar la retrodispersión del agua y provocar omisiones; las sombras de radar en zonas montañosas pueden confundirse con agua, para lo cual existe la máscara de sombras SRTM opcional.
- Las máscaras de referencia empleadas en el entrenamiento provienen de otro modelo y arrastran sus propios errores, lo que introduce un sesgo heredado en las etiquetas.
- La licencia CC BY 4.0 exige atribución mediante la cita del artículo de Wagner et al. (2024); el código del repositorio GitHub está bajo MIT, pero los datos de ejemplo contienen datos Copernicus Sentinel modificados (2026).
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- El pipeline de preprocesado depende de ESA SNAP y de `esa_snappy`, lo que añade complejidad de instalación y requisitos de Java en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fabien-Ctrees/sentinel1-water-unet
- Repositorio GitHub (código, notebooks y documentación): https://github.com/fabien-w/sentinel1-water-unet
- Artículo de referencia: Wagner, F. H. et al. (2024), *The Amazon's 2023 Drought: Sentinel-1 Reveals Extreme Rio Negro River Contraction*, Remote Sensing 16(6):1056 — https://doi.org/10.3390/rs16061056
- Organización CTrees: https://ctrees.org
- Apoyo al autor: https://buymeacoffee.com/fwagner
