# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44`, publicado por el usuario `cyttic`, es un lector de texto manuscrito basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC. Su proposito es el reconocimiento optico de escritura manuscrita (HTR) sobre paginas del corpus historico Pinkas, un conjunto de manuscritos hebreos anotados a nivel de linea.

Se trata de un experimento (run `new_f0k3p_pre_s44`, semilla 44) dentro de la serie "Pinkas pilot (exp42)", entrenado desde cero sobre un conjunto sintetico generado por el propio autor, `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`, con aumento de datos activado en tiempo de entrenamiento. El modelo ocupa apenas 0,0 GB en el repositorio y cuenta con 5.329.926 parametros en sus pesos completos, lo que lo sitúa en la categoria de modelos ligeros de vision para OCR historico.

Es relevante como pieza de investigacion reproducible en HTR sobre hebreo historico: publica predicciones de desarrollo, resultados y log de entrenamiento, y evalua explicitamente sobre paginas retenidas (held-out), lo que permite auditar el comportamiento real del modelo en lineas no vistas durante el entrenamiento. No es un modelo de lenguaje generalista ni esta pensado para generacion de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo con ventana de contexto; procesa lineas de imagen de altura normalizada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la model card (el corpus de entrenamiento es escritura manuscrita hebrea del Pinkas Dataset) |
| Licencia | mit |
| Formato de pesos | safetensors (archivo `model.safetensors`; acompanado de `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC ("crnn CTC reader"). La arquitectura combina capas convolucionales para extraer rasgos de la imagen de linea manuscrita con una parte recurrente que modela la secuencia, y una salida CTC que permite alinear caracteres sin segmentacion manual. Se entreno desde cero ("pretrain from scratch"), sin inicializar sobre un checkpoint previo de otro modelo de OCR.

El entrenamiento utilizo el conjunto sintetico `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`, con aumento de datos activado mediante el modulo `exp42_pinkas/pinkas_augment.py`. La configuracion concreta del run es `new_f0k3p_pre_s44`, semilla 44, con particion "A1 rotation fold 0". Las paginas retenidas para evaluacion son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documentan en la informacion disponible el numero de tokens (carece de sentido en un modelo de vision), la composicion detallada del dataset sintetico, el numero de epocas, la tasa de aprendizaje ni si se aplicaron tecnicas de refinamiento adicionales.

## Capacidades

- Reconocimiento optico de escritura manuscrita (HTR) a nivel de linea sobre imagenes de paginas historicas.
- Decodificacion CTC codiciosa (greedy) para transcribir secuencias de caracteres sin segmentacion previa.
- Entrenamiento con aumento de datos, lo que confiere cierta robustez frente a variaciones de rotacion y contraste (la evaluacion de desarrollo indica normalizacion por estiramiento de contraste).
- Evaluacion documentada mediante CER (Character Error Rate) y WER (Word Error Rate).
- No consta soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales mas alla de la lectura de imagen.
- No consta capacidad de generacion de lenguaje natural: el modelo transcribe, no dialoga.

## Casos de uso

- Digitalizacion de libros de registro historicos (Pinkas, takanot, memorias de comunidad): el modelo transcribe lineas de manuscrito hebreo procedente de colecciones escaneadas, permitiendo indexar y buscar contenido en archivos que hoy solo existen como imagen.
- Investigacion cuantitativa en humanidades digitales: al generar transcripciones con metrica CER/WER documentada, permite analizar terminologia, onomastica y estructuras discursivas de corpus historicos a gran escala.
- Construccion de conjuntos de datos auxiliares para entrenar modelos mayores: una CRNN ligera de 5,3 millones de parametros puede servir como etiquetadora automatica previa a revision humana en pipelines de paleografia.
- Transcripcion asistida en herramientas de archivo: integrar el modelo en una interfaz donde el paleografo revisa y corrige las lineas transcritas, aprovechando que el coste computacional es minimo.
- Prototipado de pipelines HTR con presupuesto de GPU bajo: con 5,3 millones de parametros, el modelo es viable en CPU o en GPU de gama baja para experimentos academicos.
- Referencia comparativa en experimentos de reproducibilidad: la publicacion de `results.json`, `dev_predictions.tsv` y log de entrenamiento permite replicar y comparar variantes (semillas, aumentos, particiones) en investigaciones sobre HTR hebreo.
- Segmentacion y filtrado de calidad en colecciones: usar el CER frente a transcripciones conocidas para detectar automaticamente paginas con condiciones de digitalizacion deficientes.

## Benchmarks y rendimiento

El autor publica resultados unicamente sobre el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev, 3 paginas / 108 lineas) | 0.3270 |
| WER (dev, 3 paginas / 108 lineas) | 0.8442 |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5.329.926 parametros, el modelo puede ejecutarse holgadamente en CPU. No se ha documentado un calculo exacto de VRAM en la informacion disponible.
- GPU recomendadas: no aplica una GPU de gama alta; el modelo cabe en cualquier GPU consumer actual (RTX 3060, RTX 4060, RTX 4090) e incluso en GPU integradas.
- Cabe en consumer GPU: si, sin practicamente restricciones por tamano.
- Opciones de despliegue: no se documentan en la model card; el formato `safetensors` sugiere el uso de PyTorch o frameworks compatibles con safetensors, pero no hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI (estas herramientas no estan orientadas a modelos CRNN/CTC).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado en la informacion disponible modelos comparables de la misma categoria (CRNN con CTC para HTR del Pinkas Dataset) con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad. El propio autor referencia el Pinkas Dataset como base de evaluacion (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), pero no se proporcionan los resultados de otros sistemas sobre esas mismas paginas.

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad | CER dev |
|---|---|---|---|---|---|---|
| `cyttic/exp42-crnn-...-seed44` | 5.329.926 | CRNN + CTC | no aplica | MIT | Hub de Hugging Face | 0.3270 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de desarrollo es 0.3270 y el WER 0.8442 sobre 108 lineas: es un rendimiento experimental, no apto como solucion lista para produccion sin revision humana.
- La ventana evaluada es muy pequena (3 paginas de desarrollo, mas 6 paginas retenidas declaradas), por lo que las metricas tienen alta varianza y pueden no generalizar a otros manuscritos o condiciones de captura.
- El conjunto de entrenamiento es sintetico (`cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k`): existe riesgo de sesgo dominio sobre el estilo de generacion del propio autor y de degradacion ante manuscritos reales con trazos, tintas o soportes distintos.
- La model card no especifica el alfabeto, las clases de salida ni la normalizacion aplicada al texto hebreo, por lo que no es posible confirmar el manejo de signos diacriticos, abreviaturas o ligaduras.
- El autor indica que la evaluacion de desarrollo se realizo con "contrast-stretched": variaciones de contraste o iluminacion en produccion pueden afectar el rendimiento.
- La licencia MIT permite uso comercial del modelo, pero el corpus Pinkas Dataset se distribuye bajo CC-BY-4.0 y exige atribucion; las paginas evaluadas provienen de ese corpus.
- Los conjuntos sinteticos generados en la serie "llmgen" pueden derivarse de salidas de modelos de lenguaje: conviene revisar los terminos de esos modelos generadores si se pretende un uso comercial amplio.
- El repositorio no incluye pipeline declarado en el Hub y el autor no documenta un script de inferencia en la informacion disponible.
- El modelo no es generalista: no debe usarse para tareas de generacion de texto, chat ni razonamiento fuera del ambito de transcripcion de lineas manuscritas.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed44
- Conjunto sintetico de entrenamiento: `cyttic/heb-pinkasglyph-recut-f0k3p-llmgen-50k` (referido en la model card; no se proporciona URL directa en la informacion disponible)
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0; referido en la model card, sin URL directa en la informacion disponible)
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
