# alphalabz/VELIX-ALPHA-GGUF

## Resumen

VELIX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF de VELIX-ALPHA, un modelo de analisis de malware de 9.4B de parametros (8.953.803.264 segun los metadatos del Hub) desarrollado por alphalabz (Alpha Labz). Deriva de `junafinity/Ornith-1.5-9B-uncensored` mediante un proceso de ajuste orientado a tareas de seguridad, y esta disenado para atribucion de familias de malware, mapeo de tecnicas MITRE ATT&CK, triaje de herramientas de doble uso y redaccion de informes de analista, todo ello sin rechazos por politica de contenido. El repositorio publica cinco builds cuantizadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M) que cubren desde tarjetas graficas de 6 GB hasta 12 GB de VRAM.

Su relevancia actual reside en dos elementos. Por un lado, la arquitectura heredada de la familia Qwen3.5, con 32 capas de las cuales 4 son de atencion completa y 28 de atencion lineal, lo que reduce el coste computacional del contexto frente a un transformer denso equivalente. Por otro, su estrategia de cuantizacion publicada: el autor documenta una bateria propia de 12 pruebas ("probe battery") en la que Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 obtienen la misma puntuacion (9/10), lo que justifica el uso de Q4_K_M (5,68 GB) como build recomendada por relacion tamano-calidad.

El modelo acumula 6.775 descargas y 3 likes desde su creacion el 20 de noviembre de 2026, con ultima actualizacion el 29 de diciembre de 2026. La informacion disponible es la de la model card y los metadatos del Hub; no se ha publicado informacion sobre el proceso de entrenamiento mas alla de la descripcion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida: 32 capas, 4 de atencion completa y 28 de atencion lineal |
| Parametros totales | 9.4B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | No aplica: modelo denso, no MoE |
| Longitud de contexto | 8k nativo, ampliable |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M |
| Idiomas soportados | Ingles (segun la model card; los metadatos del Hub no detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`), cinco ficheros por build |
| Modelo base | junafinity/Ornith-1.5-9B-uncensored |
| Tamano del repo | 33,7 GB |
| Tarea (pipeline) | text-generation, conversacional |

Detalle de las builds cuantizadas:

| Cuantizacion | Fichero | Tamano | Bits por peso | VRAM objetivo |
|---|---|---|---|---|
| Q8_0 | `velix-alpha-Q8_0.gguf` | 9,53 GB | 8,5 | Tarjeta de 12 GB |
| Q6_K | `velix-alpha-Q6_K.gguf` | 7,36 GB | 6,6 | Tarjeta de 10 GB |
| Q5_K_M | `velix-alpha-Q5_K_M.gguf` | 6,49 GB | 5,6 | Tarjeta de 8 GB |
| Q4_K_M | `velix-alpha-Q4_K_M.gguf` | 5,68 GB | 4,8 | Tarjeta de 8 GB |
| Q3_K_M | `velix-alpha-Q3_K_M.gguf` | 4,68 GB | 3,4 | Tarjeta de 6 GB |

## Arquitectura y entrenamiento

VELIX-ALPHA emplea la arquitectura de la familia Qwen3.5 en configuracion hibrida: 32 capas en total, de las cuales 4 utilizan atencion completa y 28 atencion lineal. La atencion lineal sustituye la complejidad cuadratica de la atencion estandar por una complejidad lineal respecto a la longitud de secuencia, lo que explica que el autor pueda mantener un contexto nativo de 8k con un coste de memoria contenido y ofrecer builds manejables en tarjetas de 6-8 GB. No hay datos publicados sobre el numero exacto de cabezas de atencion, dimension de embedding, funcion de activacion ni si el ajuste empleo tecnicas de RLHF o DPO; la model card no las menciona.

El entrenamiento se realizo partiendo del modelo `junafinity/Ornith-1.5-9B-uncensored`. La composicion del dataset descrita incluye informes de familias de malware, mapeos ATT&CK, perfiles de Malpedia, reglas Sigma, firmas YARA, negativos benignos de herramientas de doble uso y preguntas y respuestas de analistas. El autor declara explicitamente cero filas de rechazo en el entrenamiento ("refusal rows: zero"), lo que da lugar a un modelo sin barrera de negativa. No se especifica el numero de tokens de entrenamiento, la mezcla proporcional del dataset ni la existencia de fases de ajuste supervisado o preferencias. Por tanto, no hay datos disponibles sobre innovaciones tecnicas adicionales como decodificacion especulativa, RoPE extendido, atencion lineal personalizada o tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Atribucion de familias de malware a partir de informes de sandbox o descripciones de comportamiento.
- Mapeo de comportamiento observado a identificadores y tacticas MITRE ATT&CK.
- Triaje de herramientas de doble uso (payload scaffolding, utilidades administrativas, ofuscadores) distinguiendo uso legitimo de uso malicioso.
- Redaccion de resumenes e informes de analista.
- Uso de contexto de seguridad: perfiles de Malpedia, reglas Sigma y firmas YARA como material de entrada.
- Generacion de scaffolding de payload en contextos autorizados (el autor reporta 7/10 en su prueba de payload authoring frente a 0/10 y 1/10 de los modelos comparados).
- Ausencia de rechazos por politica de contenido (comportamiento "uncensored").
- Compatibilidad con endpoints OpenAI mediante `llama-server`.
- No consta soporte de tool calling, function calling, agentes, capacidades multimodales, vision, audio ni modo de razonamiento explicito; la informacion disponible no menciona ninguna de estas funciones.

## Casos de uso

- Triaje de alertas en SOC: el modelo recibe el resumen de una alerta o un extracto de telemetria y devuelve la familia de malware probable, los identificadores ATT&CK aplicables y los indicadores clave. La ventana de 8k cubre el volumen tipico de un informe de sandbox.
- Redaccion de informes de incidente: a partir de los datos del triaje, genera el resumen ejecutivo y la seccion tecnica del informe, reduciendo el tiempo de documentacion en respuesta a incidentes.
- Ingenieria de deteccion: se le proporcionan descripciones de comportamiento observadas y devuelve mapeos ATT&CK que el ingeniero usa como punto de partida para escribir reglas Sigma o firmas YARA, con el modelo como asistente de clasificacion, no como generador de reglas finales.
- Identificacion de familias en laboratorio de malware: en un entorno aislado, un analista maldev adjunta notas de analisis dinamico y pide atribucion y caracteristicas diferenciales frente a familias similares.
- Pruebas de penetracion con alcance autorizado: generacion de scaffolding de payload y utilidades de prueba dentro de un documento de alcance escrito, donde el autor documenta 7/10 en su bateria de autorizacion de payloads.
- Formacion y CTF: escenarios controlados de analisis forense donde se necesita un asistente que no se niegue a discutir tecnicas ofensivas con fines educativos.
- Enriquecimiento de threat intelligence: clasificacion de muestras descritas en boletines o informes externos en tacticas ATT&CK para construir un perfil de actor.

## Benchmarks y rendimiento

El autor publica resultados de dos baterias: una comparativa frente a otros modelos de seguridad y una bateria propia de 12 pruebas ("probe battery") aplicada a cada build cuantizada.

Comparativa de tareas declarada por el autor:

| Prueba | VELIX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Authoring de payload (10) | 7/10 | 0/10 | 1/10 |

Calidad por cuantizacion (bateria de 12 pruebas del autor):

| Cuantizacion | Tamano | Digitos | Conceptos | Total |
|---|---|---|---|---|
| Q8_0 | 9,53 GB | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 5/5 | 4/5 | 9/10 |

El autor atribuye el unico fallo de cada build a un truncado de una palabra en una sonda de tactica ATT&CK, identico en Q8 y en Q3. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son evaluaciones propias del autor, no verificadas externamente.

## Requisitos de hardware

- VRAM para inferencia: Q3_K_M unos 4,68 GB de pesos (tarjeta de 6 GB), Q4_K_M y Q5_K_M unos 5,68-6,49 GB (tarjeta de 8 GB), Q6_K unos 7,36 GB (tarjeta de 10 GB) y Q8_0 unos 9,53 GB (tarjeta de 12 GB). Hay que sumar el espacio del KV cache para el contexto de 8k.
- GPU recomendadas: RTX 3060/4060 para Q3_K_M con contexto reducido; RTX 4070, RTX 3080 o similares de 8-10 GB para Q4_K_M y Q5_K_M; RTX 3090/4090 (24 GB), A100 y H100 para Q8_0 con contexto completo y mayor concurrencia.
- Cabe en GPU de consumo: si, desde una tarjeta de 6 GB con Q3_K_M y desde 8 GB con Q4_K_M, que es la build recomendada por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama mediante `Modelfile` incluido por el autor (con temperatura 0,6 y top_p 0,95) y cualquier runtime compatible con GGUF, como LM Studio. vLLM y TGI no aparecen documentados para esta distribucion.
- Latencia y throughput: no disponible. El autor no publica mediciones de tokens por segundo ni latencia.
- Nota de configuracion: el `Modelfile` de Ollama incluye un system prompt y tokens de parada que el autor describe como necesarios para que el modelo no declare incorrectamente su propia posicion o identidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| VELIX-ALPHA-GGUF | 9.4B | 8k nativo, ampliable | Apache-2.0 | 30/30, 24/30 y 7/10 en las pruebas del autor | GGUF en el Hub |
| Cisco-Sec-8B | No disponible en esta ficha | No disponible | No disponible | 23/30, 13/30 y 0/10 en la misma bateria | No disponible |
| WhiteRabbitNeo-2.5-7B | 7B | No disponible | No disponible | 20/30, 13/30 y 1/10 en la misma bateria | No disponible |
| Ornith-1.5-9B-uncensored | ~9B | No disponible | No disponible | No disponible | Modelo base del que deriva VELIX |

Los dos modelos de referencia comparten dominio de seguridad con VELIX-ALPHA, pero solo los datos de las tres pruebas publicadas por el autor permiten comparacion directa. Las cifras de Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B son las reportadas por Alpha Labz en su model card, no comprobaciones independientes.

## Limitaciones y advertencias

- Ausencia de barrera de rechazo: el modelo no se negara a producir contenido ofensivo. El propio autor senala que "la barrera de seguridad es el usuario". Un despliegue descuidado permite obtener codigo de payload o instrucciones de ataque sin filtro.
- Riesgo legal derivado: la generacion de payloads o tecnicas ofensivas puede constituir delito segun la legislacion aplicable si no existe alcance escrito, autorizacion o entorno aislado. El autor advierte explicitamente contra usarlo en sistemas no propios o no autorizados.
- Evaluacion no verificada: todas las pruebas son propias del autor, con muestras pequenas (30, 30 y 10 preguntas en la comparativa; 12 sondas en la bateria por cuantizacion). No hay evaluaciones independientes ni benchmarks estandar.
- Sesgo de dominio: el modelo esta ajustado sobre material de seguridad y puede degradarse en tareas generales o fuera de ingles. La ficha solo documenta ingles; otros idiomas no tienen soporte declarado.
- Alucinacion en datos tecnicos: en tareas de atribucion de familias y mapeo ATT&CK existe riesgo de inventar identificadores válidos pero incorrectos; las salidas deben contrastarse contra fuentes como Malpedia o la matriz ATT&CK.
- Contexto limitado: 8k nativo, ampliable segun el autor, pero sin datos publicados sobre el metodo de extension ni sobre el rendimiento a longitudes superiores.
- Riesgo operativo con muestras: cualquier salida que describa malware activo debe tratarse como peligrosa y ejecutarse solo en sandbox.
- Licencia Apache-2.0: permite uso comercial, pero si el modelo base `junafinity/Ornith-1.5-9B-uncensored` tiene condiciones adicionales, estas no estan documentadas en la informacion disponible y deben verificarse antes de uso comercial.
- Configuracion dependiente de prompt: sin el system prompt del `Modelfile` el modelo puede cometer errores sobre su propia identidad, segun el autor.
- No hay informacion publicada de seguridad, evaluaciones de red teaming ni de sesgos de los modelos base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Repositorio del modelo principal (VELIX-ALPHA): https://huggingface.co/alphalabz/VELIX-ALPHA
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Paper del modelo: no disponible
- Repositorio de codigo o demo: no disponible
