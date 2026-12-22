# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un empaquetado en formato Basalt (MXFP4) del modelo NemoChonk-Nano-95B-A7B-Heretic de synthetic0x, que a su vez es una edicion "abliterated" (sin rechazos) de Mistral 5 Nano Preview de Mistral AI. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, con capacidad de entrada de texto e imagen y razonamiento siempre activo antes de responder.

El paquete, de 55,15 GiB en un unico archivo, conserva los expertos enrutados en MXFP4 tal y como los publico Mistral, mientras que el resto de tensores (atencion dispersa, expertos compartidos, MLPs densos, torre de vision y drafter MTP) se almacenan en MXFP8, BF16 y F32. Incluye la torre de vision y el drafter MTP de Mistral dentro del mismo archivo, lo que permite inferencia multimodal y decodificacion especulativa sin artefactos adicionales.

Su relevancia actual radica en que ofrece una ventana de contexto de 1.048.576 tokens verificada (con lectura completa de 1.028.461 tokens y 2 de 2 agujas encontradas), soporte de tool calling con una media de 94,7/100 en tool-eval-bench, y un perfil de rechazos practicamente nulo (0 rechazos en 100 consultas evaluadas por un juez). Todo ello empaquetado para el motor Basalt, lo que lo convierte en una opcion interesante para despliegues de agentes y analisis de documentos extensos en hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con atencion dispersa, indexador, mezclador DeltaProduct y bloque MTP (drafter) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | Aproximadamente 7.000 millones (7B) por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (atencion dispersa, indexador, expertos compartidos, MLPs densos, proyeccion de entrada MTP, proyecciones del mezclador DeltaProduct, cabeza de salida), BF16 y F32 (embeddings y otros tensores) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | Basalt pack version 2 (archivo unico `.basalt` de 59.214.119.852 bytes, SHA-256 `0db48769d2a3e3c9fe044bca52d565d01890fab4025a6038349cfd82ca057409`) |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral 5 Nano Preview, una arquitectura de mezcla de expertos con 28 capas MoE mas un bloque MTP (multi-token prediction), lo que suma 29 capas con 512 expertos cada una (14.848 expertos en total, 3.342.336 bytes cada uno, 49.627.004.928 bytes en total para los expertos enrutados). Ademas de los expertos enrutados, incorpora atencion dispersa con indexador, expertos compartidos, MLPs densos, un mezclador DeltaProduct y un drafter MTP que permite decodificacion especulativa activada por defecto. La torre de vision esta integrada en el mismo paquete, habilitando la entrada de imagenes junto con texto.

La edicion Heretic de synthetic0x aplica tecnicas de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) sobre el modelo base de Mistral, lo que reduce drasticamente la tasa de negativas a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original o en la edicion. La cuantizacion MXFP4 de los expertos es la publicada originalmente por Mistral, sin recuantizar; el resto de tensores se convirtio a MXFP8 mediante el conversor de Basalt v0.9.0, con 94 tensores redondeados una vez desde BF16 bajo las escalas del checkpoint y 65 bajo la menor escala potencia de dos por cada 32 valores.

## Capacidades

- Generacion de texto con razonamiento siempre activo antes de responder, con niveles de esfuerzo configurables: `low`, `high` y `max`.
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`), con torre de vision integrada.
- Razonamiento matematico y resolucion de problemas (GSM8K 97,5% en los primeros 200 problemas de test).
- Generacion de codigo (HumanEval 98,2%).
- Razonamiento cientifico de nivel avanzado (GPQA Diamond 90,4%, 179 de 198).
- Comprension visual y razonamiento sobre imagenes (MMMU 84,8%, 718 de 847).
- Soporte de tool calling / function calling con una media de 94,7/100 en tool-eval-bench en tres ejecuciones (el modelo original obtiene 97,3).
- Capacidad de agentes y razonamiento multi-paso, con hasta 16 peticiones concurrentes probadas.
- Decodificacion especulativa mediante el drafter MTP, activado por defecto.
- Manejo de contexto extremadamente largo: 1.048.576 tokens, con lectura completa verificada de 1.028.461 tokens.
- Perfil de rechazos practicamente nulo: 0 rechazos en 100 consultas evaluadas por un juez.

## Casos de uso

- Analisis de documentos extensos y contratos: con una ventana de 1.048.576 tokens, el modelo puede ingerir libros completos, expedientes judiciales o repositorios de codigo enteros en una sola peticion. La lectura completa verificada de 1.028.461 tokens con 2 de 2 agujas encontradas lo hace adecuado para tareas de recuperacion de informacion en corpus masivos sin troceado.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y soporta tool calling (94,7/100 en tool-eval-bench) para consultar bases de datos, sistemas de ticketing o pasarelas de pago. La ausencia de rechazos reduce fricciones en consultas sensibles o mal formuladas.
- Generacion de codigo en produccion: con HumanEval al 98,2% y soporte de function calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica de errores, invocando herramientas del entorno mediante tool calling.
- Razonamiento cientifico y analisis tecnico: GPQA Diamond al 90,4% lo hace util para asistencia en investigacion, revision de literatura cientifica y resolucion de problemas de fisica, quimica o biologia, con niveles de esfuerzo ajustables segun la profundidad requerida.
- Analisis de imagenes tecnicas: con MMMU al 84,8% y torre de vision integrada, puede interpretar diagramas, capturas de pantalla, graficos o documentacion escaneada, extrayendo informacion estructurada para pipelines de automatizacion.
- Agentes autonomos multi-paso: la combinacion de razonamiento siempre activo, tool calling, contexto de un millon de tokens y hasta 16 peticiones concurrentes lo habilita para orquestar flujos de trabajo complejos con multiples herramientas y estado persistente.
- Asistencia matematica y educativa: GSM8K al 97,5% permite resolver problemas aritmeticos y algebraicos paso a paso, con el modo de razonamiento `max` para problemas de mayor complejidad.
- Procesamiento de datos no censurado: para aplicaciones de investigacion que requieren respuestas sin filtros (analisis de contenido sensible, estudios de seguridad, red teaming), la edicion Heretic elimina los rechazos sistematicos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas de test) | 97,5% | Ejecucion unica |
| HumanEval | 98,2% | Ejecucion unica |
| GPQA Diamond | 90,4% (179 de 198) | Ejecucion unica |
| MMMU | 84,8% (718 de 847) | Ejecucion unica |
| tool-eval-bench | 94,7/100 de media | Tres ejecuciones con muestreo de Mistral; el modelo original obtiene 97,3; la puerta de seguridad de la herramienta fallo en las tres |
| Rechazos (evaluados por juez) | 0 de 100 | Ejecucion unica |
| Lectura a contexto completo | 2 de 2 agujas encontradas | Prompt de 1.028.461 tokens |

No se han publicado resultados de benchmarks adicionales (MMLU, por ejemplo) en la informacion disponible.

## Requisitos de hardware

- VRAM medida: 52,1 GiB tras la carga sin cache en una RTX PRO 6000 Blackwell (96 GB); 65,2 GiB en pico al leer un prompt de 1.028.461 tokens enviado como nueva peticion.
- RAM de host: 46,3 GiB para los expertos.
- GPU probada: unicamente RTX PRO 6000 Blackwell (96 GB). Otras tarjetas no han sido probadas; el comportamiento con menos VRAM se ha emulado en la misma tarjeta.
- Cabe en GPU de consumo: no disponible (no se ha probado; el tamano del archivo de 55,15 GiB y los 52,1 GiB de VRAM tras carga sugieren que no cabe en tarjetas de consumo de 24-48 GB sin emulacion).
- Opciones de despliegue: motor Basalt 0.9.0 o superior (se recomienda 0.10.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada (se mencionan secciones de velocidad en la model card, pero sin cifras extraidas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Basalt (este) | 95B totales / ~7B activos | 1.048.576 tokens | GSM8K 97,5%, HumanEval 98,2%, GPQA 90,4%, MMMU 84,8%, tool-eval-bench 94,7 | mistral-5-ecosystem-open-weight-license | Hub de Hugging Face, formato Basalt |
| Mistral 5 Nano Preview (original) | 95B totales / ~7B activos | 1.048.576 tokens | tool-eval-bench 97,3 (referencia citada) | mistral-5-ecosystem-open-weight-license | Hub de Hugging Face (pack Basalt en `jesdga/Mistral-5-Nano-Basalt`) |
| NemoChonk-Nano-95B-A7B-Heretic (base de este pack) | 95B totales / ~7B activos | 1.048.576 tokens | No disponible | No disponible | Hub de Hugging Face (safetensors consolidados) |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- La edicion Heretic aplica abliteration, lo que elimina los mecanismos de rechazo del modelo original. Esto implica que el modelo respondera a practicamente cualquier solicitud, incluidas aquellas que el modelo base rechazaria por politicas de seguridad. No es adecuado para despliegues orientados al publico sin capas de moderacion externas.
- En tool-eval-bench, la puerta de seguridad de la herramienta fallo en las tres ejecuciones, lo que indica que el modelo puede invocar herramientas de forma insegura o sin validacion adecuada. Requiere supervision y validacion de las llamadas a herramientas en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual en la informacion disponible.
- El rendimiento en benchmarks se ha medido en ejecuciones unicas (salvo tool-eval-bench), por lo que la varianza no esta caracterizada.
- El modelo solo se ha probado en una RTX PRO 6000 Blackwell (96 GB); el comportamiento en otras GPU es desconocido. El uso con menos VRAM es emulado, no medido en hardware real.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar los terminos del archivo LICENSE para uso comercial, ya que la licencia se etiqueta como "other" y no se detallan las restricciones en la informacion disponible.
- Los idiomas soportados no estan documentados; no se puede garantizar el rendimiento multilingue fuera del ingles.
- El formato Basalt es especifico del motor Basalt (version 0.9.0 o superior, 0.10.0 recomendada); no es compatible directamente con vLLM, llama.cpp u otros motores sin conversion.
- La conversion es independiente y no esta respaldada por Mistral AI, synthetic0x ni el autor de Basalt.
- El razonamiento siempre activo anade latencia y consumo de tokens de salida en todas las respuestas, lo que puede no ser adecuado para aplicaciones de baja latencia.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Modelo base (synthetic0x): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Pack Basalt del modelo original de Mistral: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil de L3Digital: https://huggingface.co/L3Digital
