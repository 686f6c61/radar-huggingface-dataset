# badlogicgames/Qwen3-TTS-12Hz-1.7B-Base-CPU-Q4

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-CPU-Q4 es una cuantizacion a 4 bits del modelo text-to-speech Qwen3-TTS-12Hz-1.7B-Base de Alibaba (equipo Qwen), publicada por el usuario badlogicgames. El modelo original sintetiza voz en diez idiomas y permite clonar la voz a partir de una grabacion de 5 a 30 segundos con su transcripcion. Esta version concreta redondea y empaqueta los pesos para que la sintesis se ejecute mas rapida que el tiempo real en CPU (PC con AVX2 o chips Apple), sin GPU.

La relevancia de esta publicacion es el formato de despliegue: los pesos no estan en safetensors ni en GGUF, sino en ficheros propietarios `model.qwen` y `clone.qwen` que solo lee `pi-speech`, el servidor de voz del proyecto pi-roam-voice. Transformers, `qwen-tts`, vLLM y llama.cpp no pueden cargarlos. El repo ocupa 2,0 GB en total.

Es un modelo Base: no incluye voces propias ni instrucciones habladas; requiere siempre una grabacion de referencia para hablar. La licencia es Apache 2.0, pero la cuantizacion no cuenta con el aval del equipo Qwen, que no ha participado ni respaldado estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos de lenguaje internos (talker de 28 capas y code predictor de 5 capas) mas decodificador de voz; modelo TTS del equipo Qwen |
| Parametros totales | 1,7 mil millones (modelo base); repo cuantizado de 2,0 GB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la condicion de entrada es una grabacion de 5 a 30 segundos con su transcripcion) |
| Tipos de cuantizacion | Tamano, predictor de codigo y salida: 4 bits (escala por cada 64 pesos, ajuste por minimos cuadrados); capas de salida: 8 bits; decodificador de voz: 8 bits; tablas de texto y sonido en 16 bits; proyeccion de texto, normas y sesgos sin cuantizar |
| Idiomas soportados | en, de, es, fr, it, ja, ko, pt, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.qwen` y `clone.qwen` (formato propio leido unicamente por pi-speech; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base integra dos modelos de lenguaje internos: un "talker" de 28 capas y un "code predictor" de 5 capas, seguidos de un decodificador de voz. La cuantizacion aplicada por el autor deja ambos motores a 4 bits con una escala por cada bloque de 64 pesos (determinada por minimos cuadrados), las capas de salida y el decodificador de voz a 8 bits, y mantiene en 16 bits las tablas de texto y sonido. La proyeccion de texto, las normas, los sesgos y el modulo de creacion de voz a partir de grabaciones se mantienen sin cambios respecto al modelo original.

No se ha entrenado, recortado ni reemplazado ningun componente durante la cuantizacion; la misma entrada produce los mismos ficheros byte a byte. No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento del modelo original (numero de tokens, composicion del dataset, tecnicas de RLHF o DPO). El informe tecnico de referencia es el Qwen3-TTS Technical Report (arXiv:2601.15621).

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: ingles, aleman, espanol, frances, italiano, japones, coreano, portugues, ruso y chino.
- Clonacion de voz a partir de una grabacion de referencia de 5 a 30 segundos y su transcripcion, mediante el fichero `clone.qwen`.
- Ejecucion en CPU: requiere AVX2 (Intel y AMD desde aproximadamente 2013) o un chip Apple; sin alguna de estas dos condiciones el modelo es demasiado lento.
- Salida determinista: la misma entrada produce los mismos ficheros, byte a byte.
- No incluye voces predefinidas: al ser la variante Base, toda sintesis requiere una grabacion de referencia.
- Sin soporte de instrucciones habladas, CustomVoice ni VoiceDesign (limitados al modelo Base en este repositorio).
- No se mencionan tool calling, agentes, vision ni otras capacidades multimodales.

## Casos de uso

- Narracion local en escritorio sin GPU: el modelo sintetiza voz mas rapida que el tiempo real sobre CPU (0,22 s por segundo de audio en Apple M5 Max; 0,46 s en Intel i9-13900 con 4 nucleos rapidos), habilitando lectores de texto o asistentes de voz en equipos portatiles y equipos de sobremesa sin tarjeta grafica.
- Clonacion de voz personal en aplicaciones de accesibilidad: con una grabacion de 5 a 30 segundos y su transcripcion se genera una voz personalizada para usuarios que han perdido el habla, siempre que el propietario de la voz de su consentimiento.
- Servidores de voz conversacionales basados en pi-speech: el modelo es el backend natural del proyecto pi-roam-voice; se activa al instalar sus voces "naturales" y sirve para domotica hablada, notas de voz y respuestas de asistentes.
- Localizacion de contenido en diez idiomas: permite generar audio para articulos, documentacion o interfaces en en, de, es, fr, it, ja, ko, pt, ru y zh desde una unica instalacion, util para prototipos de producto multilingue.
- Pruebas de integracion de pipelines TTS en CI sin aceleradores: al requerir 1,4 GB de memoria y no necesitar GPU, se puede ejecutar en entornos de integracion continua con CPU estandar para validar texto-a-voz de extremo a extremo.
- Generacion de voz en entornos con restricciones de memoria: el consumo de 1,4 GB, mayoritariamente mapeado desde disco, encaja en equipos modestos para pruebas y demos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor aporta medidas de velocidad y una evaluacion de calidad propia:

| Metrica | Valor |
|---|---|
| Segundos de computo por segundo de habla (Apple M5 Max) | 0,22 |
| Tiempo hasta el primer sonido (Apple M5 Max) | 0,15 a 0,33 s |
| Segundos de computo por segundo de habla (Intel i9-13900, 4 nucleos rapidos) | 0,46 |
| Tiempo hasta el primer sonido (Intel i9-13900, 4 nucleos rapidos) | 0,33 a 0,52 s |
| Memoria al hablar | 1,4 GB (la mayor parte mapeada desde disco) |
| Calidad (42 grabaciones en aleman, 726 palabras, transcripcion con Whisper medium) | 6 palabras distintas (0,8 %) |

Como referencia de calidad, el autor indica que con todos los pesos a 8 bits las palabras distintas serian 4 (0,6 %); la prueba es pequena y solo sugiere que la version de 4 bits no es claramente peor, no que sea equivalente.

## Requisitos de hardware

- Memoria: 1,4 GB al sintetizar, la mayor parte mapeada desde el fichero en disco.
- CPU: obligatorio AVX2 (Intel y AMD desde aproximadamente 2013) o chip Apple (medido en M5 Max). Otros procesadores ARM no fueron medidos; sin AVX2 o chip Apple el modelo es demasiado lento. Con AVX2 pero sin AVX-VNNI es mas lento que las cifras publicadas; no se midio ningun caso.
- GPU: no es necesaria; el autor no reporta medidas en GPU y los ficheros no se cargan con vLLM ni llama.cpp.
- Rendimiento medido: 0,22 s por segundo de audio en Apple M5 Max y 0,46 s por segundo en Intel i9-13900 (4 nucleos rapidos); primer sonido entre 0,15 y 0,52 s segun plataforma.
- Opciones de despliegue: solo `pi-speech`, el servidor de voz de pi-roam-voice. Transformers, `qwen-tts`, vLLM y llama.cpp no pueden leer los ficheros.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia del propio autor: este repositorio es la version de 4 bits del Qwen3-TTS-12Hz-1.7B-Base (el autor menciona una variante de 8 bits en su evaluacion de calidad) y su formato de pesos es propietario, por lo que no es intercambiable con herramientas TTS estandar.

## Limitaciones y advertencias

- Dependencia total de pi-speech: los pesos `model.qwen` y `clone.qwen` no son safetensors ni GGUF; ninguna otra herramienta puede cargarlos.
- Requiere AVX2 o chip Apple; el rendimiento en ARM no medido y en CPUs con AVX2 sin AVX-VNNI es desconocido y presumiblemente inferior.
- Solo variante Base: sin CustomVoice, sin VoiceDesign y sin instrucciones habladas; siempre hace falta una grabacion de referencia.
- Cobertura linguistica desigual: aleman fue el idioma mas probado; del resto de idiomas solo se probo una frase cada uno.
- Clonacion de voz: se necesita una grabacion de 5 a 30 segundos y los usuarios deben usar su propia voz o una con consentimiento explicito del propietario.
- Uso responsable: el modelo dice lo que se le da, tambien lo que es incorrecto; los usuarios deben informar a terceros de que habla una maquina.
- Cuantizacion no avalada: los ficheros fueron creados por badlogicgames; el equipo Qwen no los fabrico ni respalda.
- Licencia: Apache 2.0, la misma que el original; se incluyen LICENSE y NOTICE con copyright de Alibaba Cloud.
- Sin datos de benchmarks estandar ni de sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio: https://huggingface.co/badlogicgames/Qwen3-TTS-12Hz-1.7B-Base-CPU-Q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Proyecto pi-roam-voice: https://github.com/badlogic/pi-roam-voice
- Informe tecnico: https://arxiv.org/abs/2601.15621
