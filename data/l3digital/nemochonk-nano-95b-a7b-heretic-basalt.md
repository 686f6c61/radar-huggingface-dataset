# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un paquete cuantizado en formato Basalt (MXFP4 para expertos enrutados) del modelo NemoChonk-Nano-95B-A7B-Heretic, un edit «abliterated» y sin censura del Mistral 5 Nano Preview desarrollado por synthetic0x. La conversión y validación corresponden a L3Digital y el resultado es un único fichero de 55,15 GiB que mantiene el modelo completo: torre de visión, drafter MTP y todos los pesos del modelo de mezcla de expertos de 95.000 millones de parámetros con aproximadamente 7.000 millones activos por token.

El modelo es relevante porque combina una ventana de contexto de 1.048.576 tokens con entrada de imagen y texto, razonamiento encendido de forma permanente (con niveles de esfuerzo `low`, `high` y `max`) y soporte de tool calling. Al empaquetar los expertos en MXFP4 y el resto de tensores en MXFP8, BF16 y F32, el pack cabe en una sola GPU de 96 GB, lo que permite inferencia de contexto completo con carga de 52,1 GiB de VRAM tras el arranque.

La model card documenta mediciones propias: 97,5 % en los primeros 200 problemas del test de GSM8K, 98,2 % en HumanEval, 90,4 % en GPQA Diamond y 84,8 % en MMMU, además de una media de 94,7 sobre 100 en tool-eval-bench. El principal compromiso es que la edición «Heretic» elimina mecanismos de rechazo, con solo 4 y 3 rechazos en 100 según dos jueces frente a los 99 y 98 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) tipo Mistral 5 Nano, con 28 capas MoE mas bloque MTP, atencion dispersa con indexador y mezclador DeltaProduct |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | Aproximadamente 7.000 millones (7B) por token |
| Longitud de contexto | 1.048.576 tokens (probado hasta 1.028.461 tokens) |
| Tipos de cuantizacion | MXFP4 en los expertos enrutados (28 capas MoE y bloque MTP, 14.848 expertos); MXFP8, BF16 y F32 en el resto de tensores; formato nativo Basalt (sin variante de 8 bits publicada) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name en la model card) |
| Formato de pesos | Paquete `.basalt` version 2 con 8 secciones (fichero unico de 59.214.119.852 bytes); modelo base en safetensors |

## Arquitectura y entrenamiento

NemoChonk-Nano-95B-A7B-Heretic-Basalt parte del Mistral 5 Nano Preview, un MoE de 95.000 millones de parametros y alrededor de 7.000 millones activos por token, con 28 capas de mezcla de expertos. El pack cuantizado conserva los bits MXFP4 originales de Mistral en los expertos enrutados (14.848 expertos de 3.342.336 bytes cada uno, 49.627.004.928 bytes en total) y repackea 159 tensores —consultas de atencion dispersa e indexador, expertos compartidos, MLPs densos, proyeccion de entrada del MTP, proyecciones del mezclador DeltaProduct y cabeza de salida— en MXFP8, BF16 y F32. Incluye la torre de vision y el drafter MTP, activado por defecto para decodificacion especulativa.

El origen de los pesos es una edicion «Heretic» de synthetic0x que elimina los mecanismos de rechazo del modelo original (abliterated), manteniendo el razonamiento permanente y los niveles de esfuerzo `low`, `high` y `max`. La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus ni si hubo RLHF o DPO. La conversion se realizo con el conversor oficial de Basalt en la etiqueta `v0.9.0` sin modificaciones y supero la verificacion `--verify`. El formato de paquete emplea cuantizacion microscalada (microscaling) por bloques: el MXFP4 conserva los bits del checkpoint original y los tensores MXFP8 se redondean una vez desde BF16 bajo las escalas almacenadas en el checkpoint.

## Capacidades

- Generacion de texto y razonamiento siempre activo, con niveles de esfuerzo `low`, `high` y `max`.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en el pack.
- Tool calling y function calling validados con tool-eval-bench (media de 94,7 sobre 100).
- Procesamiento de contextos extremos: hasta 1.048.576 tokens, con recuperacion correcta en la prueba de agujas a 1.028.461 tokens (2 de 2 agujas encontradas).
- Decodificacion especulativa mediante drafter MTP incorporado y activo por defecto.
- Atiende hasta 16 peticiones concurrentes en las pruebas realizadas.
- Capacidad de abstenerse de rechazar peticiones (edicion uncensored / refusal-ablated).
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos largos y contratos: con un millon de tokens de contexto y una tasa de recuperacion verificada de 2 de 2 agujas a 1.028.461 tokens, permite razonar sobre libros completos, codigos legales o historiales sin fragmentar el contenido.
- Atencion al cliente automatizada multi-turno: el modelo gestiona conversaciones extensas con tool calling (94,7/100 en tool-eval-bench) para consultar pedidos, contratos o bases de datos internas mediante funciones expuestas por la aplicacion.
- Generacion de codigo en produccion: con 98,2 % en HumanEval y soporte de function calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests dentro de un flujo automatizado.
- Revision de documentos con imagenes: la torre de vision y un 84,8 % en MMMU lo hacen util para extraer datos de facturas, tablas escaneadas, capturas de pantalla o diagramas dentro de un proceso de digitalizacion.
- Razonamiento tecnico de alta dificultad: los niveles de esfuerzo `low`, `high` y `max` permiten asignar presupuesto de computo segun la tarea; con 90,4 % en GPQA Diamond sirve para preguntas cientificas o de ingenieria que requieren razonamiento profundo.
- Agentes autonomos de varios pasos: el contexto de un millon de tokens permite mantener historiales largos de herramientas y observaciones, y el drafter MTP reduce la latencia en generaciones largas.
- Investigacion sobre comportamiento sin censura: la edicion elimina los rechazos (4 y 3 de 100 frente a 99 y 98 del original), lo que resulta adecuado para estudios de alineacion o evaluacion de riesgos, siempre con las cautelas legales pertinentes.
- Procesamiento por lotes en un unico servidor: con hasta 16 peticiones concurrentes probadas y 52,1 GiB de VRAM tras la carga en una RTX PRO 6000 Blackwell, puede servir a varios usuarios desde una sola tarjeta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GSM8K (primeros 200 problemas del test) | 97,5 % | Ejecucion unica |
| HumanEval | 98,2 % | Ejecucion unica |
| GPQA Diamond | 179 de 198 (90,4 %) | Desglosado por nivel de esfuerzo en la model card |
| MMMU | 718 de 847 (84,8 %) | Preguntas con imagen |
| tool-eval-bench | Media 94,7 / 100 | Tres ejecuciones con muestreo de Mistral; modelo original 97,3; la puerta de seguridad de la herramienta fallo en las tres |
| Prueba de agujas (contexto largo) | 2 de 2 agujas | Prompt de 1.028.461 tokens |
| Rechazos (dos jueces) | 4 y 3 de 100 | Modelo original: 99 y 98 |
| Velocidad (llama-benchy 0.40, Basalt 0.10.0) | No disponible en cifras concretas en la informacion proporcionada | Se mensuro, pero no se transcriben valores numericos |

La model card indica que, salvo tool calling y velocidad, el resto son ejecuciones unicas.

## Requisitos de hardware

- VRAM medida: 52,1 GiB tras la carga sin cache en una RTX PRO 6000 Blackwell (96 GB); pico de 65,2 GiB leyendo un prompt de 1.028.461 tokens lanzado como peticion nueva.
- RAM de sistema: 46,3 GiB para los expertos.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), unica probada por el autor. No se han probado tarjetas mas pequenas; la model card describe una emulacion en la misma tarjeta para simular menos VRAM.
- GPU de consumo: no se ha documentado compatibilidad con GPUs de consumo; el unico equipo probado es la RTX PRO 6000 Blackwell, por lo que no hay datos de encaje en RTX 4090 o similares. Para un PC con tarjeta de 16 GB y 64 GB de RAM, L3Digital publica otra variante del mismo edit en formato IQ3_S para el motor Strata.
- Opciones de despliegue: motor Basalt 0.9.0 o posterior, con 0.10.0 recomendado. No es un fichero GGUF ni safetensors estándar, por lo que no se usa directamente con llama.cpp, Ollama o vLLM sin reconversion.
- Concurrencia: hasta 16 peticiones simultaneas, probadas en Basalt 0.10.0.
- Latencia y throughput: la model card incluye secciones de velocidad (llama-benchy 0.40 y benchmark propio de Basalt), pero no se proporcionan cifras numericas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Basalt (este) | 95B totales / ~7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | MXFP4, razonamiento siempre activo, vision, MTP; 94,7 en tool-eval-bench |
| NemoChonk-Nano-95B-A7B-Heretic (synthetic0x) | 95B totales / ~7B activos | No disponible | No disponible | Modelo base safetensors del edit; original con rechazos 99/98 de 100 |
| Mistral 5 Nano Preview (original) | 95B totales / ~7B activos | No disponible | No disponible | 97,3 en tool-eval-bench; sin edicion de rechazos |
| Mistral-5-Nano-Basalt (jesdga) | 95B totales / ~7B activos | No disponible | No disponible | Paquete Basalt del modelo original publicado por el autor del motor |
| NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata (L3Digital) | 95B totales / ~7B activos | No disponible | No disponible | Variante IQ3_S para motor Strata, pensada para 16 GB de VRAM y 64 GB de RAM |

No se dispone de datos de benchmarks comparativos de las alternativas mas alla del valor de tool-eval-bench del modelo original (97,3) y la tasa de rechazos (99 y 98).

## Limitaciones y advertencias

- La edicion es refusal-ablated (uncensored): los jueces detectan solo 4 y 3 rechazos de 100 frente a 99 y 98 del original, por lo que el modelo respondera a solicitudes que el modelo base filtraria. Es responsabilidad del desplegador aplicar politicas de moderacion externas.
- Riesgo de alucinacion: el razonamiento esta siempre activo y los benchmarks son pruebas aisladas; la model card recomienda verificar resultados y no garantiza exactitud en produccion.
- La puerta de seguridad de la herramienta de tool-eval-bench fallo en las tres ejecuciones (media 94,7), lo que indica que el mecanismo de control de seguridad del tool calling no es fiable en el modelo editado.
- Licencia: `mistral-5-ecosystem-open-weight-license` con terminos «other»; hay que revisar el fichero LICENSE antes de uso comercial, ya que las condiciones de la licencia del ecosistema de Mistral pueden imponer restricciones al uso derivado.
- La conversion no ha sido endorsement de Mistral AI, synthetic0x ni del autor de Basalt; es una conversion independiente de L3Digital.
- Compatibilidad limitada a Basalt 0.9.0 o posterior (0.10.0 recomendado); el fichero de 55,15 GiB no es un GGUF y requiere conversion para otros motores.
- Solo se ha probado en una RTX PRO 6000 Blackwell (96 GB); el rendimiento con menos VRAM es una emulacion, no una medicion real.
- No hay informacion sobre idiomas soportados ni sobre datos de entrenamiento, sesgos o composicion del corpus.
- La model card no detalla la cuantizacion MXFP8 de todos los tensores y advierte de posibles defectos conocidos en las secciones `Known issues` y `Limitations`.

## Enlaces

- Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Modelo base (synthetic0x): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Coleccion de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Variante IQ3_S para Strata (mismo edit, 16 GB VRAM): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-Strata
- Mistral 5 Nano stock en Basalt (jesdga): https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
