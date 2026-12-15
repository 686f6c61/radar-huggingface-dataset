# cstr/PP-LCNet_x1_0_textline_ori-GGUF

## Resumen

PP-LCNet_x1_0_textline_ori es un clasificador de orientación de líneas de texto desarrollado originalmente por PaddlePaddle (equipo de PaddleOCR) y redistribuido en formato GGUF por el usuario cstr bajo el proyecto CrispEmbed. Su tarea es binaria: dada una imagen recortada de una línea de texto, determinar si está en orientación correcta (0 grados) o invertida (180 grados). No es un modelo generativo ni un LLM, sino una red convolucional ligera de aproximadamente 1,69 millones de parámetros.

La relevancia de esta conversión a GGUF radica en que permite ejecutar el clasificador dentro de ecosistemas de inferencia basados en GGUF (como llama.cpp o CrispEmbed) sin depender del runtime de PaddlePaddle, lo que simplifica su integración en pipelines de OCR multiplataforma. El modelo forma parte de la cadena de preprocesado de PaddleOCR, donde se usa para normalizar la orientación de líneas antes del reconocimiento de texto.

Al ser un modelo de visión muy pequeño y especializado, su interés para desarrolladores e investigadores es acotado: útil como componente de un pipeline OCR, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional (CNN) PP-LCNet x1.0 |
| Parametros totales | 1.685.026 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | F16 (convoluciones pointwise) y F32 (BatchNorm, convoluciones depthwise y cabeza clasificadora) |
| Idiomas soportados | no disponible (clasificador de orientación, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una PP-LCNet x1.0, una red neuronal convolucional ligera diseñada por PaddlePaddle para tareas de visión eficientes. La conversión a GGUF mantiene las convoluciones pointwise en F16, mientras que las BatchNorm, las convoluciones depthwise y la cabeza clasificadora se conservan en F32 para preservar la precisión numérica. La salida es una clasificación binaria: texto en posición vertical (clase 0) o invertido 180 grados.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, el esquema de aumentos ni si hubo fases de ajuste fino específicas en la información proporcionada. La conversión fue verificada contra el predictor original de Paddle sobre 8 líneas renderizadas: en F32 las probabilidades coinciden hasta 6 decimales con Paddle, y en F16 la diferencia máxima es de 1,3e-5.

## Capacidades

- Clasificación binaria de orientación de líneas de texto recortadas: vertical (0) o invertida (180).
- Inferencia sobre imágenes de línea de texto, no sobre texto ni tokens.
- Integración en pipelines OCR como paso de normalización previo al reconocimiento.
- Ejecución mediante formatos GGUF en runtimes compatibles (CrispEmbed, llama.cpp con soporte de visión si aplica).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.
- No dispone de capacidades multilingües en sentido textual: la orientación es independiente del idioma.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la clasificación de orientación.

## Casos de uso

- Preprocesado en pipelines OCR: antes de pasar una línea recortada al reconocedor de texto, el modelo decide si debe rotarse 180 grados, reduciendo errores de reconocimiento en documentos escaneados con orientación mixta.
- Digitalización de documentos históricos o mal escaneados: permite detectar y corregir líneas invertidas en lotes de imágenes sin intervención manual.
- Integración en sistemas de captura móvil: al fotografiar documentos, algunas líneas pueden quedar invertidas; este clasificador ligero (1,69 M de parámetros) puede ejecutarse en dispositivo para normalizar antes del OCR.
- Componente de cadena PaddleOCR sin dependencia de PaddlePaddle: al estar en GGUF, se puede desplegar en entornos donde el runtime de Paddle no está disponible pero sí un motor GGUF.
- Filtrado de calidad en datasets de OCR: clasificar automáticamente líneas invertidas para descartarlas o rotarlas antes de entrenar o evaluar modelos de reconocimiento.
- Verificación en pipelines de extracción de texto en servidor: usar el clasificador como paso rápido de sanity check para detectar orientaciones anómalas en documentos entrantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de validación reportada es la fidelidad numérica frente al predictor original de Paddle: coincidencia en F32 hasta 6 decimales y diferencia máxima de 1,3e-5 en F16 sobre 8 líneas renderizadas. No hay datos de precisión (accuracy) sobre un conjunto de evaluación público.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en F16 (1,69 M de parámetros), más el overhead del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluso modelos de gama baja (GTX 1050, RTX 3050); también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna y en la mayoría de integradas.
- Opciones de despliegue: CrispEmbed (runtime para el que fue convertido), llama.cpp si el soporte de visión del runtime lo permite; no aplica vLLM ni TGI para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| cstr/PP-LCNet_x1_0_textline_ori-GGUF | 1.685.026 | Clasificación de orientación de línea | no aplica | Apache-2.0 | GGUF |
| PaddlePaddle/PP-LCNet_x1_0_textline_ori | 1.685.026 | Clasificación de orientación de línea | no aplica | Apache-2.0 | Paddle (modelo original) |
| Otros clasificadores de orientación de PaddleOCR | no disponible | Clasificación de orientación | no aplica | Apache-2.0 | Paddle |

La comparativa directa más relevante es con el modelo original de PaddlePaddle, del que esta versión GGUF es una conversión cuantizada/empaquetada. No se dispone de datos de benchmarks comparativos con otros clasificadores de orientación en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo clasifica orientación binaria (0 o 180 grados); no detecta rotaciones intermedias ni otras transformaciones.
- No es un LLM ni un modelo generativo: no debe esperarse generación de texto, razonamiento ni capacidades conversacionales.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en líneas con poco texto, tipografías ambiguas o imágenes de baja calidad.
- La validación reportada se limita a 8 líneas renderizadas; no hay evaluación sobre un conjunto amplio y diverso, por lo que la robustez en producción no está garantizada por datos públicos.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; el modelo base también es Apache-2.0.
- Dependencia del runtime GGUF: la disponibilidad de operadores para convoluciones y BatchNorm en F32/F16 puede variar según el motor de inferencia; conviene verificar compatibilidad antes de desplegar.
- Sin información sobre sesgos: al ser un clasificador de orientación, los sesgos relevantes serían de rendimiento diferencial según tipo de documento o tipografía, no documentados.

## Enlaces

- Hugging Face (versión GGUF): https://huggingface.co/cstr/PP-LCNet_x1_0_textline_ori-GGUF
- Modelo base en Hugging Face: https://huggingface.co/PaddlePaddle/PP-LCNet_x1_0_textline_ori
- Repositorio PaddleOCR (contexto del modelo): https://github.com/PaddlePaddle/PaddleOCR
- Proyecto CrispEmbed (conversión y runtime): no disponible como enlace directo en la información proporcionada
