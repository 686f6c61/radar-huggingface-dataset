# jafarahmadi/ava-negar

## Resumen

Ava Negar es un modelo de tipo encoder-decoder basado en la arquitectura T5, desarrollado por el usuario jafarahmadi y publicado en Hugging Face. Su tarea principal es la conversion grafema-fonema (G2P, grapheme-to-phoneme) para persa (farsi), un paso intermedio critico en pipelines de sintesis de voz (TTS) para ese idioma. El modelo transforma texto escrito en persa a su representacion fonetica, resolviendo el problema de la correspondencia irregular entre ortografia y pronunciacion en farsi.

Con 19.072.512 parametros, se trata de un modelo compacto orientado a una tarea muy especifica, no a generacion de texto general. Su relevancia radica en que el persa cuenta con pocos recursos abiertos para G2P de calidad, y este modelo se ofrece bajo licencia Apache 2.0, lo que facilita su integracion en sistemas de TTS comerciales o de investigacion.

El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El repositorio es de pequeno tamano (0,1 GB) y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder, transformer) |
| Parametros totales | 19.072.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5, un transformer encoder-decoder disenado originalmente para tareas de text-to-text. En este caso, la entrada es texto en persa y la salida es su transcripcion fonetica, lo que encaja con el pipeline de text2text-generation declarado en la model card. Al tratarse de una adaptacion de T5 para G2P, es probable que se haya partido de un checkpoint T5 preentrenado y afinado sobre un corpus paralelo grafema-fonema en farsi, aunque la informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

No se dispone de informacion sobre el uso de RLHF, DPO ni otras tecnicas de alineacion, algo esperable en un modelo de este tamano y proposito. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el modelo se limita a la arquitectura T5 estandar adaptada a la tarea.

## Capacidades

- Conversion grafema-fonema (G2P) para texto en persa: transforma palabras y frases escritas en farsi a su representacion fonetica.
- Generacion de texto seq2seq limitada a la tarea de transcripcion fonetica; no es un modelo de proposito general.
- Integracion en pipelines de sintesis de voz (TTS) como modulo previo a la sintesis acustica.
- Soporte de un unico idioma: persa (fa).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento (thinking).
- Compatible con text-generation-inference y endpoints segun los tags de Hugging Face.

## Casos de uso

- Sintesis de voz en persa: el modelo se situa como etapa G2P en un pipeline TTS, convirtiendo el texto de entrada en fonemas antes de la generacion acustica, lo que mejora la pronunciacion de palabras irregulares.
- Lectores de pantalla y accesibilidad: permite que aplicaciones de lectura en voz alta para personas con discapacidad visual pronuncien correctamente texto en farsi.
- Asistentes de voz en persa: integrado en sistemas de respuesta de voz, aporta la transcripcion fonetica necesaria para una sintesis natural.
- Localizacion de contenido audiovisual: facilita el doblaje o la generacion de voces sinteticas en persa para videos, audiolibros o material educativo.
- Investigacion en fonetica computacional: sirve como herramienta para generar lexicos foneticos y estudiar correspondencias grafema-fonema en farsi.
- Prototipado rapido de TTS: al ser un modelo pequeno (19M parametros) y de licencia Apache 2.0, permite experimentar con pipelines de voz en persa sin grandes requisitos de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado el tamano de 19M parametros; en fp16 o int8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, etc.) e incluso en hardware integrado.
- Opciones de despliegue: transformers, text-generation-inference (segun tags) y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ava Negar | 19,07 M | no disponible | G2P persa | Apache 2.0 | Gated en HF |
| Otros modelos G2P para persa | no disponible | no disponible | G2P | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables especificos de G2P para persa en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en G2P para persa; no debe emplearse para generacion de texto general.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de su uso.
- No se documenta la longitud de contexto, lo que limita el conocimiento sobre el maximo de texto procesable por llamada.
- Al ser un modelo de 19M parametros, su cobertura lexica y su robustez ante palabras fuera del vocabulario de entrenamiento pueden ser limitadas.
- Riesgo de errores en la transcripcion fonetica de palabras ambiguas, neologismos o nombres propios no vistos durante el entrenamiento.
- No se documentan sesgos especificos, pero al entrenarse probablemente sobre un corpus limitado puede reflejar sesgos dialectales del persa estandar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones adicionales del acceso gated.
- No se documentan datos de entrenamiento, lo que dificulta evaluar su calidad y cobertura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jafarahmadi/ava-negar
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
