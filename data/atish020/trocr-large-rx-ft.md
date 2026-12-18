# Atish020/trocr-large-rx-ft

## Resumen

`Atish020/trocr-large-rx-ft` es un ajuste fino de `microsoft/trocr-large-handwritten` orientado a reconocimiento de nombres de medicamentos manuscritos en recetas médicas. El modelo recibe una imagen recortada de una única línea de escritura a mano y devuelve como texto el nombre del fármaco. Lo publica el usuario Atish020 y se apoya en un repositorio de GitHub con código de inferencia, evaluación y una política de abstención.

Arquitectura vision-encoder-decoder propia de TrOCR: un encoder de visión ViT-Large y un decoder de texto Transformer, con 558.226.432 parámetros totales en pesos safetensors y un tamaño de repositorio de 2,2 GB. El ajuste se realizó sobre 3.726 recortes etiquetados de marcas principalmente bangladeshíes, con fine-tuning completo en fp16 sobre una única GPU T4.

Su relevancia es acotada pero clara: demuestra un caso de uso sanitario de OCR especializado y, sobre todo, documenta de forma explícita el fallo peligroso del modelo (sustituir un nombre desconocido por uno conocido) y una estrategia de abstención que reduce ese riesgo a cambio de cobertura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR: encoder ViT-Large + decoder Transformer) |
| Parametros totales | 558.226.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: imagen de una línea; salida: secuencia de tokens del nombre) |
| Tipos de cuantizacion | no disponible (pesos en fp16/safetensors) |
| Idiomas soportados | no disponible (entrenado con nombres de marcas bangladeshíes, alfabeto latino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura TrOCR-large de Microsoft: un encoder de visión ViT-Large que codifica la imagen del recorte y un decoder autorregresivo Transformer que genera la transcripción token a token. El pipeline declarado en el Hub es `image-to-text` y el modelo base es `microsoft/trocr-large-handwritten`, ya especializado en escritura manuscrita en inglés.

El ajuste fino se hizo con 3.726 recortes etiquetados de nombres de medicamentos manuscritos procedentes de un conjunto de evaluación privado, mayoritariamente de marcas bangladeshíes. El preprocesado recorta a la tinta y aplica aumentos ligeros (grosor de trazo, rotaciones pequeñas, escala y cizalladura). El entrenamiento fue un fine-tuning completo en fp16 sobre una sola GPU T4. El checkpoint publicado corresponde a la época 1, seleccionada por el mejor CER medio de validación; el autor advierte que esta selección sobre el conjunto de validación hace que las métricas reportadas sean optimistas.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre escritura manuscrita: transcribe una línea de texto a partir de una imagen recortada.
- Especialización en nombres de medicamentos, con vocabulario orientado a marcas farmacéuticas bangladeshíes.
- Salida de texto plano (image-to-text) mediante generación autorregresiva con beam search.
- Integración con una política de abstención externa en el repositorio del autor: compara la salida del modelo ajustado con la de TrOCR-large zero-shot y emite `UNSURE` cuando discrepan o la confianza es baja.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales más allá de imagen-a-texto.
- Capacidad multilingüe: no disponible; el vocabulario de entrenamiento está limitado a nombres latinos de marcas locales.

## Casos de uso

- Triaje de recetas en farmacia: el modelo transcribe el nombre manuscrito de una línea de receta y el sistema lo contrasta con un léxico de fármacos; si la confianza es baja o hay discrepancia con el modelo zero-shot, se marca `UNSURE` para revisión del farmacéutico. Es el flujo exacto para el que se diseñó.
- Digitalización de registros de dispensación: procesar lotes de recetas escaneadas para poblar una base de datos de medicamentos prescritos, con revisión humana obligatoria de las entradas marcadas como inciertas.
- Control de calidad de datos en estudios de evaluación: usar el modelo como primer pasada de anotación de recortes manuscritos y derivar a anotación manual los casos dudosos, aprovechando la tasa de abstención documentada.
- Detección de errores de transcripción en pipelines existentes: ejecutar el modelo ajustado en paralelo a un OCR genérico y usar las discrepancias como señal de alarma en un sistema de verificación.
- Extracción de entidades para auditoría de prescripciones: alimentar un NER posterior con los nombres transcritos para detectar interacciones o duplicidades, siempre con revisión farmacéutica.
- Investigación en OCR de dominio específico: servir como referencia reproducible de fine-tuning de TrOCR con un conjunto pequeño (3.726 muestras) y una sola GPU T4, útil para replicar el enfoque en otros dominios de escritura manuscrita.

## Benchmarks y rendimiento

Resultados de validación reportados por el autor (beam search, salida cruda):

| Split | Accuracy | Tasa de error peligroso |
|---|---|---|
| Nombres vistos en entrenamiento | 0,783 | 0,072 |
| Nombres no vistos (held-out) | 0,472 | 0,105 |

Con la política de abstención del repositorio:

| Split | Tasa de error peligroso | Cobertura (tasa de `UNSURE`) |
|---|---|---|
| Nombres vistos en entrenamiento | 0,036 | 22 % |
| Nombres no vistos (held-out) | 0,043 | 57 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 558 millones de parámetros en fp16, el peso ronda 1,1 GB y la inferencia cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: el autor entrenó en una T4; para inferencia son suficientes T4, RTX 3060/4060 o superiores. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM en fp16.
- Opciones de despliegue: el autor proporciona `predict.py` en su repositorio de GitHub; al ser un modelo de la familia TrOCR, es compatible con los pipelines de `transformers` (image-to-text) y con servidores de inferencia basados en Transformers. No se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplicables a un encoder-decoder de visión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atish020/trocr-large-rx-ft | 558 M | Imagen de una línea manuscrita | Accuracy 0,783 (vistos) / 0,472 (held-out); error peligroso 0,072 / 0,105 | no disponible | Hugging Face, 0 descargas |
| microsoft/trocr-large-handwritten | ~558 M | Imagen de una línea manuscrita | Modelo base; métricas específicas no disponibles en esta ficha | no disponible en la información proporcionada | Hugging Face, ampliamente usado |
| microsoft/trocr-base-handwritten | ~334 M | Imagen de una línea manuscrita | Métricas específicas no disponibles en esta ficha | no disponible en la información proporcionada | Hugging Face |

La comparativa se limita a la familia TrOCR porque no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: toda salida requiere revisión de un farmacéutico.
- Error peligroso documentado: ante nombres no vistos en entrenamiento, el modelo tiende a escribir un nombre de medicamento conocido, lo que puede producir una transcripción plausible pero incorrecta.
- El rendimiento cae notablemente en nombres no vistos (accuracy 0,472 frente a 0,783 en vistos).
- Las métricas de validación son optimistas porque el checkpoint se seleccionó sobre el propio conjunto de validación (época 1).
- Las etiquetas de coincidencia exacta se conservan tal cual, de modo que "Tab. X" y "X" se consideran distintos.
- La política de abstención reduce el error peligroso a 0,036 y 0,043, pero a costa de marcar `UNSURE` en el 22 % y el 57 % de las imágenes respectivamente.
- El conjunto de entrenamiento es privado y no se distribuye, lo que impide reproducir el ajuste.
- Vocabulario limitado a marcas bangladeshíes; el rendimiento fuera de ese dominio no está evaluado.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos conocidos: no documentados explícitamente; el sesgo hacia nombres conocidos está descrito como comportamiento del modelo.
- Riesgo de alucinación: alto en el sentido descrito (sustitución por nombres conocidos), mitigado solo si se usa la política de abstención del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atish020/trocr-large-rx-ft
- Repositorio de código y evaluación: https://github.com/Atish019/medicine-handwriting-recognition
- Modelo base: https://huggingface.co/microsoft/trocr-large-handwritten
