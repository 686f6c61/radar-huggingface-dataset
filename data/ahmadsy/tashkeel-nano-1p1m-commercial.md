# ahmadsy/tashkeel-nano-1p1m-commercial

## Resumen

Tashkeel Nano 1.1M (commercial) es un modelo de diacritización árabe (tashkeel/harakat) desarrollado por el usuario ahmadsy y publicado en Hugging Face. Su tarea es asignar a cada letra árabe su marca correspondiente (fatha, damma, kasra, sukun, shadda o tanwin) mediante token classification con 15 clases por letra, trabajando a nivel de carácter.

Lo diferencial del modelo es el equilibrio entre tamaño mínimo y licencia permisiva: 1.083.328 parámetros (aproximadamente 4 MB en safetensors fp32 y 4,6 MB en ONNX), entrenado exclusivamente sobre datos con permiso de uso comercial (Tashkeela y Wikipedia árabe etiquetada con el modelo CATT), bajo licencia Apache-2.0. Colma el hueco del modelo hermano `tashkeel-nano-1p1m`, más preciso pero restringido a investigación por sus datos de entrenamiento.

Su relevancia práctica reside en que puede ejecutarse en CPU, en navegador mediante ONNX o en dispositivos móviles, lo que permite integrar diacritización árabe en producción sin GPU y sin restricciones legales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal a nivel de caracter con clasificacion por token (15 clases por letra); detalles internos de capas no disponibles |
| Parametros totales | 1.083.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 64 caracteres con stride 32 (segmentacion deslizante externa al modelo) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; ONNX en fp32) |
| Idiomas soportados | Arabe (ar); el texto no arafbe se devuelve sin cambios |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors (4,1 MiB), ONNX (4,6 MiB); codigo PyTorch incluido en el repo |

## Arquitectura y entrenamiento

El modelo opera como token classifier a nivel de carácter sobre texto árabe: recibe texto con o sin diacritización parcial y emite, para cada letra árabe, una de 15 clases de marca. El pipeline de inferencia (tokenizador, conjunto de etiquetas y codec de passthrough para caracteres no árabes) es solo biblioteca estándar y se distribuye en el propio repositorio. El grafo ONNX acepta `input_ids` int64 y devuelve `logits` fp32 de forma `[batch, seq, 15]`; la ventana de 64 caracteres con stride 32 y el renderizado de marcas se realizan fuera del grafo.

El entrenamiento combinó la Tashkeela y la Wikipedia árabe etiquetada automáticamente con el modelo CATT, ambas con condiciones de licencia compatibles con uso comercial. El modelo actual es una recompilación comercial (denominada F2 en la model card) que persigue licenciar pesos y datos de forma coherente, sacrificando algo de precisión frente a su hermano de investigación en dominios cuyo texto de entrenamiento original no admite uso comercial. La decodificación empleada en las metricas declaradas es "centered decode" sobre ventanas de 64/32, con salida normalizada en Unicode NFC.

## Capacidades

- Diacritización automática de texto árabe completo, letra a letra, con 15 clases de marca (fatha, damma, kasra, sukun, shadda, tanwin, etc.).
- Acepta texto sin diacritizar o parcialmente diacritizado y conserva los caracteres no árabes sin modificar.
- Procesamiento por ventanas deslizantes de 64 caracteres con solapamiento de 32, lo que permite tratar documentos largos.
- Inferencia en lote (`diacritize_batch`) con batching de ventanas de la misma longitud en dispositivo.
- Ejecución en CPU, CUDA y ONNX Runtime (Python, web y móvil).
- Interfaz de línea de comandos (`diacritize.py`) sobre texto o fichero.
- Salida normalizada en Unicode NFC.
- No se declaran capacidades de generación de texto libre, razonamiento, código ni multimodalidad.

## Casos de uso

- Produccion de corpus de texto arabe vocalizado: el modelo convierte articulos o transcripciones sin marcas en texto diacritizado de forma automatica, procesando documentos extensos por ventanas de 64 caracteres con solape de 32.
- Aplicaciones educativas para ensenar arabe: al ejecutarse en navegador via ONNX y sin subir el texto del usuario, permite vocalizar ejercicios o lecturas en una web escolar sin dependencia de servidor.
- Procesamiento en dispositivos de bajo recurso: con 4 MB de peso y ejecucion en CPU, es viable vocalizar texto en moviles, dispositivos de borde o entornos sin GPU, integrandose en apps de lectura.
- Preseleccion para motores TTS y sistemas de lectura: marcar correctamente las harakat mejora la pronunciacion en sintetizadores de voz arabes y en lectores de pantalla.
- Alineacion y control de calidad de corpus arabes: el modelo puede aplicarse para detectar textos con diacritizacion defectuosa comparando las marcas predichas frente a las presentes, apoyando tareas de limpieza de datos.
- Integracion comercial sin riesgo de licencia: al ser Apache-2.0 con datos compatibles, puede incrustarse en productos propietarios, SaaS o aplicaciones de terceros donde un modelo de investigacion seria inviable.
- Enriquecimiento de datos para otros modelos: entrada de texto sin vocalizar en sistemas de busqueda, POS tagging o analisis morfologico que se benefician de mayor informacion de marca.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. Metrica: DER a nivel de palabra (%), es decir, porcentaje de palabras arabes con al menos una marca incorrecta; menor es mejor. Evaluacion sobre la mitad par (desarrollo) de cada conjunto de prueba, hasta 2.000 lineas por conjunto, con la decodificacion centralizada propia de cada modelo.

| Modelo | Licencia | Parametros | fadel_test | SadeedDiac-25 | WikiNews 2014 | Media | abdou_test |
|---|---|---|---|---|---|---|---|
| **tashkeel-nano-1p1m-commercial (este)** | **Apache-2.0** | **1,08 M** | **5,85** | **13,73** | **18,35** | **12,64** | **14,05** |
| compilacion comercial anterior (F2) | no disponible | 1,08 M | 6,26 | 14,03 | 18,99 | 13,09 | 14,43 |
| tashkeel-nano-1p1m (solo investigacion) | solo investigacion | 1,08 M | 5,18 | 11,42 | 17,58 | 11,40 | 10,66 |
| CATT EO (profesor) | Apache-2.0 | aprox. 18,9 M | 5,06 | 10,30 | 20,28 | 11,88 | no disponible |

Notas adicionales del autor: sin deteccion de terminaciones de caso el DER de palabra baja a 3,44 en fadel_test, 8,87 en SadeedDiac-25, 9,44 en WikiNews 2014 y 10,78 en abdou_test. Las cifras son sobre la mitad de desarrollo y no son verificadas por un tercero; el autor advierte que la metrica a nivel de palabra no es comparable con el DER (CE) del leaderboard de SadeedDiac-25.

## Requisitos de hardware

- Memoria: aproximadamente 4,1 MiB en pesos fp32 (safetensors) o 4,6 MiB en ONNX; la huella en ejecucion es de pocos tensores adicionales de la ventana (64 posiciones en plano).
- GPU: no requiere GPU especifica; funciona en CPU, CUDA o cualquier GPU disponible. En GPU recomendadas, cualquier modelo moderno (RTX 4090, L40, A100, H100) ejecuta el modelo sin carga apreciable.
- Consumidor: cabe con holgura en cualquier GPU de consumidor, y el autor lo disena explicitamente para CPU y dispositivos de borde, incluyendo navegador y movil.
- Opciones de despliegue: PyTorch (`torch` + `safetensors` + `huggingface_hub`), ONNX Runtime (Python, Web, movil), script CLI incluido, portatio en JavaScript en el Space de demostracion. No se documentan integraciones nativas en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras medidas. El coste dominante es la inferencia por ventana de 64 caracteres; con batching de ventanas de igual longitud aprovecha la paralelizacion del dispositivo.

## Comparativa con modelos similares

| Modelo | Licencia | Parametros | DER medio | Uso comercial |
|---|---|---|---|---|
| tashkeel-nano-1p1m-commercial | Apache-2.0 | 1,08 M | 12,64 | Si |
| tashkeel-nano-1p1m (investigacion) | solo investigacion | 1,08 M | 11,40 | No |
| CATT EO (profesor) | Apache-2.0 | aprox. 18,9 M | 11,88 (sin abdou) | Si |

Frente al modelo hermano de investigacion, este pierde 1,24 puntos de media, concentrados en SadeedDiac-25 y abdou_test, dominios donde el modelo de investigacion uso texto no comercial. Frente al profesor CATT EO (unos 18,9 M de parametros) es mas debil en fadel_test y SadeedDiac-25 pero le supera en WikiNews 2014 (18,35 frente a 20,28) con diecisiete veces menos parametros.

## Limitaciones y advertencias

- Las cifras son sobre la mitad de desarrollo observada durante el entrenamiento (no usada para elegir checkpoint), por lo que son ligeramente optimistas; la mitad sellada no se abrio para este modelo.
- El DER a nivel de palabra no es comparable con el DER (CE) del leaderboard oficial de SadeedDiac-25; no deben cruzarse cifras de ambas metricas.
- Menor precision que su hermano de investigacion en dominios cuya fuente admite solo uso investigador.
- La model card no ofrece datos de sesgos sociales; al estar entrenado solo en arabe, no cubre otras lenguas y devuelve sin cambios los caracteres no arafbes.
- El modelo asigna marcas por ventanas de 64 caracteres con solape de 32; textos largos requieren logica de segmentacion y fusion por parte del usuario.
- Riesgo de errores en palabras raras, nombres propios, dialectos y textos muy cortos: la metrica de DER en WikiNews 2014 (18,35) es alta, en parte por la dificultad de ese conjunto.
- La licencia Apache-2.0 cubre pesos y codigo, pero los datos fuente (Tashkeela, Wikipedia etiquetada con CATT) pueden imponer obligaciones o condiciones de atribucion adicionales al desplegar.
- No se han verificado de forma independiente los resultados declarados; el autor los marca como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m-commercial
- Hermano de investigacion: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m
- Demo en navegador (Space): https://huggingface.co/spaces/ahmadsy/tashkeel-compare
- Repositorio de pesos y codigo: https://huggingface.co/ahmadsy/tashkeel-nano-1p1m-commercial/tree/main
