# Duckets/Qwen4-hemp-agri-v2

## Resumen

Qwen4-hemp-agri-v2 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) con 256 expertos, orientado especificamente al dominio del cultivo de canamo industrial (hemp), cannabis y agronomia general. Lo desarrolla el usuario Duckets y se distribuye bajo licencia Apache 2.0. El modelo parte del checkpoint base de Unsloth y se entrena con LoRA de expertos fusionados (r32/a32, 400 pasos, perdida final 1.2137) sobre un dataset de instrucciones de 17.304 filas.

La relevancia de este modelo radica en su especializacion vertical: no es un modelo generalista, sino una herramienta afinada para responder preguntas tecnicas de agronomia del canamo, diagnostico de plagas y enfermedades, calculos agronomicos y recomendaciones de manejo de cultivo. Se distribuye exclusivamente como GGUF cuantizado en Q4_K_M (36,08 GB), lo que lo hace desplegable en estaciones de trabajo con GPU de consumo alta o en servidores con GPU profesionales.

El modelo conserva la capacidad de vision del modelo base mediante el proyector multimodal original (mmproj), lo que permite introducir imagenes de plantas y hojas para tareas de diagnostico visual. La ventana de contexto, el numero de parametros activos y otros detalles del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 256 expertos |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); proyector de vision en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); proyector mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 256 expertos, del que se desconoce en la informacion disponible el numero de parametros activos por token, la longitud de contexto nativa y la composicion exacta de su dataset de preentrenamiento. El ajuste fino se realizo con la tecnica de LoRA de expertos fusionados de Unsloth (rango 32, alpha 32), durante 400 pasos, alcanzando una perdida final de 1.2137. El entrenamiento se ejecuto en una GPU H100 en Vast.ai mediante Unsloth Studio.

El adaptador LoRA se fusiono con el modelo base (80 de 80 tensores por experto) y posteriormente se convirtio con llama.cpp y se cuantizo a Q4_K_M. El dataset de ajuste contiene 17.304 filas de instrucciones centradas en agronomia del canamo, cultivo y diagnostico de cannabis, agricultura general y matematicas agronomicas, proveniente exclusivamente de fuentes de dominio publico o con licencia adecuada. El stack de vision se congelo durante el ajuste, por lo que el proyector multimodal original del modelo base (mmproj-Qwen4-35B-A3B-BF16.gguf, 0,90 GB) es compatible y necesario para la entrada de imagenes.

## Capacidades

- Generacion de texto y razonamiento tecnico especializado en agronomia del canamo y cannabis.
- Diagnostico de plagas y enfermedades del cultivo, incluyendo entrada de imagenes mediante el proyector de vision.
- Calculos agronomicos: deficits de presion de vapor (VPD), dosis de tratamientos de semillas, recomendaciones de humedad y riego.
- Conocimiento de produccion de hemp: manejo de cultivo, cosecha y practicas agronomicas.
- Agricultura general: cobertura de cultivos y practicas mas alla del canamo.
- Capacidad multimodal texto + imagen heredada del modelo base.
- No se documenta soporte de tool calling, function calling ni capacidades de agente multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Diagnostico visual de plagas y enfermedades: el modelo acepta imagenes de hojas y plantas a traves del proyector mmproj y puede identificar problemas como la presencia de arana roja, con la salvedad de que se ha documentado una respuesta vacia en un item de diagnostico de este tipo.
- Asistencia tecnica a cultivadores: responde consultas multi-turno sobre manejo de cultivo de hemp y cannabis, con conocimiento especifico de produccion (puntuacion del 90 % en la categoria de produccion de hemp en el banco de pruebas del autor).
- Calculo de parametros agronomicos: apoyo en el calculo de VPD, dosis de tratamientos y planificacion de riego, aunque se ha documentado un error sistematico en el calculo de VPD a temperatura de hoja.
- Formacion y consulta agronomica: base de conocimiento interactiva para tecnicos agricolas que necesiten resolver dudas sobre agricultura general (85,7 % en la categoria de agricultura general del banco del autor).
- Analisis de imagenes de cultivo en campo: integracion en flujos de trabajo de inspeccion donde se carguen fotografias de plantas para obtener una evaluacion preliminar.
- Despliegue local en estacion de trabajo: al distribuirse como GGUF Q4_K_M, puede ejecutarse en LM Studio o llama.cpp en equipos con suficiente VRAM, sin dependencia de servicios en la nube.
- Prototipado de asistentes especializados: servir como base para construir un chatbot de dominio agronomico en ingles, dado su caracter conversacional y su licencia permisiva.

## Benchmarks y rendimiento

El autor publica un banco de pruebas propio (house hemp-agri bench) de 36 items, con temperatura 0 y evaluacion respuesta por respuesta, ejecutado en la API de LM Studio el 2026-12-08:

| Modelo | Pass | Partial | Fail | Ponderado /36 | Ponderado /28 |
|---|---|---|---|---|---|
| Qwen4-hemp-agri-v2 | 29 | 4 | 3 | 31,0 | 23,5 |
| ornith-1.5-9b-hemp-agri-v1 | 28 | 5 | 3 | 30,5 | 24,0 |
| minicpm-v-4.7-1b-hemp-agri-v3 | 10 | 11 | 15 | 15,5 | 13,0 |

Puntuaciones por categoria (porcentaje ponderado): conocimiento 95,0; produccion de hemp 90,0; agricultura general 85,7; diagnostico 72,2.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 36,08 GB, mas 0,90 GB del proyector de vision; se necesita al menos esa cantidad de VRAM para cargar el modelo completo en GPU, o mas si se descarga parcialmente a RAM.
- GPU recomendadas: H100 (usada en el entrenamiento), A100 80 GB, o GPUs profesionales con 48 GB o mas de VRAM para carga completa.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en carga completa; requeriria offloading parcial a RAM del sistema con penalizacion de velocidad. En configuraciones multi-GPU de consumo (por ejemplo, 2x RTX 4090) podria cargarse con reparto.
- Opciones de despliegue: LM Studio (verificado por el autor, con el archivo mmproj junto al GGUF para vision) y llama.cpp (`llama-cli --mmproj mmproj-Qwen4-35B-A3B-BF16.gguf`). No se documenta soporte verificado de vLLM ni TGI para este GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en banco del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-hemp-agri-v2 | 56,38 mil millones (MoE, 256 expertos) | no disponible | 31,0 / 36 ponderado | Apache 2.0 | GGUF en Hugging Face |
| ornith-1.5-9b-hemp-agri-v1 | no disponible | no disponible | 30,5 / 36 ponderado | no disponible | no disponible |
| minicpm-v-4.7-1b-hemp-agri-v3 | no disponible | no disponible | 15,5 / 36 ponderado | no disponible | no disponible |

La comparativa se limita al banco de pruebas propio del autor, ya que no se dispone de datos estandarizados de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Error documentado en el calculo de VPD: calcula el deficit de presion de vapor a temperatura del aire (~1,8 kPa) cuando el estandar del banco es a temperatura de hoja (1,1-1,3 kPa); el consejo de humedad derivado sigue siendo correcto.
- Respuesta vacia documentada en un item de diagnostico de arana roja.
- Error de recall documentado: tasa de tratamiento de semillas con carboxin dada como 2 g/kg frente a los 3 g/kg del entrenamiento.
- Tendencia a respuestas largas (estilo de razonamiento): un limite de 700 tokens trunco una respuesta correcta en las pruebas del autor.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado exclusivamente en ingles y sobre fuentes de dominio publico, puede presentar sesgos derivados de la composicion del dataset.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en un dominio tecnico como la agronomia, las recomendaciones de dosis o tratamientos deben verificarse con fuentes oficiales.
- Limitacion de idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de ajuste imponen sus propias condiciones; verificar la licencia del modelo base Qwen4-35B-A3B antes de un despliegue comercial.
- Para produccion: el modelo se distribuye unicamente como GGUF Q4_K_M, sin safetensors ni otras cuantizaciones; el proyector de vision es obligatorio para entrada de imagenes y debe acompanar al GGUF.
- El adaptador LoRA solo puede fusionarse con CUDA mediante Unsloth, lo que limita la reproducibilidad del entrenamiento en otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Duckets/Qwen4-hemp-agri-v2
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
