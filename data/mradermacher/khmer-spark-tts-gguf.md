# mradermacher/Khmer-Spark-TTS-GGUF

## Resumen

Khmer-Spark-TTS-GGUF es la version cuantizada en formato GGUF del modelo SingSing55/Khmer-Spark-TTS, un sistema de sintesis de voz (text-to-speech) especializado en jemer (khmer, codigo de idioma `km`). El modelo original lo desarrolla SingSing55 y esta construido sobre la arquitectura Spark-TTS con tokenizador de audio BiCodec, segun las etiquetas de la model card. La cuantizacion la realiza mradermacher, un autor conocido por publicar versiones GGUF de modelos populares para su uso con llama.cpp y entornos de inferencia local.

El modelo cuenta con aproximadamente 506,6 millones de parametros y esta entrenado o ajustado con el dataset `djsamseng/openslr-khmer-tts-asr`, orientado a voz en jemer. Su relevancia radica en que cubre una lengua con muy poca representacion en el ecosistema TTS open source: el jemer es el idioma oficial de Camboya, con mas de 16 millones de hablantes, y apenas existen modelos de voz abiertos de calidad para este idioma. La disponibilidad de cuantizaciones GGUF desde 0,5 GB facilita su despliegue en hardware modesto, incluso en CPU.

La licencia es CC-BY-NC-SA-4.0, lo que restringe el uso comercial y exige atribucion y compartir igual. La model card no documenta detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spark-TTS con tokenizador de audio BiCodec (segun etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 506.634.112 (~506,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS y f16 |
| Idiomas soportados | jemer (km); no se documentan otros idiomas |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (modelo base en transformers) |

## Arquitectura y entrenamiento

La model card identifica el modelo como una implementacion de Spark-TTS con BiCodec, un esquema de tokenizacion de audio que separa la informacion semantica y acustica de la voz. Sin embargo, la informacion proporcionada no detalla la arquitectura interna completa (capas, dimensiones, mecanismo de atencion ni el componente vocoder), por lo que no es posible describirla con mayor precision. El modelo base es `SingSing55/Khmer-Spark-TTS`, del que esta ficha solo cubre la version cuantizada.

Respecto al entrenamiento, la unica referencia disponible es el dataset `djsamseng/openslr-khmer-tts-asr`, asociado a OpenSLR y orientado a TTS y reconocimiento automatico de voz en jemer. No se documenta el numero de tokens, las horas de audio, la composicion del corpus, ni si hubo etapas de RLHF, DPO o ajuste fino supervisado. Tampoco se indica si el modelo admite control de prosodia, clonacion de voz o estilos, aunque la arquitectura Spark-TTS original suele permitir condicionamiento por hablante.

## Capacidades

- Sintesis de voz (text-to-speech) en jemer a partir de texto.
- Generacion de audio mediante el tokenizador BiCodec, segun las etiquetas del modelo.
- Integracion con la libreria `transformers` (pipeline `text-to-speech`).
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Uso en conversaciones (etiqueta `conversational`), aunque no se especifica el mecanismo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision o audio de entrada).
- No se documenta capacidad multilingue: solo se referencia el jemer.

## Casos de uso

- **Locucion de contenido en jemer para medios digitales**: el modelo puede convertir articulos, guiones o noticias en audio en jemer, util para medios locales o podcasts que necesitan versiones habladas sin locutor humano.
- **Accesibilidad para personas con discapacidad visual en Camboya**: integrado en lectores de pantalla o aplicaciones de lectura, permite escuchar textos en jemer con una voz sintetica local, sin depender de servicios en la nube.
- **Sistemas de atencion al ciudadano**: ayuntamientos y administraciones pueden usar el modelo para leer avisos, procedimientos o formularios en jemer, reduciendo la brecha linguistica en servicios publicos.
- **Aprendizaje de idiomas**: aplicaciones de estudio del jemer pueden emplear el modelo para generar ejemplos de pronunciacion y practicar escucha con vocabulario controlado.
- **Prototipado de asistentes de voz en entornos sin conexion**: gracias a las cuantizaciones GGUF de 0,5 GB, el modelo puede ejecutarse en equipos modestos o en el borde (edge) para prototipos de asistentes locales en jemer.
- **Generacion de audiolibros y material educativo**: editoriales o docentes pueden sintetizar cuentos, lecciones o materiales de refuerzo en jemer, con coste reducido al no requerir estudio de grabacion.
- **Investigacion en TTS de bajos recursos**: el modelo sirve como punto de partida para experimentos de sintesis en lenguas poco representadas, comparando arquitecturas Spark-TTS/BiCodec con otros enfoques.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MOS, WER, MCD ni similares) ni comparaciones con otros sistemas TTS en jemer.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 0,5 GB (cuantizaciones Q2_K a Q5_K_M) y 0,6 GB (Q6_K y Q8_0); la version f16 ocupa 1,1 GB. El repo completo pesa 5,6 GB, pero solo es necesario descargar el archivo de la cuantizacion elegida.
- **GPU recomendadas**: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para las cuantizaciones; no se requiere una GPU de gama alta. Una RTX 3060, RTX 4060 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU con llama.cpp.
- **Opciones de despliegue**: llama.cpp (formato GGUF nativo), Ollama (si se importa el GGUF), y entornos basados en `transformers` para la version original. La model card remite a las guias de TheBloke para el uso de GGUF y a la pagina `hf.tst.eu` para un listado de descargas.
- **Latencia y throughput**: no disponibles. Al tratarse de un modelo TTS, la latencia dependera del componente vocoder y de la longitud del texto; no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Khmer-Spark-TTS-GGUF | ~506,6 M | no disponible | jemer | CC-BY-NC-SA-4.0 | GGUF |
| SingSing55/Khmer-Spark-TTS (base) | ~506,6 M | no disponible | jemer | CC-BY-NC-SA-4.0 | transformers |
| Otros TTS multilingues open source (p. ej. XTTS, MMS-TTS) | no disponible en esta ficha | no disponible | multilingue | variable | variable |

No se dispone de informacion suficiente en la busqueda para establecer una comparativa cuantitativa con alternativas concretas. La unica comparacion directa posible es con el modelo base `SingSing55/Khmer-Spark-TTS`, del que esta version es una cuantizacion GGUF: misma arquitectura y licencia, pero con pesos comprimidos para inferencia local. Para modelos TTS multilingues como XTTS o MMS-TTS no se han proporcionado datos de parametros, contexto ni rendimiento en jemer, por lo que no se puede afirmar superioridad en ningun sentido.

## Limitaciones y advertencias

- **Licencia no comercial**: CC-BY-NC-SA-4.0 prohibe el uso comercial y obliga a atribuir y compartir bajo la misma licencia. Cualquier producto o servicio que genere ingresos con este modelo requiere autorizacion expresa del titular.
- **Idioma unico**: solo se documenta jemer; no hay evidencia de soporte para otros idiomas ni de manejo de texto mixto (por ejemplo, jemer con terminos en ingles).
- **Sesgos desconocidos**: al no documentarse la composicion del dataset de entrenamiento, no se puede evaluar el sesgo de genero, edad, acento o dialecto de las voces sintetizadas.
- **Riesgo de alucinacion y artefactos**: en TTS, los fallos se manifiestan como pronunciaciones incorrectas, omisiones, repeticiones o artefactos acusticos; no se han publicado evaluaciones de calidad que permitan cuantificar este riesgo.
- **Sin benchmarks**: la ausencia de metricas objetivas (MOS, WER) impide garantizar calidad de produccion.
- **Cuantizaciones sin evaluar**: la model card indica que las cuantizaciones con imatrix o ponderadas no estan disponibles por el momento; las estaticas pueden degradar la calidad del audio, especialmente las de 2 y 3 bits.
- **Documentacion escasa**: no se detallan la arquitectura interna, el contexto maximo de texto, ni el procedimiento de inferencia recomendado, lo que complica la integracion en produccion sin experimentacion previa.
- **Compatibilidad**: aunque la etiqueta indica `transformers` y `endpoints_compatible`, no se especifica que version de `transformers` ni que runtime de GGUF (llama.cpp) soporta el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Khmer-Spark-TTS-GGUF
- Modelo base: https://huggingface.co/SingSing55/Khmer-Spark-TTS
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/djsamseng/openslr-khmer-tts-asr
- Pagina de descargas y vision general: https://hf.tst.eu/model#Khmer-Spark-TTS-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
