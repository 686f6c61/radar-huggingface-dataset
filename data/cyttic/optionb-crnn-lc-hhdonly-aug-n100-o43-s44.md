# cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n100-o43-s44` es un modelo de reconocimiento óptico de caracteres sobre líneas de texto manuscrito (OCR de línea, HTR) desarrollado por el usuario `cyttic`. Se trata de una red convolucional recurrente (CRNN) con decodificación CTC, compuesta por 5 bloques convolucionales y una BiLSTM de 3 capas al estilo de PyLaia, con 5.329.926 parámetros de pesos completos según los metadatos del Hub.

El modelo forma parte de un experimento de curva de aprendizaje (learning curve) sobre el split `cyttic/hhd-optionb-split`, en concreto la ejecución `lc_hhdonly_n100_o43_s44` con semilla 44, entrenada desde cero con solo 100 líneas de entrenamiento procedentes de 5 escritores (subconjuntos anidados de escritores, con `SUBSET_SEED` 43). En la mejor época (época 35) sobre el 20% fijo de escritores de validación, el modelo alcanza en test (955 líneas, decodificación greedy, entrada con contraste estirado) un CER de 0,3325 y un WER de 0,9250.

Su relevancia es experimental: sirve como punto de referencia para medir qué calidad de HTR se obtiene con un conjunto de entrenamiento mínimo y aumento de datos activado (`exp42_pinkas/pinkas_augment.py`), útil para investigar escenarios de pocos datos y escritores no vistos. No es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con decodificacion CTC: 5 bloques convolucionales + BiLSTM de 3 capas (estilo PyLaia) |
| Parametros totales | 5.329.926 (pesos completos, metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision sobre imagen de linea, no basado en contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN de reconocimiento de líneas manuscritas con decodificación CTC: 5 bloques convolucionales que extraen características de la imagen de la línea, seguidos de una BiLSTM de 3 capas que modela la secuencia y una cabeza de salida CTC. El estilo de implementación es PyLaia. El entrenamiento se realizó desde cero sobre el split HHD Option-B (`cyttic/hhd-optionb-split`), con una curva de aprendizaje de 100 líneas de entrenamiento pertenecientes a 5 escritores, seleccionados mediante subconjuntos anidados de escritores con semilla 43.

La ejecución lleva semilla 44 y no incluye fase 2. Se activó aumento de datos en entrenamiento (`exp42_pinkas/pinkas_augment.py`), y la evaluación de test se hizo sobre 955 líneas con decodificación greedy y entrada con contraste estirado. No se dispone de datos sobre el número total de tokens o líneas del corpus completo, ni sobre la composición del dataset más allá de los citados 100/5, ni de técnicas de RLHF/DPO (no aplicables a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (HTR) a partir de imágenes, mediante salida CTC.
- Segmentación implícita a nivel de carácter: la decodificación CTC produce secuencias de caracteres sin necesidad de segmentación explícita.
- Generalización limitada a escritores no vistos: la evaluación en dev usa un 20% fijo de escritores de validación y el test cubre 955 líneas.
- Aumento de datos aplicado en entrenamiento para compensar el escaso volumen (100 líneas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidad multilingüe declarada.
- No es un modelo de lenguaje: no genera texto libre, no tiene modo de pensamiento (thinking mode) ni capacidades de visión generales, audio o vídeo.

## Casos de uso

- Investigación de HTR con pocos datos: servir como línea base empírica para comparar curvas de aprendizaje con 100 líneas y 5 escritores frente a configuraciones con más datos o sin aumento.
- Estudio de generalización a escritor no visto: evaluar el impacto de particionar por escritores (split Option-B, 20% fijo de dev) y medir CER/WER en test con 955 líneas.
- Reproducción experimental: el repositorio incluye `results.json`, `test_predictions.tsv` y logs de entrenamiento, lo que permite auditar y reproducir la ejecución con semilla 44.
- Validación de pipelines de preprocesado: comprobar el efecto del contraste estirado en la entrada sobre el CER, comparando predicciones greedy registradas en `test_predictions.tsv`.
- Análisis de errores por carácter y por palabra: con CER 0,3325 y WER 0,9250, los ficheros de predicciones permiten estudiar tipos de fallo (sustituciones, inserciones, borrados) en manuscrito de escritores nuevos.
- Docencia y formación: ejemplo mínimo y autocontenido (5,3 M de parámetros, licencia MIT, un único `model.safetensors`) para mostrar el ciclo completo de un CRNN-CTC estilo PyLaia.
- No se recomienda su uso en producción de digitalización documental: el WER superior a 0,9 indica que la salida no es fiable fuera del contexto experimental.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (test) | 0,3325 | 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER (test) | 0,9250 | 955 líneas, decodificación greedy, entrada con contraste estirado |
| Mejor época | 35 | Evaluada sobre el 20% fijo de escritores de dev, sin fase 2 |
| Datos de entrenamiento | 100 líneas, 5 escritores | Subconjuntos anidados, `SUBSET_SEED` 43, semilla 44 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 M de parámetros y pesos safetensors, el peso en memoria es de aproximadamente 21 MB en FP32 (unos 11 MB en FP16/BF16); no disponible el requisito de memoria de activaciones para imágenes de línea de longitud variable.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente por tamaño de pesos; no se especifican GPU concretas (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; también es viable en CPU para inferencia en lotes pequeños, aunque no se publican latencias.
- Opciones de despliegue: no disponible; el peso se distribuye como `model.safetensors`, sin formato GGUF ni configuración de vLLM, TGI, llama.cpp u Ollama documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | optionb-crnn-lc-hhdonly-aug-n100-o43-s44 | Alternativas CRNN-CTC estilo PyLaia | Modelos de HTR preentrenados a gran escala |
|---|---|---|---|
| Parametros | 5.329.926 | No disponible | No disponible |
| Contexto / entrada | Imagen de línea (longitud no disponible) | No disponible | No disponible |
| CER / WER publicados | 0,3325 / 0,9250 en 955 líneas | No disponible | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Hugging Face (`cyttic`), 0 descargas, 0 likes | No disponible | No disponible |

No se dispone de datos comparativos con alternativas concretas en la información suministrada; los modelos comparables de HTR no están identificados.

## Limitaciones y advertencias

- Rendimiento muy bajo: WER de 0,9250 y CER de 0,3325 sobre 955 líneas de test implican que más del 90% de las palabras se predicen mal en esas condiciones.
- Entrenamiento con solo 100 líneas de 5 escritores: la generalización a escritores nuevos es muy limitada por diseño del experimento.
- Riesgo alto de alucinación en el sentido de sustituciones de caracteres y palabras plausibles pero incorrectas en la salida CTC; no hay mecanismo de confianza documentado.
- Sesgos de escritura: el modelo está condicionado por los 5 escritores de entrenamiento; estilos caligráficos, alfabetos o idiomas distintos no están cubiertos ni declarados.
- Idiomas soportados no disponibles: no se puede asumir castellano ni latín genérico sin verificación.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el estado experimental del artefacto desaconseja su uso en producción.
- Pipeline no disponible en el Hub y sin documentación de cuantizaciones ni formatos alternativos; solo `model.safetensors`.
- Repo de tamaño 0,0 GB con 0 descargas y 0 likes: artefacto de investigación sin validación comunitaria.
- Dependencia de preprocesado: los resultados citados se obtuvieron con contraste estirado; sin ese preprocesado el rendimiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n100-o43-s44
- Split de datos citado: `cyttic/hhd-optionb-split` (referencia indicada en la model card; URL no verificada)
- Script de aumento citado en la model card: `exp42_pinkas/pinkas_augment.py`
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `test_predictions.tsv`, logs de entrenamiento
- No disponible el repositorio de código, paper o demo del autor.
