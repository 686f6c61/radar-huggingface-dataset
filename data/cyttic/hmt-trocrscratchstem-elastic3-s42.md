# cyttic/hmt-trocrscratchstem-elastic3-s42

## Resumen

`cyttic/hmt-trocrscratchstem-elastic3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) desarrollado por el usuario `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`. Se trata de un modelo especializado en hebreo (`he`) que utiliza un esquema de entrenamiento con pérdida CTC sobre una arquitectura derivada de TrOCR, adaptada para trabajar sobre texto manuscrito y con un *stem* específico del experimento (`trocrscratchstem`).

El modelo forma parte de una matriz de experimentos en la que se varía la técnica de aumento de datos (`elastic3`) y la semilla (`s42`), con el objetivo de medir la transferencia de métricas de reconocimiento entre particiones del conjunto de datos. Según la model card, alcanza un CER de 0,0876 y un WER de 0,3764 sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje externo.

Con unos 24,9 millones de parámetros y un tamaño de repositorio de aproximadamente 0,1 GB, es un modelo compacto y fácil de desplegar, pero con una licencia no comercial (`cc-by-nc-sa-4.0`) que condiciona su uso en producción. Su relevancia actual es principalmente investigadora: sirve como referencia reproducible para estudiar cómo el aumento de datos elástico afecta al rendimiento en HTR de escritura hebrea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de TrOCR (transformer vision-encoder / text-decoder) con cabeza CTC, según las etiquetas `htr` y `ctc` del Hub; detalles internos no disponibles |
| Parámetros totales | 24.928.588 |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se indica cuantización oficial) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | `cc-by-nc-sa-4.0` (Creative Commons Atribución-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |
| Tarea | Reconocimiento de texto manuscrito (HTR) |
| Decodificación de referencia | Greedy, sin modelo de lenguaje |

## Arquitectura y entrenamiento

El nombre del modelo (`trocrscratchstem`) indica una variante de TrOCR entrenada desde cero (`scratch`) con un *stem* particular, y las etiquetas del Hub confirman el uso de CTC (`ctc`) para la tarea de secuencia a secuencia en reconocimiento manuscrito. Se desconoce si el encoder es un ViT y el decoder un transformer de texto, así como la resolución de entrada o la longitud máxima de secuencia, porque la model card no aporta esos detalles.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el split de desarrollo, con aumento de datos de tipo `elastic3` y semilla 42. No se indica el número de tokens, el número de épocas ni si se aplicaron fases de ajuste adicionales. Los resultados completos del experimento remiten a un fichero `results.json` referenciado en la model card, aunque no se incluye su contenido.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo línea a línea (salida de secuencia mediante decodificación greedy y CTC).
- Transcripción directa sin modelo de lenguaje adicional, lo que reduce dependencias externas.
- Especialización en el dominio del corpus HHD Option-B y en el aumento de datos elástico.
- No dispone de soporte documentado de *tool calling*, *function calling* ni de razonamiento multietapa.
- No dispone de capacidades de visión general (descripción de imágenes) ni de audio.
- No dispone de modo de razonamiento extendido ni de etiquetas think en la documentación.
- Capacidad multilingüe limitada al hebreo según la etiqueta `language: he`.

## Casos de uso

- Evaluación comparativa de aumentos de datos en HTR: sirve como punto de control en experimentos que comparan `elastic3` con otras técnicas y semillas, ya que el autor publica métricas CER/WER reproducibles.
- Digitalización de archivos manuscritos históricos en hebreo: el modelo puede transcribir líneas de documentos escaneados y servir de primer filtro antes de una revisión humana.
- Investigación sobre transferencia de métricas: el identificador `htr-metrics-transfer` indica su uso para estudiar si las métricas obtenidas en un conjunto se generalizan a otro conjunto de escritores.
- Generación de datos sintéticos supervisados: su salida puede emplearse para preetiquetar líneas manuscritas y acelerar la anotación de nuevos corpus.
- Prototipo en proyectos de humanidades digitales: su tamaño de 0,1 GB permite integrarlo en flujos locales sin infraestructura de GPU dedicada.
- Línea base en competiciones o estudios internos de HTR: con 24,9 M de parámetros ofrece un punto de partida fácil de reproducir y comparar.
- Integración en pipelines de OCR personalizados con vocabulario hebreo: al no requerir modelo de lenguaje, simplifica el despliegue en entornos con recursos limitados.

## Benchmarks y rendimiento

Los únicos resultados disponibles provienen de la model card:

| Conjunto de evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0876 | 0,3764 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no son aplicables a este tipo de modelo. Tampoco se ofrecen comparaciones numéricas frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 24,9 M de parámetros, la inferencia en fp16 se sitúa en el orden de decenas de megabytes de pesos más las activaciones del encoder de visión, lo que sugiere un consumo inferior a 1-2 GB de VRAM.
- GPU recomendadas: no disponibles; cualquier GPU consumer (por ejemplo, series RTX 30/40) debería ser suficiente para inferencia individual, aunque no se han publicado mediciones.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifica compatibilidad con cuantizaciones GGUF ni versiones distribuidas.
- Opciones de despliegue: no disponibles en la model card; al tratarse de un modelo de imagen a texto no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cyttic/hmt-trocrscratchstem-elastic3-s42` | 24,9 M | No disponible | `cc-by-nc-sa-4.0` | Hugging Face |
| Otros modelos del estudio `htr-metrics-transfer` de `cyttic` | No disponible | No disponible | No disponible | Hugging Face (según autor) |
| TrOCR (`microsoft/trocr-base-handwritten` como referencia general) | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas. La única comparación directa posible es entre configuraciones del mismo estudio de aumento de datos del autor.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligatoria la redistribución bajo la misma licencia, lo que limita su integración en productos.
- Modelo restringido a hebreo: no se documenta comportamiento en otras lenguas ni en alfabetos distintos.
- Entrenado exclusivamente con el split de `cyttic/hhd-optionb-split` excluyendo escritores de desarrollo: puede degradarse ante escritores, estilos o escaneos fuera de esa distribución.
- Sin modelo de lenguaje: al usar decodificación greedy pura, el WER de 0,3764 indica una tasa de error elevada en palabras, por lo que conviene tratar las transcripciones como aproximaciones.
- Riesgo de alucinación en líneas con caligrafía poco legible, ya que el decoder puede generar caracteres plausibles aunque no aparezcan en la imagen.
- No se documenta el comportamiento en documentos de múltiples columnas, tablas, anotaciones marginales ni texto impreso.
- No se publican mediciones de robustez a degradaciones de escaneo ni de variabilidad entre semillas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un modelo experimental sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-elastic3-s42
- Conjunto de datos referenciado en la model card: `cyttic/hhd-optionb-split` (búsqueda en https://huggingface.co/cyttic/hhd-optionb-split)
- Fichero de resultados citado en la model card: `results.json` (ubicación no especificada)
