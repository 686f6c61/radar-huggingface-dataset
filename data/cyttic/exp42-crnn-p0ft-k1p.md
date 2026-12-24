# cyttic/exp42-crnn-p0ft-k1p

## Resumen

`exp42-crnn-p0ft-k1p` es un modelo de reconocimiento de texto manuscrito (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte de una serie de experimentos denominada "Pinkas pilot (exp42)", en concreto la ejecucion `crnn_p0ft_k1_s42`, y se ha obtenido mediante ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, utilizando la semilla 42 y 12 lineas reales del corpus Pinkas procedentes de una unica pagina de adaptacion.

El modelo esta orientado a la lectura de lineas de manuscrito historico del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) y cuenta con 5.329.926 parametros totales segun los metadatos del Hub. Su relevancia es acotada pero clara: documenta un experimento reproducible de adaptacion de un lector CRNN a un dominio muy especifico con muy pocos datos (12 lineas) y publica las predicciones de validacion junto con los pesos.

Los resultados publicados por el autor son modestos: sobre 3 paginas de validacion (108 lineas, con estiramiento de contraste y decodificacion voraz) se reporta un CER de 0,6337 y un WER de 0,9969, lo que indica que el modelo todavia no produce transcripciones utilizables en produccion y debe considerarse un artefacto de investigacion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision para lineas de texto, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas es manuscrito historico en hebreo |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clasica para reconocimiento de texto en imagen: un extractor convolucional que procesa la linea de imagen, una capa recurrente que modela la secuencia de caracteres y una cabeza de salida con funcion de perdida CTC para alinear secuencias sin segmentacion a nivel de caracter. El modelo no es un transformer ni un modelo de lenguaje; su "contexto" no aplica en el sentido habitual, ya que opera sobre imagenes de lineas de texto.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y aplica un ajuste fino con 12 lineas reales del corpus Pinkas correspondientes a 1 pagina de adaptacion, con semilla 42. El autor indica que la evaluacion de validacion se realizo sobre 3 paginas (108 lineas) con estiramiento de contraste y decodificacion voraz (greedy). No se dispone de informacion sobre el numero de tokens, composicion del dataset de preentrenamiento, uso de RLHF/DPO (no aplica a un modelo OCR) ni innovaciones tecnicas adicionales mas alla del pipeline CRNN+CTC estandar.

## Capacidades

- Reconocimiento optico de caracteres sobre lineas de manuscrito historico (transcripcion linea a linea).
- Decodificacion CTC voraz para convertir la salida de la red en secuencias de caracteres.
- Procesamiento de imagenes con preprocesado de estiramiento de contraste, segun la configuracion de evaluacion del autor.
- Ajuste de dominio sobre un corpus especifico (Pinkas) con muy pocos datos.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues generales.
- No dispone de modo de razonamiento (thinking), vision generativa, audio ni generacion de texto libre.

## Casos de uso

- Investigacion academica en OCR de manuscritos historicos: el modelo sirve como punto de partida reproducible (semilla 42, 12 lineas de adaptacion) para estudiar el efecto del ajuste fino con pocos datos en lectores CRNN sobre el corpus Pinkas.
- Experimentos de adaptacion de dominio con datos escasos: permite comparar estrategias de finetune (numero de lineas, preprocesado de contraste) frente al checkpoint base `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`.
- Analisis de errores en transcripcion CTC: las predicciones de validacion (`dev_predictions.tsv`) permiten estudiar donde falla el modelo (CER 0,6337, WER 0,9969) y disenar mejoras de preprocesado o aumentado de datos.
- Linea base para benchmarking interno: al publicar pesos, resultados (`results.json`) y log de entrenamiento, puede usarse como referencia en comparativas de lectores CRNN sobre el dataset Pinkas.
- Prototipado de pipelines de digitalizacion de archivos historicos: integrable como modulo de lectura de lineas en un pipeline mayor, siempre que se asuma su baja precision actual y se combine con revision humana.
- Docencia y formacion en OCR: ejemplo compacto (5,3 M de parametros) y ligero para explicar el funcionamiento de CRNN + CTC y la evaluacion con CER/WER en un caso real.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (validacion: 3 paginas, 108 lineas, contraste estirado, decodificacion voraz):

| Metrica | Valor |
|---|---|
| CER (validacion) | 0,6337 |
| WER (validacion) | 0,9969 |
| Paginas de validacion | 3 |
| Lineas de validacion | 108 |

No se han publicado resultados de benchmarks comparativos adicionales (por ejemplo frente a otros lectores CRNN) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parametros en safetensors (aproximadamente 21 MB en fp32), el modelo cabe holgadamente en cualquier GPU consumer, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se requieren GPU de datacenter (A100, H100); cualquier GPU consumer (por ejemplo RTX 4090, RTX 3060 o incluso integradas) es suficiente. El cuello de botella sera el preprocesado de imagenes, no los pesos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con unos pocos cientos de MB de VRAM libres.
- Opciones de despliegue: no se documentan en la informacion disponible; al publicarse solo `model.safetensors` sin pipeline declarado, se requerira cargar los pesos con el codigo de arquitectura del autor (no incluido en el repositorio). No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p0ft-k1p` | 5,33 M | no aplica (OCR de lineas) | CER 0,6337 / WER 0,9969 en 108 lineas de validacion | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (checkpoint base) | no disponible | no aplica (OCR de lineas) | no disponible | no disponible | Hugging Face |
| Otros lectores CRNN para Pinkas | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables de la misma categoria con los que establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Precision muy baja: CER 0,6337 y WER 0,9969 sobre la validacion indican que la mayoria de las lineas no se transcriben correctamente; no es apto para produccion sin revision humana intensiva.
- Entrenamiento con datos muy escasos: solo 12 lineas reales de 1 pagina de adaptacion, lo que limita la generalizacion a otras paginas, estilos o manuscritos.
- Sesgo de dominio: el modelo esta especializado en el corpus Pinkas y en las condiciones de preprocesado evaluadas (contraste estirado); su comportamiento fuera de ese dominio es desconocido.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial; requiere atribucion, no admite uso comercial y obliga a compartir derivados bajo la misma licencia.
- El corpus Pinkas original es CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), pero la licencia del modelo derivado es la indicada arriba.
- No se declara pipeline ni codigo de inferencia en el repositorio; el tamano del repo aparece como 0.0 GB en metadatos, por lo que la reproducibilidad depende de los archivos incluidos (`model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento).
- Con 0 descargas y 0 likes en el momento de la consulta, el modelo no ha sido validado por la comunidad.
- Riesgo de alucinacion en el sentido de transcripciones incorrectas (inserciones, sustituciones y omisiones de caracteres), inherente a la decodificacion CTC con modelos poco entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p
- Checkpoint base citado en la model card: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3477575
