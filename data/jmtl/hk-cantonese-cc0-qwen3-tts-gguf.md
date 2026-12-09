# jmtl/hk-cantonese-cc0-qwen3-tts-GGUF

## Resumen

hk-cantonese-cc0-qwen3-tts-GGUF es la distribucion en formato GGUF del modelo de sintesis de voz hk-cantonese-cc0, una voz femenina de cantonés de Hong Kong construida sobre Qwen3-TTS en su variante de 12 Hz y 1.700 millones de parametros. Lo desarrolla el usuario independiente jmtl y se publica bajo licencia Apache 2.0. El modelo base es un adaptador sobre el tokenizer de Qwen3-TTS-12Hz, y esta version GGUF permite ejecutar la inferencia sin Python ni PyTorch mediante el runtime qwen3-tts.cpp.

El problema que resuelve es concreto: no existen muchas voces TTS abiertas de calidad para cantonés de Hong Kong, un idioma con poca representacion en los corpus de sintesis. Este modelo ofrece una unica voz donante, reproducible a partir de una receta publica, y con artefactos ligeros (1,3 GB en q4_0 y 2,0 GB en q8_0 para el talker) que caben en equipos modestos.

La version actual es la v0.0.5 (25 de octubre de 2026), que anade datos de entrenamiento nuevos, limpieza, entrenamiento reproducible y segmentacion de hasta 45 caracteres por fragmento. El hablante se renombra a `hk_voice_343`. Ademas, existe un paquete complementario de presets de emocion que permite modular la prosodia (ira, miedo, tristeza) mediante steering por capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS 12 Hz (talker + tokenizer de audio), adaptador sobre el tokenizer base |
| Parametros totales | 1.916.676.352 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; segmentacion de texto de hasta 45 caracteres por fragmento |
| Tipos de cuantizacion | q8_0 (talker 2,0 GB; tokenizer 278 MB) y q4_0 (talker 1,3 GB) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien tflite y ggml segun tags) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-TTS en su variante de 12 Hz, que separa un componente "talker" (el modelo generador de tokens de audio) de un tokenizer de audio de 12 Hz. Sobre el tokenizer base Qwen/Qwen3-TTS-Tokenizer-12Hz se entrena un adaptador especifico para una voz femenina de Hong Kong. La cuantizacion a GGUF se publica en dos niveles (q8_0 y q4_0) para el talker, mas un tokenizer cuantizado en q8_0.

El entrenamiento se documenta en una receta publica (repositorio qwen3-tts-cantonese-recipe, tag v0.0.5) que reproduce el md5 del fichero a partir de los mismos clips de entrada. La v0.0.5 incorpora datos nuevos y limpieza respecto a la v0.0.1, entrenamiento reproducible y fragmentos de hasta 45 caracteres. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion practica mas destacable es la ejecucion sin Python ni PyTorch mediante qwen3-tts.cpp, y el soporte opcional de steering por capas para control emocional.

## Capacidades

- Sintesis de voz (text-to-speech) en cantonés de Hong Kong con voz femenina unica (`hk_voice_343`).
- Lectura de texto chino y cantonés escrito, con resolucion de lecturas vernaculas frente a literarias (por ejemplo, 爭 como zaang1 en uso coloquial).
- Segmentacion automatica de parrafos largos en fragmentos de hasta 45 caracteres para mantener coherencia.
- Control emocional opcional mediante presets de steering (ira, miedo, tristeza) en el runtime ggtts, con escala y capas configurables (por ejemplo, `--steer-scale 0.1875 --steer-layers 21,22,23,24,25`).
- Generacion determinista con semilla fija, lo que permite reproducir muestras.
- Ejecucion en C++ sin dependencias de Python ni PyTorch.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Audiolibros y narracion en cantonés: el modelo lee prosa sostenida dividiendo el texto en fragmentos de 45 caracteres, lo que permite generar capitulos completos con una voz consistente y reproducible mediante semilla fija.
- Accesibilidad para lectores de pantalla en Hong Kong: integracion en aplicaciones de lectura que necesiten una voz cantonesa nativa con artefactos ligeros (1,3 GB en q4_0) ejecutables en local.
- Contenido para redes y video: generacion de locuciones para videos cortos en cantonés, con la posibilidad de aplicar presets de emocion para ajustar el tono segun el guion.
- Sistemas de anuncios y avisos automatizados: sintesis de mensajes dinamicos en transporte, comercio o administracion publica de Hong Kong, donde la latencia y el coste de despliegue en CPU son criticos.
- Prototipado de asistentes conversacionales en cantonés: uso del modelo como modulo TTS dentro de un pipeline mayor, al poder ejecutarse sin pila Python y desplegarse en contenedores ligeros.
- Investigacion en TTS de bajos recursos: la receta publica y el entrenamiento reproducible permiten replicar el modelo y experimentar con nuevas voces o datos, sirviendo como linea base para el cantonés.
- Preservacion linguistica y docencia: generacion de material audio con lectura vernacula correcta, util para ensenanza de pronunciacion y para documentar variantes locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, WER, MCD) en la informacion disponible. La model card aporta una evaluacion cualitativa: en prueba ciega con un oyente nativo, la v0.0.5 fue preferida frente a la v0.0.1 en 15 parrafos frente a 8, y su rango de sonoridad es 1,4 dB mas estrecho. Tambien se indica que supera todas las pruebas de release.

## Requisitos de hardware

- VRAM estimada: el talker en q4_0 ocupa 1,3 GB y en q8_0 2,0 GB; el tokenizer q8_0 anade 278 MB. En total, menos de 2,5 GB en q8_0.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Tambien es viable en CPU gracias al runtime en C++.
- GPU recomendadas para produccion: RTX 4090 o A100/H100 si se necesita throughput alto por lotes; para uso individual basta una GPU de gama media.
- Opciones de despliegue: qwen3-tts.cpp (runtime principal, sin Python), y ggtts para el steering emocional. Otros runtimes GGUF no aplican los presets de emocion segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. La segmentacion en fragmentos de 45 caracteres sugiere un procesamiento por bloques que favorece la generacion en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hk-cantonese-cc0-qwen3-tts-GGUF (este) | 1,7B | no disponible | yue, zh | Apache 2.0 | GGUF |
| Qwen3-TTS Cantonese (jmtl/hk-cantonese-cc0-qwen3-tts) | 1,7B | no disponible | yue, zh | Apache 2.0 | adaptador (safetensors) |
| Kitten-TTS 2 Cantonese QAT (jmtl) | no disponible | no disponible | yue, zh | no disponible | safetensors y GGUF |
| Qwen/Qwen3-TTS-Tokenizer-12Hz (base) | no disponible | no disponible | zh, multilingue | no disponible | safetensors |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de otros TTS abiertos de cantonés en la informacion proporcionada.

## Limitaciones y advertencias

- Voz unica: solo existe un hablante donante (`hk_voice_343`); no hay clonacion ni seleccion de voz.
- Cobertura limitada a yue y zh; el rendimiento en otros idiomas no esta documentado.
- Riesgo de errores de pronunciacion en caracteres con lecturas vernaculas frente a literarias; la propia model card marca caracteres leidos incorrectamente en las muestras.
- Los presets de emocion solo funcionan con el runtime ggtts; otros runtimes GGUF no los aplican.
- No se documentan sesgos sociales especificos, pero al derivar de un corpus limitado puede reflejar sesgos de la voz donante y del texto de entrenamiento.
- Riesgo de alucinacion acustica: el modelo puede generar prosodia o lecturas no presentes en el texto de entrada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-TTS-Tokenizer-12Hz, cuya licencia no se detalla en la informacion disponible.
- La version v0.0.1 sigue disponible con el tag correspondiente; las comparaciones de calidad deben hacerse contra la version correcta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo principal (adaptador): https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Presets de emocion: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-emotion-steering
- Kitten-TTS 2 Cantonese QAT: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat
- Kitten-TTS 2 Cantonese QAT GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-kitten-tts-2-qat-GGUF
- Runtime qwen3-tts.cpp: https://github.com/Danmoreng/qwen3-tts.cpp
- Receta de entrenamiento: https://github.com/dandelion-love/qwen3-tts-cantonese-recipe
- Runtime ggtts: https://github.com/dandelion-love/ggtts
- Modelo base tokenizer: https://huggingface.co/Qwen/Qwen3-TTS-Tokenizer-12Hz
- Paper de referencia: https://arxiv.org/abs/2601.15621
- ToJyutping (romanizacion): https://pypi.org/project/ToJyutping/
