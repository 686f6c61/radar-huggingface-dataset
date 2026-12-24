# cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s44

## Resumen

`optionb-crnn-lc-hhdonly-aug-n2000-s44` es un modelo de reconocimiento de texto manuscrito en línea (line reader) basado en una arquitectura CRNN (red convolucional recurrente) con salida CTC, al estilo de PyLaia. Lo publica el usuario de Hugging Face `cyttic` como parte de una línea de experimentos de curvas de aprendizaje sobre el conjunto de datos `cyttic/hhd-optionb-split`. El modelo se ha entrenado desde cero con 2000 líneas de entrenamiento procedentes de 177 escritores distintos y ha alcanzado su mejor época en la iteración 79.

Con 5,3 millones de parámetros, es un modelo pequeno orientado a transcripcion de lineas manuscritas, no a generacion de texto general. Su interes radica en que documenta de forma reproducible el efecto del tamano del conjunto de entrenamiento (curva de aprendizaje) en un modelo CTC con augmentation activa, y publica las metricas de test junto con las predicciones. Es relevante como referencia tecnica para quienes investigan reconocimiento de escritura manuscrita con recursos limitados y modelos ligeros desplegables en CPU.

No se dispone de informacion sobre el pipeline declarado, los idiomas soportados ni el contexto, ya que no aplica a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con salida CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion de lineas, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clasico de un lector de lineas CRNN con funcion de perdida CTC: cinco bloques convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una cabeza de clasificacion CTC. Es la arquitectura tipica de la familia PyLaia para reconocimiento de texto manuscrito (HTR).

El entrenamiento se realizo desde cero sobre el split Option-B de HHD (`cyttic/hhd-optionb-split`), en la ejecucion `lc_hhdonly_n2000_s44` con semilla 44. La curva de aprendizaje utilizo 2000 lineas de entrenamiento de 177 escritores, seleccionados mediante subconjuntos anidados de escritores (`SUBSET_SEED` 42). Se activo augmentation en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). No se aplico una fase 2 de ajuste. La mejor epoca fue la 79, evaluada sobre el 20 % fijo de escritores de desarrollo. En test (955 lineas, decodificacion greedy con entrada con contraste estirado) se obtuvo CER 0,0808 y WER 0,3454.

## Capacidades

- Reconocimiento de texto manuscrito en lineas a partir de imagenes, mediante decodificacion CTC.
- Decodificacion greedy sobre las probabilidades emitidas por la BiLSTM.
- Funcionamiento con entrada preprocesada con contraste estirado (contrast stretch), tal como se especifica en la model card.
- No dispone de generacion de texto abierta, razonamiento, codigo, matematicas, vision general, tool calling ni capacidades multiagente.
- Soporte multilingue: no disponible.

## Casos de uso

- Digitalizacion de documentos manuscritos historicos: el modelo transcribe lineas de texto a partir de imagenes preprocesadas, adecuado para archivos y colecciones con escritura manuscrita acotada a un vocabulario de escritores similar al del conjunto HHD.
- Linea base reproducible en investigacion HTR: al publicarse con semilla, logs, predicciones y resultados, sirve como referencia de curva de aprendizaje con 2000 lineas para comparar con otros tamanos de muestra o configuraciones de augmentation.
- Prototipado de pipelines de OCR manuscrito en entornos con recursos limitados: con solo 5,3 M de parametros, puede ejecutarse en CPU o GPU consumer para pruebas de concepto.
- Evaluacion de estrategias de seleccion de escritores: el entrenamiento con subconjuntos anidados de escritores (177 en total) permite estudiar el impacto de la diversidad de estilos de escritura en el CER y el WER.
- Comparacion de preprocesado de imagen: el uso documentado de contraste estirado en test permite evaluar variantes de normalizacion y su efecto en CER (0,0808) y WER (0,3454).
- Generacion de transcripciones para anotacion asistida: los archivos `test_predictions.tsv` incluidos pueden servir como punto de partida para revision humana y correccion en flujos de etiquetado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER (Character Error Rate) | 0,0808 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| WER (Word Error Rate) | 0,3454 | Test de 955 lineas, decodificacion greedy, entrada con contraste estirado |
| Mejor epoca | 79 | Evaluada sobre el 20 % fijo de escritores de desarrollo |

No se han publicado mas resultados de benchmarks comparativos en la informacion disponible.

## Requisitos de hardware

- Con 5,3 millones de parametros, la huella en memoria de los pesos es del orden de 21 MB en fp32 (estimacion aproximada); no se dispone de datos oficiales de VRAM.
- Cabe con holgura en cualquier GPU consumer actual (por ejemplo, series RTX 3060, 4060 o superiores) y tambien en CPU para inferencia por lotes pequenos.
- No se recomiendan GPU de datacenter (A100, H100) salvo que se necesite paralelismo masivo; el modelo es demasiado pequeno para aprovecharlas.
- Opciones de despliegue: al ser un modelo safetensors de arquitectura PyLaia/CRNN CTC, lo natural es importar los pesos en el framework de entrenamiento correspondiente; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s44 | 5.329.926 | no aplica | HTR (lineas manuscritas) | CC BY-NC-SA 4.0 | Hugging Face (0 descargas) |
| Modelos de referencia de PyLaia | no disponible | no aplica | HTR (lineas manuscritas) | no disponible | no disponible |
| Modelos CRNN CTC de HTR en HHD | no disponible | no aplica | HTR (lineas manuscritas) | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables directos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir bajo la misma licencia las obras derivadas, con atribucion.
- El modelo se ha entrenado unicamente con 2000 lineas de 177 escritores, por lo que su generalizacion a otros escritores, dominios graficos o tipos de documentos no esta garantizada.
- El WER (0,3454) es notablemente alto frente al CER (0,0808), lo que indica errores en la segmentacion de palabras ademas de errores de caracteres.
- Las predicciones dependen del preprocesado (contraste estirado); sin ese tratamiento la precision puede degradarse y no se han publicado resultados para otras condiciones.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion aplicables a un modelo de transcripcion restrictivo.
- Repositorio con 0 descargas y 0 likes; creado el 5 de diciembre de 2026 y actualizado el 17 de diciembre de 2026. Tamano del repo reportado como 0.0 GB en los metadatos.
- Los archivos auxiliares incluidos (results.json, test_predictions.tsv, logs de entrenamiento) son necesarios para reproducir resultados; su ausencia condiciona la evaluabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n2000-s44
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Repositorios o papers adicionales: no disponible
