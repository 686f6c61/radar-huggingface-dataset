# Dastitwa/knee-oa-grading

## Resumen

Knee OA Grader es un modelo de clasificación de imágenes médicas desarrollado por Dastitwa que estima la severidad de la artrosis de rodilla (osteoarthritis, OA) a partir de una radiografía frontal de una articulación. Se trata de un ConvNeXt-Tiny preentrenado en ImageNet y ajustado sobre 5.778 radiografías de rodilla del Osteoarthritis Initiative (OAI) con grados Kellgren-Lawrence (KL) anotados. El modelo produce una puntuación continua de severidad entre 0 y 4, el grado KL discreto y un mapa de calor Grad-CAM que indica las regiones de la imagen que influyeron en la predicción.

La relevancia del modelo reside en su formulación como regresión ordinal: en lugar de clasificar directamente en cinco clases, predice cuatro probabilidades acumuladas P(KL > 0), P(KL > 1), P(KL > 2) y P(KL > 3), de modo que el grado se obtiene contando cuántas superan 0,5 y la severidad como su suma. Esta aproximación respeta el orden natural de la escala KL y permite obtener una medida continua de progresión. El modelo se distribuye como un único archivo ONNX de 112 MB (opset 20) que ya incorpora el promediado con la imagen espejo y el cálculo del Grad-CAM, por lo que no requiere PyTorch para su ejecución.

El proyecto es un prototipo de investigación académica que reimplementa y mejora el método de Belton et al. (2025), y el propio autor advierte explícitamente de que no es un dispositivo médico ni ha sido validado clínicamente. La licencia es MIT, lo que permite uso comercial y modificación, pero las restricciones regulatorias de software médico siguen aplicando con independencia de la licencia del código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (CNN), preentrenada en ImageNet y ajustada con regresión ordinal |
| Parametros totales | no disponible (ConvNeXt-Tiny ronda los 28 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible (se distribuye un único archivo ONNX float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 20, archivo `knee_oa.onnx`, 112 MB) |

## Arquitectura y entrenamiento

La red es un ConvNeXt-Tiny con cabeza de cuatro salidas ordinales. Cada imagen de entrada se promedia con su versión espejo (test-time augmentation horizontal) antes de pasar por la red, y el archivo ONNX incluye además el cálculo del Grad-CAM como segunda salida. La entrada es un recorte cuadrado de una rodilla, convertido a escala de grises de 8 bits y replicado a tres canales, normalizado con las medias y desviaciones estándar de ImageNet, y redimensionado a 224 × 224. El preprocesado debe replicar el del entrenamiento: recorte cuadrado centrado de 0,85 × la altura para imágenes anchas, conversión correcta de PNG de 16 bits (escalado, no recorte) y redimensionado.

El ajuste se realizó sobre 5.778 radiografías de rodilla del OAI con anotaciones KL. La formulación ordinal sustituye la clasificación multiclase por cuatro clasificadores binarios acumulados, lo que permite derivar tanto el grado discreto como una puntuación de severidad continua. No se detalla en la información disponible el número total de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de su procedencia OAI, ni si se emplearon técnicas de aumento de datos adicionales, regularización específica o calibración durante el entrenamiento. La calibración de umbrales para dominios externos se realiza a posteriori con `src/calibrate.py` y no está incorporada al archivo ONNX.

## Capacidades

- Clasificación de severidad de artrosis de rodilla en una escala ordinal de 0 a 4 (grados Kellgren-Lawrence).
- Predicción de cuatro probabilidades acumuladas P(KL > 0) a P(KL > 3), a partir de las cuales se obtiene el grado y la puntuación de severidad.
- Generación de mapas de calor Grad-CAM (salida `heatmap` de 224 × 224) que indican las regiones de la radiografía que más influyeron en la predicción.
- Promediado con imagen espejo incorporado en el propio grafo ONNX (test-time augmentation).
- Inferencia sin dependencia de PyTorch: el archivo ONNX es autónomo y ejecutable con ONNX Runtime.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión puro de una sola pasada.

## Casos de uso

- Triaje asistido en radiología: el modelo puede priorizar radiografías de rodilla según la severidad estimada, ayudando a ordenar la revisión por parte de especialistas en entornos con alta carga asistencial. La salida continua de severidad permite umbrales ajustables según la política del servicio.
- Investigación epidemiológica: la puntuación continua de severidad facilita el análisis de progresión de la artrosis en cohortes longitudinales, donde una medida ordinal discreta pierde información.
- Herramienta docente: el Grad-CAM permite ilustrar qué regiones de la radiografía contribuyen a la estimación de severidad, útil en formación de residentes.
- Preprocesado de datasets: clasificación automática de grandes volúmenes de radiografías para estratificar subconjuntos de estudio antes de una revisión manual.
- Segunda opinión en estudios de investigación: comparación de la estimación automática con la lectura de radiólogos para detectar discrepancias sistemáticas.
- Prototipado de pipelines de imagen médica: al ser un ONNX autónomo de 112 MB, sirve como componente de referencia en arquitecturas de despliegue ligero (por ejemplo, servicios web o aplicaciones de escritorio) sin infraestructura de GPU pesada.
- Validación de técnicas de regresión ordinal: el modelo y su código asociado pueden reutilizarse como línea base en trabajos que comparen formulaciones ordinales frente a clasificación multiclase en imagen médica.

## Benchmarks y rendimiento

| Conjunto de test | Rodillas | AUC para OA (KL ≥ 2) | Spearman | QWK |
|---|---|---|---|---|
| OAI test (EE. UU.) | 1.656 | 0,954 | 0,866 | 0,871 [0,855; 0,884] |
| Hospital de India, nunca usado en entrenamiento | 1.299 | 0,933 | 0,803 | 0,679 |
| India, umbrales calibrados con 150 radiografías propias | 1.299 | 0,933 | 0,803 | 0,824 [0,806; 0,841] |

Los corchetes indican intervalos de confianza bootstrap del 95 %. El archivo ONNX reproduce los mismos grados que el modelo PyTorch en todas las imágenes de test de OAI y de India. El archivo distribuido usa los umbrales por defecto de 0,5; los umbrales calibrados para India se generan con `src/calibrate.py` y no están integrados en el modelo. Como referencia, el método del artículo original (entrenado solo con 150 rodillas sanas) reporta AUC 0,810 y Spearman 0,580 en el test de OAI, aunque el autor advierte de que no es una comparación equivalente porque este modelo usa unas 40 veces más etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el archivo ONNX float32 de 112 MB con entrada de 224 × 224; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); una RTX 4090, A100 o H100 no son necesarias y estarían sobredimensionadas. Funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1-2 GB de VRAM; incluso en GPUs integradas o en CPU con latencias de decenas de milisegundos por imagen.
- Opciones de despliegue: ONNX Runtime (Python, Node, C++, C#), ejecución en navegador vía ONNX Runtime Web (el demo usa JavaScript en `website/grader.js`), y servicios ligeros en contenedor. No requiere vLLM, llama.cpp ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la resolución de entrada, se espera un throughput alto en GPU y adecuado en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto/entrada | AUC OA (KL ≥ 2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Knee OA Grader (este) | ConvNeXt-Tiny con regresión ordinal | no disponible | 224 × 224 | 0,954 (OAI test) | MIT | ONNX en Hugging Face |
| Belton et al. (2025) | Método del artículo reimplementado, entrenado con 150 rodillas sanas | no disponible | no disponible | 0,810 (OAI test) | no disponible | Paper; código no indicado |
| Alternativas genéricas de clasificación de imagen médica | CNN/ViT ajustados por clasificación multiclase KL | variable | variable | no disponible | variable | variable |

La comparación con Belton et al. no es equivalente en volumen de datos (150 frente a 5.778 etiquetas). No se dispone de datos de otros modelos específicos de gradación KL en la información proporcionada para establecer una comparativa más amplia.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha sido validado clínicamente y no debe usarse para diagnóstico ni para decisiones de tratamiento.
- Entrenado solo con radiografías del OAI (EE. UU., mayoritariamente adultos mayores y pocos tipos de escáner). En un hospital nuevo es necesario calibrar los umbrales de grado con unas 150 radiografías propias anotadas.
- El grado KL 1 ("dudoso") es difícil incluso para expertos; la mayoría de los errores son confusiones entre KL 1 y KL 0 o KL 2.
- Espera una vista frontal de una sola articulación de rodilla. No se han probado imágenes de pierna completa, vistas laterales, implantes ni rodillas infantiles.
- El mapa de calor muestra qué influyó en la puntuación, no una localización validada de la enfermedad.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones seguras pero erróneas en dominios fuera de distribución.
- La licencia MIT permite uso comercial del artefacto, pero cualquier aplicación clínica requeriría cumplir la normativa de productos sanitarios (por ejemplo, MDR en la UE o FDA en EE. UU.), independientemente de la licencia.
- El archivo distribuido usa umbrales fijos de 0,5; sin calibración local, el QWK cae de 0,824 a 0,679 en el conjunto externo de India.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dastitwa/knee-oa-grading
- Repositorio de código, entrenamiento y resultados: https://github.com/Dasti-dev/knee-oa-grading
- Demo en vivo: https://dasti-dev.github.io/knee-oa-grading/
- Space del demo (API): https://huggingface.co/spaces/Dastitwa/knee-oa-grader
- Dataset OAI (Chen, 2018): https://doi.org/10.17632/56rmx5bjcr.1
- Dataset externo India (Gornale y Patravali, 2020): https://doi.org/10.17632/t9ndx37v5h.1
- Artículo de referencia: N. Belton et al., "An AI system for continuous knee osteoarthritis severity grading", *Artificial Intelligence in Medicine*, 2025 (sin enlace directo en la información proporcionada).
