# fluxcost/cohere-transcribe-2.0-nano-gguf

## Resumen

`fluxcost/cohere-transcribe-2.0-nano-gguf` es una conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, publicado por Cohere Labs y redistribuido por el usuario fluxcost. El repositorio contiene un unico archivo cuantizado en Q4_K_M (334.728.224 bytes, unos 319 MiB) para la aplicacion de dictado Fluxvoice, y es una copia sin modificaciones del archivo original de `handy-computer/cohere-transcribe-2.0-nano-gguf` en la revision `e964315c3683c5c767418452ccce0819f455ac11`.

El modelo resuelve transcripcion de voz a texto multilingue en 14 idiomas (entre ellos castellano, ingles, frances, aleman, chino, japones, coreano y arabe) con un tamano reducido: los metadatos del Hub registran 456.018.823 parametros en los pesos completos del modelo base. Su relevancia practica radica en que la cuantizacion Q4_K_M reduce el peso a menos de 350 MB, lo que permite ejecutar transcripcion local en portatiles y equipos sin GPU dedicada, sin depender de APIs en la nube.

Al tratarse de un repositorio de redistribucion, no incluye informacion propia sobre arquitectura interna, datos de entrenamiento ni evaluaciones; esta ficha se apoya en los datos verificables del Hub y de la model card, y marca como no disponibles aquellos campos sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: `CohereLabs/cohere-transcribe-2.0-nano`; tarea automatic-speech-recognition) |
| Parametros totales | 456.018.823 (pesos completos del modelo base, segun metadatos del Hub) |
| Parametros activos | No aplicable (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-nano-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. Los metadatos indican que es un modelo de automatic-speech-recognition con 456.018.823 parametros, publicado por Cohere Labs, y que este repositorio ofrece una conversion a GGUF en cuantizacion Q4_K_M generada por terceros (handy-computer) y redistribuida por fluxcost. No consta el tipo de encoder o decoder de audio, ni si emplea atencion estandar o alguna variante lineal.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. El unico dato reproducible es la integridad del archivo: `cohere-transcribe-2.0-nano-Q4_K_M.gguf`, con SHA-256 `96685bb54510d43e6cd7c729d02931a232466721cc4de3cec5d5d4f3438bcf81`, y licencia Apache-2.0 con archivos LICENSE y NOTICE incluidos.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 14 idiomas: ingles, frances, aleman, italiano, castellano, portugues, griego, neerlandes, polaco, chino, japones, coreano, vietnamita y arabe.
- Orientado a dictado de voz: el autor declara que el archivo se proporciona para la aplicacion de dictado Fluxvoice.
- Ejecucion local mediante runtime compatible con GGUF (el modelo esta pensado para inferencia en CPU/GPU de consumo).
- No consta soporte de traduccion automatica, diarizacion de hablantes, marcas de tiempo, tool calling ni capacidades multimodales distintas del audio.

## Casos de uso

- Dictado de voz en aplicaciones de escritorio: el modelo encaja en utilidades como Fluxvoice, donde se carga un GGUF de menos de 350 MB y se transcribe audio del microfono en tiempo real o por lotes sin enviar datos a la nube.
- Transcripcion de reuniones internas: al ser multilingue y ejectarse en local, permite transcribir grabaciones de equipos con mezcla de idiomas (por ejemplo, castellano e ingles) sin exponer contenido confidencial a terceros.
- Subtitulado de contenido audiovisual en pequenos flujos: integrado en un pipeline que extrae audio con ffmpeg y pasa segmentos al modelo, genera transcripciones para videos en qualquiera de los 14 idiomas soportados.
- Atencion al cliente con notas por voz: aplicaciones de call center o soporte que reciben audios de clientes pueden transcribirlos en castellano para clasificar incidencias en un CRM, con latencia bajo control al ser un modelo de ~456 M de parametros.
- Prototipado de asistentes de voz para desarrolladores: con un GGUF Q4_K_M se puede montar una demo de dictado en portatil sin GPU, conectando la salida del modelo a un LLM local.
- Investigacion academica en ASR: sirve como linea base cuantizada para comparar precision de transcripcion y coste computacional frente a modelos mas grandes, con una licencia permisiva Apache-2.0.
- Accesibilidad y captura de notas para personas con movilidad reducida: la combinacion de tamano reducido y soporte multilingue permite distribuir la transcripcion dentro de herramientas de escritorio sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 334.728.224 bytes (unos 319 MiB); con overhead de runtime y buffers de audio, la inferencia completa deberia caber en menos de 1 GB de RAM o VRAM.
- GPU recomendadas: al ser un modelo de ~456 M de parametros en Q4_K_M, cualquier GPU con al menos 1-2 GB libres es suficiente; modelos como RTX 3050, RTX 4060 o superiores lo cargan sin problema, y tambien funciona en CPU.
- GPU de gama alta (A100, H100): no aportan ventaja practica al tamano del modelo; no se publicado latencias especificas.
- Despliegue: al estar en formato GGUF, los runtimes naturales son llama.cpp y Ollama; no consta soporte directo en vLLM ni TGI para este archivo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| fluxcost/cohere-transcribe-2.0-nano-gguf | 456.018.823 | No disponible | Apache-2.0 | GGUF (Q4_K_M) | 14 |
| handy-computer/cohere-transcribe-2.0-nano-gguf | 456.018.823 | No disponible | Apache-2.0 | GGUF | 14 |
| CohereLabs/cohere-transcribe-2.0-nano | 456.018.823 | No disponible | Apache-2.0 | No disponible | 14 |

Los datos disponibles solo permiten comparar variantes del mismo modelo base; no se dispone de informacion sobre alternativas de otros autores para establecer una comparativa tecnica rigurosa.

## Limitaciones y advertencias

- Repositorio de redistribucion: no es el original de Cohere Labs, sino una copia sin modificar de un archivo GGUF de un tercero (handy-computer); para cambios, soporte o versiones nuevas conviene acudir al modelo base o al repo de handy-computer.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion, siempre que se conserven LICENSE y NOTICE y se acredite la procedencia.
- Solo se publica cuantizacion Q4_K_M: la precision de transcripcion puede ser inferior a la del modelo full precision; no hay comparativa de calidad entre cuantizaciones.
- Sin informacion sobre calidad de transcripcion, WER ni benchmarks; no se puede garantizar el rendimiento en produccion sin evaluacion previa.
- Riesgo de alucinacion tipico de modelos ASR: posibles transcripciones incorrectas en audio con ruido, acentos marcados o idiomas poco representados (vietnamita, griego o polaco).
- Los idiomas se declaran en los metadatos, pero no hay verificacion publica de cobertura o exactitud por idioma.
- No consta soporte de marcas de tiempo, diarizacion ni deteccion automatica de idioma.
- No se especifica longitud maxima de audio por segmento ni contexto; habra que trocear audios largos en la aplicacion cliente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fluxcost/cohere-transcribe-2.0-nano-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion GGUF de handy-computer (revision `e964315c3683c5c767418452ccce0819f455ac11`): https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Aplicacion mencionada por el autor (Fluxvoice): no disponible
