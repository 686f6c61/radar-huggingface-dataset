# Nanthasit/sakthai-tts-model

## Resumen

SakThai TTS es un empaquetado en GGUF (Q8_0, 141 MB) del modelo de síntesis de voz Kokoro-82M de hexgrad, publicado por el usuario Nanthasit dentro de su familia de modelos SakThai. El autor no ha entrenado el modelo: se limita a redistribuir los pesos originales en un formato pensado para inferencia en CPU, sin API en la nube y con ejecución totalmente local.

El modelo resuelve la generación de audio a partir de texto en 8 idiomas (inglés, japonés, chino mandarín, español, francés, hindi, italiano y portugués de Brasil) con 54 voces heredadas de Kokoro, en un tamaño (81,7 millones de parámetros) que cabe en un Raspberry Pi con 180 MB de RAM libre. Su relevancia radica en que permite integrar voz en aplicaciones de accesibilidad, asistentes sin pantalla o pipelines offline en hardware muy modesto.

Es importante señalar que la model card del autor aclara explícitamente que se trata de un reempaquetado: el ejemplo en Python descarga Kokoro original, no este archivo, y el modelo no está servido por la Inference API serverless de Hugging Face. Asimismo, el autor corrigió el 25 de diciembre de 2026 la lista de idiomas, retirando tailandés y coreano porque Kokoro no tiene voces para ellos (aunque los metadatos del Hub aún los listan).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS neuronal de hexgrad); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 81.731.256 (81,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | en, es, fr, hi, it, ja, pt (Brasil), zh (8 idiomas segun la model card; los metadatos del Hub listan ademas ko, de, pl, ru, ar, bn y th, pero el autor corrigio que tailandes y coreano no tienen voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); tamano del repo 0,1 GB, archivo kokoro-82m-q8_0.gguf de 141.322.336 bytes |
| Libreria / pipeline | kokoro / text-to-speech |
| Voces | 54 voces (segun la model card) |
| Frecuencia de muestreo del ejemplo | 24 kHz |
| Modelo base | hexgrad/Kokoro-82M |

## Arquitectura y entrenamiento

SakThai TTS no introduce entrenamiento nuevo: es Kokoro-82M de hexgrad, reempaquetado como un archivo GGUF cuantizado en Q8_0. La model card no describe los detalles internos de la arquitectura (tipo de red, mecanismo de sintesis, tokenizador fonetico) ni los datos de entrenamiento, el numero de tokens de audio, la composicion del dataset o si se empleo RLHF o DPO.

La innovacion atribuible a este repositorio es el formato de distribucion: la exportacion a GGUF permite inferencia en CPU con un fichero de 141 MB y requisitos minimos de 1 nucleo a 1,5 GHz con 180 MB de RAM libre. La model card menciona una rama hermana (Nanthasit/sakthai-tts) y describe este modelo como la "etapa de voz" del pipeline SakThai, pero no documenta ninguna modificacion de pesos respecto al modelo original.

## Capacidades

- Generacion de voz (text-to-speech) a partir de texto en 8 idiomas: ingles, japones, chino mandarin, espanol, frances, hindi, italiano y portugues de Brasil.
- Seleccion entre 54 voces heredadas de Kokoro, con control de idioma mediante codigo de idioma en la libreria kokoro.
- Inferencia completamente local en CPU, sin dependencia de API externa ni de conexion a red.
- Ejecucion en dispositivos de recursos limitados (Raspberry Pi, asistentes sin pantalla, dispositivos de accesibilidad).
- Empaquetado en GGUF Q8_0 para integracion en runtimes que soporten dicho formato.
- No dispone de capacidades de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Accesibilidad para personas con discapacidad visual: lectura en voz alta de notificaciones, mensajes o documentos en un dispositivo local (por ejemplo, un Raspberry Pi) sin enviar contenido a la nube, usando cualquiera de las 54 voces y 8 idiomas.
- Doblaje o narracion multilingue de contenido interno: generacion de pistas de audio en espanol, frances, italiano, portugues, etc. a partir de guiones, con coste cero de API y sin salida de datos de la organizacion.
- Asistentes sin pantalla (altavoces, electrodomesticos, terminales de kiosco): respuesta hablada a comandos locales con una huella de memoria inferior a 300 MB de RAM.
- Educacion y lectura de idiomas: sintesis de frases en ingles, japones, chino, hindi o portugues para ejercicios de comprension auditiva o aprendizaje de pronunciacion, ejecutable offline en aulas sin conectividad fiable.
- Prototipado de aplicaciones de voz: validacion rapida de ideas de interfaz hablada en portatiles o equipos modestos antes de invertir en un modelo TTS mayor o en un servicio en la nube.
- Sistemas de megafonia o avisos en entornos aislados: anuncios automaticos generados en el propio dispositivo (fabrica, granja, instalacion remota) sin internet ni suscripciones.
- Pipeline híbrido de SakThai: uso como etapa final de voz junto a otros modelos de la familia SakThai (por ejemplo, para convertir la salida de un modelo de texto en audio), siempre que el usuario implemente la orquestacion local.

## Benchmarks y rendimiento

La model card declara un unico resultado, obtenido de forma no verificada y referido al Kokoro-82M original en ingles, no a este archivo GGUF:

| Tarea | Metrica | Valor | Origen | Verificado |
|---|---|---|---|---|
| Speech Quality | MOS (ingles, Kokoro-82M original) | 3,87 | Paper de Kokoro-82M (declarado por el autor) | No |

No hay mediciones de velocidad, latencia ni calidad para el fichero kokoro-82m-q8_0.gguf en concreto; la model card indica explicitamente "not measured for this file". No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para inferencia en CPU. Memoria RAM minima: 180 MB libres; recomendado 300 MB libres.
- CPU: minimo 1 nucleo a 1,5 GHz; recomendado 2 o mas nucleos a 2,0 GHz o superior.
- Disco: 150 MB minimo; 300 MB recomendado (archivo GGUF de 141.322.336 bytes).
- GPU recomendadas: no aplica; cualquier GPU con al menos 1 GB de VRAM podria cargar el GGUF si el runtime ofrece soporte, pero no es el escenario previsto ni hay datos de rendimiento.
- Cabe en GPU consumer: si, aunque no es necesario; tambien cabe en Raspberry Pi (Linux con Raspberry Pi OS Bookworm) y en equipos con Linux, macOS o Windows.
- Opciones de despliegue: ejecucion local con runtime GGUF (la model card no detalla el runtime concreto para GGUF; si ofrece ejemplo de uso mediante la libreria `kokoro>=0.9.2` con `KPipeline`, que descarga el modelo original). No hay soporte de Inference API serverless de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Estado en el Hub |
|---|---|---|---|---|---|
| SakThai TTS (este modelo) | 81,7 M | 8 | GGUF Q8_0 (141 MB) | Apache 2.0 | Empaquetado por tercero; 3.365 descargas |
| hexgrad/Kokoro-82M | 81,7 M | 8 (mismo conjunto) | Pesos originales (no GGUF) | Apache 2.0 | Modelo original de referencia; sin cuantizacion GGUF oficial documentada en esta ficha |
| Nanthasit/sakthai-tts | no disponible | no disponible | no disponible | no disponible (rama hermana del autor) | Citado como sibling en la model card |

No se dispone en la informacion proporcionada de datos comparativos de otros modelos TTS (por ejemplo, sistemas de mayor tamano) sobre parametros, contexto, calidad o licencia, por lo que no se incluyen.

## Limitaciones y advertencias

- Es un reempaquetado, no un modelo entrenado por el autor: la model card declara explicitamente "This is Kokoro-82M by hexgrad, repackaged as a GGUF file. SakThai did not train it."
- El ejemplo de Python de la model card con `KPipeline` descarga Kokoro original, no este archivo GGUF; el usuario debe verificar el runtime GGUF concreto para cargar `kokoro-82m-q8_0.gguf`.
- No esta disponible en la Inference API serverless de Hugging Face; solo en el Space de demostracion (que usa la voz del navegador segun la propia model card) o en local.
- Los metadatos del Hub listan 15 idiomas (incluyendo tailandes y coreano), pero el autor aclaro que esos dos no tienen voz y que el conjunto real es de 8 idiomas. Los demas idiomas de los metadatos (de, pl, ru, ar, bn) no aparecen en la lista corregida.
- La unica metrica reportada (MOS 3,87) corresponde al modelo original en ingles y no esta verificada ni medida sobre este archivo.
- No hay datos de latencia, throughput ni calidad percibida para el GGUF Q8_0; en produccion con requisitos de tiempo real conviene medir antes.
- Es un modelo exclusivamente TTS: no admite entrada de texto generativa, razonamiento, tool calling ni control por prompt.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener la atribucion y los avisos correspondientes; los derechos sobre las voces concretas no se detallan en la informacion disponible.
- Riesgo de alucinacion no aplica a este tipo de modelo, pero si puede haber errores de pronunciacion, prosodia o lectura de texto fuera de los idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-tts-model
- Descarga directa del GGUF: https://huggingface.co/Nanthasit/sakthai-tts-model/resolve/main/kokoro-82m-q8_0.gguf
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Rama hermana (sibling): https://huggingface.co/Nanthasit/sakthai-tts
- Demo en Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-tts
- Leaderboard de la familia SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Perfil del autor en Hugging Face: https://huggingface.co/Nanthasit
- GitHub del autor: https://github.com/beer-sakthai
