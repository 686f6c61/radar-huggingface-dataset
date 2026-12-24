# cyttic/exp42-crnn-p3augft-aug-k12p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k12p-seed43` es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito (lectura de linea completa, "line-level OCR"), publicado por el usuario `cyttic` en Hugging Face dentro del experimento denominado "Pinkas pilot (exp42)". Se corresponde con la ejecucion `crnn_p3augft_aug_k12_s43`: un ajuste fino (seed 43) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` sobre 326 lineas reales del corpus Pinkas, repartidas en 12 paginas de adaptacion, con aumento de datos activado en tiempo de entrenamiento.

El modelo resuelve el problema de transcripcion automatica de documentos historicos manuscritos del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), un corpus de registros comunitarios judios con escritura cursiva hebrea y estilos heterogeneos. Con 5.329.926 parametros, es un modelo pequeno y orientado a despliegue ligero, no a razonamiento generativo general.

Su relevancia es acotada y experimental: se trata de un checkpoint intermedio de una serie de pruebas de adaptacion de dominio con muy pocos datos (326 lineas), y el autor informa de un CER del 0,1024 y un WER del 0,3467 sobre 3 paginas de validacion (108 lineas, con estirado de contraste y decodificacion voraz). No se publican prestaciones fuera de ese conjunto de validacion ni metricas comparativas con otros sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de linea, sin ventana de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; el corpus de entrenamiento es escritura manuscrita hebrea (Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC: capas convolucionales que extraen caracteristicas de la imagen de la linea manuscrita, seguidas de capas recurrentes que modelan la secuencia y una cabecera CTC que permite alinear imagen y transcripcion sin segmentacion a nivel de caracter. El nombre del run (`k12p`) sugiere un alfabeto o juego de clases de 12 caracteres, pero la composicion exacta del vocabulario no se detalla en la informacion disponible.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y realiza un ajuste fino con semilla 43 sobre 326 lineas reales de Pinkas pertenecientes a 12 paginas de adaptacion. Se aplica aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, cuyo detalle de transformaciones no se especifica. No se indica numero total de tokens ni de iteraciones, ni el uso de RLHF o DPO (no aplica a un modelo discriminativo de OCR). El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que no se han podido inspeccionar en la informacion proporcionada.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de linea (line-level OCR) sobre imagenes de documentos historicos.
- Decodificacion CTC con estrategia voraz (greedy), segun la evaluacion reportada por el autor.
- Adaptacion a un dominio concreto: paginas del corpus Pinkas con escritura cursiva hebrea.
- Robustez parcial frente a variacion de contraste: la evaluacion se realizo sobre paginas con estirado de contraste.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas ni vision general.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingues: no disponibles; el unico dominio documentado es el hebreo manuscrito del corpus Pinkas.

## Casos de uso

- Digitalizacion de registros comunitarios historicos: el modelo transcribe lineas manuscritas de paginas de Pinkas a texto plano, lo que permite indexar y buscar contenido en archivos que hasta ahora solo existian en imagen.
- Pipeline de human-in-the-loop para archivos: con un CER del 10,24 % sobre validacion, la salida se puede usar como pretranscripcion que un paleografo corrige, reduciendo el coste frente a la transcripcion manual completa.
- Etiquetado asistido de corpus para entrenamiento posterior: las transcripciones del modelo, tras revision, sirven para ampliar el conjunto de datos de nuevos ajustes finos del mismo dominio.
- Investigacion en adaptacion de dominio con pocos datos: el run documenta el efecto de ajustar un CRNN con solo 326 lineas y aumento de datos, util como referencia metodologica en experimentos de OCR historico.
- Filtrado y clasificacion de paginas candidatas: aplicando el lector sobre lotes de imagenes se pueden detectar paginas con texto legible y descartar las deterioradas antes de un proceso de transcripcion costoso.
- Integracion en visores de documentos: al tener 5,3 millones de parametros, el modelo puede ejecutarse en CPU junto a un visor web de archivo para ofrecer transcripcion bajo demanda de la linea seleccionada.
- Extraccion de nombres y fechas en registros: si el alfabeto de 12 clases corresponde a un subconjunto controlado de caracteres, el lector puede emplearse para localizar campos concretos (nombres, cifras) en formularios manuscritos estandarizados.

## Benchmarks y rendimiento

Unicos resultados publicados en la model card, sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1024 |
| WER | 0,3467 |
| Conjunto de evaluacion | 3 paginas, 108 lineas (dev) |
| Decodificacion | Greedy (CTC) |
| Preprocesado | Estirado de contraste |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros sistemas (MMLU, HumanEval, GSM8K u otros no aplican a esta tarea; no hay cifras de CER/WER de modelos alternativos).

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en precision completa para 5,33 millones de parametros (unos 21 MB en fp32, unos 11 MB en fp16); el cuello de botella real es la memoria de activaciones de las capas convolucionales, dependiente de la resolucion de la imagen de linea, no disponible.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni similar. Funciona en CPU.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o iGPU moderna, y tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch a partir de `model.safetensors`; no se documenta soporte de vLLM, TGI, llama.cpp u Ollama (no aplica a una CRNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-k12p-seed43 | 5,33 M | no aplica | CER 0,1024 / WER 0,3467 en dev (108 lineas) | cc-by-nc-sa-4.0 | Hugging Face, 0 descargas |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k | no disponible | no aplica | no disponible | no disponible | Hugging Face (checkpoint base) |
| OCR generalista tipo Tesseract o Kraken | no disponible | no aplica | no disponible | no disponible | open source |
| Modelos OCR comerciales (API) | no disponible | no disponible | no disponible | propietaria | API de pago |

No hay datos de rendimiento comparativos en la informacion proporcionada; los modelos alternativos se citan solo como referencia de categoria.

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con el corpus Pinkas (manuscritos comunitarios judios); el rendimiento fuera de ese dominio, estilo de escritura o tipo de documento es desconocido.
- Riesgo de error: el WER del 34,67 % en validacion implica que aproximadamente un tercio de las palabras contiene errores, lo que descarta el uso sin revision humana en transcripcion definitiva.
- Tamano de evaluacion reducido: 108 lineas de 3 paginas, con estirado de contraste; las cifras no son extrapolables a condiciones de imagen sin ese preprocesado.
- Adaptacion con muy pocos datos (326 lineas reales): riesgo de sobreajuste y de degradacion al cambiar de pagina o de escribano.
- Licencia CC-BY-NC-SA 4.0: prohibido el uso comercial y obliga a compartir igual las obras derivadas con atribucion; cualquier producto comercial que use el modelo o sus salidas derivadas requeriria otra licencia.
- Los datos de entrenamiento proceden de Pinkas (CC-BY-4.0); se debe mantener la atribucion a Rabaev, Kurar Barakat y El-Sana.
- Repositorio con tamano declarado de 0.0 GB y 0 descargas: la disponibilidad de los ficheros auxiliares (`results.json`, `dev_predictions.tsv`, log) no se ha verificado.
- El idioma y el vocabulario exactos no estan documentados en los metadatos del Hub; el sufijo `k12p` no se explica en la model card.

## Enlaces

- [Hugging Face: cyttic/exp42-crnn-p3augft-aug-k12p-seed43](https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p-seed43)
- Checkpoint base citado en la model card: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` (enlace no verificado en la informacion proporcionada)
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL exacta no disponible en la informacion proporcionada.
