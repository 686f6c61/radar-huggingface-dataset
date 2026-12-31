# eieihihi/kivmo-tts

## Resumen

kivmo-tts es un modelo de sintesis de voz (text-to-speech) en mandarin desarrollado por el usuario eieihihi, disenado para funcionar de forma completamente offline en CPU. Con alrededor de 49,31 millones de parametros, ofrece dos variantes de pesos: una version FP16 de 99,78 MB y una version cuantizada a INT8 de 50,85 MB, ambas con vocoder y diccionario de pronunciacion integrados en el propio fichero de pesos. Genera audio WAV a 24 kHz a partir de texto en chino, con control de estilo y velocidad de habla.

El modelo se entrena mediante destilacion de conocimiento tomando Qwen3-TTS como profesor, con un estudiante de arquitectura propia. Su relevancia practica radica en que no requiere cargar el modelo profesor, ni grabaciones de referencia, ni conexion a servicios en la nube: basta un fichero de pesos y los scripts Python del repositorio. El repositorio ocupa 0,2 GB y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de sintesis de voz destilado de Qwen3-TTS, con vocoder integrado) |
| Parametros totales | ~49,31 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la demo online limita la entrada a 200 caracteres) |
| Tipos de cuantizacion | FP16 (99,78 MB) e INT8 (50,85 MB); cuantizacion simetrica por canal de salida en pesos 2D y 3D, con escalas FP16 |
| Idiomas soportados | Mandarin (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del estudiante mas alla de que se trata de un modelo de sintesis de voz de unos 49,31 millones de parametros, entrenado por destilacion de conocimiento a partir de Qwen3-TTS como profesor. El modelo integra en los propios pesos el vocoder y el diccionario de pronunciacion, lo que elimina dependencias externas en inferencia. Genera audio a 24 kHz y permite seleccionar estilo y velocidad de habla en la generacion.

La cuantizacion INT8 aplica cuantizacion simetrica por canal de salida a los pesos bidimensionales y tridimensionales, guardando una escala FP16 por canal; los parametros unidimensionales y el diccionario se mantienen sin cambios. Los pesos se descomprimen a coma flotante en la carga y siguen el mismo flujo de inferencia. Segun el autor, esta version reduce el tamano del fichero un 49,04 % y su principal beneficio es el ahorro de descarga y disco, sin garantia de mejora equivalente en memoria de ejecucion ni en velocidad. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz en mandarin a partir de texto, con salida en WAV a 24 kHz.
- Control de estilo de habla (el autor muestra ejemplos de sorpresa, consuelo, charla cotidiana, cuento infantil y locucion de noticias).
- Control de velocidad de habla.
- Pronunciacion de numeros, horas y texto en alfabeto latino dentro de frases en chino (ejemplos de la model card con "12:10" y "19:30").
- Ejecucion offline en CPU sin GPU, sin servicios en la nube y sin grabaciones de referencia.
- Incluye vocoder y diccionario de pronunciacion dentro de los pesos.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de voz.
- No se documentan capacidades de clonacion de voz, emociones arbitrarias fuera del estilo seleccionable ni idiomas distintos del mandarin.

## Casos de uso

- Lectura de notificaciones y avisos en aplicaciones de escritorio: el modelo cabe en menos de 100 MB y se ejecuta en CPU, por lo que puede embeberse en un cliente local que lea en voz alta mensajes con numeros y horas, como los ejemplos de la model card.
- Audiolibros y cuentos infantiles: los ejemplos de la model card incluyen un fragmento de cuento de 9,22 segundos generado en CPU; el control de estilo permite una entonacion mas suave en narracion infantil.
- Locucion de noticias breves: el ejemplo con marcador y horario ("上半场比分是12:10...") demuestra el tratamiento de cifras y horas, util para boletines generados automaticamente.
- Asistentes de voz locales para chino mandarin: al no depender de la nube ni de referencia de audio, encaja en sistemas de accesibilidad o domotica que deban funcionar sin conexion.
- Prototipado y demostraciones en entornos sin GPU: la version INT8 de 50,85 MB permite distribuir la demo en equipos modestos; existe una demo en Hugging Face Spaces con limite de 200 caracteres por peticion.
- Evaluacion academica de tecnicas de destilacion: el repositorio sirve como caso practico de destilacion de un TTS grande (Qwen3-TTS) a un estudiante de ~50 M de parametros, con pesos FP16 e INT8 comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos comparativos aportados por el autor son duraciones de audio generado en CPU con semilla 85153, muy similares entre FP16 e INT8:

| Muestra | FP16 | INT8 |
|---|---:|---:|
| Sorpresa | 3,00 s | 3,02 s |
| Consuelo | 3,36 s | 3,37 s |
| Charla cotidiana | 5,67 s | 5,67 s |
| Cuento infantil | 9,22 s | 9,25 s |
| Noticias | 5,54 s | no disponible |

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal declarado por el autor; el modelo esta pensado para "ordenadores corrientes" sin GPU.
- Memoria: pesos de 99,78 MB (FP16) o 50,85 MB (INT8); la memoria de ejecucion no se especifica, y el autor advierte de que INT8 no garantiza reduccion proporcional en RAM ni en velocidad.
- GPU recomendadas: no disponibles; no se documenta ningun requisito ni rendimiento en GPU (A100, H100, RTX 4090 u otras).
- Cabe en cualquier GPU de consumo por tamano de pesos, aunque no hay datos de rendimiento en GPU.
- Opciones de despliegue: scripts Python del repositorio con PyTorch y safetensors, y una demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conocen las duraciones de los clips de ejemplo generados en CPU (entre 3 y 9,25 segundos de audio).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia es Qwen3-TTS, empleado como profesor en la destilacion, del que no se aportan parametros ni resultados.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| kivmo-tts (este modelo) | ~49,31 M | no disponible | no disponible | solo duraciones de clips de ejemplo |
| Qwen3-TTS (profesor) | no disponible | no disponible | no disponible | no disponible |
| kivmo-chinese-tts-100M-v2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta mandarin (zh); no se documentan otros idiomas.
- La licencia no esta disponible en el repositorio, por lo que no puede confirmarse si se permite el uso comercial.
- No se publican benchmarks objetivos (MOS, WER, comparativas con otros TTS), solo clips de muestra.
- Limite practico de entrada: la demo online restringe las peticiones a 200 caracteres; no se especifica el limite del modelo en local.
- La cuantizacion INT8 reduce el tamano del fichero un 49,04 %, pero el autor no garantiza mejoras equivalentes en memoria de ejecucion ni en velocidad.
- El proyecto tiene un unico autor, 1 like y 0 descargas en el momento de la consulta, con creacion el 28 de diciembre de 2026: no hay historial de mantenimiento ni comunidad.
- Al ser un TTS destilado, la fidelidad respecto al profesor Qwen3-TTS no esta cuantificada.
- No hay soporte documentado de clonacion de voz ni de control emocional fino mas alla del estilo seleccionable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eieihihi/kivmo-tts
- Repositorio del proyecto V1: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M
- Repositorio V2: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M-v2
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/eieihihi/kivmo-tts
- GitHub del proyecto: https://github.com/ClarkWain/kivmo-chinese-tts-100M
- Pesos FP16: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/kivmo-tts.safetensors
- Pesos INT8: https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/kivmo-tts-int8.safetensors
- Muestra de audio (lectura): https://huggingface.co/eieihihi/kivmo-chinese-tts-100M/resolve/main/samples/reading.wav
