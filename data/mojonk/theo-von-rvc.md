# mojonk/theo-von-rvc

## Resumen

Theo Von voice models (RVC v2, 40k) es un paquete de dos modelos de conversion de voz basados en RVC v2 (Retrieval-based Voice Conversion, version 2) con frecuencia de muestreo de 40 kHz, entrenados por el usuario mojonk (AirBudd Dwyer) para replicar la voz del comico y podcaster Theo Von. El repositorio incluye dos variantes diferenciadas por su proposito: una optimizada para canto y otra para habla o sintesis de texto a voz (TTS).

Cada archivo comprimido contiene un checkpoint de modelo en formato `.pth` junto con su indice de caracteristicas `.index`, que es el componente de recuperacion que caracteriza a RVC. El modelo de canto se entreno sobre 1.522 clips (72,4 minutos) durante 114 epocas, mientras que el de habla se entreno sobre 880 clips (37,5 minutos) extraidos de episodios del podcast Joe Rogan Experience durante 160 epocas. Ambos entrenamientos se realizaron en GPUs alquiladas en RunPod.

Es relevante para desarrolladores e investigadores interesados en pipelines de conversion de voz, clonacion de voz few-shot y generacion de audio para doblaje, modding o prototipado creativo, ya que ilustra un caso practico de ajuste fino de RVC con conjuntos de datos pequenos y recursos de computo alquilados. El tamano total del repositorio es de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion, basada en VITS/HuBERT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de voz, depende del audio de entrada) |
| Licencia | other |
| Formato de pesos | `.pth` (checkpoint PyTorch) + `.index` (indice de caracteristicas FAISS) |
| Frecuencia de muestreo | 40 kHz |
| Version del framework | RVC v2 |

## Arquitectura y entrenamiento

RVC (Retrieval-based Voice Conversion) es una arquitectura de conversion de voz que combina un codificador de contenido basado en HuBERT para extraer representaciones foneticas del audio de entrada, un indice de recuperacion (FAISS) que busca caracteristicas similares en el conjunto de entrenamiento para preservar el timbre objetivo, y un decodificador generativo (herencia de VITS) que sintetiza el audio convertido. La version v2 y la tasa de 40 kHz permiten una reproduccion de frecuencias mas alta que la v1 (32 kHz), con mayor fidelidad en agudos y armonicos.

El entrenamiento se dividio en dos variantes con propositos distintos. La variante de canto (`Theo Von (v1, old_theo).zip`) se entreno con 1.522 clips que suman 72,4 minutos durante 114 epocas, con un indice de caracteristicas mas pequeno que favorece la retencion de melodias sostenidas y un rango vocal y de tono mas amplio. La variante de habla (`Theo Von.zip`) se entreno con 880 clips que suman 37,5 minutos, extraidos de los episodios JRE #2478, #2413 y #1118, durante 160 epocas, buscando claridad y naturalidad para TTS, dialogo y entregas habladas o de rap. No se especifica en la model card si se aplicaron tecnicas de aumento de datos, balanceo de clases ni funciones de perdida concretas.

## Capacidades

- Conversion de voz de un audio fuente a la voz objetivo (timbre de Theo Von).
- Soporte de canto: la variante `old_theo` mantiene melodias sostenidas y rangos de tono amplios.
- Soporte de habla y TTS: la variante `Theo Von.zip` produce voz clara y natural para dialogo y narracion.
- Seguimiento de tono mediante RMVPE (pitch tracking) para preservar la entonacion del audio de entrada.
- Control de proteccion de consonantes y sibilantes mediante el parametro `protect` (valor recomendado 0,33).
- Ajuste de tono mediante el parametro `pitch` (valor recomendado 0).
- No incluye capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es exclusivamente un modelo de audio.

## Casos de uso

- Doblaje y parodia de podcast: usar la variante de habla para convertir la voz de un locutor en la de Theo Von en episodios simulados o sketches, aprovechando el entrenamiento sobre banter de estudio de JRE para un timbre natural.
- Produccion de covers musicales: emplear la variante de canto con el parametro `pitch` ajustado para interpretar canciones con la voz de Theo Von, manteniendo melodias sostenidas gracias a su rango vocal amplio.
- Generacion de TTS para proyectos creativos: integrar el modelo en un pipeline de sintesis de voz (por ejemplo, con un TTS previo que genere el audio fuente) para producir narraciones con el timbre objetivo.
- Modding de videojuegos: sustituir lineas de dialogo de personajes por la voz de Theo Von en mods de PC, usando la variante de habla para lineas cortas y rapidas.
- Creacion de contenido para redes sociales: generar clips de audio con la voz del comediante para videos cortos, memes o montajes, aprovechando la baja latencia de RVC en GPU consumer.
- Prototipado de investigacion en conversion de voz: usar los dos modelos como referencia para comparar el efecto del tamano del dataset y el numero de epocas en la calidad del timbre (72,4 min / 114 epocas frente a 37,5 min / 160 epocas).
- Evaluacion de pipelines de recuperacion de caracteristicas: analizar como el indice `.index` afecta a la fidelidad de la voz en distintos tipos de audio de entrada (habla frente a canto).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; en RVC v2 a 40 kHz el consumo tipico ronda los 2-4 GB de VRAM en FP16, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible; el autor menciona entrenamiento en GPUs alquiladas en RunPod, sin especificar modelo.
- Compatibilidad con GPU consumer: por el tamano del repositorio (0,5 GB) y la naturaleza de RVC, es probable que quepa en GPUs consumer como RTX 3060, RTX 4060 o superiores, pero no se confirma en la documentacion.
- Opciones de despliegue: RVC WebUI, aplicaciones derivadas de RVC (por ejemplo, w-okada voice changer, RVC GUI) y scripts de inferencia en Python con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a modelos de audio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| Theo Von RVC v2 (este) | RVC v2, conversion de voz | 40 kHz | other | Hugging Face (mojonk/theo-von-rvc) |
| RVC v1 generico | RVC v1, conversion de voz | 32 kHz | MIT (framework) | Multiples repos en GitHub |
| So-VITS-SVC 4.1 | SVC, conversion de canto | 44,1 kHz | AGPL-3.0 (framework) | GitHub |
| OpenVoice (MyShell) | Clonacion de voz zero-shot | 22-24 kHz | MIT | GitHub y Hugging Face |

La comparativa se centra en el framework y la categoria, ya que no existen modelos publicos equivalentes entrenados especificamente con la voz de Theo Von. RVC v2 a 40 kHz ofrece mayor fidelidad que RVC v1 (32 kHz) y So-VITS-SVC 4.1 esta mas orientado a canto que a habla, mientras que OpenVoice se enfoca en clonacion zero-shot con menor tasa de muestreo.

## Limitaciones y advertencias

- La licencia es "other" sin texto explicito en la model card; no se especifican permisos de uso comercial, por lo que debe consultarse con el autor antes de cualquier despliegue productivo.
- Se trata de la voz de una persona real (Theo Von); su uso puede vulnerar derechos de imagen, voz y publicidad, ademas de las politicas de las plataformas de distribucion.
- Riesgo de uso indebido: la clonacion de voz de una persona publica puede emplearse para suplantacion, desinformacion o fraude; se recomienda no publicar audio sin marcas de agua o etiquetado explicito.
- El indice de caracteristicas puede sobreajustarse al dataset de entrenamiento (72,4 min y 37,5 min son conjuntos pequenos), lo que puede degradar la calidad fuera del dominio (por ejemplo, acentos, ruido de fondo o estilos vocales no vistos).
- No se documentan sesgos de idioma ni de acento; el dataset proviene de podcast en ingles, por lo que la calidad en otros idiomas no esta garantizada.
- El parametro `protect` y `pitch` requieren ajuste manual; valores distintos a los recomendados (0,33 y 0) pueden producir artefactos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No se proporcionan resultados de benchmarks objetivos (MOS, F0 RMSE, etc.) que permitan cuantificar la calidad subjetiva.

## Enlaces

- Hugging Face: https://huggingface.co/mojonk/theo-von-rvc
- Repositorio oficial de RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Repositorio de So-VITS-SVC (alternativa): https://github.com/svc-develop-team/so-vits-svc
- OpenVoice (alternativa): https://github.com/myshell-ai/OpenVoice
- RunPod (plataforma de entrenamiento mencionada): https://www.runpod.io
