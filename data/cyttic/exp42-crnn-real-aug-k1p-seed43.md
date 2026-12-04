# cyttic/exp42-crnn-real-aug-k1p-seed43

## Resumen

`cyttic/exp42-crnn-real-aug-k1p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en el corpus Pinkas. Lo desarrolla el autor identificado como `cyttic` en el marco de una serie de experimentos denominada "exp42" (pilot Pinkas). No es un modelo de lenguaje generativo, sino un lector CTC basado en una red neuronal convolucional-recurrente (CRNN) entrenado para transcribir líneas de texto de manuscritos.

El modelo se ha afinado "from scratch" (sin pesos preentrenados) sobre 12 líneas reales del Pinkas con una única página de adaptación, semilla 43 y aumento de datos activado. Con 5,33 millones de parámetros, es un modelo muy pequeño orientado a una tarea concreta: la lectura de líneas manuscritas segmentadas. Su relevancia es de nicho, dentro de la investigación en humanidades digitales y reconocimiento de escritura histórica.

Los resultados publicados en la model card son modestos: sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) reporta un CER de 0,7084 y un WER de 1,0528, lo que indica un rendimiento limitado y un margen amplio de mejora. El modelo se distribuye con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a hebreo manuscrito histórico por el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Pipeline | no disponible |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales para extraer rasgos visuales de la línea de texto, capas recurrentes para modelar la secuencia y una capa de salida con pérdida CTC que permite alinear secuencias de longitud variable sin segmentación a nivel de carácter. El autor describe el modelo como "crnn CTC reader".

El entrenamiento parte de cero (finetune from scratch), sin inicialización desde un modelo preentrenado, con semilla 43 y sobre 12 líneas reales del corpus Pinkas correspondientes a una página de adaptación. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documentan en la información disponible detalles sobre número de épocas, composición exacta del conjunto de entrenamiento, ni uso de RLHF/DPO (improcedente en esta tarea).

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen segmentadas (transcripción línea a línea).
- Decodificación CTC con estrategia greedy, según los resultados reportados.
- Entrenamiento con aumento de datos para robustez frente a variaciones de la escritura.
- Especialización en el dominio del corpus Pinkas (manuscritos hebreos históricos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR.

## Casos de uso

- Transcripción asistida de manuscritos hebreos históricos: el modelo puede procesar líneas segmentadas de páginas del corpus Pinkas y generar una transcripción preliminar que un paleógrafo revise y corrija. Es adecuado por su especialización en ese dominio concreto, aunque el CER de 0,7084 exige revisión humana intensiva.
- Investigación en humanidades digitales: sirve como línea base reproducible (semilla fija, script de aumento publicado) para comparar variantes de aumento de datos y arquitecturas CRNN en reconocimiento de escritura histórica.
- Experimentación académica con CTC: al ser un modelo pequeño (5,3 M de parámetros) y de entrenamiento desde cero, es útil para estudiar el efecto del aumento de datos y de pocas líneas de adaptación en el rendimiento de un lector CTC.
- Prototipado de pipelines de OCR histórico: puede integrarse en un flujo que segmente páginas en líneas (mediante un detector previo) y pase cada línea al CRNN para obtener borradores de transcripción.
- Evaluación comparativa de decodificación: permite comparar decodificación greedy frente a búsqueda por haz u otras estrategias sobre las mismas predicciones de desarrollo (`dev_predictions.tsv` incluido en el repo).
- Docencia y demostraciones: por su tamaño reducido y licencia MIT, es apto para ilustrar el funcionamiento de una CRNN con CTC en cursos de visión por computador o procesamiento de documentos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0,7084 |
| WER (dev) | 1,0528 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,33 millones de parámetros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo CRNN y no un transformer generativo, no es compatible con vLLM, TGI ni Ollama de forma nativa; requeriría un script de inferencia propio (PyTorch) o exportación a ONNX/TorchScript.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cabría comparar con otros lectores CTC para escritura histórica (por ejemplo, variantes CRNN entrenadas sobre el Pinkas Dataset), pero no se han aportado datos de rendimiento de esos modelos en esta ficha, por lo que la comparación cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-k1p-seed43 | 5,33 M | no aplica | 0,7084 (dev) | MIT | Hugging Face |
| Alternativas CRNN sobre Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,7084 y WER de 1,0528 sobre desarrollo indican que la transcripción requiere corrección humana sustancial.
- Entrenamiento con muy pocos datos: solo 12 líneas reales de una página de adaptación, lo que limita la generalización.
- Sesgo de dominio: especializado en el corpus Pinkas; probable degradación fuera de ese estilo de escritura o de otros manuscritos.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles pero incorrectas en zonas ambiguas.
- Idiomas: no se documentan idiomas soportados; el uso previsto es hebreo manuscrito histórico.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar en despliegues comerciales.
- Sin pipeline declarado en Hugging Face: la integración requiere código propio.
- Fecha de creación futura en los metadatos (2026-12-04), lo que puede indicar un repositorio de prueba o experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k1p-seed43
- Pinkas Dataset (Zenodo, 2019): referencia citada en la model card, sin URL directa en la información disponible.
- Repositorio o paper adicional: no disponible.
