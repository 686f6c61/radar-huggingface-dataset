# mradermacher/CycberX_AI_2B-i1-GGUF

## Resumen

CycberX_AI_2B-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo CycberX_AI_2B, publicada por el usuario mradermacher. El modelo original lo desarrolla cycberx y se presenta como un modelo multimodal de tipo lfm3-omni orientado a la interpretacion y generacion de comandos de Windows (PowerShell y cmd), con soporte declarado para hinglish e hindi y orientado a asistentes de voz. Esta publicacion concreta no es el modelo base, sino una redistribucion cuantizada con tecnicas imatrix para facilitar su ejecucion en hardware modesto.

La relevancia de esta ficha radica en que ofrece variantes de cuantizacion que van desde aproximadamente 0,6 GB (IQ1_S) hasta 1,5 GB (Q6_K), lo que permite desplegar el modelo en equipos de consumo sin GPU dedicada de gama alta. El repositorio incluye ademas un fichero imatrix para generar cuantizaciones propias y enlaza a un repositorio estatico con los ficheros mmproj necesarios para el procesamiento de vision.

No se dispone de informacion publica sobre arquitectura detallada, numero de parametros, longitud de contexto ni datos de entrenamiento mas alla de las etiquetas y el nombre del modelo. La model card se limita a describir el proceso de cuantizacion y las variantes disponibles, sin detallar las capacidades del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como lfm3-omni, multimodal) |
| Parametros totales | no disponible (el nombre sugiere 2B, sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, hi (segun la model card); etiquetas adicionales mencionan hinglish |
| Licencia | MIT |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base CycberX_AI_2B. Las etiquetas de la model card lo clasifican como lfm3-omni y multimodal, lo que sugiere una arquitectura basada en la familia Liquid Foundation Models (LFM) con capacidades multimodales, pero no se confirma en la documentacion disponible. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si se documenta es el proceso de cuantizacion: mradermacher ha generado las variantes GGUF mediante cuantizacion con imatrix (importancia matrix), una tecnica que ajusta la perdida de precision segun la relevancia de cada peso. El repositorio incluye el fichero imatrix.gguf para que otros puedan generar sus propias cuantizaciones. Se menciona que los ficheros mmproj (necesarios para la parte de vision) se alojan en el repositorio estatico hermano CycberX_AI_2B-GGUF, no en este.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational.
- Generacion e interpretacion de comandos de Windows: PowerShell y cmd, segun las etiquetas windows-commands, powershell y cmd.
- Capacidades multimodales: la model card indica que es un modelo de vision y remite a los ficheros mmproj en el repositorio estatico.
- Soporte de hinglish e hindi, ademas de ingles, segun las etiquetas y el campo language.
- Orientacion a asistentes de voz (voice-assistant).
- Ajuste mediante LoRA: el modelo base se etiqueta como adapter y se referencia un dataset propio (cycberx/CycberX_AI).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de linea de comandos en Windows: el modelo puede traducir instrucciones en lenguaje natural a comandos de PowerShell o cmd, lo que resulta util para herramientas de administracion que quieran ofrecer una interfaz conversacional a usuarios no expertos.
- Soporte tecnico en hinglish e hindi: al declarar soporte para estos idiomas, puede emplearse en mesas de ayuda para usuarios del subcontinente indio que planteen dudas sobre configuracion del sistema o comandos.
- Asistente de voz embebido: su tamano reducido en cuantizaciones Q4 (1,2 GB) permite integrarlo en aplicaciones de escritorio o dispositivos con recursos limitados que necesiten transcripcion de ordenes y respuesta hablada.
- Automatizacion de tareas de sistema en entornos de desarrollo: generacion de scripts de PowerShell para tareas repetitivas (gestion de ficheros, procesos, servicios) dentro de pipelines o herramientas internas.
- Prototipado rapido de asistentes multimodales: la presencia de mmproj permite experimentar con entradas de imagen y texto en un modelo pequeno, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Educacion y formacion en administracion de sistemas: el modelo puede explicar que hace un comando de Windows o proponer alternativas, sirviendo como apoyo en materiales didacticos.
- Despliegue en equipos sin GPU: las cuantizaciones IQ2 e IQ3 (0,7-1,1 GB) permiten ejecutar el modelo en CPU con llama.cpp u Ollama, lo que facilita demos locales y entornos de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano de fichero, las cuantizaciones IQ2 rondan 0,7-0,8 GB, las Q4 1,2 GB y la Q6_K 1,5 GB; a ello hay que sumar la memoria del contexto y, en su caso, los ficheros mmproj para vision.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los ficheros, cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar las cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: si, previsiblemente en practicamente todas las GPU consumer actuales, dado el reducido tamano de los ficheros.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, KoboldCpp) al ser formato GGUF; tambien transformers segun la libreria declarada, aunque la via natural es llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas del modelo base, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

## Limitaciones y advertencias

- La informacion publica es muy escasa: no hay datos de arquitectura, contexto, entrenamiento ni evaluacion, lo que impide validar sus capacidades reales mas alla de las etiquetas declaradas.
- El nombre del modelo sugiere 2B parametros, pero el recuento no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es de "very low quality".
- La parte de vision requiere ficheros mmproj que no estan en este repositorio, sino en el repositorio estatico enlazado; un despliegue multimodal debe descargarlos aparte.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en modelos pequenos orientados a comandos de sistema, el riesgo de generar comandos incorrectos o peligrosos es especialmente relevante.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright.
- Caveat para produccion: al ser una cuantizacion de un modelo pequeno y poco documentado, se recomienda validacion exhaustiva antes de usarlo en entornos donde los comandos generados se ejecuten automaticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/CycberX_AI_2B-i1-GGUF
- Modelo base: https://huggingface.co/cycberx/CycberX_AI_2B
- Repositorio estatico (con ficheros mmproj): https://huggingface.co/mradermacher/CycberX_AI_2B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CycberX_AI_2B-i1-GGUF
- Dataset declarado: https://huggingface.co/datasets/cycberx/CycberX_AI
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
