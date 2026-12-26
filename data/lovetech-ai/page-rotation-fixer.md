# lovetech-ai/page-rotation-fixer

## Resumen

`lovetech-ai/page-rotation-fixer` es un sistema de orientación y enderezado (deskew) de páginas escaneadas desarrollado por LoveTech AI, empaquetado como un modelo de Hugging Face con pipeline `image-to-image` y etiquetado como `vision` + `document-ai`. Combina dos etapas: una clasificación de cuarto de vuelta sobre 360 grados (0, 90, 180 y 270 grados) mediante modelos neuronales equivariantes a C4, y un estimador determinista de enderezado fino en el rango de más o menos 15 grados basado en FFT y ajuste de líneas, sin pesos neuronales. Está construido sobre `timm/vit_large_patch16_dinov3.lvd1689m` como modelo base.

La etapa gruesa se ofrece en dos variantes: `accurate` (ViT-L/16 DINOv3 adaptado al dominio más cabezal de "uprightness" C4 y zoom de texto disperso, con 304,8 M de parámetros y 612,9 MB en safetensors) y `fast` (una CNN residual depthwise equivariante a C4 de 880 K parámetros y 3,53 MB). El sistema está pensado para pipelines de OCR y digitalización archivística de libros históricos de los siglos XVI a XIX, obras de referencia multicolumna y escaneos de mesa plana con bordes oscuros inclinados.

Su relevancia actual radica en que sustituye la orientación y el enderezado heurísticos por una combinación de red equivariante y algoritmos deterministas con errores medios absolutos inferiores a 0,1 grados en conjuntos de evaluación ciegos, con latencias de milisegundos en CPU para la etapa fina y de decenas de milisegundos en GPU para la gruesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etapa 1: ViT-L/16 DINOv3 adaptado al dominio con cabezal de orientación C4 (modo `accurate`), o CNN residual depthwise equivariante a C4 (modo `fast`). Etapa 2: algoritmos deterministas (FFT espectral, ajuste de líneas, detección de trazo) sin pesos neuronales |
| Parametros totales | 304,8 M (modo `accurate`, ViT-L/16 + cabezal C4); 880 K (modo `fast`, CNN C3); 0 en modo `fine`-only |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe (etiqueta declarada); el modelo opera sobre imagen de documento, con soporte de texto histórico y tipos modernos |
| Licencia | Apache-2.0 con atribución obligatoria en `NOTICE` para código, F7/F8/F9, C4 y pesos CNN C3; licencia Meta DINOv3 para los pesos ViT C1 |
| Formato de pesos | safetensors (612,9 MB para `accurate`, 3,53 MB para `fast`) |
| Rango angular total | 360 grados: cuartos de vuelta 0/90/180/270 más enderezado continuo de más o menos 15 grados |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | `timm/vit_large_patch16_dinov3.lvd1689m` |

## Arquitectura y entrenamiento

La etapa 1 (`coarse`) resuelve el problema de rotación de cuarto de vuelta mediante dos implementaciones alternativas. La variante `accurate` (C1 + C4) parte de un ViT-L/16 de DINOv3 adaptado al dominio, con un cabezal de orientación equivariante a C4 y una técnica denominada "Sparse Text Zoom" que refuerza la señal de texto antes de clasificar. La variante `fast` (C3) es una CNN residual depthwise 880 K parámetros diseñada para ser equivariante al grupo C4, sin ViT ni dependencias pesadas, con modo CPU opcional. El autor declara además una opción `coarse="none"` que elimina por completo la primera etapa para páginas que ya se encuentran dentro de más o menos 15 grados, sin pesos ni dependencias de PyTorch o timm.

La etapa 2 (`fine deskew`) es un conjunto de estimadores deterministas sin pesos neuronales: `spectral` (F7, por defecto, basado en FFT), `line_fit` (F8, orientado a columnas históricas) y `stroke` (F9, para tipografía o tramas regulares). El autor afirma que estos métodos superan a una línea base de ViT de 303 M parámetros en GPU (0,079 grados frente a 0,1126 grados MAE en columnas históricas; 0,00376 grados frente a 0,0554 grados en recortes tipográficos ciegos). No se han publicado detalles sobre el número de tokens de entrenamiento, composición del dataset ni la existencia de fases de RLHF o DPO; el modelo base DINOv3 es un extractor de características self-supervised y no un modelo generativo de lenguaje.

## Capacidades

- Detección de orientación de página en los cuatro cuartos de vuelta (0, 90, 180 y 270 grados) con salida de confianza.
- Enderezado fino continuo en el rango de más o menos 15 grados (evaluación amplia declarada hasta más o menos 14,5 grados en recortes tipográficos).
- Resistencia a marcos de escáner distractores y bordes oscuros inclinados: el autor reporta 0,0012 grados MAE en un contrafactual de marco de escáner opuesto y 0,000 de confianza media en 32 controles de ruido sin texto.
- Procedimiento completo de imagen a imagen: recibe el escaneo y devuelve la página corregida.
- Modo de inferencia ligero (`coarse="fast"`) apto para CPU, y modo solo fino (`coarse="none"`) sin dependencias de aprendizaje profundo.
- Procesamiento multilingüe de documentos, con validación específica en columnas históricas de los siglos XVI a XIX y en tipografía moderna, no solo en inglés.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de la visión documental.

## Casos de uso

- Digitalización de archivos históricos: el sistema corrige páginas con rotaciones arbitrarias de 0, 90, 180 o 270 grados y añade un enderezado fino de 0,079 grados MAE en columnas históricas, lo que reduce los errores de segmentación de líneas antes del OCR.
- Libros manuscritos o impresos antiguos con bordes de escáner inclinados: la inmunidad de 0,0012 grados MAE reportada frente a marcos distractores permite procesar lotes sin máscaras manuales.
- Pipeline de OCR de producción: al ser un módulo `image-to-image` con latencias de 15-39 ms en RTX 3090 para la etapa gruesa y 23-54 ms en CPU para la etapa fina, puede insertarse como paso de preprocesado previo a Tesseract, EasyOCR o motores OCR basados en transformadores.
- Normalización de escaneos tipográficos modernos: la configuración `stroke` (F9) alcanza 0,00376 grados MAE en recortes ciegos con inclinación de más o menos 14,5 grados, adecuada para recortes de libros de referencia y cuadros tabulares.
- Detección de orientación en aplicaciones de mobile capture o digitalización de oficina: la variante C3 de 880 K parámetros y 3,53 MB puede desplegarse en CPU o GPU de gama baja, con 97,25% de precisión en páginas limpias y 96,19% en inclinaciones de más o menos 5 grados.
- Control de calidad archivístico: la confianza de la etapa fina permite marcar lotes con posible ausencia de texto (controles sin texto arrojaron confianza media 0,000), útil para filtrar páginas en blanco o con ruido de escaneo.

## Benchmarks y rendimiento

Según los resultados declarados por el autor (model-index de la model card, sin verificación oficial):

| Tarea | Conjunto de evaluación | Métrica | Valor |
|---|---|---|---|
| Orientación gruesa 360 grados (0/90/180/270) | Frozen Book-Disjoint Real Page Suite (400 limpias) | C1+C4 Accurate Clean Accuracy | 100,0% |
| Orientación gruesa 360 grados | Frozen Book-Disjoint Real Page Suite (236 ±5 grados) | C1+C4 Accurate ±5° Skewed Accuracy | 100,0% |
| Orientación gruesa 360 grados | Frozen Book-Disjoint Real Page Suite (400 limpias) | C3 Fast CNN Clean Accuracy | 97,25% |
| Orientación gruesa 360 grados | Frozen Book-Disjoint Real Page Suite (236 ±5 grados) | C3 Fast CNN ±5° Skewed Accuracy | 96,19% |
| Deskew ciego fino y amplio (±15 grados) | Locked Blind Evaluation, 480 columnas históricas no vistas | F8 Line Fit MAE (grados) | 0,07901 |
| Deskew ciego fino y amplio (±15 grados) | Locked Blind Evaluation, 480 columnas históricas no vistas | F7 Spectral MAE (grados) | 0,09438 |
| Deskew ciego fino y amplio (±15 grados) | Locked Blind Evaluation, 384 recortes tipográficos no vistos ±14,5 grados | F9 Stroke MAE (grados) | 0,00376 |
| Deskew ciego fino y amplio (±15 grados) | Locked Blind Evaluation, 384 recortes tipográficos no vistos ±14,5 grados | F7 Spectral MAE (grados) | 0,0103 |

Comparativas declaradas por el autor en la model card: F8 achieves 72,1% de las 480 columnas ciegas con error ≤ 0,05 grados (mediana 0,0236 grados) y F9 logra 99,5% de los 384 recortes con error ≤ 0,05 grados (mediana 0,00172 grados). El autor menciona asimismo una línea base de ViT en GPU con 0,1126 grados MAE en columnas históricas y 0,0554 grados en recortes tipográficos.

## Requisitos de hardware

- Memoria: no se publica un valor explícito de VRAM; el ViT-L/16 de 304,8 M parámetros en safetensors ocupa 612,9 MB de pesos, y la variante CNN C3 ocupa 3,53 MB.
- GPU recomendadas: el autor cita una RTX 3090 para los tiempos de inferencia medidos (etapa gruesa 15-39 ms). No se detallan ejecuciones en A100, H100 ni en otras gamas.
- GPU de consumidor: la variante `fast` (CNN de 880 K parámetros) está diseñada para funcionar en CPU o GPU de gama baja; la etapa fina (F7/F8/F9) es solo CPU con tiempos de 23-54 ms. La variante `accurate` con ViT-L/16 queda por confirmar en GPU de consumidor con 8-12 GB; el autor solo especifica que usa `device="auto"` por defecto.
- Opciones de despliegue: el script empaquetado `page_rotation_fixer.py` soporta el pipeline completo en Python. La etapa fina no requiere PyTorch ni timm en modo `coarse="none"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión dedicado), ni soporte XTTS/TensorRT en la información disponible.
- Latencia: etapa 1 gruesa 15-39 ms en RTX 3090 (C3 a C1+C4); etapa 2 fina 23-54 ms en CPU. Un caso de extremo a extremo con RTX 3090 más CPU reporta 132 ms en la demostración de la model card. El rendimiento (throughput) no está disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Rango | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| `lovetech-ai/page-rotation-fixer` (C1+C4 + F8) | Sistema híbrido neural más algorítmico | 304,8 M (accurate) / 880 K (fast) | 360 grados y ±15 grados | Apache-2.0 con NOTICE, más DINOv3 para el ViT | 100,0% en orientación limpia y 0,079 grados MAE en columnas históricas | Hugging Face, safetensors |
| Baseline ViT GPU citado por el autor | ViT de 303 M | 303 M | ±15 grados | No disponible | 0,1126 grados MAE (columnas históricas) y 0,0554 grados (recortes tipográficos) | No disponible (línea base interna) |
| Alternativas de detección de orientación de documentos en el ecosistema | Clasificadores o regresores sobre CNN o ViT, tipo PaddleOCR, docTR | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: la búsqueda web realizada no ha devuelto resultados sobre modelos comparables concretos; los únicos datos de comparación disponibles son los de la propia model card. La celda de alternativas del ecosistema se mantiene como "no disponible" por falta de información fiable.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente publicada.
- El tamaño y la composición de los conjuntos de evaluación son limitados (400 y 236 páginas limpias y con inclinación de ±5 grados; 480 columnas históricas; 384 recortes tipográficos), y los nombres de los conjuntos son específicos del autor, considerados "custom".
- El rendimiento fuera de páginas históricas occidentales (16th-19th c.) o tipografía moderna no está documentado; no hay mención a idiomas no latinos ni a escrituras verticales.
- Los datos de entrenamiento, número de tokens, composición del dataset y posible ajuste fino adicional no se han publicado.
- La licencia combinada Apache-2.0 más Meta DINOv3 para los pesos ViT impone obligaciones de atribución (archivo `NOTICE`) y condiciones específicas para el componente DINOv3; el uso comercial del ViT queda sujeto a la licencia DINOv3, no solo a Apache-2.0.
- La confianza de los clasificadores puede ser alta en dominios distintos a los evaluados (por ejemplo, documentos manuscritos con tinta degradada o páginas sin estructura textual), ya que el autor solo documenta controles de ruido sin texto con confianza media 0,000.
- Riesgo de alucinación de orientación o de ángulo elevado fuera de rango cuando la página no contiene texto detectable, según los propios controles del autor.
- No hay datos de VRAM máxima ni de coste de pico en GPU, lo que dificulta planificar despliegues en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/page-rotation-fixer
- Archivo de licencia y atribuciones: https://huggingface.co/lovetech-ai/page-rotation-fixer/blob/main/NOTICE
- Licencia DINOv3: https://huggingface.co/lovetech-ai/page-rotation-fixer/blob/main/LICENSE-DINOV3
- Modelo base: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Repositorio del autor: no disponible (solo el espacio de Hugging Face)
- Paper: no disponible
- Demo: no disponible (se citan visualizaciones en `assets/before_after_showcase.png` dentro del repositorio del modelo)
- Resultado de búsqueda web: https://en.wikipedia.org/wiki/Main_Page (sin relación con el modelo; descartado)
