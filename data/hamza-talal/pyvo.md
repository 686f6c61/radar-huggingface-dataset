# hamza-talal/pyvo

## Resumen

Pyvo 1.4 es un detector de voz sintetica especializado en arabe egipcio, desarrollado por Hamza Talal. Se trata de una CNN compacta de solo 136.000 parametros que clasifica fragmentos de audio como reales o generados por IA, y que se distribuye en formato ONNX para su despliegue en practicamente cualquier entorno. El modelo se entreno desde pesos aleatorios, sin encoder ni detector preentrenado, lo que lo convierte en un artefacto muy ligero y autocontenido.

Su relevancia actual radica en la proliferacion de voces sinteticas de alta calidad (ElevenLabs, Coqui, Piper, Kokoro, entre otras) y la necesidad de herramientas de deteccion que funcionen en dispositivos con recursos limitados. Pyvo reporta un AUC de 0,998 a 0,999 en cuatro conjuntos de prueba sinteticos y un EER agrupado del 1,49% sobre 734 clips falsos, con una tasa de falsos positivos del 6,11% sobre voz real egipcia.

El modelo esta pensado para investigacion y desarrollo, no para tomar decisiones sobre personas ni como prueba de autenticidad de una grabacion. La licencia Apache 2.0 se aplica unicamente a los pesos, mientras que los terminos de los datasets y proveedores de audio son independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN compacta (entrenada desde pesos aleatorios, sin encoder preentrenado) |
| Parametros totales | 136.000 (136K) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX) |
| Idiomas soportados | arabe egipcio (voz real); deteccion sobre sintesis en espanol, lituano e ingles entre otros |
| Licencia | Apache 2.0 (solo pesos) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Pyvo es una red neuronal convolucional (CNN) de muy baja capacidad, con 136.000 parametros, disenada para clasificar clips de voz como reales o sinteticos. No emplea un encoder preentrenado ni un detector de partida: se entreno desde pesos aleatorios, lo que reduce dependencias y facilita el despliegue en formato ONNX. El contrato de entrada y salida del modelo se detalla en el archivo PREPROCESSING.md del repositorio.

El entrenamiento combino datos reales y sinteticos. Por el lado real, se usaron 182.574 clips procedentes de 10.307 identificadores de grabacion de YODAS (unas 265 horas), extraidos del subconjunto etiquetado de arabe oddadmix de ESPnet YODAS v3 (audio original bajo CC BY 3.0) y filtrados por una puntuacion de dialecto arabe egipcio. Por el lado sintetico, se emplearon colecciones privadas que cubren 141 etiquetas de motor y voz, incluyendo Edge, Coqui, Piper, MMS, MeloTTS, Kokoro, Tiny-Voca, nipponjo, ElevenLabs y VoiceRSS. Los clips Coqui en espanol y lituano usan voces de stock y texto de Tatoeba bajo CC BY 2.0 FR.

## Capacidades

- Deteccion binaria de voz real frente a voz generada por IA, con una puntuacion de salida por clip.
- Especializacion en arabe egipcio como dominio de voz real.
- Deteccion cruzada sobre sintesis en espanol (Coqui), lituano (Coqui) e ingles (Edge, Omni, ElevenLabs v2.1).
- Inferencia en formato ONNX, ejecutable en CPU y en entornos sin GPU.
- Modelo de muy bajo coste computacional (136K parametros), apto para despliegue en dispositivos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de audio, no un modelo generativo.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Moderacion de contenido en plataformas de audio: integrar el modelo en un pipeline de subida de clips para marcar posibles voces sinteticas antes de la revision humana, aprovechando su bajo coste y su salida ONNX.
- Verificacion de autenticidad en periodismo y OSINT: usar la puntuacion como senal auxiliar (nunca como prueba) al analizar grabaciones de audio atribuidas a fuentes arabes, combinada con otras tecnicas forenses.
- Deteccion de fraude en call centers: desplegar el modelo en el flujo de atencion telefonica para flagrar llamadas con voz sintetica en arabe egipcio, dado su bajo requisito de recursos y su capacidad de ejecucion en CPU.
- Investigacion en forense de audio: emplear el modelo como linea base reproducible (pesos ONNX, Apache 2.0) para comparar detectores y estudiar transferencia entre motores de sintesis.
- Filtrado de datasets de voz: descartar clips sinteticos al construir corpus de entrenamiento en arabe egipcio, reduciendo contaminacion por audio generado.
- Despliegue en dispositivos edge: al ser una CNN de 136K parametros en ONNX, puede ejecutarse en navegador, movil o hardware embebido para prefiltrar audio antes de enviarlo a un servidor.
- Auditoria de contenido generado con TTS comerciales: comprobar clips producidos con Coqui, Piper, Kokoro o Edge en flujos de publicacion automatizada.

## Benchmarks y rendimiento

Resultados reportados en la model card (conjuntos de prueba de desarrollo):

| Conjunto sintetico | Detectados con umbral fijado | AUC frente a clips reales | EER |
|---|---|---|---|
| Coqui Spanish | 106/106 | 0,9980 | 1,89% |
| Coqui Lithuanian | 106/106 | 0,9992 | 0,94% |
| Legacy Edge | 371/372 | 0,9988 | 1,49% |
| Legacy Omni | 150/150 | 0,9994 | 1,33% |
| ElevenLabs v2.1 | 6/6 | n/a | n/a |

- Tasa de falsos positivos sobre voz real egipcia: 6,11% (45/737 clips reales de prueba).
- EER agrupado sobre 734 clips sinteticos: 1,49% (valor valido solo para esta mezcla concreta, ya que Edge representa mas de la mitad del conjunto falso).
- Los seis clips de ElevenLabs cubren dos prompts y cuatro voces de stock; no constituyen una validacion representativa.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo cabe en CPU y en memoria RAM minima (136K parametros en ONNX).
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna. En GPU, cualquier tarjeta (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer y en hardware embebido, dado su tamano.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), WebAssembly/ONNX Web, integracion en pipelines de Python con `onnxruntime`. No se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponibles en la informacion proporcionada; se espera muy baja dado el numero de parametros.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a detectores de voz sintetica mas pesados (basados en encoders como Wav2Vec2 o Whisper fine-tuneados), pero no se aportan cifras de estos para una comparacion directa.

| Modelo | Parametros | Contexto/entrada | AUC reportado | Licencia | Formato |
|---|---|---|---|---|---|
| Pyvo 1.4 | 136K | clip de audio | 0,998-0,999 | Apache 2.0 | ONNX |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados son comparaciones repetidas de desarrollo, no validacion independiente; no establecen rendimiento en motores, hablantes o idiomas no vistos.
- La tasa de falsos positivos sobre voz real egipcia es del 6,11%, relevante para cualquier uso en produccion.
- La puntuacion de salida no es una probabilidad calibrada; no debe interpretarse como tal.
- No debe usarse para tomar decisiones sobre personas ni como prueba de que una grabacion es autentica o sintetica.
- El conjunto de prueba de ElevenLabs es muy reducido (6 clips, dos prompts, cuatro voces), por lo que su cobertura es limitada.
- El modelo esta especializado en arabe egipcio como dominio real; su comportamiento en otros dialectos o idiomas reales no esta documentado.
- La licencia Apache 2.0 se aplica solo a los pesos; los terminos de los datasets y proveedores de audio son independientes.
- No se incluyen grabaciones fuente, clips generados ni manifiestos de datos en el repositorio.
- El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hamza-talal/pyvo
- Contrato de preprocesamiento: PREPROCESSING.md (referenciado en la model card, dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- ESPnet YODAS v3: no disponible en la informacion proporcionada
- oddadmix (subconjunto arabe derivado): no disponible en la informacion proporcionada
- Tatoeba (texto CC BY 2.0 FR): no disponible en la informacion proporcionada
