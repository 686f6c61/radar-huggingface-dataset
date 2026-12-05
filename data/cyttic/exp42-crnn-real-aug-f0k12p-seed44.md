# cyttic/exp42-crnn-real-aug-f0k12p-seed44

## Resumen

exp42-crnn-real-aug-f0k12p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic. Forma parte del "Pinkas pilot (exp42)", una serie de experimentos orientados a la transcripción de manuscritos históricos hebreos del corpus Pinkas. El modelo se ha entrenado desde cero (finetune from scratch) con la semilla 44 sobre 428 líneas reales extraídas de 12 páginas adaptadas del dataset Pinkas.

El modelo es de tamaño muy reducido: 5.329.926 parámetros totales, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPUs de gama baja. Su tarea es específica: leer líneas de texto manuscrito y producir la secuencia de caracteres correspondiente mediante CTC. No es un modelo de lenguaje generativo ni un modelo multimodal general; es un componente especializado dentro de un pipeline de digitalización documental.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, sin model card extensa ni benchmarks públicos más allá de las métricas de desarrollo reportadas por el autor (CER 0.1291, WER 0.4290 en 3 páginas de dev). Resulta útil como referencia para quien trabaje en OCR de manuscritos históricos o quiera reproducir el pipeline de aumento de datos empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de lineas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas; presumiblemente hebreo historico, no confirmado en la informacion) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clasico para reconocimiento de texto en imagen: una pila convolucional extrae rasgos visuales de la linea de texto, una capa recurrente modela la secuencia y la decodificacion CTC alinea la salida con la transcripcion sin necesidad de segmentacion caracter a caracter. El autor indica "finetune from scratch", es decir, el modelo se inicializa y entrena desde cero en esta ejecucion, con semilla 44.

El entrenamiento utiliza 428 lineas reales procedentes de 12 paginas adaptadas del corpus Pinkas, con aumento de datos activado en tiempo de entrenamiento (modulo `exp42_pinkas/pinkas_augment.py`) y un "A1 rotation fold 0". Las paginas retenidas para evaluacion son pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo consta de 3 paginas (108 lineas) con contraste estirado y decodificacion greedy. No se especifican en la informacion el numero de tokens, la composicion completa del dataset ni si hubo RLHF/DPO (no aplicable en un modelo CTC de OCR). El dataset de origen es *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito en imagenes de linea (OCR a nivel de linea, no de pagina completa de forma nativa).
- Transcripcion de manuscritos historicos del corpus Pinkas mediante decodificacion CTC greedy.
- Entrenamiento con aumento de datos (rotacion, entre otras transformaciones segun el modulo de augmentacion), lo que aporta cierta robustez a variaciones de orientacion.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues documentadas.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del OCR de lineas.

## Casos de uso

- Digitalizacion de manuscritos hebreos historicos: el modelo transcribe lineas de texto de documentos del corpus Pinkas, adecuado por su entrenamiento especifico sobre ese dominio y su bajo coste computacional.
- Pipeline de OCR por lineas en archivos: combinado con un detector de lineas previo, permite procesar paginas completas segmentandolas en lineas y pasandolas al modelo.
- Prototipado rapido en investigacion documental: con 5,3 M de parametros se puede ejecutar en CPU para experimentos de transcripcion sin infraestructura GPU.
- Generacion de transcripciones iniciales para correccion humana: el CER de 0.1291 en dev sugiere que las salidas sirven como borrador que un revisor humano pule, reduciendo el coste de transcripcion manual.
- Evaluacion de tecnicas de aumento de datos: el modelo sirve como referencia reproducible (semilla 44, fold 0) para comparar el efecto del augment en OCR de manuscritos.
- Integracion en herramientas de patrimonio cultural: digitalizacion de fondos judaicos historicos con licencia MIT, lo que facilita su incorporacion en proyectos de archivo sin restricciones de licencia.
- Base para fine-tuning en otros corpus de escritura historica: al ser pequeno y de licencia permisiva, puede reentrenarse con pocos datos para alfabetos o estilos similares.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1291 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.4290 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parametros, aproximadamente 21 MB de pesos); en la practica, el consumo dominado por el framework y los buffers de imagen.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo cabe en GPUs integradas y en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi para inferencia por lineas.
- Opciones de despliegue: PyTorch nativo (formato safetensors), exportacion a ONNX para servir en produccion; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-real-aug-f0k12p-seed44 | 5,3 M | no aplica | OCR de lineas (Pinkas) | MIT | Hugging Face |
| TrOCR (Microsoft) | 334 M (base) / 558 M (large) | no aplica | OCR de lineas generico | MIT | Hugging Face |
| CRNN clasicos (Shi et al.) | ~8-10 M | no aplica | OCR de lineas | variable | Repos academicos |
| Kraken / Calamari | variable | no aplica | OCR de manuscritos historicos | Apache/MIT | GitHub |

La comparativa detallada con metricas no esta disponible en la informacion proporcionada; los modelos citados son alternativas conocidas de la misma categoria (OCR de lineas) pero no se han evaluado sobre el mismo conjunto de dev.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente sobre 428 lineas de 12 paginas del corpus Pinkas; el rendimiento fuera de ese dominio (otras manos, alfabetos, epocas o calidades de escaneo) es impredecible.
- Riesgo de alucinacion: en decodificacion CTC, el modelo puede producir caracteres espurios o saltarse caracteres en lineas ruidosas; el WER de 0.4290 en dev indica una tasa de error de palabras elevada para uso sin revision.
- Limitaciones de contexto o idioma: no hay informacion sobre idiomas soportados; el corpus Pinkas es de manuscritos hebreos historicos, por lo que se espera un rendimiento muy degradado en otros idiomas.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; el dataset de origen (Pinkas, CC-BY-4.0) exige atribucion a Rabaev, Kurar Barakat y El-Sana.
- Caveat para produccion: con 0 descargas y 0 likes, no hay validacion externa; las metricas de dev proceden del propio autor y sobre solo 108 lineas, por lo que la generalizacion no esta demostrada.
- El modelo es un experimento de investigacion (exp42) sin pipeline declarado en Hugging Face, lo que complica su uso directo sin conocer el codigo de preprocesado y decodificacion.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p-seed44
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; no se proporciona URL directa en la informacion disponible.
- No se han encontrado en la busqueda web enlaces relevantes al modelo, papers asociados ni repositorios adicionales.
