# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44

## Resumen
`exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44` es un modelo experimental de reconocimiento óptico de caracteres manuscritos (OCR/HTR) desarrollado por el usuario de Hugging Face `cyttic`, dentro del proyecto denominado "Pinkas pilot" (experimento `exp42`, ejecución `old_f0k3p_pre_s44`). Consiste en un lector CRNN (Convolutional Recurrent Neural Network) con capa de decodificación CTC, entrenado desde cero sobre un conjunto sintético generado con el método `llmgen` (`cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`), orientado a texto manuscrito del corpus histórico Pinkas de la Universidad Ben-Gurion del Negev. Es un modelo de visión lina a línea, no un modelo de lenguaje.

Con 5.329.926 parámetros de pesos totales según los metadatos del Hub, el modelo es muy pequeño (del orden de 5 millones de parámetros), lo que lo sitúa como un prototipo de investigación reproducible más que como un sistema de producción. Su relevancia radica en servir de línea base experimental para HTR sobre manuscritos hebreos históricos con augmentation en tiempo de entrenamiento y una partición de páginas de prueba fija (páginas 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1 del corpus Pinkas). El rendimiento reportado en la partición de validación (3 páginas, 108 líneas) es de CER 0,3034 y WER 0,8241 bajo decodificación greedy con contraste estirado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC en modo línea a línea |
| Parámetros totales | 5.329.926 (pesos completos según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso, no Mixture of Experts) |
| Longitud de contexto | No disponible (modelo de imagen a secuencia; sin ventana textual) |
| Tipos de cuantización | No disponible (distribución solo en `safetensors`, sin artefactos GGUF ni ONNX) |
| Idiomas soportados | No disponible en la ficha del Hub; el corpus fuente (Pinkas) contiene manuscrito hebreo histórico |
| Licencia | MIT |
| Formato de pesos | `safetensors` (también incluye `results.json`, `dev_predictions.tsv` y log de entrenamiento en el repositorio) |

## Arquitectura y entrenamiento
El modelo es un CRNN con capa CTC, entrenado pretraining from scratch a partir de imágenes de líneas manuscritas del corpus Pinkas. La arquitectura combina bloques convolucionales para la extracción de características visuales seguidas de capas recurrentes que modelan la secuencia temporal de los trazos, y una salida CTC que decodifica directamente la secuencia de caracteres sin alineación explícita a nivel de carácter. El entrenamiento se realizó con incremento de datos activado (`exp42_pinkas/pinkas_augment.py`), con la variante A1 que aplica "rotation fold 0", y usando la semilla 44.

Los datos de entrenamiento proceden del conjunto sintético `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado con el método `llmgen` del propio autor, y la partición de evaluación reserva hasta seis páginas del corpus Pinkas (Page 127_1, Page 122_2, Page 113_2, Page 121_1, Page 114_2 y Page 116_1). La model card no documenta el número total de tokens de texto (no aplica en un modelo OCR), la composición exacta del dataset sintético ni si hubo ajuste por RLHF/DPO (no aplicable en un modelo de visión-OCR). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal, al tratarse de un CRNN clásico con CTC.

## Capacidades
- Reconocimiento de texto manuscrito línea a línea sobre imágenes escaneadas del corpus Pinkas (decalado desde el texto de la model card).
- Decodificación CTC greedie (greedy) con la salida esperada en caracteres/secuencia.
- Aplica aumento de datos en entrenamiento (rotación y otras transformaciones combinadas en `pinkas_augment.py`), lo que en principio aporta robustez frente a variaciones de inclinación y contraste.
- Capacidad multilingüe: no disponible; la ficha del Hub no declara idiomas y el corpus fuente está compuesto por manuscritos hebreos históricos.
- No se declaran capacidades de tool calling, function calling, agentes o razonamiento multi-paso: no aplica a un modelo OCR.
- No hay capacidad de visión general, generación de lenguaje natural ni diálogo multi-turno. El modelo no es un LLM pese a que el nombre del dataset citado contenga la etiqueta `llmgen` (se refiere al generador sintético, no al modelo).

## Casos de uso
- Digitalización de registros históricos manuscritos: usar el CRNN como componente de un pipeline de HTR que recorta líneas de página y devuelve transcripciones candidatas para revisión humana, aprovechando que el modelo trabaja línea a línea de forma directa y ligera.
- Investigación en HTR hebrero: servir como línea base reproducible para comparar métodos de aumento de datos en el corpus Pinkas, dado que la partición de páginas de validación está fijada y el repositorio incluye `dev_predictions.tsv` y log de entrenamiento.
- Generación de datasets sintéticos curados: el modelo puede actuar como evaluador barato de la calidad de datasets `llmgen` alternativos, midiendo CER/WER sobre particiones fijas antes de escalar a modelos mayores.
- Prototipado en dispositivos con recursos limitados: con solo ~5,3 millones de parámetros, el CRNN puede ejecutarse en CPU o en GPU de gama baja para experimentos de OCR sobre líneas, lo que lo hace útil en laboratorios sin infraestructura de inferencia intensiva.
- Verificación de preprocesado de imágenes: comparar el efecto de distintas técnicas de estirado de contraste o rotación sobre la exactitud del reconocimiento, porque el modelo está entrenado con aumento específico y las métricas de referencia se publican con contraste estirado.
- Docencia y pruebas de concepto de CTC: su tamaño reducido y la licencia MIT permiten usarlo como ejemplo didáctico de entrenamiento de un CRNN con CTC desde cero, sin restricciones de redistribución.
- Integración en visores de archivo: un pipeline sencillo de recorte de línea y este modelo puede ofrecer búsqueda aproximada sobre páginas escaneadas, aunque con la precisión reportada (CER ~0,30) la salida requeriría corrección posterior.

## Benchmarks y rendimiento

Se reportan únicamente resultados de validación sobre la partición interna de desarrollo. No hay comparaciones con otros modelos en la información disponible.

| Métrica | Valor | Condiciones |
|---|---|---|
| CER | 0,3034 | Partición dev de 3 páginas, 108 líneas, decodificación greedy, contraste estirado |
| WER | 0,8241 | Mismas condiciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con la naturaleza OCR del modelo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (5,33 millones de parámetros) el modelo cabe en menos de 100 MB en precisión completa, pero no se documenta el pico de memoria de activaciones del CRNN.
- GPU recomendadas: no disponible; no hay tabla de GPU probadas. Dado el reducido tamaño de parámetros, cabría esperar ejecución en CPU y en GPU de consumo, pero el autor no lo confirma.
- ¿Cabe en GPU de consumo? No especificado; por número de parámetros es compatible con GPU consumer, pero no se aporta evidencia.
- Opciones de despliegue: no documentadas; el repositorio incluye solo `safetensors`, `results.json`, `dev_predictions.tsv` y log de entrenamiento, sin artefactos para vLLM, llama.cpp, Ollama ni TGI. Al no ser un modelo de lenguaje, esas herramientas pueden no ser aplicables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44` | CRNN + CTC (OCR) | 5.329.926 | No aplica | CER 0,3034 / WER 0,8241 en dev | MIT | Hugging Face |
| Otros modelos HTR/OCR para manuscritos hebreos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos OCR comerciales (p. ej. motores de visión general) | Multimodales / visión | No disponible | No disponible | No comparable | Propietaria | No disponible |

No se dispone de modelos comparables en la información proporcionada. La búsqueda web no ha devuelto alternativas con los mismos criterios de benchmark, por lo que esta sección queda incompleta por falta de datos verificables.

## Limitaciones y advertencias
- Precisión limitada: el CER de 0,3034 y el WER de 0,8241 en desarrollo indican una tasa alta de error; el modelo no es apto como sistema de transcripción final sin verificación humana.
- Sesgo de partición: las métricas se calculan sobre solo 3 páginas / 108 líneas, lo que deja un intervalo de confianza amplio y puede ocultar variabilidad inter-página.
- Especialización de dominio: está entrenado sobre manuscrito hebreo histórico del corpus Pinkas y sobre datos sintéticos del propio autor; no hay evidencia de generalización a otras escrituras, fuentes, idiomas o documentos modernos.
- Idiomas no declarados: la ficha del Hub no lista idiomas; no se garantiza cobertura multilingüe.
- Dependencia del preprocesado: las métricas reportadas se obtienen con contraste estirado, de modo que otros pipelines de imagen pueden degradar aún más los resultados.
- Riesgo de alucinación en sentido OCR: el CTC puede generar inserciones o saltos de caracteres que no existen en la imagen original; se recomienda validar contra el texto fuente.
- Licencia MIT: permite uso comercial sin obligación de publicar derivados, pero no exime de compartir la licencia y atribución del modelo; el corpus Pinkas de origen se distribuye bajo CC-BY-4.0, por lo que su reutilización debe citarse.
- Estado experimental: nombre con prefijo `exp42`, sin descargas ni likes en la fecha de la ficha, sin pruebas de estabilidad ni soporte documentado; se recomienda no considerar el modelo en producción.
- Estado de la información en el Hub: tamaño del repo de 0,0 GB y metadatos incompletos (pipeline no disponible, actualización 9 segundos después de la creación), lo que sugiere un repositorio recién subido y sin verificación posterior.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k-seed44
- Conjunto sintético citado en la model card (referencia): https://huggingface.co/datasets/cyttic/heb-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas (referencia bibliográfica, Zenodo 2019, CC-BY-4.0): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo, 2019
- Ficheros en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
