# EXAiStudio/EX-AI-STT-10M

## Resumen
EX-AI-STT-10M-Persian es un modelo de reconocimiento automatico del habla (speech-to-text) para persian/farsi desarrollado por EXAiStudio. Convierte audio de voz en persa a texto escrito en persa y se distribuye bajo licencia MIT. El modelo corresponde a la arquitectura Wav2Vec2ForCTC, entrenada desde cero sin pesos preentrenados de otros modelos de voz. Cuenta con unos 9,6 millones de parametros (el nombre "10M" es redondeado) y un tamano de repositorio de aproximadamente 0,1 GB (modelo en safetensors de unos 36 MB).

El modelo resuelve la transcripcion de voz, trabajando exclusivamente con persa (`fa`) y audio mono a 16 kHz. Se define explicitamente como un modelo de investigacion, pensado para experimentacion, aprendizaje y prototipado de STT en persa. Es relevante ahora por su caracter ligero, su licencia permisiva (MIT) y su formato compatible con `transformers` y ONNX, lo que permite desplegarlo en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC con decodificador CTC |
| Parametros totales | 9.606.309 (aprox. 9,6 M; nombre comercial 10M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio mono a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Persa (fa) unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), ONNX disponible en el repositorio |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Wav2Vec2 con cabecera y decodificador CTC (`Wav2Vec2ForCTC`). Se entreno desde cero, sin reutilizar pesos preentrenados de otros modelos de reconocimiento de voz. El audio de entrada debe ser mono, a 16 kHz, en formato WAV, y la salida es texto persa obtenido mediante decodificacion CTC.

El entrenamiento se realizo en seis etapas (V1 a V6). Cada etapa continuo desde el modelo final de la fase anterior: V1 se entreno 1 epoca y de V2 a V6 un total de 5 epocas cada una, sumando 26 epocas sobre los mismos 8000 ejemplos. Los datos proceden de los primeros 8000 ejemplos del split de entrenamiento del dataset `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (que contiene 33.452 ejemplos en total), con audio a 16 kHz y transcripciones en persa. El entrenamiento completo (V1 a V6) se ejecuto aproximadamente en 7 horas sobre una NVIDIA Tesla T4 de 16 GB. No se indica el uso de RLHF o DPO.

## Capacidades
- Transcripcion de voz a texto en persa (farsi) mediante decodificacion CTC.
- Procesamiento de audio de entrada mono a 16 kHz.
- Uso como pipeline de `automatic-speech-recognition` en `transformers` (`pipeline`) o cargando procesador y modelo directamente.
- Compatible con inferencia en formato ONNX segun los tags del repositorio.
- Capacidad exclusivamente monolingue en persa; no soporta ingles ni otros idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio bidireccional ni modo de pensamiento (etiquetas think no mencionadas), por tratarse de un modelo STT especializado.

## Casos de uso
- Prototipado de STT en persa: cargar el modelo con el pipeline de `transformers` para convertir frases en persa en texto durante experimentos con audio limpio y de corta duracion. Adecuado por su minima huella de parametros y licencia MIT.
- Investigacion academica en reconocimiento de voz: utilizar el modelo como referencia de entrenamiento desde cero en persa para comparar con modelos preentrenados o de mayor tamano.
- Transcripcion de notas de voz cortas y limpias en persa: procesar clips mono a 16 kHz para obtener transcripciones aproximadas que luego se revisan manualmente, aprovechando la compatibilidad con ONNX para entornos ligeros.
- Validacion de pipelines de audio: emplear el modelo en pruebas de integracion de sistemas de STT en persa en CI/CD, dado su bajo coste computacional y su tamano de 36 MB en safetensors.
- Despliegue embebido o en dispositivos con recursos limitados: por sus ~9,6 M de parametros se puede integrar en aplicaciones web o dispositivos donde no cabe un modelo de cientos de millones de parametros.
- Educacion en aprendizaje automatico: usar el codigo y el proceso de entrenamiento por etapas (26 epocas sobre 8000 ejemplos) como ejemplo didactico de entrenamiento Wav2Vec2 desde cero con licencia MIT.
- Experimentacion con cuantizacion y conversiones (transformers/ONNX): el modelo admite ajustes de tamaño que se ajustan a entornos de memoria reducida (la disponibilidad de cuantizaciones concretas no esta documentada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no se especifica cifra; por tamano (~9,6 M de parametros, ~36 MB en safetensors) la huella de memoria es muy pequena en relacion con modelos de cientos de millones de parametros.
- GPU recomendadas: cualquier GPU de consumo actual (RTX 4090, RTX 3060, GTX 1660 y similares) deberia ser suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, por el reducido tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline o carga manual con procesador + modelo) y ONNX, segun los formatos y tags del repositorio. No se documentan opciones especificas como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| EX-AI-STT-10M-Persian | ~9,6 M | audio 16 kHz mono | Persa (fa) | MIT | Entrenado desde cero en 8000 ejemplos |
| Otros modelos STT persa | no disponible | no disponible | Persa | no disponible | no disponible |
| Modelos Wav2Vec2 generales | no disponible | audio 16 kHz | Multiples | no disponible | no disponible en la informacion proporcionada |

Los datos para comparar con modelos alternativos no estan disponibles en la informacion proporcionada. El modelo se diferencia por su tamano reducido (~9,6 M de parametros), su entrenamiento desde cero y su licencia MIT.

## Limitaciones y advertencias
- Modelo de investigacion: el propio autor indica que no es un modelo de produccion y que no debe usarse para decisiones medicas, legales, de seguridad o de alto riesgo.
- Rendimiento dependiente de la calidad del audio: funciona mejor con voz persa clara, corta y limpia; puede fallar con ruido, habla rapida, acentos pronunciados, audio largo, superposicion de hablantes, musica y palabras poco frecuentes.
- Errores de transcripcion: puede omitir o repetir caracteres; los ejemplos de la model card muestran errores ocasionales en letras (p.ej. "ظاهر" transcrito como "زاهر" y "تحقیقات" como "تفقیقات").
- Monolingue en persa: no soporta ingles ni otros idiomas; los resultados con audio no persa no son fiables.
- Sesgos conocidos: no se documentan explicitamente; al entrenarse con una muestra de 8000 ejemplos de un corpus concreto, el rendimiento y posibles sesgos estan condicionados por esa distribucion.
- Licencia MIT: permisiva, sin restricciones documentadas para uso comercial, aunque el autor recomienda no emplearla en aplicaciones criticas sin revision manual.
- Caveat de produccion: revisar manualmente las salidas en casos importantes y validar el comportamiento en el dominio concreto antes de desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-STT-10M
- Dataset de entrenamiento: `pymmdrza/Common-Voice-Speech-26.0-Persian-Clean` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
