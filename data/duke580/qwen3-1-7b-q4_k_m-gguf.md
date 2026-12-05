# Duke580/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Duke580/Qwen3-1.7B-Q4_K_M-GGUF es una cuantizacion en formato GGUF del modelo Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversion y cuantizacion la ha realizado el usuario Duke580 mediante la herramienta GGUF-my-repo de Hugging Face, con el objetivo de ofrecer una version ejecutable localmente en equipos con recursos limitados a traves de Ollama y llama.cpp.

El modelo base Qwen3-1.7B es un transformer denso de 2.031.739.904 parametros (aproximadamente 2.030 millones), disenado para generacion de texto y conversacion. Esta cuantizacion Q4_K_M reduce el peso del archivo a 1,28 GB, lo que permite su despliegue en ordenadores personales sin GPU dedicada, manteniendo un equilibrio razonable entre calidad y consumo de memoria.

La relevancia de esta ficha radica en que documenta una variante practica y ligera de la familia Qwen3, pensada para asistentes locales de bajo coste. El autor la valido con un caso de uso concreto (un asistente de soporte para biblioteca municipal en espanol) y aporto mediciones de velocidad y memoria en hardware de consumo, lo que resulta util para quien evalue desplegar modelos pequenos en produccion ligera o en entornos educativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (configurado en las pruebas con Ollama); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (1,28 GB) y Q8_0 (2,17 GB) documentados por el autor |
| Idiomas soportados | es (segun la model card); cobertura multilingue del modelo base no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers y llama-cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3. La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original Qwen/Qwen3-1.7B y no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la conversion a GGUF y la cuantizacion Q4_K_M mediante GGUF-my-repo, orientada a inferencia local con Ollama. El autor documenta que el modelo base emplea etiquetas think para razonamiento, aunque en las pruebas se observaron fragmentos de razonamiento en ingles antes de las respuestas finales incluso tras activar `/set nothink`, lo que sugiere que el control del modo de razonamiento no es completamente fiable en esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en espanol con lenguaje sencillo y breve, segun la configuracion de sistema empleada por el autor.
- Razonamiento basico y conocimientos generales: la bateria de validacion incluyo preguntas de cultura general y calculos.
- Generacion de codigo Python, evaluada en la bateria de diez preguntas del autor.
- Generacion de JSON y cumplimiento de instrucciones de formato, aunque con dificultades detectadas.
- Traduccion y elaboracion de resumenes, segun las pruebas documentadas.
- Soporte de conversaciones multi-turno mediante Ollama con contexto configurado de 4.096 tokens.
- Capacidad de reconocer cuando no dispone de informacion, si se le instruye explicitamente en el system prompt.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades de agente multi-paso: no documentadas para esta cuantizacion.

## Casos de uso

- Asistente de soporte tecnico local: el autor valido un asistente llamado AulaSoporte para una biblioteca municipal, con respuestas en espanol sencillo sobre ordenadores, aplicaciones y conexiones a Internet. El modelo cabe en 1,8 GB de memoria y funciona en CPU, lo que lo hace adecuado para equipos de escritorio sin GPU.
- Despliegue en equipos de consumo sin GPU dedicada: con 1,28 GB de archivo y ejecucion al 100 % en CPU (Intel Core i7-1355U), es viable en portatiles y mini-PC para tareas de generacion de texto de baja latencia.
- Generacion de codigo Python en entornos educativos: la bateria de validacion incluyo generacion de codigo, lo que permite usarlo como asistente de aprendizaje en aulas o talleres, con revision humana del resultado.
- Extraccion y formateo de datos estructurados: puede generar JSON a partir de instrucciones, util para prototipos de pipelines ligeros, aunque el autor detecto problemas de formato (bloques Markdown adicionales) que requieren post-procesado.
- Traduccion y resumen de textos breves: las pruebas incluyeron traduccion y resumen, adecuado para tareas de apoyo en entornos con recursos limitados.
- Chatbot de atencion al ciudadano en administraciones locales: su bajo consumo permite desplegarlo en servidores modestos o incluso en el puesto de trabajo, con la advertencia de que las respuestas deben revisarse cuando se trate de datos criticos.
- Prototipado rapido de asistentes conversacionales: la plantilla Modelfile documentada por el autor permite crear un asistente personalizado en Ollama con un solo comando, util para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor publica una bateria de validacion propia de diez preguntas (conocimientos generales, calculos, traduccion, codigo Python, JSON, resumen y seguimiento de instrucciones), puntuada de 0 a 2 puntos por pregunta:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Puntuacion bateria de validacion | 18/20 | 18/20 |
| Tamano del archivo | 1,28 GB | 2,17 GB |
| Memoria en uso (ollama ps) | 1,8 GB | 2,7 GB |
| Velocidad de generacion (mediana) | 27,07 tokens/s | 18,72 tokens/s |
| Velocidad relativa | ~45 % mas rapida | linea base |

Las mediciones se realizaron en un Intel Core i7-1355U de 13.a generacion con 16 GB de RAM (15,7 GB utilizables) y grafica integrada Intel Iris Xe, ejecutando al 100 % en CPU con contexto de 4.096 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en las pruebas se ejecuto al 100 % en CPU. Para Q4_K_M, Ollama reporto 1,8 GB de memoria en uso; para Q8_0, 2,7 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor no realizo pruebas con GPU dedicada.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM para Q4_K_M, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: Ollama (documentado con Modelfile), llama.cpp (formato GGUF), y compatible con transformers segun los tags del repositorio.
- Latencia y throughput: 27,07 tokens/s de mediana con Q4_K_M y 18,72 tokens/s con Q8_0 en CPU Intel Core i7-1355U. No hay datos de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Duke580/Qwen3-1.7B-Q4_K_M-GGUF | 2.031.739.904 | 4.096 (configurado) | apache-2.0 | GGUF | Cuantizacion Q4_K_M de Qwen3-1.7B, validada en CPU |
| Qwen/Qwen3-1.7B (original) | 2.031.739.904 | no disponible en la informacion | apache-2.0 | safetensors | Modelo base sin cuantizar; requiere mas memoria |
| Otras cuantizaciones de Qwen3-1.7B | 2.031.739.904 | no disponible | apache-2.0 | GGUF | Publicaciones de terceros no verificadas en esta ficha |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: el autor detecto que el modelo genera informacion incorrecta cuando desconoce un dato, como un horario de cierre de biblioteca inventado o un dato falso sobre el ganador del Mundial de 2022.
- Cumplimiento de formato: se observaron dificultades para respetar instrucciones de JSON (bloques Markdown adicionales) y de limitacion del numero de frases.
- Razonamiento en ingles: aparecieron fragmentos de razonamiento en ingles antes de las respuestas finales incluso tras activar `/set nothink`, lo que puede degradar la experiencia en un asistente en espanol.
- Contexto limitado: la configuracion validada usa 4.096 tokens; conversaciones largas o documentos extensos pueden superar esa ventana.
- Idiomas: la model card solo declara espanol; la cobertura multilingue real del modelo base no esta documentada en esta publicacion.
- Licencia: apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen/Qwen3-1.7B enlazada por el autor.
- Uso en produccion: el propio autor recomienda tratar el asistente como ayuda basica y no como fuente fiable, revisando las respuestas cuando se trate de datos importantes.
- Repositorio de terceros: se trata de una cuantizacion no oficial con 244 descargas y 0 likes en el momento de la consulta, sin garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Duke580/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
