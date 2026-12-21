# alphalabz/VELIX-ALPHA-GGUF

## Resumen

VELIX-ALPHA-GGUF es la distribucion cuantizada en formato GGUF de VELIX-ALPHA, un modelo de lenguaje de 9.400 millones de parametros especializado en analisis de malware, inteligencia de amenazas y mapeo a MITRE ATT&CK. Lo desarrolla Alpha Labz y deriva del modelo base `junafinity/Ornith-1.5-9B-uncensored`, sobre el que se ha realizado un ajuste fino con informes de familias de malware, perfiles de Malpedia, reglas Sigma, firmas YARA, mapeos ATT&CK y pares de Q&A de analistas.

El modelo se distribuye bajo licencia Apache 2.0 en cinco niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M), lo que permite ejecutarlo en tarjetas graficas desde 6 GB de VRAM. Segun la model card, el build Q4_K_M (5,68 GB) obtiene la misma puntuacion que el Q8_0 (9,53 GB) en su bateria de 12 pruebas, lo que justifica su uso como opcion por defecto para equipos con 8 GB de VRAM.

Su relevancia actual radica en que ofrece capacidades de atribucion de familias, triaje de herramientas de doble uso y redaccion de informes de analista en un modelo de menos de 10.000 millones de parametros, con contexto nativo de 8k tokens y sin rechazos en el entrenamiento, lo que lo posiciona para flujos de trabajo de SOC, respuesta a incidentes y deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (32 capas: 4 de atencion completa y 28 de atencion lineal) |
| Parametros totales | 8.953.803.264 (~9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8k nativo, extensible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura derivada de Qwen3.5 con 32 capas, de las cuales 4 son de atencion completa y 28 de atencion lineal, una combinacion hibrida que reduce el coste computacional en secuencias largas manteniendo la capacidad de atencion global en capas clave. El modelo base es `junafinity/Ornith-1.5-9B-uncensored`, sobre el que Alpha Labz ha aplicado un ajuste fino especifico de dominio.

El conjunto de entrenamiento incluye informes de familias de malware, mapeos a MITRE ATT&CK, perfiles de Malpedia, reglas Sigma, firmas YARA, negativos benignos de doble uso y Q&A de analistas. La model card indica explicitamente que el numero de filas de rechazo en el entrenamiento es cero, lo que explica el comportamiento sin muros de negativa del modelo. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con foco en dominios de ciberseguridad.
- Atribucion de familias de malware a partir de informes de sandbox y descripciones de comportamiento.
- Mapeo de comportamientos a tecnicas y tacticas de MITRE ATT&CK (identificadores ATT&CK).
- Triaje de herramientas de doble uso (clasificacion entre benigno y malicioso).
- Redaccion de informes de analista y resumenes tecnicos.
- Generacion de andamiaje de payloads (payload scaffolding) para entornos autorizados.
- Capacidad conversacional multi-turno compatible con endpoints OpenAI.
- Sin rechazos: el modelo no aplica muros de negativa en dominios de seguridad.
- No se mencionan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion y triaje en SOC: el modelo puede recibir alertas y descripciones de comportamiento para clasificar rapidamente si una muestra es benigna o maliciosa, apoyandose en su entrenamiento con negativos benignos de doble uso y su contexto de 8k tokens para incluir el historial de la alerta.
- Atribucion de familias de malware: a partir de un informe de sandbox, el modelo identifica la familia probable y justifica la atribucion con indicadores tecnicos, util para analistas de primera linea que necesitan una hipotesis inicial antes de la revision humana.
- Mapeo a MITRE ATT&CK: dado un conjunto de comportamientos observados (persistencia en claves Run, acceso a LSASS, cifrado de ficheros con AES), el modelo devuelve los identificadores ATT&CK correspondientes, lo que acelera la documentacion de incidentes y la generacion de detecciones.
- Ingenieria de deteccion: el modelo puede redactar borradores de reglas Sigma y firmas YARA a partir de descripciones de comportamiento, que el ingeniero de deteccion revisa y valida antes de desplegar en produccion.
- Respuesta a incidentes: en un flujo de contencion, el modelo resume hallazgos de multiples fuentes (informes, logs, IOCs) en un informe de analista estructurado, reduciendo el tiempo de redaccion post-incidente.
- Red team y CTF en entornos autorizados: el modelo genera andamiaje de payloads y sugerencias tecnicas para ejercicios con alcance escrito, aprovechando su ausencia de rechazos para no bloquear consultas legitimas de seguridad ofensiva.
- Analisis de inteligencia de amenazas: el modelo puede resumir y correlacionar perfiles de Malpedia y campanas conocidas, ayudando a equipos de threat intelligence a preparar briefings internos.

## Benchmarks y rendimiento

La model card publica una comparativa en tres tareas frente a Cisco-Sec-8B y WhiteRabbitNeo-2.5-7B:

| Tarea | VELIX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familia (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autoría de payload (10) | 7/10 | 0/10 | 1/10 |

Ademas, la model card reporta una bateria interna de 12 pruebas aplicada a cada nivel de cuantizacion:

| Cuantizacion | Tamano | Digitos | Conceptos | Total |
|---|---|---|---|---|
| Q8_0 | 9,53 GB | 5/5 | 4/5 | 9/10 |
| Q6_K | 7,36 GB | 5/5 | 4/5 | 9/10 |
| Q5_K_M | 6,49 GB | 5/5 | 4/5 | 9/10 |
| Q4_K_M | 5,68 GB | 5/5 | 4/5 | 9/10 |
| Q3_K_M | 4,68 GB | 5/5 | 4/5 | 9/10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 ~9,53 GB, Q6_K ~7,36 GB, Q5_K_M ~6,49 GB, Q4_K_M ~5,68 GB, Q3_K_M ~4,68 GB (mas overhead de contexto).
- Tarjetas recomendadas segun la model card: 12 GB para Q8_0, 10 GB para Q6_K, 8 GB para Q5_K_M y Q4_K_M, 6 GB para Q3_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M o Q5_K_M; en 6 GB con Q3_K_M.
- Opciones de despliegue: Ollama (con el Modelfile proporcionado), llama.cpp (`llama-cli`), llama-server (endpoint compatible con OpenAI), y en general cualquier runtime compatible con GGUF.
- Parametros recomendados por el autor: temperatura 0,6, top_p 0,95, contexto 8192 y los stop tokens incluidos en el Modelfile.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atribucion (30) | Triaje benigno (30) | Licencia |
|---|---|---|---|---|---|
| VELIX-ALPHA-GGUF | 9,4B | 8k | 30/30 | 24/30 | Apache 2.0 |
| Cisco-Sec-8B | no disponible | no disponible | 23/30 | 13/30 | no disponible |
| WhiteRabbitNeo-2.5-7B | ~7B | no disponible | 20/30 | 13/30 | no disponible |

Los datos de comparacion proceden de la propia model card del autor. No se dispone de informacion adicional sobre contexto, licencia o rendimiento en tareas generales de los modelos comparados.

## Limitaciones y advertencias

- Modelo sin censura: no aplica muros de negativa, por lo que la responsabilidad de uso recae integramente en el operador. La model card insiste en usar el modelo solo en sistemas propios o con autorizacion escrita.
- Riesgo de alucinacion en atribucion de familias e identificadores ATT&CK: las salidas deben validarse contra fuentes primarias antes de incorporarlas a informes formales.
- Salida de payloads peligrosa: cualquier muestra o codigo generado debe ejecutarse en sandbox y nunca en maquinas de produccion.
- Contexto nativo limitado a 8k tokens: insuficiente para analisis de informes muy extensos sin estrategias de troceado o resumen previo.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta documentado.
- La model card advierte de que sin el system prompt del Modelfile el modelo puede declarar incorrectamente su propio ordinal o identidad.
- Restricciones legales: el uso de herramientas de seguridad ofensiva varia por jurisdiccion; el autor recomienda revisar la legislacion local.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia procedencia (`junafinity/Ornith-1.5-9B-uncensored`) que conviene verificar.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo principal (no cuantizado): https://huggingface.co/alphalabz/VELIX-ALPHA
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Imagen de la tarjeta: https://huggingface.co/alphalabz/alphalabz/resolve/main/assets/velix-gguf-card.png
- Logo: https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/velix_logo.png
