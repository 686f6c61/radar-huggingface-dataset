# lovetech-ai/page-rotation-fixer

## Resumen

`lovetech-ai/page-rotation-fixer` es un sistema de dos etapas para la correccion automatica de orientacion y enderezado (deskew) de paginas escaneadas, desarrollado por LoveTech AI. Resuelve un problema clasico en pipelines de OCR y digitalizacion de archivos: las paginas escaneadas llegan rotadas en multiplos de 90 grados (0, 90, 180, 270) y con inclinaciones finas de hasta ±15 grados, lo que degrada gravemente el reconocimiento de texto.

La primera etapa (orientacion gruesa, 360 grados) emplea dos variantes: una version precisa basada en un ViT-L/16 DINOv3 adaptado al dominio con una cabeza C4-equivariante y zoom de texto disperso (304,8 millones de parametros, 612,9 MB en safetensors), y una version rapida basada en una CNN residual depthwise C4-equivariante de solo 880.000 parametros (3,53 MB). La segunda etapa (deskew fino, ±15 grados) no usa pesos neuronales: son estimadores puramente de CPU basados en Fourier espectral, ajuste de lineas y trazos, con errores medios de 0,0038 a 0,079 grados en benchmarks ciegos.

El modelo es relevante porque combina precision casi perfecta en la deteccion de cuarto de vuelta (100% declarado en el conjunto congelado) con una etapa fina que no requiere GPU y que supera a baselines ViT en GPU, todo bajo licencias permisivas (Apache-2.0 para el codigo y los pesos CNN, licencia DINOv3 de Meta para los pesos ViT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: ViT-L/16 DINOv3 adaptado (C1+C4) o CNN residual depthwise C4-equivariante (C3) para orientacion gruesa; estimadores CPU de Fourier, ajuste de lineas y trazos para deskew fino |
| Parametros totales | 304,8 M (variante precisa C1+C4); 880 K (variante rapida C3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (el modelo opera sobre imagenes de documentos, independiente del idioma del texto) |
| Licencia | Apache-2.0 con atribucion obligatoria (NOTICE) para codigo, F7/F8/F9, C4 y pesos CNN C3; licencia DINOv3 de Meta para los pesos ViT C1 |
| Formato de pesos | safetensors (612,9 MB para C1+C4; 3,53 MB para C3) |

## Arquitectura y entrenamiento

El sistema se organiza en dos etapas independientes. La etapa 1 (orientacion gruesa de 360 grados) clasifica la pagina en uno de cuatro cuartos de vuelta (0, 90, 180, 270 grados en sentido horario). La variante precisa C1+C4 parte de un ViT-L/16 DINOv3 preentrenado por Meta (`timm/vit_large_patch16_dinov3.lvd1689m`), adaptado al dominio de documentos, con una cabeza de "uprightness" C4-equivariante y un mecanismo de zoom de texto disperso que concentra la atencion en regiones con texto. La variante rapida C3 es una CNN residual depthwise standalone, tambien C4-equivariante, sin dependencia de ViT ni de timm, pensada para entornos con pocos recursos.

La etapa 2 (deskew fino de ±15 grados) no tiene pesos neuronales: son tres estimadores puramente de CPU. `spectral` (F7, por defecto) usa analisis de Fourier; `line_fit` (F8) ajusta lineas de texto, optimizado para columnas historicas; `stroke` (F9) analiza trazos, optimizado para tipografia regular y marcos. Esta etapa se puede usar sola (`coarse="none"`) para paginas ya dentro de ±15 grados, con cero dependencia de PyTorch o timm.

No se detallan en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se empleo RLHF o DPO (no aplica a un modelo de vision). La model card menciona evaluaciones sobre un "Frozen Book-Disjoint Real Page Suite" (400 paginas limpias y 236 pruebas con inclinacion de ±5 grados) y un "Locked Blind Evaluation" con 480 columnas historicas no vistas y 384 recortes tipograficos no vistos.

## Capacidades

- Deteccion de orientacion gruesa en 360 grados: clasifica paginas en 0, 90, 180 o 270 grados en sentido horario.
- Deskew fino continuo en el rango de ±15 grados, con precision sub-grado (MAE de 0,0038 a 0,079 grados en benchmarks ciegos).
- Tres modos de deskew fino seleccionables segun el tipo de documento: espectral (general), ajuste de lineas (columnas historicas) y trazos (tipografia regular y marcos).
- Resistencia a bordes de escaner oscuros y ruido: en pruebas contrafactuales de marco de escaner, MAE de 0,0012 grados; en 32 controles de ruido sin texto, confianza media de 0,000.
- Procesamiento multilingue: al operar sobre la imagen del documento, es independiente del idioma del texto.
- Modo "solo fino" (`coarse="none"`) sin dependencias de PyTorch ni timm, para paginas ya casi rectas.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision generativa: es un modelo discriminativo de clasificacion y transformacion de imagen.

## Casos de uso

- Digitalizacion de archivos historicos (siglos XVI-XIX): el pipeline corrige primero la orientacion gruesa con C1+C4 y luego aplica `line_fit` (F8) para enderezar columnas historicas con MAE de 0,079 grados, mejorando la tasa de acierto del OCR posterior en libros escaneados con encuadernacion irregular.
- Preprocesado en pipelines de OCR industrial: integrado antes de motores como Tesseract o modelos de vision-lenguaje, reduce errores de reconocimiento al normalizar la orientacion de lotes de escaneos de flatbed con bordes oscuros inclinados.
- Procesamiento de libros y revistas con tipografia moderna: con `stroke` (F9) se alcanza un MAE de 0,00376 grados en recortes tipograficos, adecuado para digitalizacion de referencia multicolumna donde la precision sub-grado es critica.
- Despliegue en entornos sin GPU: la etapa fina (F7/F8/F9) corre en CPU en 23-54 ms, y la variante rapida C3 (3,53 MB) permite orientacion gruesa en dispositivos con recursos limitados, como servidores de digitalizacion o Raspberry Pi.
- Correccion de lotes escaneados con orientacion mixta: el modo 360 grados gestiona paginas que llegan en cualquier cuarto de vuelta, comun en escaneos de libros donde algunas paginas se introducen al reves o de lado.
- Control de calidad en digitalizacion masiva: la salida de confianza permite descartar imagenes sin texto (confianza 0,000 en controles de ruido) y marcar paginas problematicas para revision manual.
- Normalizacion previa a la extraccion de metadatos o segmentacion de layout: paginas enderezadas con precision sub-grado facilitan la deteccion de columnas, tablas y regiones de texto en etapas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| Clasificacion de orientacion gruesa (0/90/180/270) | C1+C4 precision limpia (400 paginas) | 100,0% |
| Clasificacion de orientacion gruesa | C1+C4 precision con inclinacion ±5 grados (236 pruebas) | 100,0% |
| Clasificacion de orientacion gruesa | C3 CNN precision limpia | 97,25% |
| Clasificacion de orientacion gruesa | C3 CNN precision con inclinacion ±5 grados | 96,19% |
| Deskew fino ciego (±15 grados) | F8 line_fit MAE, 480 columnas historicas ciegas | 0,07901 grados |
| Deskew fino ciego | F7 spectral MAE, 480 columnas historicas ciegas | 0,09438 grados |
| Deskew fino ciego | F9 stroke MAE, 384 recortes tipograficos ±14,5 grados | 0,00376 grados |
| Deskew fino ciego | F7 spectral MAE, 384 recortes tipograficos ±14,5 grados | 0,0103 grados |

La model card anade datos adicionales no incluidos en el model-index: C1+C4 con 100,0% en holdout real (64/64); C3 con 100,0% en Hist28 (112/112), holdout real (64/64) y sintetico (128/128); F8 con 72,1% de casos ≤ 0,05 grados y mediana de 0,0236 grados; F9 con 99,5% ≤ 0,05 grados y mediana de 0,00172 grados; comparacion frente a baseline ViT en GPU de 0,1126 grados (columnas historicas) y 0,0554 grados (tipografia). Latencia en estado estacionario: etapa fina en CPU 23-54 ms; etapa gruesa en RTX 3090 aproximadamente 15-39 ms.

## Requisitos de hardware

- VRAM para la etapa gruesa C1+C4: el checkpoint ocupa 612,9 MB en safetensors; la inferencia en GPU requiere aproximadamente 1-2 GB de VRAM segun el batch y la resolucion de entrada (estimacion, no disponible en la model card).
- VRAM para la etapa gruesa C3: 3,53 MB de pesos; cabe en cualquier GPU consumer e incluso en CPU.
- Etapa fina (F7/F8/F9): 0 MB de pesos neuronales, puramente CPU.
- GPU recomendadas: la model card reporta latencias con RTX 3090 (15-39 ms para etapa gruesa). Cualquier GPU con al menos 2 GB de VRAM puede ejecutar C1+C4; C3 y la etapa fina funcionan en CPU.
- Cabe en GPU consumer: si, en RTX 3090, RTX 4090, RTX 3060 y similares; C3 y la etapa fina caben en cualquier equipo sin GPU dedicada.
- Opciones de despliegue: el paquete incluye `page_rotation_fixer.py`; la etapa fina no requiere PyTorch ni timm; la etapa gruesa C1+C4 requiere PyTorch y timm (DINOv3); C3 es standalone. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: etapa fina 23-54 ms en CPU; etapa gruesa 15-39 ms en RTX 3090; casos de showcase end-to-end (RTX 3090 + CPU) entre 98 y 132 ms por pagina.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos alternativos de deteccion de orientacion y deskew. La model card solo menciona un baseline ViT en GPU con MAE de 0,1126 grados (columnas historicas) y 0,0554 grados (tipografia), frente a los 0,0790 y 0,00376 grados del sistema propuesto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lovetech-ai/page-rotation-fixer | 304,8 M (C1+C4) / 880 K (C3) | No aplica | 100% orientacion; MAE 0,0038-0,079 grados | Apache-2.0 + DINOv3 | Hugging Face |
| Baseline ViT en GPU (mencionado en model card) | No disponible | No aplica | MAE 0,0554-0,1126 grados | No disponible | No disponible |
| Alternativas de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo cubre orientacion y deskew; no realiza OCR, segmentacion de layout ni correccion de perspectiva.
- La etapa fina esta limitada a ±15 grados; inclinaciones mayores deben resolverse con la etapa gruesa o con otra herramienta.
- La variante C1+C4 depende de la licencia DINOv3 de Meta para sus pesos ViT, con condiciones distintas a Apache-2.0; es necesario revisar `LICENSE-DINOV3` antes de uso comercial.
- El uso de la parte Apache-2.0 exige atribucion obligatoria a LoveTech AI mediante el fichero `NOTICE`.
- No se dispone de informacion sobre sesgos, comportamiento con idiomas no latinos, documentos manuscritos o tipos de pagina distintos a los evaluados (libros historicos y tipografia moderna).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- No se especifican requisitos de resolucion de entrada ni preprocesado detallado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/page-rotation-fixer
- Licencia y aviso: https://huggingface.co/lovetech-ai/page-rotation-fixer/blob/main/NOTICE
- Modelo base DINOv3: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Codigo del pipeline: `page_rotation_fixer.py` (incluido en el repositorio de Hugging Face)
- Imagenes de benchmarks y showcase: `assets/benchmark_overview.png`, `assets/before_after_showcase.png` (en el repositorio de Hugging Face)
