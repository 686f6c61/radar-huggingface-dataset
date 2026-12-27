# cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed43` es un modelo de reconocimiento optico de caracteres (OCR) de escritura manuscrita historica basado en una red neuronal convolucional recurrente (CRNN) con capa CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del piloto `exp42`, una serie de experimentos centrados en la lectura automatica de lineas del corpus Pinkas (manuscritos hebreos historicos).

Se trata de un finetune del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 43, entrenado sobre 83 lineas reales del corpus Pinkas correspondientes a 3 paginas de adaptacion. El modelo usa un esquema de entrenamiento fijo de 100 epocas con aumento de datos activado (rotacion fold 1) y sin seleccion de modelo por pagina de desarrollo, lo que lo convierte en una referencia reproducible para ablation de tecnicas de aumento y ajuste fino en OCR manuscrito.

Con 5,33 millones de parametros, es un modelo muy ligero, orientado a inferencia en CPU o GPU de gama baja, y liberado bajo licencia MIT. Su relevancia radica en servir como punto de comparacion en experimentos de transcripcion de lineas manuscritas con vocabulario y alfabeto especificos (Pinkas), no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se podria cuantizar a FP16/INT8 con herramientas estandar, no documentado por el autor) |
| Idiomas soportados | no disponible (entrenado sobre lineas manuscritas del corpus Pinkas, alfabeto hebreo historico) |
| Licencia | MIT |
| Formato de pesos | safetensors (los ficheros publicados son `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN clasica para OCR de lineas: un extractor convolucional que procesa la imagen de la linea, seguido de una o varias capas recurrentes que modelan la secuencia temporal, y una cabeza de salida con funcion de perdida CTC para alinear la secuencia de caracteres predicha con la transcripcion objetivo sin segmentacion explicita. El checkpoint concreto se obtiene por finetune desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`, con semilla 43.

El entrenamiento se realizo sobre 83 lineas reales del corpus Pinkas correspondientes a 3 paginas de adaptacion (`pinkas:Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1`, `Page 122_1` como paginas retenidas). Se aplico aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, con rotacion (fold 1). El plan de entrenamiento es fijo a 100 epocas y no se realizo seleccion de checkpoint basandose en las paginas de desarrollo. El corpus de datos es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, por lo que se asume entrenamiento supervisado puro con la perdida CTC.

## Capacidades

- Transcripcion de lineas de texto manuscrito: dado un recorte de linea, devuelve la secuencia de caracteres mediante decodificacion CTC.
- Aceptacion de imagenes de entrada (procesamiento OCR sobre recortes de linea), no de texto.
- Robustez parcial a rotaciones leves gracias al aumento de datos con rotacion fold 1 aplicado durante el entrenamiento.
- Capacidad multilingue: no documentada; el modelo esta especificamente entrenado sobre escritura del corpus Pinkas (alfabeto hebreo historico).
- Soporte de tool calling / function calling: no aplica (no es un modelo generativo de texto conversacional).
- Soporte de agentes / multi-step reasoning: no aplica.
- Capacidades especiales: el modelo se concibe como un componente OCR dentro de pipelines de digitalizacion de manuscritos; no dispone de modo "thinking" ni de vision de proposito general.

## Casos de uso

- Transcripcion de lineas en proyectos de humanidades digitales: el modelo puede procesar recortes de linea extraidos de escaneos del corpus Pinkas y producir transcripciones que despues se revisan manualmente, dado su CER de 0,1715 sobre paginas de desarrollo.
- Benchmark de experimentos de aumento de datos: al tratarse de un checkpoint fijo sin seleccion por pagina de desarrollo, sirve como referencia reproducible para comparar tecnicas de augmentation (rotacion, ruido, elastic) en OCR manuscrito.
- Ajuste fino con pocos datos: el modelo sirve como punto de partida para finetunear sobre 80-100 lineas anotadas a mano de un nuevo manuscrito o scriba, gracias a su tamano reducido (5,33 M de parametros).
- Integracion en pipelines de digitalizacion on-premise: al caber en hardware modesto, puede desplegarse en estaciones de archivo historico sin dependencia de servicios en la nube, manteniendo los manuscritos bajo control local.
- Ablation de esquemas de entrenamiento: la combinacion de plan fijo a 100 epocas + semilla 43 permite reproducir experimentos y aislar el efecto de hiperparametros como la rotacion fold 1.
- Investigacion sobre OCR de hebreo historico: como linea base comparativa para nuevos modelos (mASR, TrOCR, CRNN con attention) sobre el mismo corpus y las mismas paginas de desarrollo.
- Generacion de datos pseudoconfianza para preetiquetado: sus predicciones (disponibles en `dev_predictions.tsv`) pueden usarse como sugerencias iniciales para anotadores humanos en un esquema de correccion asistida.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0,1715 | Dev: 3 paginas, 108 lineas, contraste estirado |
| WER (greedy) | 0,5408 | Dev: 3 paginas, 108 lineas, contraste estirado |

El autor reporta CER de 0,1715 y WER de 0,5408 sobre las paginas de desarrollo (108 lineas, preprocesado de contraste estirado, decodificacion greedy). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que no corresponden a la tarea del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (5,33 M de parametros ~ 21 MB en FP32; el pico de memoria lo determina la activacion de la CNN/RNN sobre imagenes de linea, tipicamente unos cientos de MB).
- GPU recomendadas: cualquiera de gama baja o integrada resulta suficiente (GTX 1650, RTX 3050, GTX 1060); para lotes grandes se puede aprovechar RTX 4090, A10, L4 o superiores, aunque el modelo no las necesita.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con >=1 GB de VRAM, y en CPU con tiempos por linea del orden de decenas de milisegundos (estimacion no medida por el autor).
- Opciones de despliegue: no hay soporte nativo documentado de vLLM, TGI o llama.cpp (no es un LLM). Se puede servir con PyTorch/ONNX Runtime y envolver en FastAPI o en un microservicio; para cuantizacion se puede exportar a ONNX e INT8, aunque no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed43` | 5,33 M | OCR de lineas manuscritas (Pinkas) | MIT | Hugging Face | CER 0,1715 / WER 0,5408 en dev |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` | no disponible | OCR de lineas manuscritas (Pinkas) | no disponible en la informacion | Hugging Face | Modelo base del que parte este finetune; mismo autor |
| CRNN clasico (Shi et al., 2015) | ~8-12 M (segun implementacion) | OCR de lineas de texto impreso | MIT (implementaciones de referencia) | Repositorios publicos | Referencia general, no especifica de manuscrito |
| TrOCR (microsoft) | 60-334 M | OCR de lineas (impreso y manuscrito moderno) | MIT (segun variante) | Hugging Face | Arquitectura transformer encoder-decoder; sin datos publicados sobre Pinkas |

No se dispone de modelos comparables especificamente entrenados sobre el corpus Pinkas en la informacion proporcionada; la comparativa con TrOCR y CRNN clasico es orientativa por tarea, no por conjunto de datos.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta finetuneado sobre 83 lineas reales de 3 paginas del corpus Pinkas, por lo que su generalizacion a otros manuscritos, scribas o alfabetos no esta garantizada.
- CER de 0,17 y WER de 0,54 en desarrollo indican que la mayoria de las palabras aun requieren revision humana; el WER superior al 50 % es demasiado alto para transcripcion automatica sin post-edicion.
- Sensible al preprocesado: los resultados reportados se obtuvieron con contraste estirado y decodificacion greedy; otros preprocesados pueden degradar el rendimiento.
- Sesgos: dependientes del corpus de entrenamiento (Pinkas, escritura hebrea historica); no se documenta analisis de sesgos ni evaluacion por subconjuntos.
- Riesgo de alucinacion en el sentido OCR (sustituciones, omisiones y repeticiones de caracteres) inherente a la decodificacion CTC; el autor no reporta tasas de confusion por caracter.
- Licencia del modelo MIT, pero el corpus Pinkas esta bajo CC-BY-4.0: cualquier redistribucion o uso comercial derivado debe respetar la atribucion del dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019).
- El modelo no es un LLM ni un OCR de proposito general; no procesa imagenes de documento completo sin un paso previo de segmentacion por lineas.
- Documentacion escasa: no se publican idiomas exactos, tokenizador/vocabulario ni instrucciones de inferencia en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de soporte activo por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p-seed43
- Checkpoint base del finetune: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (buscar "The Pinkas Dataset", Zenodo 2019)
