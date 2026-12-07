# cyttic/optionb-kraken-hhdonly-s44

## Resumen

`optionb-kraken-hhdonly-s44` es un modelo de reconocimiento de líneas de texto manuscrito (line recognizer) para la herramienta Kraken 7.3, desarrollado por el usuario cyttic. No es un modelo de lenguaje generativo, sino una red neuronal de visión entrenada específicamente para transcribir imágenes de líneas de escritura a mano a texto. Se entrenó desde cero con el comando `ketos train` usando la red VGSL por defecto, con un tamaño de lote de 16, sobre el split denominado HHD Option-B.

El modelo forma parte de una serie de experimentos reproducibles (run `kraken_s44`, semilla 44) y se presenta explícitamente como línea base para el ítem de revisión #12. Su relevancia es acotada: sirve como referencia de rendimiento para futuros entrenamientos sobre el mismo conjunto de datos y para comparar configuraciones de Kraken en tareas de reconocimiento de escritura manuscrita histórica o documental.

El conjunto de entrenamiento consta de 3.872 líneas, con parada temprana sobre 949 líneas de desarrollo (20% de los escritores del train, semilla 42) y una única evaluación sobre 955 líneas de test disjuntas tanto por escritor como por párrafo. El resultado publicado es un CER de 0,0783 y un WER de 0,3205 medidos con jiwer sobre texto en bruto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red VGSL por defecto de Kraken 7.3 (reconocimiento de líneas, CNN + capas recurrentes según plantilla VGSL estándar) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (depende del alfabeto y corpus de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | no disponible (formato nativo de Kraken/ketos, presumiblemente `.prtg` o similar; el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo se entrenó con `ketos train` de Kraken 7.3 usando la red VGSL por defecto, que en Kraken combina capas convolucionales para extraer características de la imagen de la línea con capas recurrentes (LSTM/GRU) y una capa de salida CTC para alinear secuencias de caracteres. El tamaño de lote fue de 16 y el entrenamiento partió de cero (sin inicialización desde un modelo preentrenado).

Los datos provienen del split `cyttic/hhd-optionb-split`: 3.872 líneas de entrenamiento, 949 de desarrollo (20% de los escritores del train, semilla 42) y 955 de test disjuntas por escritor y por párrafo, lo que evita fuga de información entre particiones. Se aplicó parada temprana sobre el conjunto de desarrollo y el mejor modelo se evaluó una sola vez sobre el test. No se documenta en la información disponible el número de épocas, la composición del corpus ni si hubo aumentación de datos.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea: convierte una imagen de línea de texto manuscrito en una cadena de texto.
- Transcripción de documentos históricos o archivísticos, siempre que el alfabeto coincida con el del corpus de entrenamiento.
- Evaluación reproducible: el modelo está pensado como línea base comparable dentro de una serie de experimentos con semillas y splits fijos.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No es un modelo multilingüe ni generativo; su alcance lingüístico queda limitado al vocabulario y alfabeto del corpus HHD Option-B.
- No soporta visión general más allá de la transcripción de líneas manuscritas.

## Casos de uso

- Línea base para experimentos de HTR: sirve para comparar nuevas configuraciones de Kraken (otras redes VGSL, aumentación, tamaños de lote) sobre el mismo split HHD Option-B, ya que ofrece métricas CER/WER reproducibles con semilla fija.
- Transcripción de colecciones documentales manuscritas: se puede integrar en un pipeline de Kraken para segmentar y transcribir páginas de archivo, siempre que el estilo de escritura se parezca al del corpus de entrenamiento.
- Digitalización de fondos históricos con revisión humana: dado el WER de 0,3205, el modelo es adecuado como primera pasada que un revisor corrige, no como transcripción final automática.
- Evaluación de calidad de segmentación: al medir CER por línea, permite aislar errores de reconocimiento de los errores de segmentación previa en un pipeline documental.
- Reproducibilidad de investigación: útil para replicar el resultado del ítem de revisión #12 y verificar la estabilidad del entrenamiento con la semilla 44.
- Prototipado de modelos HTR específicos de dominio: sirve como punto de partida para medir cuánto mejora un modelo al añadir datos o ajustar hiperparámetros sobre el mismo corpus.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Herramienta |
|---|---|---|---|
| CER | 0,0783 | 955 líneas de test (disjuntas por escritor y párrafo) | jiwer, texto en bruto |
| WER | 0,3205 | 955 líneas de test (disjuntas por escritor y párrafo) | jiwer, texto en bruto |

No se han publicado en la información disponible resultados comparativos con otros modelos sobre el mismo conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una red de reconocimiento de líneas de tamaño moderado, es previsible que quepa en GPU de consumo, pero no se documenta la cifra.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable según la arquitectura típica de Kraken, pero no confirmada en la información disponible.
- Opciones de despliegue: Kraken 7.3 (`ketos`/`kraken` CLI y API Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | CER / WER | Licencia |
|---|---|---|---|---|
| optionb-kraken-hhdonly-s44 | Kraken VGSL, desde cero | 3.872 líneas HHD Option-B | 0,0783 / 0,3205 | MIT |
| Otros modelos de la serie `cyttic` sobre el mismo split | Kraken VGSL | mismo split, otras semillas/configuraciones | no disponible en esta ficha | MIT (presumible) |
| Modelos HTR preentrenados de Kraken (p. ej. modelos genéricos de escritura histórica) | Kraken VGSL preentrenado | corpus amplios multi-dominio | no disponible | varía |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- El WER de 0,3205 indica que aproximadamente uno de cada tres tokens a nivel de palabra difiere del texto de referencia; no es apto para transcripción automática sin revisión.
- El modelo se entrenó solo con 3.872 líneas de un único corpus (HHD Option-B); es probable que generalice mal a otras manos, idiomas, alfabetos o dominios documentales.
- No se documentan los idiomas ni el alfabeto cubiertos, lo que impide garantizar su uso fuera del corpus original.
- Riesgo de sesgo hacia los estilos de escritura presentes en el split de entrenamiento; las métricas de test son disjuntas por escritor, pero siguen dentro del mismo corpus.
- No hay información sobre calibración de confianza ni sobre tasas de error por carácter que permitan umbrales de rechazo en producción.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia y los derechos del corpus HHD antes de desplegarlo.
- El repositorio figura con 0.0 GB, por lo que no se puede confirmar que los pesos estén efectivamente publicados en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-kraken-hhdonly-s44
- Split de datos: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Kraken (herramienta de HTR): https://kraken.re
- Repositorio de Kraken: https://github.com/mittagessen/kraken
- jiwer (métrica CER/WER): https://github.com/jitsi/jiwer
