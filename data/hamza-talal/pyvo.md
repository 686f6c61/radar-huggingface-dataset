# hamza-talal/pyvo

## Resumen

Pyvo 1.4 es un detector de voz sintetica en arabe egipcio desarrollado por Hamza Talal. Se trata de una CNN compacta de 136.000 parametros entrenada desde pesos aleatorios, sin encoder ni detector preentrenado, que puntua fragmentos de audio como reales o sinteticos. El modelo se distribuye en formato ONNX, lo que facilita su despliegue en practicamente cualquier entorno.

El modelo aborda un problema concreto: distinguir audio humano real de audio generado por motores TTS en dialecto arabe egipcio, un idioma y variante poco cubiertos por los detectores existentes. Segun la model card, alcanza un AUC de 0,998 a 0,999 en cuatro conjuntos de prueba sinteticos, con una tasa de falsos positivos del 4,34 % sobre voz real egipcia.

Su relevancia radica en el tamano reducido (136K parametros) combinado con el rendimiento reportado y el formato ONNX, que permite ejecutarlo en CPU o dispositivos con recursos limitados. No obstante, el autor advierte que los resultados son comparaciones repetidas de desarrollo, no validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN compacta (sin encoder ni detector preentrenado) |
| Parametros totales | 136.000 (136K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX |
| Idiomas soportados | arabe egipcio (voz real); pruebas sinteticas en espanol, lituano, ingles y otros |
| Licencia | Apache 2.0 (solo pesos del modelo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Pyvo 1.4 es una red neuronal convolucional (CNN) compacta entrenada desde pesos aleatorios, sin usar un detector o encoder preentrenado. El modelo recibe fragmentos de audio y produce una puntuacion que indica si el clip es real o sintetico. El contrato de entrada y salida se detalla en el archivo PREPROCESSING.md del repositorio.

Los datos de entrenamiento proceden de dos fuentes. Por el lado real, se usaron 182.574 clips de 10.307 identificadores de grabacion de YODAS (unas 265 horas), extraidos del subconjunto etiquetado de arabe de ESPnet YODAS v3 (audio bajo CC BY 3.0) y seleccionados mediante una puntuacion de dialecto arabe egipcio. Por el lado sintetico, se emplearon colecciones privadas de voz que cubren 141 etiquetas de motor y voz, incluyendo Edge, Coqui, Piper, MMS, MeloTTS, Kokoro, Tiny-Voca, nipponjo, ElevenLabs y VoiceRSS. Los clips Coqui en espanol y lituano usan voces estandar y texto de Tatoeba bajo CC BY 2.0 FR.

No se incluyen grabaciones fuente, clips generados ni manifiestos de datos en el repositorio. Los terminos de los datasets y proveedores son independientes de la licencia de los pesos.

## Capacidades

- Deteccion de voz sintetica frente a voz real en arabe egipcio.
- Puntuacion de clips de audio con un umbral de corte fijo (0,063677) para clasificacion binaria.
- Ejecucion en formato ONNX, compatible con entornos de inferencia ligeros.
- Manejo de clips cortos mediante padding reflejado, que reduce la tasa de falsos positivos del 6,11 % al 4,34 % en las pruebas de desarrollo.
- No es un modelo generativo: no produce texto, codigo ni audio.
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a la deteccion sobre voz real en arabe egipcio; las pruebas sinteticas cubren espanol, lituano, ingles y otros motores.

## Casos de uso

- Moderacion de contenido en plataformas de audio en arabe egipcio: el modelo puede puntuar clips subidos por usuarios para marcar posibles voces sinteticas antes de revision humana, gracias a su tamano reducido y formato ONNX.
- Verificacion de autenticidad en investigación forense de audio: como herramienta de apoyo para investigadores que analizan grabaciones en dialecto egipcio, siempre como evidencia de desarrollo y no como prueba definitiva.
- Filtrado de datasets de entrenamiento: detectar y descartar clips sinteticos en corpus de voz arabe egipcio antes de usarlos para entrenar modelos ASR o TTS.
- Deteccion en entornos con recursos limitados: al ser una CNN de 136K parametros en ONNX, puede ejecutarse en CPU o dispositivos embebidos para prefiltrar audio en tiempo casi real.
- Monitorizacion de llamadas y atencion al cliente: identificar posibles voces generadas por IA en grabaciones de call centers que operan en arabe egipcio, con revision humana posterior.
- Investigacion sobre deteccion de deepfakes de audio: servir como linea base ligera y reproducible para comparar con detectores mas grandes en el dominio del arabe egipcio.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos de prueba de desarrollo):

| Conjunto sintetico | Detectados con corte fijo | AUC frente a clips reales | EER |
|---|---|---|---|
| Coqui Spanish | 106/106 | 0,9980 | 1,89 % |
| Coqui Lithuanian | 106/106 | 0,9992 | 0,94 % |
| Legacy Edge | 371/372 | 0,9988 | 1,49 % |
| Legacy Omni | 150/150 | 0,9994 | 1,33 % |
| ElevenLabs v2.1 | 6/6 | n/a | n/a |

- Tasa de falsos positivos sobre voz real egipcia: 4,34 % (32/737) con padding reflejado en clips cortos y corte fijo de 0,063677, frente al 6,11 % (45/737) con padding cero. El split de calibracion se mantiene en 3,34 % (21/629).
- Al recalibrar cada modo de padding con su propio corte derivado de calibracion, la diferencia baja a 5,97 % (44/737), por lo que el autor lo describe como evidencia de desarrollo de un efecto de preprocesado, no como validacion independiente de una mejora duradera.
- EER agrupado sobre los 734 clips sinteticos: 1,49 %. El autor advierte que esta cifra solo es significativa para esa mezcla concreta, ya que Edge representa mas de la mitad del grupo sintetico; los EER por conjunto son mas representativos.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 136K parametros el modelo ocupa una fraccion muy pequena de memoria (del orden de kilobytes a unos pocos megabytes segun la implementacion ONNX). No se proporcionan cifras exactas.
- GPU recomendadas: no se especifican; por su tamano puede ejecutarse en CPU sin problema.
- Cabe en cualquier GPU consumer y en dispositivos embebidos; tambien en CPU.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime), con soporte en Python, C++, etc. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. No obstante, por categoria (deteccion de voz sintetica ligera), se puede senalar que la mayoria de detectores publicados (por ejemplo, clasificadores basados en wav2vec 2.0 o AASIST) tienen ordenes de magnitud mas parametros y no estan especializados en arabe egipcio. No se dispone de cifras verificadas para una tabla comparativa.

## Limitaciones y advertencias

- Los resultados son comparaciones repetidas de desarrollo, no validacion independiente.
- Los seis clips de ElevenLabs cubren solo dos prompts y cuatro voces estandar.
- Los resultados no establecen rendimiento en motores, hablantes o idiomas no vistos.
- La puntuacion no es una probabilidad calibrada; no debe usarse para tomar decisiones sobre personas ni como prueba de que una grabacion sea autentica o sintetica.
- Uso previsto para investigacion y desarrollo.
- Licencia Apache 2.0 aplicada solo a los pesos; los terminos de los datasets y proveedores son independientes.
- No se incluyen grabaciones fuente, clips generados ni manifiestos de datos.
- Riesgo de sesgo hacia los motores TTS presentes en el conjunto de entrenamiento (141 etiquetas de motor y voz), con posible degradacion frente a motores nuevos.
- El EER agrupado (1,49 %) depende de la mezcla concreta del conjunto de prueba y no es extrapolable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hamza-talal/pyvo
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
