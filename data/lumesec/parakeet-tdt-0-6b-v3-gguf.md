# lumesec/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 (GGUF, Q8_0) es una version cuantizada y convertida a formato GGUF del modelo de reconocimiento automatico del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, desarrollado originalmente por NVIDIA. La conversion la ha realizado LumeSec Technologies GmbH para su uso en su aplicacion LumeSec Minutes, un producto de transcripcion de reuniones. El modelo resuelve la tarea de transcripcion de voz a texto multilingue, cubriendo 25 idiomas europeos segun la model card, e incluye aleman de forma explicita.

El modelo original emplea la arquitectura TDT (Token-and-Duration Transducer), una variante de los transductores recurrentes que predice conjuntamente tokens y duraciones, lo que permite un alineamiento mas eficiente y decodificacion no autoregresiva por tramos. Con 627.052.166 parametros, se situa en la gama de 0,6 mil millones, un tamano que permite inferencia en CPU y GPU de consumo, especialmente tras la cuantizacion a 8 bits en formato GGUF.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo ASR de NVIDIA en entornos locales o de borde mediante el ecosistema GGUF (llama.cpp y derivados), sin depender de infraestructura en la nube. La licencia CC BY 4.0 permite uso comercial con atribucion, lo que facilita su integracion en productos. No obstante, la informacion publica disponible sobre esta conversion concreta es escasa: no se detallan los idiomas exactos, los benchmarks ni los requisitos de hardware especificos de la version GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun el modelo base nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | 25 idiomas europeos, incluido aleman (segun model card; lista completa no disponible) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo base nvidia/parakeet-tdt-0.6b-v3 se basa en la arquitectura TDT (Token-and-Duration Transducer), una evolucion de los transductores recurrentes que predice simultaneamente el token de salida y su duracion. Esta formulacion permite saltar frames de audio durante la decodificacion, reduciendo el coste computacional frente a transductores clasicos y facilitando la decodificacion en streaming o por lotes. El modelo esta orientado a ASR multilingue para lenguas europeas.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado adicional. Tampoco se especifican innovaciones adicionales mas alla de la propia arquitectura TDT. La conversion a GGUF y la cuantizacion Q8_0 las ha realizado LumeSec; segun la model card, los pesos por lo demas no se han modificado respecto al modelo original.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) multilingue, con cobertura declarada de 25 idiomas europeos, incluido el aleman.
- Transcripcion de audio con alineamiento temporal implicito gracias a la prediccion de duraciones de la arquitectura TDT.
- Ejecucion en local o en dispositivo mediante el formato GGUF, sin necesidad de servicios en la nube.
- Integracion en aplicaciones de transcripcion de reuniones (caso de uso declarado por LumeSec Minutes).
- Verificacion de integridad de los ficheros mediante SHA-256 y fijado por revision, segun la model card.
- Soporte de tool calling / function calling: no disponible (es un modelo ASR, no un LLM de proposito general).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio generativo o modo thinking: no disponibles.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo esta disenado para convertir audio de reuniones en texto, que es precisamente el escenario de LumeSec Minutes; su tamano de 0,6 B y la cuantizacion Q8_0 permiten ejecutarlo en equipos de usuario final sin enviar audio a la nube.
- Subtitulado y generacion de transcripciones en 25 idiomas europeos: util para plataformas de contenido que necesiten cubrir varias lenguas con un unico modelo, reduciendo la complejidad de mantener varios modelos por idioma.
- Notas de voz y dictado en aplicaciones de productividad: al caber en entornos de borde, puede integrarse en apps de escritorio o moviles para dictado local con baja latencia y privacidad de datos.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para su posterior analisis de calidad o extraccion de temas, con la ventaja de que el modelo puede ejecutarse en infraestructura propia.
- Accesibilidad: generacion de subtitulos en tiempo real o diferidos para personas con discapacidad auditiva en entornos con requisitos de privacidad, al no requerir envio de audio a terceros.
- Investigacion en ASR: punto de partida ligero y cuantizado para experimentar con decodificacion TDT, comparar cuantizaciones o evaluar el rendimiento en idiomas europeos sin necesidad de GPU de gama alta.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos para indexacion y busqueda por texto, aprovechando que el modelo es pequeno y puede desplegarse en paralelo en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas de WER (word error rate) ni comparaciones con otros modelos, y no se dispone de los resultados del modelo base en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 0,7 GB, por lo que la cuantizacion Q8_0 requiere aproximadamente 0,7-1 GB de memoria, mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre deberia ser suficiente; no se dispone de datos especificos de rendimiento para A100, H100 o RTX 4090 en esta conversion.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU, dado el reducido tamano del modelo cuantizado.
- Opciones de despliegue: al ser GGUF, es compatible con runtimes del ecosistema llama.cpp; no se confirma soporte explicito en vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lumesec/parakeet-tdt-0.6b-v3-gguf | 627 M | no disponible | 25 idiomas europeos (segun model card) | CC BY 4.0 | GGUF (Q8_0) |
| nvidia/parakeet-tdt-0.6b-v3 | 627 M | no disponible | 25 idiomas europeos | CC BY 4.0 | safetensors (modelo original) |
| Whisper large-v3 (referencia) | ~1,55 B | 30 s de audio por ventana | ~99 idiomas | MIT | safetensors, GGUF, etc. |
| Whisper small (referencia) | ~244 M | 30 s de audio por ventana | ~99 idiomas | MIT | safetensors, GGUF, etc. |

La comparativa con Whisper se ofrece como referencia de categoria (ASR multilingue), pero no se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La informacion publica de esta conversion es muy limitada: no se detallan los 25 idiomas exactos, el contexto de audio maximo, ni los resultados de calidad.
- Solo se ofrece una cuantizacion (Q8_0); no hay variantes Q4, Q5 u otras que reduzcan aun mas el uso de memoria.
- Al ser un modelo ASR, no soporta generacion de texto libre, razonamiento, codigo ni tool calling; no debe evaluarse como un LLM.
- Riesgo de errores de transcripcion en audio con ruido, acentos no cubiertos o vocabulario tecnico; no se dispone de datos de WER para cuantificar este riesgo.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion a NVIDIA Corporation y al autor de la conversion (LumeSec); es necesario revisar los terminos de atribucion en produccion.
- La model card indica que los pesos no se han modificado salvo la conversion y cuantizacion, pero no se aportan hashes publicos ni procedimiento de verificacion reproducible fuera de la aplicacion LumeSec.
- No se especifican sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/lumesec/parakeet-tdt-0.6b-v3-gguf
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion LumeSec Minutes: https://lumesec.ai/minutes
