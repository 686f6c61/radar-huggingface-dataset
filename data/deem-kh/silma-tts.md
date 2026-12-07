# deem-kh/silma-tts

## Resumen

SILMA TTS v1 es un modelo de sintesis de voz (text-to-speech) bilingue arabe/ingles desarrollado por SILMA AI. Se trata de un modelo ligero de 150 millones de parametros construido sobre la arquitectura de difusion F5-TTS, entrenado desde cero con decenas de miles de horas de datos publicos y propietarios. Su relevancia radica en combinar un tamano reducido (adecuado para entornos con recursos limitados) con clonacion de voz instantanea a partir de menos de 8 segundos de audio de referencia y una licencia Apache 2.0 plenamente permisiva para uso comercial.

El modelo destaca por su soporte nativo de arabe fusha/MSA con diacritizacion completa (tashkeel), lo que permite un control preciso de la pronunciacion, ademas de un rendimiento en ingles. Incorpora normalizacion de texto mediante NeMo Text Processing y esta optimizado para baja latencia, con un factor de tiempo real (RTF) en torno a 0,12 sobre una GPU RTX 4090.

La version publicada es totalmente compatible con F5-TTS v1.1.7, lo que permite reutilizar el ecosistema de herramientas de entrenamiento y ajuste fino de dicho proyecto. El repositorio ocupa 2,6 GB e incluye pesos, vocabulario, configuracion y un script de ajuste fino parcheado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS (difusion, derivada de transformer) |
| Parametros totales | 150M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo con model.pt, vocab.txt, config.yaml) |

## Arquitectura y entrenamiento

SILMA TTS v1 se basa en la arquitectura de difusion de F5-TTS, un enfoque de sintesis de voz no autorregresivo que genera audio mediante un proceso de difusion condicionado por texto. El modelo fue preentrenado desde cero (no es un ajuste fino de un checkpoint previo de F5-TTS) sobre decenas de miles de horas de datos de audio publicos y propietarios de alta calidad. La arquitectura y la mayor parte del codigo proceden del proyecto F5-TTS, mientras que el trabajo propio de SILMA AI aporta los pesos preentrenados y mejoras de implementacion.

El modelo es 100% compatible con F5-TTS v1.1.7, lo que significa que se puede ajustar finamente utilizando el codigo de entrenamiento de F5-TTS junto con la configuracion, el vocabulario y el script `finetune_cli.py` proporcionados por SILMA. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La clonacion de voz se realiza mediante audio de referencia (menos de 8 segundos) y su transcripcion, que puede proporcionarse o generarse automaticamente.

## Capacidades

- Sintesis de voz de alta fidelidad en arabe e ingles.
- Clonacion de voz instantanea con menos de 8 segundos de audio de referencia.
- Soporte completo de diacritizacion arabe (tashkeel) para control preciso de la pronunciacion.
- Normalizacion de texto mediante NeMo Text Processing.
- Generacion bilingue en una misma llamada (mezcla de arabe e ingles en el texto de entrada).
- Ajuste de velocidad de habla mediante el parametro `speed`.
- Control de semilla (`seed`) para reproducibilidad.
- Inferencia de baja latencia optimizada para aplicaciones en tiempo real (RTF ~0,12 en RTX 4090).
- Interfaz Gradio integrada (`silma-tts-app`) y API de Python (`SilmaTTS`).
- Compatibilidad con el ecosistema de entrenamiento y ajuste fino de F5-TTS v1.1.7.

## Casos de uso

- **Atencion al cliente automatizada en arabe e ingles**: el modelo puede generar respuestas de voz naturales en centros de contacto bilingues, con pronunciacion controlada mediante tashkeel para terminos tecnicos o nombres propios, y latencia suficientemente baja para interaccion en tiempo real.
- **Clonacion de voz para locuciones corporativas**: con menos de 8 segundos de audio de un locutor de referencia se puede generar contenido de marca consistente en campanas, anuncios o audiolibros, sin necesidad de sesiones de grabacion adicionales.
- **Accesibilidad y lectura de contenido**: conversion de articulos, documentos o notificaciones a voz en arabe e ingles para usuarios con discapacidad visual, aprovechando la normalizacion de texto para manejar numeros, abreviaturas y simbolos.
- **Generacion de audiolibros y podcasts**: sintesis de textos largos con una voz clonada estable, ajustando la velocidad de habla segun el genero del contenido y manteniendo la coherencia de la voz a lo largo de la produccion.
- **Asistentes de voz embebidos**: al ser un modelo de 150M de parametros, puede desplegarse en entornos con recursos limitados (edge computing, dispositivos con GPU modesta) para asistentes de voz locales sin dependencia de la nube.
- **Doblaje y localizacion de contenido**: generacion de pistas de voz en arabe e ingles para videos y material formativo, con clonacion de la voz del presentador original a partir de una muestra corta.
- **Prototipado rapido de productos de voz**: la interfaz Gradio y la API de Python permiten iterar rapidamente en demos y pruebas de concepto, y la compatibilidad con F5-TTS facilita el ajuste fino con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el factor de tiempo real (RTF) aproximado de 0,12 sobre una GPU RTX 4090.

| Metrica | Valor |
|---|---|
| RTF (RTX 4090) | ~0,12 |
| Benchmarks de calidad (MOS, WER, etc.) | no disponible |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; con 150M de parametros y pesos en el repositorio de 2,6 GB, la huella es reducida y cabe holgadamente en GPUs de consumo.
- **GPU recomendadas**: RTX 4090 (referencia de RTF ~0,12); GPUs de gama media y consumer deberian ser suficientes dado el tamano del modelo.
- **Cabe en GPU consumer**: si, por el reducido numero de parametros (150M).
- **Opciones de despliegue**: API de Python (`silma-tts`), aplicacion Gradio (`silma-tts-app`), integracion con el ecosistema F5-TTS v1.1.7 para entrenamiento y ajuste fino.
- **Latencia y throughput**: RTF aproximado de 0,12 en RTX 4090, lo que indica generacion mas rapida que tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Clonacion de voz | Licencia | Contexto |
|---|---|---|---|---|---|
| SILMA TTS v1 | 150M | ar, en | si (<8 s) | Apache 2.0 | no disponible |
| F5-TTS (base) | no disponible | en, zh | si | no disponible en la informacion | no disponible |
| Otros modelos TTS bilingues arabe/ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de benchmarks ni especificaciones detalladas de modelos alternativos que permitan una comparacion cuantitativa rigurosa. Se indica que SILMA TTS es compatible con F5-TTS v1.1.7, del que hereda la arquitectura.

## Limitaciones y advertencias

- Solo soporta arabe e ingles; no hay soporte declarado para otras lenguas.
- No se han publicado evaluaciones de sesgo, robustez ni tasas de alucinacion en la informacion disponible.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; es responsabilidad del desplegador aplicar controles de consentimiento y verificacion.
- El rendimiento en arabe se declara para fusha/MSA; no se especifica el comportamiento en dialectos regionales.
- No se detallan los requisitos exactos de VRAM ni las opciones de cuantizacion, lo que dificulta planificar despliegues en hardware muy limitado sin pruebas previas.
- Aunque la licencia Apache 2.0 permite uso comercial, los datos de entrenamiento incluyen material propietario; conviene revisar las condiciones de uso de los pesos en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/deem-kh/silma-tts
- Repositorio GitHub: https://github.com/SILMA-AI/silma-tts
- Demo en HF Space: https://huggingface.co/spaces/silma-ai/silma-tts-v1-demo
- Sitio de SILMA AI (TTS comercial): https://silma.ai/arabic-text-to-speech
- Proyecto F5-TTS: https://github.com/SWivid/F5-TTS
- Release F5-TTS v1.1.7: https://github.com/SWivid/F5-TTS/releases/tag/1.1.7
- Guia de entrenamiento F5-TTS: https://github.com/SWivid/F5-TTS/tree/main/src/f5_tts/train
