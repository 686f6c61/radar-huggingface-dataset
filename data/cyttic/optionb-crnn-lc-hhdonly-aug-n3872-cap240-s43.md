# cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s43

## Resumen

Option B CRNN LC HDH-only es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) de tipo CRNN con salida CTC, entrenado desde cero por el autor `cyttic` sobre el conjunto de datos HHD en su variante Option-B. Consiste en una red convolucional de 5 bloques seguida de un BiLSTM de 3 capas al estilo de PyLaia, con un total de 5.329.926 parámetros en los pesos publicados. El modelo se presenta como el punto de una curva de aprendizaje con 3.872 líneas de entrenamiento procedentes de 343 escritores, entrenado durante 110 épocas y evaluado sobre un conjunto de test de 955 líneas.

Su utilidad práctica es acotada pero concreta: sirve como línea base reproducible para experimentos de segmentación por líneas en transcripción de manuscritos históricos, y como componente de reconocimiento de línea en un flujo completo de digitalización documental. Los resultados declarados son CER 0,0741 y WER 0,3151 en decodificación greedy sobre entrada con estirado de contraste, con aumento de datos activo en entrenamiento. Es relevante ahora como artefacto de investigación ligero, replicable y con licencia MIT, publicable en un repositorio de menos de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento a nivel de línea de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors sin cuantizaciones precalculadas |
| Idiomas soportados | No disponibles en los metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | safetensors (acompañado de `results.json`, `test_predictions.tsv` y registros de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de reconocimiento de líneas manuscritas: extracción de características mediante cinco bloques convolucionales que mapean la imagen de la línea a una secuencia de vectores, seguida de un BiLSTM de tres capas que modela el contexto secuencial. La decodificación se realiza con CTC en modo greedy. Los 5.329.926 parámetros lo sitúan en el rango de los CRNN-pyLaia habituales para HTR de línea.

El entrenamiento se hizo desde cero sobre el split `cyttic/hhd-optionb-split`, con la condición experimental `lc_hhdonly_n3872_cap240_s43` y semilla 43. La curva de aprendizaje fija 3.872 líneas de entrenamiento de 343 escritores seleccionados mediante subconjuntos anidados con `SUBSET_SEED 42`. La mejor época fue la 110, evaluada sobre el 20 % de escritores reservados como dev, sin fase 2. Se aplicó aumento de datos con `exp42_pinkas/pinkas_augment.py` y la evaluación de test utiliza entrada con estirado de contraste.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea de imagen, con salida de secuencia mediante CTC.
- Modelado de contexto bidireccional dentro de la línea gracias al BiLSTM de tres capas.
- Decodificación greedy de transcripciones completas sin necesidad de segmentación previa en caracteres.
- Robustez a variabilidad de escritura incrementada por el aumento de datos aplicado en entrenamiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponibles.

## Casos de uso

- Transcripción de líneas en corpus históricos digitalizados: el modelo puede recibir recortes de línea de un conjunto HHD y devolver la transcripción, sirviendo para prototipos de digitalización de archivos.
- Segmentación y reconocimiento en cadena dentro de un pipeline OCR/HTR: combinado con un detector de líneas previo, genera transcripciones de página completa por concatenación de salidas por línea.
- Investigación en curvas de aprendizaje de HTR: al estar entrenado desde cero con 3.872 líneas y semilla fija, permite reproducir exactamente el efecto de la cantidad de datos sobre CER/WER.
- Estudio de aumento de datos con `pinkas_augment`: el modelo sirve como punto de referencia sin fase 2 para comparar configuraciones de aumento contra mediciones sin aumento.
- Ensayo de preprocesado de imagen: el estirado de contraste usado en test se puede comparar frente a otros preprocesados midiendo CER sobre el mismo conjunto de 955 líneas.
- Componente de bajo coste en entornos sin GPU: con 5,3 M de parámetros, el modelo cabe en CPU y permite pruebas de integración de reconocimiento de línea en servicios internos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test (955 líneas, decodificación greedy, entrada con estirado de contraste):

| Metrica | Valor |
|---|---|
| CER | 0,0741 |
| WER | 0,3151 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB en fp32 por el tamaño del modelo (5,3 M de parámetros); la memoria real vendrá dominada por los mapas de activación de las capas convolucionales sobre imágenes de línea.
- GPU recomendadas: cualquier GPU reciente es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada pueden ejecutar la inferencia sin problemas.
- Ejecución en CPU: viable por el tamaño reducido del modelo.
- Opciones de despliegue: runtime de PyTorch o PyLaia; exportación a ONNX o TorchScript y uso de llama.cpp, vLLM, TGI u Ollama no son aplicables al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n3872-cap240-s43 | 5.329.926 | No aplica (nivel de línea) | 0,0741 en test HHD Option-B (955 líneas) | MIT | Hugging Face (`cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s43`) |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo de dominio: entrenado únicamente con datos HHD en el split Option-B, por lo que el rendimiento fuera de ese corpus o de su estilo de escritura no está caracterizado.
- El WER de 0,3151 es considerablemente más alto que el CER, lo que indica errores frecuentes al nivel de palabra (segmentación de espacios y palabras fuera de vocabulario).
- Entrenado con solo 3.872 líneas de 343 escritores: la generalización a escritores fuera del reparto es un riesgo latente.
- No hay información sobre idiomas soportados en la ficha del repositorio; no se deban asumir capacidades multilingües.
- No se proporcionan detalles de sesgos ni de datos de entrenamiento más allá del nombre del split y del pipeline de aumento.
- Al ser un modelo a nivel de línea, depende de un detector de líneas previo; errores de segmentación degradan la transcripción de forma no cuantificada en este artefacto.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías de exactitud en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n3872-cap240-s43
- Split de datos referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split (referencia del autor en la model card; enlace no verificado)
- Script de aumento referenciado: `exp42_pinkas/pinkas_augment.py` (ruta en la model card, sin URL pública)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
