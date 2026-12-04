# Chakster/lapi-tunisie-crnn

## Resumen

LAPI Tunisie CRNN es un modelo de reconocimiento optico de caracteres (OCR) especializado en matrículas tunecinas. Lo desarrollan Mohamed Ali Djemal y Ahmed Chakcha, de la Faculté des Sciences de Sfax, y se publica bajo licencia MIT. Resuelve un problema muy concreto: leer el texto de una matrícula tunecina del formato `digits تونس digits` (por ejemplo, `106 تونس 5690`) y devolver una cadena compacta como `106T5690`, donde la palabra árabe تونس se sustituye por la letra `T`.

Arquitectonicamente es una CRNN clásica: una red convolucional para extraer rasgos visuales, seguida de una BiLSTM que modela la secuencia y una capa CTC para alinear sin segmentacion explicita. Es un modelo muy pequeno (2,2 millones de parametros, 8,8 MB) entrenado desde cero, no un ajuste fino de un modelo multimodal grande. Forma parte del pipeline LAPI Tunisie como quinto paso, despues del detector de matrículas del mismo autor.

Su relevancia practica esta en el rendimiento reportado frente a soluciones comerciales y genericas: un 88 % de coincidencia exacta en 50 fotos etiquetadas a mano, frente al 50 % de EasyOCR y el 84 % de Azure AI Vision en el mismo conjunto. Para un modelo de 8,8 MB y entrenado con menos de 1.000 recortes, es un resultado notable en un dominio estrecho y con fuerte sesgo regional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC) |
| Parametros totales | 2,2 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 32 × 128 pixeles) |
| Tipos de cuantizacion | no disponible (pesos `crnn.pth`, sin variantes publicadas) |
| Idiomas soportados | no disponible como idioma natural; reconoce digitos y la palabra arabe تونس mapeada a `T` |
| Licencia | MIT |
| Formato de pesos | PyTorch (`crnn.pth`) |

## Arquitectura y entrenamiento

La red combina una pila convolucional que reduce la imagen de entrada (32 × 128, escala de grises, valores normalizados a [-1, 1]) a un mapa de rasgos, una BiLSTM que recorre las columnas resultantes y una cabeza CTC que produce 31 columnas × 12 clases (caracter en blanco, digitos `0`–`9` y la letra `T`). La decodificacion es voraz: se fusionan repeticiones y se eliminan los blancos. Toda la definicion de red, preprocesado y decodificacion vive en `crnn.py`, que solo depende de `torch`, `numpy` y `opencv-python`.

El entrenamiento se hizo desde cero con 900 recortes de matrícula procedentes del dataset de Zindi *AI Hack Tunisia 2*, de los cuales 792 se usaron para entrenamiento y 94 para validacion; se descartaron las matrículas de dos lineas. A partir de la epoca 10 se aplico aumento de datos (margen, rotacion de ±5 grados, perspectiva, brillo, desenfoque y ruido). El entrenamiento se configuro hasta 200 epocas con parada temprana tras 30 sin mejora, y la mejor epoca fue la 91. No se documenta uso de RLHF ni de ajuste por preferencias, algo esperable en una tarea de reconocimiento supervisado.

## Capacidades

- Reconocimiento de texto en recortes de matrícula tunecina de una sola linea, en formato `digits تونس digits`.
- Conversion de la palabra arabe تونس a la letra `T` en la salida, lo que simplifica el postprocesado y el almacenamiento.
- Salida con puntuacion de confianza por lectura (el ejemplo de la model card devuelve `('106T5690', 0.99)`).
- Inferencia ligera: el modelo completo ocupa 8,8 MB y funciona en CPU sin requisitos especiales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues generales ni generacion de texto libre.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni otras modalidades.

## Casos de uso

- Control de acceso en aparcamientos y recintos privados: el modelo lee la matrícula de un recorte capturado por una camara fija y devuelve la cadena normalizada para compararla con una lista de vehiculos autorizados; su tamano permite ejecutarlo en un dispositivo de borde junto a la camara.
- Peajes y estaciones de aforo: integrado tras el detector de matrículas del mismo pipeline, permite registrar el paso de vehiculos y calcular tarifas o estadisticas de trafico sin depender de servicios en la nube.
- Digitalizacion de expedientes y archivos fotograficos: lectura por lotes de fotografias de vehiculos para extraer la matrícula a texto y poblar bases de datos o sistemas de gestion documental.
- Verificacion en aplicaciones de movilidad o flotas: comprobacion automatica de que la matrícula fotografiada por el conductor coincide con la registrada en el sistema antes de iniciar un servicio.
- Aparcamiento regulado y sanciones: lectura de matrículas en imagenes tomadas por agentes para generar actas o comprobaciones de zona, con la cadena resultante lista para cruzar con el registro municipal.
- Prototipado e investigacion en ANPR: al ser un modelo pequeno, con licencia MIT y entrenamiento reproducible, sirve como linea base o componente de ensamblaje en proyectos academicos de vision por computador centrados en el Magreb.
- Preprocesado en pipelines de analitica de video: procesamiento de recortes en streaming con latencia baja, dado que la red es minima y no requiere GPU dedicada.

## Benchmarks y rendimiento

| Prueba | Coincidencia exacta | CER |
|---|---|---|
| 94 recortes de validacion | 94,7 % | 0,009 |
| 50 fotos etiquetadas a mano, pipeline completo | 88 % | 0,025 |

Comparativa en el mismo conjunto de 50 fotos: EasyOCR 50 %, Azure AI Vision 84 %.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible, algo logico porque la tarea no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 8,8 MB y cabe en cualquier GPU consumer, e incluso funciona en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 o superior) acelera el procesamiento por lotes, pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier modelo actual, y tambien en dispositivos de borde y Raspberry Pi con PyTorch.
- Opciones de despliegue: inferencia directa con PyTorch usando `crnn.py`; exportacion a TorchScript u ONNX para servir con ONNX Runtime; no hay variantes GGUF ni integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano de la red, la latencia por recorte deberia ser de pocos milisegundos en CPU moderna, pero no se aporta una cifra medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en el conjunto de 50 fotos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LAPI Tunisie CRNN | 2,2 M | imagen 32 × 128 en grises | 88 % exacto, CER 0,025 | MIT | Hugging Face |
| EasyOCR | no disponible | imagen variable | 50 % exacto | Apache 2.0 | pip, codigo abierto |
| Azure AI Vision | no disponible (servicio) | imagen variable | 84 % exacto | propietaria, API de pago | servicio en la nube |

No se dispone de datos comparativos con otros modelos especificos de matrículas tunecinas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo lee matrículas de una linea; las de dos lineas no estan soportadas y se descartaron del entrenamiento.
- Solo reconoce el formato `digits تونس digits`; otros formatos o matrículas extranjeras no estan cubiertos.
- Las matrículas inclinadas mas de unos 10 grados suelen leerse con un digito erroneo.
- El entrenamiento se hizo con 900 recortes de un unico dataset (Zindi *AI Hack Tunisia 2*), lo que limita la diversidad de condiciones de iluminacion, camara y desgaste de las placas.
- Riesgo de alucinacion en el sentido de lecturas plausibles pero incorrectas: la decodificacion CTC voraz puede devolver una cadena valida aunque el recorte sea ilegible, por lo que conviene filtrar por la puntuacion de confianza.
- No se documentan sesgos demograficos ni linguisticos, aunque el sesgo de dominio (placas tunecinas, condiciones del dataset) es evidente.
- La licencia MIT permite uso comercial sin restricciones practicas, pero no se ofrece garantia ni soporte.
- No hay informacion sobre calibracion de la confianza ni sobre el comportamiento con recortes mal encuadrados; se recomienda validar el detector previo del pipeline antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chakster/lapi-tunisie-crnn
- Detector de matrículas del mismo pipeline: https://huggingface.co/Chakster/lapi-tunisie-plate-detector
- Repositorio del pipeline LAPI Tunisie: https://github.com/Chaksterr/LAPI-Tunisie
