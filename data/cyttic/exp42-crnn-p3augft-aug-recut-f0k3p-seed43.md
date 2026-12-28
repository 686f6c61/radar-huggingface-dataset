# cyttic/exp42-crnn-p3augft-aug-recut-f0k3p-seed43

## Resumen

`exp42-crnn-p3augft-aug-recut-f0k3p-seed43` es un modelo CRNN (red neuronal convolucional recurrente) con cabecera CTC para reconocimiento de texto manuscrito (OCR/HWR) sobre líneas del manuscrito histórico Pinkas. Lo publica el usuario `cyttic` en Hugging Face como parte de una serie de experimentos denominada exp42, en concreto el run `new_f0k3p_ft_s43`.

El modelo es un ajuste fino (finetune) con semilla 43 del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43`, entrenado sobre 108 líneas reales de Pinkas procedentes de 3 páginas de adaptación. Con 5.329.926 parámetros, es un modelo muy pequeño (del orden de 5 M) pensado para experimentación en transcripción de documentos históricos, no para uso generalista.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye `results.json`, predicciones de dev y log de entrenamiento) que documenta el efecto de aumentación de datos y ajuste fino sobre un dominio manuscrito concreto, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clasico de reconocimiento de texto de lineas: una red convolucional extrae caracteristicas de la imagen de la linea manuscrita y una red recurrente modela la secuencia, entrenada con una funcion de perdida CTC que permite alinear secuencia de imagen y transcripcion sin segmentacion a nivel de caracter. El numero de parametros (5,33 M) es coherente con una CRNN compacta para alfabetos pequenos.

El entrenamiento parte del checkpoint `exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43` (pretrain/adaptacion sobre datos Pinkas con glifos generados por LLM y 50k, segun la nomenclatura del run) y se hace finetune con 108 lineas reales del manuscrito Pinkas repartidas en 3 paginas de adaptacion. La aumentacion de datos en tiempo de entrenamiento esta activa (`exp42_pinkas/pinkas_augment.py`), con pliegue de rotacion A1. Las paginas retenidas (held-out) son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). Semilla 43. No se documenta en la informacion disponible el uso de RLHF/DPO, dado que no es un modelo de lenguaje generativo.

## Capacidades

- Reconocimiento de texto manuscrito (HWR/OCR) a nivel de linea sobre imagenes de manuscritos historicos Pinkas.
- Decodificacion CTC greedy en el conjunto de desarrollo.
- Entrenado especificamente sobre escritura manuscrita historica (seculo XVIII, manuscritos judios del dominio Pinkas), no sobre texto impreso general.
- No es un modelo generativo: no soporta generacion de texto abierta, razonamiento, tool calling, agentes ni multi-step reasoning.
- Capacidades multilingues: no disponible (el modelo card no las declara; la serie esta orientada al dominio Pinkas).
- Capacidad especial: aumentacion de datos en el entrenamiento (rotacion y transformaciones) y ajuste fino reciente sobre diferencias de dominio.

## Casos de uso

- Transcripcion asistida de archivo historico Pinkas: el modelo puede procesar imagenes de lineas manuscritas segmentadas y devolver transcripciones candidatas con un CER de 0,1572 en las paginas de dev, utiles como primera pasada para revisores humanos.
- Linea base de investigacion en OCR historico: sirve como punto de partida reproducible (semilla 43, log y predicciones incluidas) para comparar el efecto de augmentacion (A1 rotation fold 0) y de finetuning con 108 lineas frente a checkpoints pre-augmentados.
- Pipeline de segmentacion y reconocimiento: al ser una CRNN CTC compacta (5,33 M), puede integrarse en un pipeline mayor en el que un detector de lineas o un proceso de recorte alimente las imagenes al modelo.
- Validacion de datasets: permite generar predicciones sobre paginas retenidas (Page 127_1, 122_2, etc.) para medir deriva de dominio entre paginas del mismo corpus.
- Prototipado en entornos con recursos limitados: 5,33 M de parametros y pesos safetensors permiten inferencia en CPU o GPUs modestas para pruebas de concepto.
- Etiquetado asistido para ampliar el conjunto de entrenamiento: usar las predicciones con CER conocido para revisar y corregir manualmente y asi generar mas lineas etiquetadas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | CER | 0,1572 |
| Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | WER | 0,4937 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 5,33 M de parametros (aproximadamente 21 MB en fp32) el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres; tambien ejecutable en CPU para pruebas.
- Cabe en consumer GPU: si, practicamente en cualquier GPU actual (RTX series, GPU integradas modernas) y en CPU.
- Opciones de despliegue: no disponible en la model card; al ser safetensors, seria necesaria una plataforma de inferencia compatible con CRNN/CTC o cargar los pesos con PyTorch y escribir el preprocesado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (esos runtimes estan orientados a modelos de lenguaje).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos comparables dentro del mismo corpus Pinkas ni benchmarks contra otros sistemas OCR/HWR.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 108 lineas de 3 paginas de Pinkas; el CER de 0,1572 no es extrapolable a otros manuscritos, idiomas o escrituras.
- WER alto (0,4937): aproximadamente la mitad de las palabras erroneas en dev, lo que obliga a revision humana.
- Riesgo de alucinacion a nivel de caracter: la decodificacion CTC greedy puede producir inserciones y sustituciones, especialmente con ruido o contrastes distintos al de entrenamiento.
- Dependencia del preprocesado (contrast stretching): los resultados de dev se reportaron sobre imagenes con contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Licencia MIT en el repositorio del modelo; los datos de entrenamiento proceden del Pinkas Dataset bajo CC-BY-4.0, por lo que el uso de los datos requiere atribucion a Rabaev, Kurar Barakat y El-Sana.
- Sin documentacion de cuantizacion ni de idiomas soportados; no apto para produccion sin validacion adicional.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha; sin senales de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-recut-f0k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-f0k3p-llmgen-50k-seed43
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card sin URL directa; ver "Pinkas Dataset" en Zenodo, autores Rabaev, Kurar Barakat y El-Sana.
- Ficheros en el repo: model.safetensors, results.json, dev_predictions.tsv, train log (sin URL individual publicada).
- Otros enlaces relevantes: no disponible.
