# aai-institute/streuobst-sam2.1-25cm

## Resumen

Streuobst-sam2.1-25cm es un modelo de segmentación de imágenes desarrollado por el appliedAI Institute for Europe (aai-institute) dentro de su proyecto qgis-segment. Se trata de un ajuste fino de SAM 2.1 en su variante hiera-b+ de Meta, especializado en detectar Streuobstwiesen (prados de frutales tradicionales) en ortofotografías aéreas RGB de la región de Neckar-Alb, en Baden-Wurtemberg (Alemania).

El modelo parte del checkpoint `sam2.1_hiera_base_plus.pt` (80,9 millones de parámetros) y solo se reentrena el codificador de imágenes (69,1 millones de parámetros, todos los pesos, sin adaptadores); el codificador de prompts y el decodificador de máscaras permanecen tal y como los publicó Meta. La entrada es un mosaico RGB de 1024 x 1024 píxeles a 0,25 m/píxel (256 m x 256 m sobre el terreno), y la salida es una puntuación de orquídea por píxel.

La relevancia actual del modelo reside en su aplicación práctica: es el modelo por defecto del plugin de QGIS del proyecto, que localiza estos prados en imágenes aéreas para su inventario y seguimiento. Sobre el vuelo de 2025 del LGL alcanza un IoU agrupado de 0,601 en una región de calibración no vista durante el entrenamiento, frente a 0,552 de la versión anterior entrenada solo con el vuelo de 2017.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 hiera-b+ (codificador de imágenes Hiera con cuello de pirámide de características, codificador de prompts y decodificador de máscaras) |
| Parametros totales | 80,9 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 1024 x 1024 píxeles) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state dict (`.pt`), float32, 324 MB |
| Parametros entrenados | 69,1 millones (solo el codificador de imágenes) |
| Resolución de entrada | 1024 x 1024 px a 0,25 m/px (256 m x 256 m en el terreno) |
| Prompt | una caja delimitadora que cubre todo el mosaico |
| Salida | puntuación de orquídea por píxel (logit); orquídea si la puntuación supera 0 |

## Arquitectura y entrenamiento

La arquitectura es SAM 2.1 en tamaño hiera-b+, con un codificador de imágenes Hiera y cuello de pirámide de características de 69,1 millones de parámetros, más un codificador de prompts y un decodificador de máscaras que se mantienen congelados tal y como los publicó Meta. Los módulos de memoria de vídeo no se utilizan para imágenes individuales. El ajuste fino entrena únicamente el codificador de imágenes, con todos los pesos y sin adaptadores.

El entrenamiento se realizó sobre 1.778 km² del Regionalverband Neckar-Alb (RVNA), utilizando dos vuelos de ortofotos digitales del LGL (2017 y 2025) remuestreados bilinealmente a 0,25 m/px, con la encuesta de orquídeas del RVNA de 2021 (13.083 polígonos) como referencia rasterizada. Se usaron 27.936 pasos de optimizador con lote de 4 mosaicos (112.000 vistas de mosaico), una NVIDIA Tesla V100-SXM2 de 32 GB, precisión mixta (float16 autocast), optimizador AdamW con weight decay 0,1, tasa de aprendizaje 5,5e-5 con decaimiento coseno hasta 5,5e-6, decaimiento por capas de 0,87 por bloque del codificador y recorte de gradiente con norma global 0,1. La función de pérdida combina entropía cruzada binaria por píxel (peso 29,75) y Dice (peso 1), aplicada tanto sobre el prompt de caja como sobre un paso simulado de clic de corrección; en los mosaicos sin orquídeas la entropía cruzada se aplica con un peso de 0,3 respecto a un mosaico con orquídeas. El tiempo de pared fue de aproximadamente 5,4 horas con validación periódica.

La separación entre entrenamiento, calibración y prueba se dibuja sobre el terreno, no por mosaico, de modo que ninguna parcela aparece en dos conjuntos: 1.778 km² de entrenamiento (27.133 mosaicos, 6.541 con orquídeas), 123 km² de sonda de entrenamiento, 113 km² de calibración y 113 km² de prueba reservada, con un búfer de 256 m alrededor de los bloques de calibración y prueba que no se usa para nada.

## Capacidades

- Segmentación de imágenes aéreas RGB para detectar prados de frutales tradicionales (Streuobstwiesen).
- Segmentación guiada por prompt de caja delimitadora que cubre todo el mosaico de entrada.
- Salida de puntuación por píxel (logit) con polaridad positiva para orquídea, umbral de decisión configurable.
- Manejo de mosaicos sin orquídeas: el modelo aprende a devolver vacío en ellos.
- Paso simulado de clic de corrección durante el entrenamiento, lo que permite refinar la máscara con clics adicionales.
- Integración con el plugin de QGIS del proyecto qgis-segment, el servicio de inferencia y la interfaz de línea de comandos.
- Capacidades multilingües: no aplica (modelo de visión).
- Tool calling / function calling: no aplica.
- Modo thinking, visión general, audio: no disponible; el modelo está especializado en un único dominio de teledetección.

## Casos de uso

- Inventario de prados de frutales tradicionales: el modelo segmenta automáticamente las Streuobstwiesen en ortofotos aéreas de 0,25 m/px, lo que permite generar inventarios actualizados a escala regional sin digitalización manual.
- Seguimiento temporal de la superficie de orquídeas: al funcionar sobre los vuelos de 2017 y 2025 del LGL, permite comparar la evolución de la superficie de estos hábitats entre ambas fechas y detectar pérdidas o ganancias.
- Integración en el plugin de QGIS: el modelo es el predeterminado del plugin qgis-segment, de modo que técnicos y planificadores pueden ejecutar la segmentación directamente en su entorno SIG habitual.
- Planificación de conservación y subvenciones agrícolas: la identificación precisa de parcelas de frutales tradicionales sirve para orientar ayudas agroambientales y programas de conservación del paisaje.
- Procesamiento por lotes a escala comarcal: con mosaicos de 256 m y una cuadrícula fija compartida entre vuelos, se pueden procesar grandes extensiones de forma sistemática mediante el servicio de inferencia o la CLI.
- Investigación en teledetección: el modelo y su partición de datos por terreno sirven como referencia reproducible para evaluar técnicas de segmentación de coberturas arbóreas en imágenes aéreas.
- Control de calidad asistido por clic: el paso de corrección con clic permite a un operador refinar máscaras dudosas sobre la salida inicial del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos a través del procesamiento propio del plugin sobre la región de calibración y la prueba reservada:

| Region | Vuelo | IoU agrupado (este modelo) | IoU agrupado (version anterior) |
|---|---|---|---|
| Calibracion (no vista en entrenamiento) | 2025 | 0,601 | 0,552 |
| Prueba reservada | 2025 | 0,582 | 0,514 |
| Prueba reservada | 2017 | 0,616 | 0,622 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de segmentación de imágenes y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 324 MB en float32; con activaciones para mosaicos de 1024 x 1024 px se estima un consumo moderado, aunque no se especifica una cifra exacta en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA Tesla V100-SXM2 de 32 GB; para inferencia es suficiente una GPU mucho menor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos unos pocos GB de VRAM, dado el tamaño reducido del modelo (80,9 M de parámetros).
- Opciones de despliegue: el proyecto ofrece un servicio de inferencia propio, una interfaz de línea de comandos (`python -m streuobst.inference.inference --model sam2.1-25cm`) y el plugin de QGIS; la carga se realiza con `streuobst.inference.model_specs.load_model("sam2.1-25cm")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| streuobst-sam2.1-25cm | 80,9 M (69,1 M entrenados) | 1024 x 1024 px a 0,25 m/px | IoU 0,601 en calibracion (vuelo 2025) | Apache-2.0 | Hugging Face |
| SAM 2.1 hiera-b+ (Meta, base) | 80,9 M | 1024 x 1024 px | No especializado en orquídeas; sin datos de IoU en este dominio | Apache-2.0 | Hugging Face |
| Version anterior del proyecto (solo vuelo 2017) | no disponible | 1024 x 1024 px a 0,25 m/px | IoU 0,552 en calibracion (vuelo 2025) | Apache-2.0 | No disponible |

No se dispone de datos de otros modelos comparables de segmentación de orquídeas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la detección de prados de frutales tradicionales en ortofotos RGB de la región de Neckar-Alb; su generalización a otras regiones, sensores o resoluciones no está garantizada.
- La entrada debe ser un mosaico RGB de 1024 x 1024 px a 0,25 m/px; las imágenes de otras resoluciones deben remuestrearse, lo que puede afectar al rendimiento.
- El prompt es siempre una caja que cubre todo el mosaico; no se ha validado su comportamiento con otros tipos de prompt.
- Riesgo de falsos positivos y negativos en parcelas con coberturas arbóreas similares (otros tipos de árboles, setos, bosques) o en mosaicos con mezcla de usos del suelo.
- La separación de datos por terreno mitiga la fuga de información, pero el rendimiento en regiones fuera del RVNA no se ha evaluado.
- Sesgos conocidos: no se documentan sesgos específicos más allá de la dependencia del dominio geográfico y del tipo de imagen aérea.
- Licencia Apache-2.0, que permite uso comercial; deben conservarse los archivos `LICENSE` y `NOTICE` con cada copia de los pesos.
- El modelo base SAM 2.1 y sus módulos de memoria de vídeo no se utilizan para imágenes individuales; el modelo no está pensado para vídeo.
- No se han publicado resultados de latencia, throughput ni cuantización, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aai-institute/streuobst-sam2.1-25cm
- Modelo base SAM 2.1 hiera-b+ de Meta: https://huggingface.co/facebook/sam2.1-hiera-base-plus
- Paper de SAM 2 (Ravi et al., 2024, "SAM 2: Segment Anything in Images and Videos"): no disponible en la información proporcionada
- Repositorio del proyecto qgis-segment: no disponible (el autor indica que se enlazará cuando sea público)
- Plugin de QGIS del proyecto: no disponible en la información proporcionada
- Datos de ortofotos del LGL (open data de Baden-Wurtemberg): no disponible en la información proporcionada
