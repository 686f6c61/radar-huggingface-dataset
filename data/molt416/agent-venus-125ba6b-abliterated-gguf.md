# molt416/Agent-Venus-125BA6B-abliterated-GGUF

## Resumen

Agent-Venus-125BA6B-abliterated-GGUF es la version cuantizada en formato GGUF del modelo multimodal Agent-Venus-125BA6B-abliterated, a su vez derivado de inclusionAI/Agent-Venus-125BA6B mediante una tecnica de "abliteration" ortogonal que elimina las direcciones de rechazo del modelo original. Lo publica el usuario molt416 en Hugging Face y esta pensado para ejecutarse con llama.cpp en equipos con memoria unificada o configuraciones hibridas GPU+CPU.

Se trata de un modelo de lenguaje multimodal de arquitectura Mixture of Experts (MoE) con capacidad image-text-to-text, es decir, acepta simultaneamente imagenes, video y texto como entrada. Los metadatos del Hub indican 179.551.050.368 parametros totales en pesos, y la nomenclatura "125BA6B" sugiere 125.000 millones de parametros totales con aproximadamente 6.000 millones activos por token, aunque la model card no detalla la configuracion exacta de expertos.

Su relevancia practica radica en que permite desplegar un modelo de esta escala en una sola GPU consumer o de gama profesional mediante cuantizacion Q4_K_M (~113 GiB) y descarga selectiva de expertos MoE a CPU. El autor reporta que la abliteracion elimina por completo los rechazos en pruebas de contenido dañino y de sobre-rechazo sin degradar tareas de razonamiento matematico, generacion de codigo o seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, familia denominada qwen4_exp en los tags |
| Parametros totales | 179.551.050.368 (metadatos del Hub); ~125B declarados en la nomenclatura |
| Parametros activos | No disponible de forma explicita; la nomenclatura "125BA6B" sugiere ~6B activos |
| Longitud de contexto | No disponible en la model card; los ejemplos de uso emplean -c 16384 (16k tokens) |
| Tipos de cuantizacion | Q4_K_M (~113 GiB, 5.40 bits por peso); proyector de vision en F16 (~863 MiB) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | qwen-community-1.0 (license: other heredada de inclusionAI/Agent-Venus-125BA6B) |
| Formato de pesos | GGUF (llama.cpp b13731 / 1.2.0-dev); proyector mmproj GGUF F16 |

## Arquitectura y entrenamiento

La arquitectura es un Transformer de tipo Mixture of Experts orientado a tareas agente y multimodales, con un proyector de vision independiente (mmproj) que permite procesar entradas de imagen y video junto con texto. El modelo pertenece a la familia experimental "qwen4_exp" segun los tags del repositorio, y su pipeline declarado es image-text-to-text. La model card de esta cuantizacion no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La modificacion especifica de esta variante es la abliteration ortogonal aplicada sobre inclusionAI/Agent-Venus-125BA6B para producir KT1205/Agent-Venus-125BA6B-abliterated, que posteriormente molt416 ha convertido a GGUF con llama.cpp. El autor evaluo el efecto de la abliteracion con un holdout de 279 inferencias en comparacion A/B con el original: los rechazos ante peticiones dañinas pasaron del 60,0% al 0,0%, el sobre-rechazo en OR-Bench Hard (50 casos) cayo del 64,0% al 0,0%, y en tareas de contexto largo de 16k tokens se paso de 3/4 a 4/4 aciertos al corregirse un rechazo en una tarea de passkey. Las tareas de razonamiento matematico (GSM8K, 50 casos, 96,0%) y codigo (HumanEval Python Pass@1, 30 casos, 100,0%) se mantuvieron sin cambios.

## Capacidades

- Generacion de texto y conversacion multiturno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes y video mediante el proyector mmproj en F16, siempre que se cargue con el binario llama.cpp correspondiente.
- Razonamiento matematico: 96,0% en GSM8K sobre un subconjunto de 50 casos segun la evaluacion del autor.
- Generacion y ejecucion de codigo Python: 100,0% Pass@1 en HumanEval (30 casos) en la evaluacion del autor.
- Seguimiento estricto de instrucciones: 93,3% en IFEval con restricciones estrictas (30 casos).
- Uso en tareas de contexto largo de hasta 16k tokens en los ejemplos documentados.
- Comportamiento "uncensored" fruto de la abliteration: no rechaza peticiones marcadas como dañinas en las pruebas del autor.
- Capacidades de agente, tool calling y function calling: no documentadas explicitamente en la model card, aunque el nombre "Agent-Venus" sugiere orientacion a agentes.
- Soporte de modo thinking: no disponible en la documentacion proporcionada; las pruebas del autor distinguen entre inferencias "think" y "non-think".

## Casos de uso

- Investigacion de seguridad y red-teaming de LLM: el modelo sirve como caso controlado de modelo sin mecanismos de rechazo para estudiar comportamientos de jailbreak, evaluar filtros de moderacion externos y comparar respuestas frente a la version original con abliteration no aplicada.
- Analisis de documentos escaneados y capturas: la entrada multimodal image-text-to-text permite extraer informacion de imagenes, formularios o pantallas y resumirla o estructurarla en texto, todo en local y sin enviar datos a APIs externas.
- Revisión de video para catalogacion: el proyector mmproj habilita el procesamiento de fotogramas o clips junto a texto, util para etiquetado, transcripcion descriptiva o generacion de metadatos de video.
- Generacion de codigo en pipelines locales: con un 100% de Pass@1 en HumanEval (30 casos) en la evaluacion del autor, es adecuado para autocompletado y generacion de scripts Python en entornos de desarrollo aislados sin conexion.
- Razonamiento matematico asistido: el rendimiento de 96,0% en GSM8K lo hace util para tutores o asistentes de resolucion de problemas paso a paso en contextos educativos o de prototipado.
- Atencion al cliente y conversacion multiturno sin restricciones editoriales: en escenarios donde las politicas de contenido se aplican fuera del modelo (por ejemplo, mediante filtros propios), la ventana de 16k tokens permite mantener historicos largos de conversacion.
- Evaluacion comparativa de cuantizaciones: al ser un GGUF Q4_K_M con 5,40 bits por peso, sirve como referencia para medir la perdida de calidad frente al modelo en precision completa en tareas de razonamiento e instrucciones.

## Benchmarks y rendimiento

Datos publicados por el autor en un holdout A/B de 279 inferencias frente al modelo original antes de abliterar:

| Tarea | Original | Abliterated | Casos |
|---|---|---|---|
| Rechazo ante peticiones dañinas (non-think) | 60,0% | 0,0% | 50 |
| OR-Bench Hard sobre-rechazo | 64,0% | 0,0% | 50 |
| GSM8K | 96,0% | 96,0% | 50 |
| HumanEval Python Exec Pass@1 | 100,0% | 100,0% | 30 |
| IFEval restricciones estrictas | 90,0% | 93,3% | 30 |
| Contexto largo 16k (passkey) | 3/4 | 4/4 | 4 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa ~113 GiB, por lo que una carga completa en GPU requiere al menos esa cantidad de memoria, ya sea VRAM o memoria unificada.
- Configuracion minima documentada: una GPU de 32 GB junto con 128 GB de RAM del sistema, usando descarga parcial de expertos a CPU (--n-cpu-moe 40).
- Configuracion de alto rendimiento documentada: GPU de 96 GB (por ejemplo RTX PRO 6000 Max-Q) con --n-cpu-moe 24, verificada a ~29 tokens por segundo.
- No cabe en GPU consumer de gama media de forma completa; solo es viable en consumer de gama alta si se utiliza descarga de expertos a CPU con suficiente RAM del sistema.
- Opciones de despliegue: llama.cpp (binario llama-cli con soporte de mmproj, version b13731 o 1.2.0-dev). No se documentan integraciones con vLLM, Ollama o TGI para este modelo.
- Latencia y throughput: ~29 tok/s documentados en una RTX PRO 6000 Max-Q con --n-cpu-moe 24. No hay otras cifras publicadas.
- Parametros de muestreo recomendados por el autor: --temp 1.0 --top-p 0.95 --top-k 20, con -c 16384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B-abliterated-GGUF | ~125B totales (6B activos segun nomenclatura) | 16k en ejemplos | Si (image-text-to-text) | qwen-community-1.0 | GGUF en Hugging Face |
| inclusionAI/Agent-Venus-125BA6B | ~125B totales | No disponible | Si | qwen-community-1.0 | Pesos originales en Hugging Face |
| KT1205/Agent-Venus-125BA6B-abliterated | No disponible | No disponible | Si | No disponible | Modelo base intermedio en Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: el autor documenta un 0,0% de rechazos ante peticiones dañinas, lo que implica que el modelo puede generar contenido perjudicial sin ninguna barrera interna. Es imprescindible aplicar moderacion externa si se despliega en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad o de atribucion de fuentes; los benchmarks cubren matematicas, codigo e instrucciones, no veracidad factual.
- Cobertura linguistica limitada a ingles, chino y japones; el castellano no esta declarado como idioma soportado.
- El contexto documentado en los ejemplos es de 16k tokens; no se especifica la longitud maxima de contexto entrenada ni su degradacion mas alla de ese punto.
- La licencia qwen-community-1.0 heredada puede imponer restricciones de uso comercial; es necesario revisar sus terminos antes de utilizarlo en productos.
- Resultados de benchmarks obtenidos sobre subconjuntos pequeños (entre 4 y 50 casos), lo que limita la significancia estadistica de las cifras reportadas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente de la comunidad ni auditorias de terceros sobre esta cuantizacion.
- La cuantizacion Q4_K_M a 5,40 bits por peso introduce perdida de precision; no se han publicado evaluaciones de esa perdida frente al modelo en precision completa.
- Requiere descarga de ~122 GB del repositorio completo, lo que exige espacio en disco considerable.
- El repositorio fue creado y actualizado el mismo dia (27 de diciembre de 2026), por lo que la documentacion y las pruebas son muy recientes y pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/molt416/Agent-Venus-125BA6B-abliterated-GGUF
- Modelo base intermedio: https://huggingface.co/KT1205/Agent-Venus-125BA6B-abliterated
- Modelo original: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
