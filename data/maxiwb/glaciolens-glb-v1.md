# MaxiWb/glaciolens-glb-v1

## Resumen
GlacioLens-GLB-v1 es un modelo de segmentación semántica multimodal para cartografía de lagos glaciares a partir de imágenes ópticas y SAR combinadas con elevación física (DEM). Lo desarrolla MaxiWb como fine-tuning de TerraMind-1.0-large de IBM y ESA, acoplado a un decodificador UPerNet y a una rama de refinamiento espacial propia de 57.249 parámetros. La arquitectura resultante ronda los 319 millones de parámetros y conserva el contexto nativo de 256 x 256 píxeles de TerraMind.

El problema que resuelve es la delimitación fiable de lagos glaciares pequeños y de líneas de costa, un caso históricamente difícil en teledetección de criosfera. Según la model card, alcanza 87,84 % de mIoU de dos clases y 76,76 % de IoU de lago sobre el conjunto GLB TEST (1.913 teselas), y mejora la F1 de contorno en 10,01 puntos porcentuales frente a la referencia TerraMind congelada.

Su relevancia actual radica en que publica pesos, una CLI de predicción sobre GeoTIFF y utilidades de CPU para reproducir las tablas de evaluación, lo que lo convierte en una referencia reproducible para segmentación geospatial con modelos fundacionales de observación de la Tierra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TerraMind-Large (encoder fundacional multimodal para observación de la Tierra) + decodificador UPerNet + rama de refinamiento espacial residual de 57.249 parámetros |
| Parametros totales | Aproximadamente 319 millones (sistema completo según model card) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Contexto espacial nativo de 256 x 256 píxeles; no aplica ventana de tokens de texto |
| Tipos de cuantizacion | No disponible (no se enumeran cuantizaciones oficiales; el repositorio pesa 1,3 GB en pesos) |
| Idiomas soportados | Inglés (en) como idioma declarado; la tarea es visual/geospatial, no textual |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch nativo para TerraTorch (pesos publicados en el repositorio de Hugging Face; no se indica GGUF ni safetensors explícitamente) |

## Arquitectura y entrenamiento
El modelo parte de TerraMind-1.0-large, un encoder fundacional de IBM y ESA para observación de la Tierra que integra de forma nativa modalidades como óptica, SAR y datos físicos de elevación. Sobre él se monta un decodificador UPerNet estándar para segmentación semántica, y se añade una rama residual compacta de 57.249 parámetros que fusiona el detalle local de la imagen con las características activas del decodificador dentro del mismo pase forward. El objetivo es recuperar objetos pequeños y precisar la línea de costa manteniendo la rejilla original de la imagen, con contexto nativo de 256 x 256.

El entrenamiento se realizó como fine-tuning específico de tarea con objetivos de objeto pequeño y negativos duros, además de muestreo suplementario fijo para el problema de lagos glaciares. La model card no detalla el número de tokens, el presupuesto de cómputo, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO (no aplicables habitualmente en segmentación). La evaluación se apoya en Glacial-Lake-Bench (GLB), con 1.912 teselas de validación, 1.913 de test y una cohorte de estrés dependiente GLBC de 1.105 observaciones.

## Capacidades
- Segmentación semántica binaria (lago frente a no lago) sobre teselas de 256 x 256 píxeles.
- Fusión multimodal de imagen óptica, canales SAR almacenados y elevación física (DEM).
- Detección y delineación de lagos glaciares pequeños, con objetivos enteros de 16 a 63 píxeles.
- Refinamiento espacial de contornos y líneas de costa mediante la rama residual integrada.
- Inferencia sobre GeoTIFF mediante CLI incluida en el proyecto.
- Evaluación reproducible en CPU a partir de máscaras públicas guardadas.
- Gestión de negativos duros para reducir falsos positivos en terreno glaciar.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo puramente visual/geospatial.
- Idioma declarado: inglés; la salida es una máscara de segmentación, no texto.

## Casos de uso
- Inventario multitemporal de lagos glaciares: aplicar el modelo sobre series de GeoTIFF históricos para medir expansión o aparición de lagos asociados al retroceso glaciar, aprovechando la segmentación binaria y la CLI de predicción.
- Monitorización de riesgo de inundación por vaciado de lagos glaciares (GLOF): la mejora en F1 de contorno (+10,01 pp frente a TerraMind congelado) permite seguir cambios de área y perímetro que son indicadores tempranos de inestabilidad.
- Cartografía de líneas de costa en zonas de alta montaña: la rama de refinamiento espacial mejora la delimitación de orillas, útil para estudios geomorfológicos que requieren límites precisos sobre la rejilla original.
- Procesado en pipelines de teledetección con TerraTorch: el modelo se carga como componente de TerraTorch, por lo que puede integrarse en flujos existentes de entrenamiento, inferencia y evaluación sobre datos ópticos y SAR.
- Validación reproducible de resultados científicos: las utilidades de CPU reconstruyen las tablas de evaluación desde máscaras públicas, lo que facilita auditorías y comparaciones frente a Cryo-Bench u otros referentes.
- Detección de lagos pequeños en escenas de gran extensión: la recuperación de objetivos de 16 a 63 píxeles (143 de 275 alcanzan al menos el 50 % de cobertura frente a 20 de 275 en la referencia) lo hace adecuado para cribado de teselas donde los lagos ocupan pocos píxeles.
- Análisis de cohortes de estrés: puede emplearse sobre escenas difíciles (cohorte GLBC, 1.105 observaciones) para estimar la degradación esperada antes de desplegar el modelo en producción cartográfica.

## Benchmarks y rendimiento
Datos publicados en la model card (evaluación sobre Glacial-Lake-Bench):

| Poblacion de evaluacion | Teselas / observaciones | mIoU dos clases | IoU de lago |
|---|---:|---:|---:|
| GLB validation | 1.912 | 88,59 % | 78,26 % |
| GLB test | 1.913 | 87,84 % | 76,76 % |
| Cohorte de estrés GLBC (dependiente) | 1.105 | 83,75 % | 69,06 % |

Comparación en objetos pequeños y contornos sobre las mismas teselas de TEST grabadas:

| Medida | TerraMind con encoder congelado | GlacioLens | Cambio |
|---|---:|---:|---:|
| F1 de contorno | 64,22 % | 74,23 % | +10,01 pp |
| Objetivos diminutos con al menos 50 % de cobertura real | 20 / 275 | 143 / 275 | +123 objetivos |

Frente a Cryo-Bench v5 (Tabla VIII-B), la model card sitúa a GlacioLens por encima de las 15 puntuaciones GLB reportadas; el comparador más alto citado es TerraMind con 83,97 %, una diferencia de +3,87 puntos porcentuales. Se advierte que esa comparación con puntuaciones publicadas utiliza entrada DEM adicional y una receta de entrenamiento distinta, mientras que las comparaciones de lagos pequeños y contornos usan la referencia TerraMind congelada. No se publican resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) porque no aplican a este modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con unos 319 millones de parámetros, en FP32 se sitúa en torno a 1,3 GB de pesos más activaciones, y en FP16 aproximadamente la mitad, estimación orientativa no confirmada por el autor.
- GPU recomendadas: no se indican en la documentación; por tamaño, cualquier GPU con 4-8 GB de VRAM es suficiente para inferencia en precisión media.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o superiores, así como en GPUs de datacenter (A100, H100) para procesado por lotes a gran escala.
- Opciones de despliegue: TerraTorch como librería principal; CLI de predicción sobre GeoTIFF incluida en el repositorio; herramientas de CPU para evaluación reproducible. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles. El repositorio de pesos ocupa 1,3 GB y la evaluación se ha validado en CPU para chequeos, pero no se publican cifras de latencia por tesela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto espacial | mIoU GLB TEST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlacioLens-GLB-v1 | ~319 M (sistema completo) | 256 x 256 px | 87,84 % | Apache-2.0 | Pesos en Hugging Face, código en GitHub |
| TerraMind-1.0-large (IBM y ESA) | No disponible en la información | 256 x 256 px nativo | 83,97 % como comparador citado en Cryo-Bench v5 | No disponible en la información | Modelo base con pesos públicos |
| TerraMind con encoder congelado (referencia del proyecto) | No disponible | 256 x 256 px | No reportado en mIoU; F1 de contorno 64,22 %, 20/275 objetivos pequeños | No disponible | Referencia reproducible en el repositorio |
| Otros comparadores de Cryo-Bench v5 (15 puntuaciones GLB) | No disponible | No disponible | Todas inferiores a 87,84 % según el autor | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo deriva de TerraMind entrenado sobre datos de observación de la Tierra y hereda la distribución geográfica y estacional de esos datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí de falsos positivos y negativos en segmentación; la model card menciona análisis de error, falsos positivos y compensaciones de detección en el informe de resultados.
- Limitaciones de contexto o idioma: contexto espacial fijo de 256 x 256 píxeles; el idioma declarado es inglés, pero la tarea es visual. Escenas mayores requieren teselado previo y, por tanto, potenciales artefactos en los bordes de tesela.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación de avisos; los datos de entrenamiento y evaluación (Glacial-Lake-Bench, CC BY 4.0) deben citarse conforme a los avisos de terceros del repositorio.
- Caveats para producción: la comparación con Cryo-Bench v5 usa entrada DEM adicional y receta distinta; las cifras de mejora en lagos pequeños se refieren a la referencia TerraMind congelada, no a todos los comparadores. Las muestras cualitativas de la model card son selecciones ilustrativas, no una muestra estadística.
- Validación limitada: el modelo es un fine-tuning específico para lagos glaciares; no se ha evaluado sobre otras clases de cubierta ni sobre otras tareas de segmentación.
- Sin datos de latencia ni de requisitos hardware oficiales: habrá que medirlos antes de desplegar en pipelines de producción a gran escala.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MaxiWb/glaciolens-glb-v1
- Árbol de archivos de pesos: https://huggingface.co/MaxiWb/glaciolens-glb-v1/tree/main
- Repositorio GitHub GlacioLens: https://github.com/AliSajedifar/GlacioLens
- Resultados: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/docs/results.md
- Reproducción de resultados: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/results/reproduction/README.md
- Demo con ejemplos reales: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/docs/native_demo.md
- Método: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/docs/method.md
- Visión general del proyecto: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/docs/project_overview.md
- Avisos de terceros y atribución de datos: https://github.com/AliSajedifar/GlacioLens/blob/2fdbec953d76e75a6eab0ca2426f004da82b8636/THIRD_PARTY_NOTICES.md
- Dataset Glacial-Lake-Bench: https://zenodo.org/records/17917359
- Cryo-Bench v5 (comparativa de referencia): https://arxiv.org/html/2603.01576v5
- Modelo base TerraMind-1.0-large: https://huggingface.co/ibm-esa-geospatial/TerraMind-1.0-large
