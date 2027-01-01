# kousai12/dicto-model

## Resumen

`kousai12/dicto-model` es una copia sin modificar de `cohere-transcribe-2.0-nano-Q4_K_M.gguf`, un modelo de reconocimiento automatico del habla (ASR) en formato GGUF destinado a la aplicacion de dictado sin conexion Dicto para Linux. No es un modelo nuevo ni un ajuste fino: el autor del repositorio lo publica unicamente para garantizar que el instalador de Dicto descargue siempre un binario identico y verificable (SHA-256 documentado en la model card).

El modelo subyacente es Cohere Transcribe 2.0 nano, desarrollado por Cohere Labs, con 456 millones de parametros en pesos completos y una cuantizacion Q4_K_M que reduce el repositorio a unos 0,3 GB. Soporta 14 idiomas (ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe) y se ejecuta mediante transcribe.cpp, una libreria centrada en inferencia de modelos de voz en CPU y GPU de consumo.

Su relevancia practica es limitada pero clara: sirve como ejemplo de distribucion reproducible de un modelo ASR cuantizado para aplicaciones de escritorio offline, y como punto de partida para desarrolladores que quieran integrar transcripcion multilingue local sin depender de APIs en la nube. La licencia Apache 2.0 heredada del modelo original permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: CohereLabs/cohere-transcribe-2.0-nano) |
| Parametros totales | 456.018.823 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, la unica variante publicada en este repositorio) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de encoder/decoder, mecanismo de atencion ni datos de entrenamiento). Lo que si consta es que el modelo procede de CohereLabs/cohere-transcribe-2.0-nano, que se distribuye en este repositorio como una conversion a GGUF realizada por handy-computer para transcribe.cpp y cuantizada a Q4_K_M.

El repositorio no describe procesos de RLHF, DPO, numero de tokens de entrenamiento ni composicion del dataset. La unica transformacion aplicada respecto al modelo original es la conversion a GGUF y la cuantizacion Q4_K_M, sin cambios en los pesos mas alla de esa compresion. El fichero publicado es bit a bit identico al de handy-computer, verificable mediante el SHA-256 indicado en la model card.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Transcripcion local y sin conexion mediante la libreria transcribe.cpp, orientada a dictado en tiempo real.
- Ejecucion en CPU y en GPU de consumo gracias al formato GGUF cuantizado Q4_K_M.
- Integracion como componente de una aplicacion de escritorio (Dicto para Linux), con descarga automatica durante la instalacion.
- No se dispone de informacion sobre soporte de tool calling, capacidades de agente, modo de razonamiento, vision, audio bidireccional ni voz sintetizada.

## Casos de uso

- Dictado offline en Linux: la aplicacion Dicto descarga este fichero al instalarse y transcribe la voz del usuario en local, sin enviar audio a servicios externos, lo que resulta adecuado en entornos con requisitos de privacidad o sin conectividad.
- Subtitulado y transcripcion de reuniones en multiples idiomas: al cubrir 14 idiomas, permite generar transcripciones de grabaciones en ingles, espanol, aleman, chino, etc., en una maquina de escritorio.
- Prototipado de aplicaciones de voz en CPU: los desarrolladores pueden usar transcribe.cpp para integrar ASR en un programa C/C++ sin depender de PyTorch ni de GPUs dedicadas, gracias al tamano reducido del GGUF Q4_K_M.
- Sistemas de notas por voz para trabajo de campo: en entornos sin red (inspecciones, investigacion de campo, sanidad rural) se puede transcribir dictado en local con un portatil convencional.
- Accesibilidad: asistencia para transcripcion de voz a texto en herramientas de escritorio para usuarios con dificultades motoras, con procesamiento local que evita la dependencia de la nube.
- Pipelines de analisis documental con audio: preprocesar audios a texto antes de aplicar busqueda o indexacion, aprovechando el soporte multilingue para corpus mixtos.
- Base para despliegues de ASR ligero en dispositivos con poca memoria: un fichero de ~0,3 GB en Q4_K_M facilita empaquetarlo en instaladores y contenedores pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible la cifra oficial. Por el tamano del fichero (~0,3 GB en Q4_K_M) y los 456M de parametros, la inferencia deberia caber en menos de 1 GB de memoria, aunque no se confirma en la model card.
- GPU recomendadas: no disponibles. La libreria transcribe.cpp esta orientada a ejecucion en CPU y en GPUs de consumo, sin que se citen modelos concretos.
- GPU de consumo: por el tamano del fichero es plausible que quepa en GPUs de gama baja, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transcribe.cpp (libreria nativa para la que se genero el GGUF) y, como aplicacion, Dicto en Linux. No se menciona soporte oficial de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es multimodal (audio) y no de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kousai12/dicto-model | 456M | GGUF Q4_K_M | 14 | Apache 2.0 | Copia del cuantizado para Dicto |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | No disponible | Apache 2.0 | Modelo original (base) |
| handy-computer/cohere-transcribe-2.0-nano-gguf | No disponible | GGUF | No disponible | Apache 2.0 | Conversion origen de este fichero |

No se dispone de informacion sobre alternativas comparables de otros desarrolladores en el material proporcionado.

## Limitaciones y advertencias

- Este repositorio no introduce mejoras: es una copia del cuantizado Q4_K_M de handy-computer, por lo que hereda cualquier limitacion del modelo original y de su cuantizacion (posible perdida de precision respecto al modelo full precision).
- Al estar cuantizado a Q4_K_M, la calidad de transcripcion puede empeorar en audio ruidoso, acentos marcados o idiomas con menor presencia en el entrenamiento.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez en la informacion disponible.
- No se especifica la longitud maxima de audio ni la ventana de contexto; el modelo podria requerir fragmentacion de audios largos en la aplicacion cliente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el LICENSE incluido y los terminos del modelo base de Cohere Labs.
- Dicto no esta afiliado a Cohere Labs ni a handy-computer, segun indica la propia model card, lo que implica que no hay soporte oficial conjunto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado practicamente al mismo tiempo que la ficha, por lo que su uso en produccion es aun muy limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kousai12/dicto-model
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion GGUF de referencia: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Libreria transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
