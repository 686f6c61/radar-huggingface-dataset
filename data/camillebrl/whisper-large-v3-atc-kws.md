# camillebrl/whisper-large-v3-atc-kws

## Resumen

whisper-large-v3-atc-kws es un modelo de deteccion de palabras clave (keyword spotting, KWS) y comprension del habla de extremo a extremo, especializado en comunicaciones de radio del control de trafico aereo (ATC) en ingles. Lo desarrolla el usuario camillebrl y parte del modelo base openai/whisper-large-v3, del que reutiliza unicamente el codificador para producir directamente, sin transcripcion intermedia, tres tipos de salida estructurada: el indicativo de llamada (callsign, con telefonia de la aerolinea y sufijo), las comandos presentes (20 clases, multi-etiqueta) y los valores asociados (niveles de vuelo, rumbos, velocidades, QNH, altitudes, pistas, transpondedores, frecuencias y puntos de ruta).

El modelo tiene 661,7 millones de parametros, de los cuales 637,0 millones corresponden al codificador Whisper large-v3 (32 capas, dimension 1280). El decodificador original de Whisper no forma parte del modelo. La entrada es audio mono a 16 kHz convertido a log-mel de 128 bandas, con soporte para enunciados de hasta 30 segundos y procesamiento a longitud variable sin relleno hasta 30 s.

Su relevancia practica radica en que evita el paso de transcripcion completa y resuelve directamente la extraccion de entidades criticas para la supervision y el analisis del trafico aereo, un dominio donde los errores de transcripcion libre son frecuentes por la calidad de la radio y la jerga. El checkpoint publicado corresponde a la ejecucion large-v3-hybrid-mix-c29-s2026, paso 34 000, seleccionado por el mejor f1_all de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Whisper large-v3 (32 capas, d=1280) con cabezas hibridas de clasificacion y decodificador autorregresivo auxiliar |
| Parametros totales | 661,7 M (637,0 M en el codificador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Enunciados de hasta 30 s de audio (entrada a longitud variable, sin relleno hasta 30 s) |
| Tipos de cuantizacion | no disponible (el autor indica float32 en reposo y bf16 en GPU) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carga via huggingface_hub y script kws_inference.py; requiere torch, transformers, soundfile, scipy) |

## Arquitectura y entrenamiento

El modelo sustituye el decodificador de Whisper por un conjunto de cabezas especializadas sobre el codificador. La entrada de audio se convierte a log-mel de 128 bandas y se procesa con el codificador de Whisper large-v3 a longitud real, con embeddings posicionales truncados y mascara de atencion sobre las tramas reales. La representacion resultante es una suma ponderada de los 33 estados de capa con pesos softmax aprendidos.

Sobre esa representacion actua una cabeza hibrida compuesta por un pequeno decodificador Transformer causal (2 capas, 4 cabezas, dimension 256) con atencion cruzada sobre las tramas. Sus primeras posiciones son consultas aprendidas (slots) cuyo estado pasa por una capa lineal de clasificacion; a continuacion, el mismo decodificador deletrea el item caracter a caracter. El deletreo actua como perdida auxiliar en entrenamiento y como puntuacion de reclasificacion en inferencia, y los slots nunca ven los caracteres por mascara causal, de modo que la clasificacion se resuelve en una sola pasada. La telefonia se clasifica con softmax sobre 8410 formas habladas (7003 codigos OACI) mas la clase none; el sufijo se genera con un decodificador autorregresivo de 2 capas con decodificacion glotona restringida a 1-5 caracteres [0-9A-Z] o none; las comandos usan 20 sigmoides mas none; y los valores emplean una consulta por tipo con clases contiguas (FL 131, HDG 73, KTS 940, QNH 251, FEET 591, RWY 144, SQUAWK 4096, FREQ 27 000, WP 12 635). Para SQUAWK y WP, con menos de un ejemplo por clase, el vector de clase se compone de una fila libre mas la salida de un pequeno codificador de su deletreo, de forma analoga a CLIP.

El entrenamiento se realizo sobre datos 100 % sinteticos, segun indica el autor, sin que la informacion disponible detalle el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Deteccion de indicativo de llamada (callsign): telefonia de la aerolinea, codigo OACI y sufijo, con salida None cuando no se detecta.
- Clasificacion multi-etiqueta de 20 comandos ATC (APPROACH, CLEAR__ILS_APPROACH, CLEAR__TO_LAND, CLEAR__VISUAL_APPROACH, CLIMB_FEET, CLIMB_FL, CONTACT, DESCEND_FEET, DESCEND_FL, HEADING, INCREASE_SPEED, INFORMATION__QNH, MAINTAIN, MAINTAIN_SPEED, REDUCE_SPEED, SPEED, SQUAWK, STOP_CLIMB, STOP_DESCEND, DIRECT_TO).
- Extraccion de valores asociados por tipo: nivel de vuelo, rumbo, velocidad, QNH, altitud en pies, pista, transpondedor, frecuencia y punto de ruta.
- Procesamiento de audio de extremo a extremo sin transcripcion intermedia.
- Soporte de prior regional de aerolineas (set_telephony_prior) para favorecer companias esperadas en la region.
- Modo de clasificacion rapida sin reclasificacion por deletreo (tel_spell_lambda=None).
- Entrada por archivos WAV o arrays numpy mono a 16 kHz de hasta 30 s.
- Interfaz de linea de comandos ademas de la API Python.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo de texto.

## Casos de uso

- Supervision y auditoria de comunicaciones ATC: el modelo extrae directamente indicativo, comandos y valores de cada transmision, lo que permite registrar y revisar instrucciones de control sin transcribir la radio completa.
- Analisis de seguridad y post-incidente: a partir de grabaciones de frecuencia, se pueden reconstruir secuencias de comandos (ascenso, descenso, rumbo, pista) y valores asociados para detectar discrepancias o incidencias.
- Monitorizacion en tiempo real de frecuencia: con enunciados de 2 a 10 s y procesamiento en bf16 en GPU, el modelo puede integrarse en un pipeline que segmenta la radio en turnos de palabra y clasifica cada transmision.
- Extraccion de entidades para bases de datos de trafico aereo: los campos estructurados (callsign, FL, HDG, QNH, RWY, SQUAWK, FREQ, WP) alimentan directamente sistemas de analitica o paneles de operaciones.
- Asistencia a la formacion de controladores: permite etiquetar automaticamente grabaciones de simulador o de sesiones reales para generar material de estudio y metricas de cobertura de comandos.
- Investigacion en comprension del habla en dominios ruidosos: sirve como referencia de spoken-language-understanding de extremo a extremo sobre audio de radio, con cabezas de clasificacion especializadas en lugar de transcripcion.
- Filtrado y enrutamiento de audio: al detectar la aerolinea y el tipo de comando, se puede dirigir cada transmision al operador o al sistema correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que el checkpoint corresponde al paso 34 000, seleccionado por el mejor f1_all de validacion, pero no se proporcionan los valores numericos de esa metrica ni de otras (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB en float32 segun el autor; en GPU la inferencia se ejecuta en bf16, con un consumo inferior.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para bf16; el modelo cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores. Para lotes grandes o mayor throughput, A100 o H100 no son necesarias por tamano, pero pueden aumentar la concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas.
- Opciones de despliegue: el autor proporciona el script kws_inference.py incluido en el repositorio, con soporte de GPU si esta disponible y CPU en caso contrario. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no ser un modelo generativo de texto estas herramientas no aplican de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de palabras clave o comprension del habla especifica de ATC con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos, lo que puede provocar una brecha de dominio frente a grabaciones reales de radio con ruido, acentos y solapamientos.
- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Un enunciado debe corresponder a una transmision (un turno de palabra); es necesario segmentar el audio en origen.
- Entrada limitada a 30 s por enunciado.
- Riesgo de alucinacion en la clasificacion: el modelo puede asignar comandos o valores con alta probabilidad aunque no esten presentes, especialmente en audio degradado.
- La licencia no esta disponible, por lo que el uso comercial queda sin garantias hasta que el autor la especifique.
- El umbral de deteccion de callsign (margen mayor que 7,0 en logit) y otros parametros de decision pueden requerir ajuste segun la calidad del audio.
- No es un modelo de lenguaje: no genera texto libre, no soporta tool calling ni razonamiento multi-paso.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camillebrl/whisper-large-v3-atc-kws
- Modelo base: https://huggingface.co/openai/whisper-large-v3
