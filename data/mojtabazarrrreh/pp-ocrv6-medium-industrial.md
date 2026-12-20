# mojtabazarrrreh/PP-OCRv6-Medium-Industrial

## Resumen

PP-OCRv6-Medium-Industrial es un modelo de reconocimiento optico de caracteres (OCR) especializado en la lectura de displays numericos de siete segmentos en entornos industriales. Lo desarrolla el usuario de Hugging Face mojtabazarrrreh como un fine-tuning del reconocedor PP-OCRv6_medium_rec de PaddlePaddle, adaptando su vocabulario a los diez digitos decimales para leer pantallas de instrumentacion industrial (contadores, paneles de control, monitores de presion arterial).

El modelo aborda un problema practico: los OCR de proposito general fallan ante displays de siete segmentos por segmentos incompletos, reflejos, bajo contraste, desenfoque de movimiento y formas de digito atipicas. La solucion pasa por un fine-tuning sobre datos industriales propios y datasets publicos de siete segmentos, alcanzando un 93,54 % de exactitud en un conjunto de test industrial de 418 imagenes y un CER del 2,55 %. Es relevante porque permite cerrar el ciclo entre instrumentacion fisica y sistemas digitales de monitorizacion de procesos sin hardware adicional.

El modelo tiene un tamano de repositorio de 0,1 GB, se exporta como grafo estatico de inferencia de Paddle y se distribuye bajo una licencia no especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LCNetV4 (backbone) + EncoderWithLightSVTR (neck) + CTC (decodificacion en inferencia); decoder NRTR solo en entrenamiento |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; tensor de entrada [3, 64, 320] en CHW) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (vocabulario restringido a digitos 0-9) |
| Licencia | no disponible |
| Formato de pesos | grafo estatico de inferencia de Paddle (inference.pdiparams, inference.yml, inference.json) |

## Arquitectura y entrenamiento

El modelo parte de PP-OCRv6_medium_rec y conserva su backbone LCNetV4 y su neck EncoderWithLightSVTR, adaptando las capas dependientes del vocabulario al conjunto de diez digitos decimales. Durante el entrenamiento se empleo un decoder CTC + NRTR, mientras que en inferencia se usa decodificacion CTC pura. La entrada es un tensor de imagen de 64x320 en formato CHW y convencion de color BGR, con una politica de redimensionado que preserva el aspect ratio mediante padding vertical con modo edge.

El entrenamiento combino muestras industriales propietarias con datasets publicos de siete segmentos (MiXaiLL76/7SEG_OCR y chakibmed/bp-monitor-seven-segment), sumando 5.839 imagenes de entrenamiento. La evaluacion se realizo sobre 418 imagenes de un hold-out industrial propio. La politica de anotacion elimina puntos decimales y excluye lecturas negativas, de modo que un display que muestra 11.8 se transcribe como la cadena "118". El trabajo esta motivado por necesidades de vision por computador en la planta de LECA Iran.

## Capacidades

- Reconocimiento de cadenas de digitos (0-9) en imagenes recortadas de displays de siete segmentos.
- Preservacion de ceros a la izquierda (por ejemplo, "0118").
- Salida de texto y puntuacion de confianza por reconocimiento (rec_text y rec_score).
- Inferencia sobre imagenes recortadas; el modelo no realiza deteccion de objetos ni localizacion de displays.
- Compatible con el ecosistema PaddleOCR (clase TextRecognition) con PaddlePaddle 3.3.0 y PaddleOCR 3.7.0.
- No soporta tool calling, razonamiento multi-paso, agentes, vision general ni capacidades multilingues: su vocabulario esta limitado a digitos.

## Casos de uso

- Lectura de contadores de produccion en planta: el modelo transcribe displays de siete segmentos ya recortados con un CER del 2,55 %, lo que permite registrar automaticamente lecturas de contadores y alimentar sistemas MES o SCADA.
- Monitorizacion de presion arterial: el fine-tuning incluye el dataset chakibmed/bp-monitor-seven-segment, por lo que puede leer paneles de tensiometros digitales en flujos de registro clinico o domotico.
- Automatizacion de instrumentacion de laboratorio: integrado en un pipeline de captura de camara, permite digitalizar lecturas de equipos sin interfaz de red, reduciendo la transcripcion manual.
- Control de calidad en lineas de fabricacion: al leer paneles de estado y contadores de piezas, puede detectar desviaciones frente a valores esperados en tiempo real.
- Digitalizacion retroactiva de registros: procesando fotografias de displays historicos, permite reconstruir series de datos de procesos industriales que solo existian en formato fisico.
- Integracion en sistemas de mantenimiento predictivo: la lectura continua de displays de maquinaria (temperatura, presion, horas de funcionamiento) alimenta modelos de alerta temprana.
- Verificacion de lecturas en entornos de bajo contraste o con reflejos: el modelo se entreno especificamente para condiciones industriales adversas donde un OCR generico falla.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del conjunto de test industrial propio del autor (418 imagenes), no de benchmarks publicos estandar.

| Metrica | Valor |
|---|---|
| Exact-match accuracy (test industrial) | 93,54 % |
| Character error rate (CER) | 2,55 % |
| Imagenes de test | 418 |
| Imagenes de entrenamiento | 5.839 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa device="cpu" con enable_mkldnn=False.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (0,1 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: PaddleOCR (clase TextRecognition) con PaddlePaddle 3.3.0; exportacion como grafo estatico de Paddle. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PP-OCRv6-Medium-Industrial | OCR de digitos (fine-tuning) | no disponible (repo 0,1 GB) | Entrada 64x320 CHW | 93,54 % exact-match, CER 2,55 % en test industrial propio | no disponible | Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec | OCR de texto general (modelo base) | no disponible | Entrada 64x320 CHW | no disponible en esta ficha | no disponible | Hugging Face |
| OCR generico (p. ej. Tesseract, EasyOCR) | OCR de proposito general | no disponible | variable | no disponible para displays de siete segmentos | variable segun proyecto | amplia |

La comparativa se limita al modelo base y a OCR genericos porque no se dispone de datos de benchmarks de alternativas especializadas en siete segmentos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo reconoce digitos 0-9; no transcribe letras, simbolos ni puntos decimales.
- La politica de anotacion elimina decimales y excluye lecturas negativas: un display con 11.8 se devuelve como "118", no como medida calibrada.
- No es un detector de objetos: la region del display debe recortarse antes de la inferencia.
- El score de reconocimiento (rec_score) no es una probabilidad calibrada de acierto.
- La evaluacion se realizo sobre un hold-out industrial propio de 418 imagenes, no sobre un benchmark publico, por lo que la generalizacion a otros dominios no esta validada.
- La licencia no esta especificada en la informacion disponible, lo que impide confirmar si se permite uso comercial.
- Los datos de entrenamiento incluyen muestras industriales propietarias de LECA Iran, lo que puede introducir sesgos hacia las condiciones de captura de esa planta.
- Es necesario mantener el archivo inference.yml junto a los pesos y no sustituir el diccionario de digitos por el vocabulario multilingue por defecto.
- Riesgo de alucinacion en lecturas: ante segmentos incompletos o reflejos fuertes, el modelo puede producir una cadena de digitos plausible pero incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mojtabazarrrreh/PP-OCRv6-Medium-Industrial
- Modelo base PP-OCRv6_medium_rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Dataset MiXaiLL76/7SEG_OCR: https://huggingface.co/datasets/MiXaiLL76/7SEG_OCR
- Dataset chakibmed/bp-monitor-seven-segment: https://huggingface.co/datasets/chakibmed/bp-monitor-seven-segment
- LECA Iran (contexto industrial del proyecto): https://leca.ir/
