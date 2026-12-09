# allahurodrigues/trocr-small-gnhk-int8

## Resumen

TrOCR-small GNHK int8 es un modelo de reconocimiento de texto manuscrito (OCR de escritura a mano) obtenido al afinar `microsoft/trocr-small-stage1` sobre las lineas manuscritas del corpus GNHK (GoodNotes Handwriting Kollection) y exportarlo a ONNX con cuantizacion dinamica int8. Lo desarrolla el usuario de Hugging Face allahurodrigues como componente del proyecto Star, una herramienta de accesibilidad que funciona en dispositivo. El objetivo explicito es evitar el IAM Handwriting Database, cuya licencia es solo para investigacion no comercial y sobre el que se entrenaron los modelos TrOCR manuscritos publicos.

La arquitectura es la de TrOCR: un encoder vision (DeiT-small, inicializado desde ImageNet-1k) y un decoder transformer de texto (inicializado desde MiniLM) que genera la transcripcion token a token. El modelo es pequeno (repo de 0,1 GB) y esta pensado para inferencia local: encoder de 23,9 MB, decoder de 40,2 MB, decoder con cache key/value de 38,9 MB y vocabulario de 4,5 MB, para un total de 107,4 MB en int8.

Es relevante porque demuestra que se puede sustituir la dependencia de IAM por un dataset con licencia CC BY 4.0 manteniendo una calidad competitiva: en el test de GNHK reduce el character error rate de 0,535 a 0,325 frente al modelo publico de Microsoft afinado con IAM. No es un modelo de lenguaje general, sino un especialista de imagen a texto para lineas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR): encoder DeiT-small + decoder transformer de texto (MiniLM) |
| Parametros totales | no disponible (pesos int8: 107,4 MB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decoder con cache key/value; longitud de secuencia de salida no especificada) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime) sobre MatMul, Gemm y Gather; pesos base en punto flotante no incluidos en el repo |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas en ingles de GNHK) |
| Licencia | MIT para codigo y pesos base, con datos de entrenamiento CC BY 4.0 (identificador `mit-weights-with-cc-by-4.0-training-data`) |
| Formato de pesos | ONNX (`image-to-text-with-past`), tres grafos: encoder, decoder y decoder con past |

## Arquitectura y entrenamiento

El modelo sigue la receta TrOCR descrita en el paper arXiv 2109.10282: el encoder parte de DeiT-small preentrenado en ImageNet-1k y el decoder de MiniLM; el preentrenamiento de etapa 1 uso 684 millones de lineas de texto impreso renderizadas a partir de 2 millones de PDF publicos. Sobre esa base, el autor afino solo con lineas manuscritas de GNHK, recortadas a partir de los poligonos de palabras y descartando lineas con tachones, texto ilegible o contenido matematico. El split se hizo por pagina con hash con semilla 105 en proporcion 70/20/10: 4.946 lineas de entrenamiento, 1.653 de desarrollo y 971 de test, y solo se usaron las de train.

El preprocesado de imagen, aplicado tambien en inferencia, convierte a escala de grises, estira el percentil 2 a negro y el 90 a blanco, recorta en 140 y redimensiona a 384x384. El entrenamiento uso AdamW con learning rate 1e-5, scheduler one-cycle, batch 8 y 3 epocas, en una Apple M1 Max con backend MPS durante 49 minutos; se conservo el checkpoint con mejor character error rate en desarrollo (0,292 frente a 0,368 del modelo base). La exportacion se hizo con `optimum-cli export onnx --task image-to-text-with-past` seguida de cuantizacion dinamica int8 de ONNX Runtime. La innovacion practica es doble: la cache key/value en el decoder ONNX, que acelera la generacion autoregresiva, y el uso de un corpus con licencia permisiva en lugar de IAM.

## Capacidades

- Reconocimiento de texto manuscrito linea a linea (imagen a texto) sobre fotografias de movil y escaneos.
- Generacion autoregresiva con cache key/value en el decoder, lo que reduce el coste por token en inferencia local.
- Ejecucion en dispositivo mediante ONNX Runtime y el runtime Rust rten (usado por el pipeline del autor).
- Salida con puntuaciones de confianza por palabra, que permiten filtrar lineas dudosas (el autor reporta 88 lineas con la palabra menos segura por encima de 0,9).
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento: es un modelo especializado de OCR.
- Capacidad multilingue: no documentada; el entrenamiento se limita a lineas manuscritas en ingles de GNHK.

## Casos de uso

- Digitalizacion de notas manuscritas en aplicaciones de accesibilidad: el modelo transcribe lineas de cuadernos fotografiados con movil, que es exactamente el escenario de Star, y su tamano de 107 MB permite empaquetarlo en la app sin depender de la nube.
- Procesamiento por lotes de formularios y encuestas manuscritas: con 416 ms por linea en una M1 Max, un pipeline puede transcribir miles de lineas en minutos y usar la confianza por palabra para derivar a revision humana las de baja puntuacion.
- Archivado de documentos historicos o personales con licencia permisiva: al no depender de IAM, encaja en proyectos que necesitan redistribuir el modelo o sus derivados sin la restriccion no comercial de IAM.
- Extraccion de texto en dispositivos sin GPU: la cuantizacion int8 y el formato ONNX permiten ejecutarlo en CPU de portatiles y en moviles mediante ONNX Runtime.
- Preetiquetado para anotacion de corpus manuscritos: el modelo genera transcripciones iniciales que un anotador corrige, reduciendo el coste frente a etiquetar desde cero.
- Verificacion de calidad en digitalizacion masiva: combinando la confianza por palabra con un umbral, se puede enrutar automaticamente cada linea a aceptacion o a revision, como hace el autor con el umbral de 0,9.
- Integracion en herramientas de investigacion sobre escritura manual: al ser pequeno y estar en ONNX, sirve como baseline reproducible para comparar preprocesados o datasets alternativos a IAM.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 971 lineas de test de GNHK (77 paginas), con intervalos de confianza bootstrap del 95 % por pagina, en el pipeline Rust de Star (rten 0.28) sobre M1 Max:

| Metrica | microsoft/trocr-small-handwritten (IAM), int8 | Este modelo |
|---|---|---|
| Character error rate | 0,535 [0,452, 0,619] | 0,325 [0,222, 0,442] |
| Word accuracy | 0,263 [0,213, 0,320] | 0,509 [0,431, 0,583] |
| Diferencia de CER | | -0,210 [-0,257, -0,164] |
| Lineas con la palabra menos segura >= 0,9 | 46, CER 0,080 | 88, CER 0,017 |
| Tiempo mediano por linea | 485 ms | 416 ms |

No se han publicado resultados en benchmarks estandar de OCR (por ejemplo, IAM test) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: minima; los pesos int8 suman 107,4 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en Apple Silicon (MPS fue usado para entrenar), en CPU x86 con ONNX Runtime y en GPUs modestas. Una RTX 4090 o A100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1 GB de memoria libre; tambien en moviles via ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, C++, Rust via rten), `optimum` para exportacion y ejecucion, y cualquier runtime compatible con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo vision-encoder-decoder.
- Latencia y throughput: 416 ms medianos por linea en M1 Max con el pipeline Rust del autor, en condiciones de carga alta (load average 37 a 140); el modelo base tarda 485 ms. El throughput depende del hardware y del numero de hilos de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en GNHK test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TrOCR-small GNHK int8) | no disponible (107,4 MB int8) | no disponible | 0,325 | MIT pesos + CC BY 4.0 datos | Hugging Face, ONNX |
| microsoft/trocr-small-handwritten | no disponible | no disponible | 0,535 | MIT pesos, entrenado con IAM (no comercial) | Hugging Face |
| microsoft/trocr-small-stage1 | no disponible | no disponible | 0,368 (dev, segun el autor) | MIT | Hugging Face |
| microsoft/trocr-base-handwritten | no disponible | no disponible | no disponible | MIT pesos, entrenado con IAM (no comercial) | Hugging Face |

La comparativa se limita a la familia TrOCR porque no se dispone de datos de otros modelos de OCR manuscrito en la informacion proporcionada; los CER de los modelos de Microsoft en GNHK test solo estan publicados para `trocr-small-handwritten` en la model card del autor.

## Limitaciones y advertencias

- Entrenado solo con lineas manuscritas en ingles de GNHK; el rendimiento en otros idiomas o alfabetos no esta documentado y previsiblemente sera pobre.
- GNHK son fotografias de movil de escritura de muchos autores; el autor advierte que los resultados en escaneos de escritura mas cuidada diferiran.
- Riesgo de alucinacion en el decoder: como todo modelo generativo de OCR, puede producir texto plausible que no aparece en la imagen, especialmente en lineas borrosas o con tachones (que se excluyeron del entrenamiento).
- La licencia es mixta: los pesos base son MIT, pero los datos de entrenamiento GNHK son CC BY 4.0 y exigen atribucion al redistribuir el modelo. Ademas, el linaje del encoder incluye DeiT entrenado en ImageNet-1k (terminos de investigacion y educacion no comercial) y el preentrenamiento de etapa 1 uso PDF publicos cuya licencia no se declara; el autor no garantiza que el modelo este libre de restricciones para uso comercial y deja la decision al usuario.
- El modelo no incluye los pesos en punto flotante en el repo, solo los grafos ONNX int8, lo que limita el reajuste fino posterior.
- No hay informacion sobre sesgos demograficos ni sobre el equilibrio de autores en GNHK; la varianza por pagina es alta (intervalo de CER 0,222 a 0,442).
- Modelo con muy poca adopcion (35 descargas, 0 likes en el momento de la consulta) y sin mantenimiento documentado; conviene validarlo en el dominio propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allahurodrigues/trocr-small-gnhk-int8
- Modelo base: https://huggingface.co/microsoft/trocr-small-stage1
- Modelo TrOCR manuscrito de Microsoft: https://huggingface.co/microsoft/trocr-small-handwritten
- Paper TrOCR: https://arxiv.org/abs/2109.10282
- Dataset GNHK empaquetado: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
