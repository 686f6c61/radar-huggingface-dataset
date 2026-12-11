# edbrdi/kroko-fr-q24

## Resumen

`edbrdi/kroko-fr-q24` es una copia sin modificaciones del fichero `kroko-fr-q24-v1.bin` publicado originalmente en el repositorio `BoumedineBillal/esp32-pie-asr-kroko-fr`, que a su vez deriva de `Banafo/Kroko-ASR`. Se trata, por tanto, de un modelo de reconocimiento automatico del habla (ASR) especializado en frances, empaquetado en formato binario cuantizado (sufijo `q24`) y orientado a su despliegue en microcontroladores de la familia ESP32, segun se deduce del nombre del repositorio de origen.

El modelo no introduce ninguna innovacion propia: es un espejo de un artefacto ya existente, publicado con licencia CC-BY-SA 4.0 y con un tamano de repositorio practicamente nulo (0.0 GB reportados), lo que sugiere que los pesos no estan alojados en el repositorio o que el fichero es de muy reducidas dimensiones. Su relevancia es limitada y circunstancial: sirve como punto de descarga alternativo para quien necesite el binario cuantizado concreto, pero no aporta documentacion tecnica adicional sobre arquitectura, datos de entrenamiento o rendimiento.

La informacion disponible es extremadamente escasa: la model card se limita a declarar que es una copia inalterada y a citar la cadena de modelos base. No se publican parametros, contexto, vocabulario ni resultados de evaluacion, por lo que la mayor parte de las especificaciones de esta ficha deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR derivado de Banafo/Kroko-ASR; arquitectura concreta no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | binario cuantizado `q24` (`kroko-fr-q24-v1.bin`); esquema exacto no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | binario propietario `.bin` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La unica referencia es la cadena de derivacion: `Banafo/Kroko-ASR` como modelo original, `BoumedineBillal/esp32-pie-asr-kroko-fr` como ajuste o empaquetado intermedio, y `edbrdi/kroko-fr-q24` como copia final del binario `kroko-fr-q24-v1.bin`. El nombre del repositorio intermedio sugiere un proceso de adaptacion para ESP32 (posiblemente cuantizacion agresiva y conversion a un runtime embebido), pero no se documenta ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo ajuste fino supervisado o tecnicas de alineacion.

Tampoco se detalla ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, destilacion, etc.). Cualquier afirmacion al respecto seria especulativa y, por tanto, se omite.

## Capacidades

- Reconocimiento automatico del habla en frances (pipeline `automatic-speech-recognition` declarado en Hugging Face).
- Transcripcion de audio a texto, presumiblemente optimizada para ejecucion en dispositivos con recursos muy limitados (ESP32).
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Multilingue: no; el modelo declara unicamente frances.
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles.

## Casos de uso

- Transcripcion de voz en dispositivos embebidos: el binario cuantizado `q24` esta pensado para ejecutarse en microcontroladores ESP32, lo que permitiria dotar de dictado por voz a dispositivos de bajo consumo sin conexion a la nube.
- Domotica por voz en frances: integracion en asistentes locales para comandos de voz en hogares francoparlantes, aprovechando la naturaleza ligera del artefacto.
- Interfaces de accesibilidad de bajo coste: prototipos de subtitulado o control por voz para personas con movilidad reducida en hardware economico.
- Investigacion en ASR embebido: uso como referencia cuantizada para comparar tasas de error frente al modelo original `Banafo/Kroko-ASR` en tareas de transcripcion en el borde.
- Pruebas de integracion en pipelines de audio: validacion del formato `.bin` y del runtime asociado antes de desplegar en produccion dispositivos con ESP32.
- Educacion y prototipado: base para talleres o proyectos academicos sobre reconocimiento de voz en microcontroladores, dado su reducido tamano y licencia permisiva con atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta orientado a ejecucion en microcontroladores (ESP32), no en GPU.
- GPU recomendadas: no aplica para el caso de uso previsto; no se documenta soporte para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no documentada.
- Opciones de despliegue: runtime especifico del binario `.bin` no documentado; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `edbrdi/kroko-fr-q24` | no disponible | no disponible | fr | CC-BY-SA 4.0 | `.bin` cuantizado q24 | Hugging Face (8 descargas) |
| `BoumedineBillal/esp32-pie-asr-kroko-fr` (modelo base directo) | no disponible | no disponible | fr | no disponible en la informacion | no disponible | Hugging Face |
| `Banafo/Kroko-ASR` (modelo original) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones tecnicas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la cadena de derivacion y a la licencia.

## Limitaciones y advertencias

- Informacion tecnica practicamente inexistente: no hay model card detallada, ni parametros, ni resultados de evaluacion, lo que impide validar su calidad antes de usarlo.
- Es una copia sin modificaciones de otro repositorio; no hay garantia de mantenimiento, soporte ni actualizaciones por parte del autor.
- Riesgo de alucinacion en la transcripcion: sin datos de WER (word error rate) publicados, no se puede estimar la fidelidad de las transcripciones.
- Cobertura limitada a frances; no se declara soporte de otros idiomas.
- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Formato de pesos no estandar (`.bin` propietario): requiere el runtime adecuado; no es directamente cargable en frameworks habituales como transformers, vLLM o llama.cpp.
- Repositorio con 0.0 GB reportados y solo 8 descargas: posible ausencia del fichero de pesos o de documentacion de uso; conviene verificar la integridad antes de integrarlo.
- Sin informacion sobre sesgos: no se documenta la composicion del dataset de entrenamiento ni posibles sesgos de acento, genero o edad en el reconocimiento de voz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/edbrdi/kroko-fr-q24
- Modelo base directo: https://huggingface.co/BoumedineBillal/esp32-pie-asr-kroko-fr
- Modelo original: https://huggingface.co/Banafo/Kroko-ASR
