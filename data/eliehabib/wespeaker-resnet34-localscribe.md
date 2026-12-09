# eliehabib/wespeaker-resnet34-localscribe

## Resumen

WeSpeaker ResNet34-LM (Local Scribe INT8 Bundle) es un export cuantizado a INT8 del modelo de embeddings de hablante `pyannote/wespeaker-voxceleb-resnet34-LM`, redistribuido por eliehabib para su uso dentro de la aplicacion Local Scribe en Apple Silicon. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional ResNet34 empleada como extractor de embeddings de voz para tareas de verificacion y diarizacion de hablantes. El bundle contiene unicamente los pesos plegados con BatchNorm y cuantizados por canal (`weights.bin` e `index.json`), con un tamano total de 6,66 MB.

El modelo resuelve el problema de identificar y separar hablantes en grabaciones de audio de forma completamente local, sin depender de servicios en la nube. Su relevancia actual radica en que permite ejecutar diarizacion en equipos de consumo con chip de Apple, manteniendo una paridad coseno de 0,996 o superior respecto al modelo original en FP32. La salida es un embedding L2-normalizado de 256 dimensiones que puede compararse por similitud coseno para verificar si dos segmentos pertenecen al mismo hablante.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 (CNN para embeddings de hablante, base WeSpeaker) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio por segmento; no disponible la ventana exacta) |
| Tipos de cuantizacion | INT8 por canal, con BatchNorm plegado |
| Idiomas soportados | no disponible (independiente del idioma en la practica, al ser embedding de hablante) |
| Licencia | MIT |
| Formato de pesos | `weights.bin` + `index.json` (bundle propio de Local Scribe, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es un ResNet34 de WeSpeaker entrenado para producir embeddings de hablante de 256 dimensiones, originalmente publicado por pyannote como `wespeaker-voxceleb-resnet34-LM`. Este bundle es un export derivado: los pesos se han plegado con las capas BatchNorm y se han cuantizado a INT8 por canal, lo que reduce el tamano a 6,66 MB y permite inferencia local en Apple Silicon. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o horas de audio, ni sobre el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

La innovacion tecnica destacable es la compresion agresiva manteniendo una paridad coseno de 0,996 o superior frente al modelo FP32, lo que hace viable la diarizacion en el dispositivo. La salida es un vector L2-normalizado de 256 dimensiones, pensado para compararse mediante similitud coseno.

## Capacidades

- Extraccion de embeddings de hablante de 256 dimensiones a partir de audio.
- Verificacion de hablante (misma persona o distinta) por similitud coseno.
- Diarizacion de hablantes (segmentacion y agrupacion de intervenciones) cuando se integra en un pipeline como Local Scribe.
- Inferencia 100% local en Apple Silicon, sin conexion a red.
- Cuantizacion INT8 con paridad coseno de 0,996+ frente a FP32.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio generativo ni thinking mode.

## Casos de uso

- Diarizacion de reuniones en local: Local Scribe descarga el bundle y lo usa para separar las intervenciones de cada participante en una grabacion, sin enviar audio a la nube.
- Transcripcion con etiquetado de hablante: combinado con un ASR, permite atribuir cada fragmento transcrito a un hablante concreto en entornos de escritorio con Apple Silicon.
- Verificacion de identidad de voz en prototipos: comparar el embedding de un segmento con el de referencia mediante similitud coseno para validar si pertenece a la misma persona.
- Analisis de entrevistas y podcast: agrupar turnos de palabra para generar resumenes o indices por interlocutor.
- Investigacion en procesamiento de audio: servir como extractor de embeddings ligero para experimentos de clustering de hablantes en equipos de consumo.
- Aplicaciones de privacidad: procesar audio sensible en el dispositivo, evitando el envio de datos biometricos a servidores externos.
- Integracion en herramientas de escritorio: al pesar 6,66 MB, puede empaquetarse en aplicaciones locales con requisitos minimos de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la paridad coseno de 0,996 o superior frente al modelo FP32 original.

## Requisitos de hardware

- VRAM/RAM estimada: muy baja; el bundle pesa 6,66 MB, por lo que la inferencia cabe en memoria unificada de cualquier equipo moderno.
- GPU recomendadas: Apple Silicon (destino principal del export); no se especifican modelos concretos de GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para otras plataformas.
- Opciones de despliegue: Local Scribe (descarga automatica en `~/.cache/localscribe/wespeaker-resnet34`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eliehabib/wespeaker-resnet34-localscribe | no disponible | no aplica | Paridad coseno 0,996+ vs FP32 | MIT | Hugging Face (bundle INT8) |
| pyannote/wespeaker-voxceleb-resnet34-LM | no disponible | no aplica | Modelo de referencia FP32 | MIT | Hugging Face |
| Otros extractores de hablante (p. ej. ECAPA-TDNN) | no disponible | no aplica | no disponible | variable | variable |

La comparacion directa con alternativas no puede cuantificarse con los datos disponibles; el modelo base pyannote es la referencia natural y el bundle se presenta como una version comprimida del mismo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tareas de razonamiento, codigo o tool calling.
- La cuantizacion INT8 introduce una pequena perdida respecto a FP32 (paridad coseno 0,996+, no identica).
- No se documentan sesgos especificos ni el dataset de entrenamiento original; pueden existir sesgos heredados del modelo base en funcion del hablante, acento o calidad de audio.
- Riesgo de confusion entre hablantes con voces similares o en condiciones de ruido; no se aportan metricas de error (EER, DER).
- El bundle esta pensado para Local Scribe en Apple Silicon; su uso fuera de ese entorno no esta documentado.
- Licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base pyannote.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso en produccion.
- No se dispone de informacion sobre idiomas, por lo que no puede garantizarse un comportamiento uniforme entre lenguas.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/eliehabib/wespeaker-resnet34-localscribe
- Modelo base: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- Proyecto Local Scribe: no disponible en la informacion proporcionada
