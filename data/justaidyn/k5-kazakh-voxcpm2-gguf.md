# JustAidyn/k5-kazakh-voxcpm2-GGUF

## Resumen

k5-kazakh-voxcpm2-GGUF es una conversion a formato GGUF del modelo de sintesis de voz alibiserikbay/k5-kazakh-voxcpm2, un ajuste fino en kazajo de VoxCPM2 (desarrollado originalmente por OpenBMB). La ficha la publica el usuario JustAidyn en Hugging Face y su proposito es permitir la ejecucion del modelo de text-to-speech mediante llama.cpp, en concreto a traves del servidor llama-server y su endpoint /tts.

La conversion no reentrena los pesos: el modelo de lenguaje se cuantiza a Q8_0 mientras que el resto de componentes se mantiene en BF16. Se distribuye en dos ficheros GGUF, uno con los pesos cuantizados (1,57 GB) y otro con el proyector multimodales en BF16 (2,01 GB). El modelo trabaja con audio muestreado a 24 kHz y soporta los idiomas kazajo (kk) y ruso (ru), con licencia Apache-2.0.

Su relevancia radica en que facilita el despliegue local de un TTS en kazajo sobre infraestructura de llama.cpp, sin necesidad de GPU de gran tamano ni de un framework de inferencia especifico de TTS. Al ser publicado el mismo dia de esta ficha (28 de diciembre de 2026) y contar con 0 descargas y 0 likes, debe considerarse un artefacto recien subido y poco probado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (modelo de text-to-speech con modelo de lenguaje interno y proyector multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la linea de comandos de ejemplo usa -c 2048) |
| Tipos de cuantizacion | Q8_0 para el modelo de lenguaje; BF16 para el resto (fichero mmproj) |
| Idiomas soportados | kazajo (kk), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: k5-kazakh-voxcpm2-Q8_0.gguf y mmproj-k5-kazakh-voxcpm2-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, sin reentrenamiento, del ajuste fino alibiserikbay/k5-kazakh-voxcpm2 (revision 7c9660ad13c211388c8b20dd28601e2b1e714004). Ese ajuste fino parte de VoxCPM2 de OpenBMB (Apache-2.0) y se entreno con el corpus ISSAI KazakhTTS2 de la Nazarbayev University, distribuido bajo CC BY 4.0 (Mussakhojayeva et al., KazakhTTS2, LREC 2022). En la conversion, el modelo de lenguaje se cuantiza a Q8_0 y el resto de los modulos se mantiene en BF16.

El audio de entrenamiento estaba muestreado a 24 kHz. La informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones especificas de arquitectura de VoxCPM2 mas alla de su naturaleza de modelo de sintesis de voz con proyector multimodal.

La conversion se probo con la build b13729 de llama.cpp, usando llama-server y el endpoint /tts. El comando de referencia es:

```
llama-server -m k5-kazakh-voxcpm2-Q8_0.gguf -mm mmproj-k5-kazakh-voxcpm2-BF16.gguf -ngl 99 -np 1 -c 2048
```

## Capacidades

- Sintesis de voz (text-to-speech) en kazajo y ruso con salida de audio a 24 kHz.
- Conversion de texto a audio mediante el endpoint /tts de llama-server.
- Clonacion de voz, segun se desprende del aviso de la model card de clonar solo voces de personas que hayan dado su consentimiento.
- Ejecucion mediante llama.cpp, lo que permite integracion en infraestructura de inferencia basada en GGUF.
- No se documentan en la informacion disponible capacidades adicionales como tool calling, razonamiento multi-paso, vision o modos de audio distintos del TTS.

## Casos de uso

- Audiolibros y locucion en kazajo: el modelo genera voz a partir de texto en kazajo, util para convertir libros o articulos en audio con una voz consistente.
- Asistentes de voz locales en kazajo: al ejecutarse sobre llama.cpp con un endpoint /tts, puede integrarse en un asistente o servicio de atencion al cliente que necesite sintesis en kazajo o ruso sin depender de la nube.
- Lectura de contenidos en aplicaciones moviles o de escritorio: la distribucion en GGUF con llama.cpp facilita incluir un motor TTS en productos que ya usan llama.cpp como backend.
- Generacion de audio para contenidos educativos y medios: sintesis de narraciones para cursos, podcasts o materiales de formacion en kazajo.
- Prototipado de voces personalizadas: con la capacidad de clonacion de voz, se pueden crear prototipos de locutores a partir de muestras de personas que hayan dado su consentimiento.
- Integracion en pipelines de produccion de audio: el endpoint /tts permite automatizar la generacion de locuciones a partir de guiones de texto en un flujo de trabajo programatico.
- Investigacion sobre TTS de bajo recurso: el modelo permite estudiar la sintesis de voz en kazajo y comparar la calidad del ajuste fino frente a otras aproximaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos cuantizados ocupa 1,57 GB y el proyector multimodal en BF16 ocupa 2,01 GB, de modo que el conjunto de ficheros suma unos 3,58 GB; la VRAM necesaria sera del orden de esta cifra mas la sobrecarga de ejecucion, aunque no se proporciona una estimacion oficial de VRAM.
- GPU recomendadas: no disponible. El comando de prueba emplea -ngl 99, lo que indica descarga de todas las capas en GPU, pero la informacion no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no se confirma ni se descarta; por tamano de ficheros es plausible en GPU de consumo modernas, pero la informacion disponible no lo verifica.
- Opciones de despliegue: llama.cpp (llama-server, endpoint /tts), build b13729 probada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| k5-kazakh-voxcpm2-GGUF (este) | no disponible | no disponible | kk, ru | Apache-2.0 | GGUF (Q8_0 + BF16) |
| alibiserikbay/k5-kazakh-voxcpm2 | no disponible | no disponible | kk, ru | Apache-2.0 | no disponible (modelo base) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

La informacion disponible no permite comparar cifras de rendimiento con otros modelos. No se dispone de benchmarks publicados para esta conversion.

## Limitaciones y advertencias

- El audio de entrenamiento es de 24 kHz y, por encima de 12 kHz, el modelo puede anadir un zumbido tenue; la model card recomienda aplicar un filtro paso bajo en torno a 11,5 kHz a la salida.
- Se trata de una cuantizacion (Q8_0) del modelo de lenguaje y no de un reentrenamiento: la calidad puede diferir del modelo original en BF16.
- El modelo solo cubre kazajo y ruso; no se documenta soporte para otros idiomas.
- Riesgo de alucinacion o artefactos en el audio: no se documenta explicitamente, pero aplica cualquier advertencia generica de los modelos TTS; no hay benchmarks que permitan cuantificarlo.
- En caso de usar clonacion de voz, la model card requiere clonar unicamente voces de personas que hayan dado su consentimiento.
- Licencia Apache-2.0, con atribucion a alibiserikbay (ajuste fino k5), OpenBMB (VoxCPM2 como modelo base) y al corpus ISSAI KazakhTTS2 de la Nazarbayev University (CC BY 4.0).
- Artefacto recien publicado (0 descargas, 0 likes en la informacion disponible): no hay validacion comunitaria del comportamiento en produccion.
- No se dispone de datos sobre parametros, longitud de contexto real, latencia ni requisitos de VRAM verificados.

## Enlaces

- Hugging Face: https://huggingface.co/JustAidyn/k5-kazakh-voxcpm2-GGUF
- Modelo base: https://huggingface.co/alibiserikbay/k5-kazakh-voxcpm2
- Referencia al ajuste fino kazajo por alibiserikbay y el proyecto k5 (mencion en la model card).
- Corpus KazakhTTS2 (ISSAI, Nazarbayev University, CC BY 4.0): Mussakhojayeva et al., KazakhTTS2, LREC 2022 (sin enlace directo en la informacion disponible).
- VoxCPM2 de OpenBMB (modelo original, Apache-2.0): mencionado en la model card, sin enlace directo en la informacion disponible.
