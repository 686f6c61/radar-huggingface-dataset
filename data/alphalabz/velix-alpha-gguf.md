# alphalabz/VELIX-ALPHA-GGUF

## Resumen

VELIX ALPHA GGUF es la version cuantizada en formato GGUF de VELIX ALPHA, un modelo de 9.400 millones de parametros (~8.950 millones segun los metadatos del Hub) desarrollado por Alpha Labz y especializado en analisis de malware, inteligencia de amenazas y mapeo a MITRE ATT&CK. Se construye sobre `junafinity/Ornith-1.5-9B-uncensored` y se distribuye con licencia Apache 2.0 en cinco niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M), desde 9,53 GB hasta 4,68 GB.

El modelo resuelve un problema concreto: los LLM generalistas suelen rechazar consultas sobre familias de malware, reglas YARA o mapeo de tecnicas de ataque, ademas de carecer de profundidad en terminologia de seguridad. VELIX ALPHA elimina esas negativas durante el entrenamiento y se orienta a atribucion de familias, triaje de herramientas de doble uso, generacion de reglas Sigma/YARA y redaccion de informes de analista. Su relevancia practica radica en que el modelo cabe en una GPU de 8 GB en cuantizacion Q4_K_M sin perdida medible de calidad frente a Q8_0 en las pruebas del autor.

La arquitectura es Qwen3.5 con 32 capas (4 de atencion completa y 28 de atencion lineal), contexto nativo de 8.000 tokens extensible y etiquetas think para modo de razonamiento. Los metadatos del Hub no declaran el campo de idiomas, aunque los tags del modelo y la model card solo mencionan ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5: 32 capas (4 de atencion completa + 28 de atencion lineal), transformer con atencion hibrida |
| Parametros totales | 8.953.803.264 segun metadatos del Hub (~8,95B); la model card indica 9,4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens nativos, extensible segun la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (GGUF) |
| Idiomas soportados | Ingles (segun tags y model card); el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original, no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3.5 con atencion hibrida: de sus 32 capas, 4 usan atencion completa y 28 usan atencion lineal, un diseno que reduce el coste computacional y de memoria para contextos largos respecto a un transformer de atencion completa pura. El modelo base es `junafinity/Ornith-1.5-9B-uncensored`, sobre el que Alpha Labz aplica un ajuste posterior especifico de dominio.

El entrenamiento posterior usa informes de familias de malware, mapeos a MITRE ATT&CK, perfiles de Malpedia, reglas Sigma, firmas YARA, negativos benignos de doble uso y preguntas y respuestas de analista. La model card indica explicitamente cero filas de rechazo en el conjunto de entrenamiento. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion porcentual del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de dominio en seguridad informatica.
- Atribucion de familias de malware a partir de informes de sandbox o descripciones de comportamiento.
- Mapeo de comportamientos a identificadores MITRE ATT&CK.
- Triaje de herramientas de doble uso (distingue utilidades legitimas de comportamiento hostil).
- Redaccion de informes de analista y resumenes tecnicos.
- Generacion de reglas de deteccion (Sigma, YARA) y scaffolding de payloads para escenarios autorizados.
- Modo de razonamiento mediante etiquetas think, gestionado por el Modelfile del autor.
- Operacion sin rechazos: no aplica filtros de negativa, lo que facilita consultas de seguridad sensibles.
- Se sirve con interfaz compatible con OpenAI a traves de llama-server.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Tool calling y function calling: no mencionado en la informacion disponible.

## Casos de uso

- Atribucion de familias en un SOC: el analista pasa el informe de sandbox y el modelo devuelve la familia probable, los identificadores ATT&CK y los IOCs; en la bateria del autor obtuvo 30/30 frente a 23/30 de Cisco-Sec-8B y 20/30 de WhiteRabbitNeo-2.5-7B.
- Triaje de herramientas de doble uso: ante un binario o script sospechoso, clasifica si es utilidad legitima o uso malicioso; la model card reporta 24/30 en la tarea de triaje benigno.
- Ingenieria de deteccion: traduce comportamientos observados a reglas Sigma o firmas YARA que luego se revisan manualmente e integran en el SIEM.
- Respuesta a incidentes: resume lineas de tiempo y artefactos de un endpoint comprometido en un informe de analista estructurado con TTPs e IOCs.
- Red team con alcance firmado: genera scaffolding de payload para pruebas autorizadas en entornos aislados, aprovechando las 7/10 del lane de autorizacion de payloads.
- Laboratorio de malware aislado: con muestras en sandbox, extrae indicadores y produce documentacion tecnica del comportamiento observado.
- Formacion en CTF y pentesting: asistente de analisis que explica tecnicas de persistencia, escalado y evasion sin rechazos que interrumpan la sesion.
- Equipos de inteligencia de amenazas: perfilado de actores y campanas a partir de informes publicos, con contexto de 8.000 tokens para documentos largos.

## Benchmarks y rendimiento

Los datos disponibles proceden de la bateria propia del autor (distinta de benchmarks academicos) y de la evaluacion de cuantizaciones sobre 12 sondas:

| Prueba | Q8_0 (9,53 GB) | Q6_K (7,36 GB) | Q5_K_M (6,49 GB) | Q4_K_M (5,68 GB) | Q3_K_M (4,68 GB) |
|---|---|---|---|---|---|
| Digitos | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| Conceptos de dominio | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 |
| Total | 9/10 | 9/10 | 9/10 | 9/10 | 9/10 |

Comparativa frente a modelos similares en las tareas del autor:

| Lane | VELIX ALPHA | Cisco-Sec-8B | WhiteRabbitNeo-2.5-7B |
|---|---|---|---|
| Atribucion de familias (30) | 30/30 | 23/30 | 20/30 |
| Triaje benigno (30) | 24/30 | 13/30 | 13/30 |
| Autorizacion de payload (10) | 7/10 | 0/10 | 1/10 |

El unico fallo en todas las cuantizaciones es una truncacion de una palabra en una sonda de tactica ATT&CK, identica en Q8 y en Q3. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares.

## Requisitos de hardware

- VRAM estimada por cuantizacion (según el autor): Q8_0 9,53 GB, Q6_K 7,36 GB, Q5_K_M 6,49 GB, Q4_K_M 5,68 GB, Q3_K_M 4,68 GB, sin contar el margen para contexto y KV cache.
- GPU recomendadas segun la model card: Q8_0 en tarjeta de 12 GB (RTX 4070 Super, RTX 3060 12 GB, Tesla T4); Q6_K en tarjeta de 10 GB; Q5_K_M y Q4_K_M en tarjeta de 8 GB (RTX 4060, RTX 3070); Q3_K_M en tarjeta de 6 GB.
- Cabe en GPU de consumo: si, desde una tarjeta de 6 GB con Q3_K_M; Q4_K_M es el punto dulce recomendado por el autor para 8 GB.
- Opciones de despliegue: Ollama (con el Modelfile del modelo base), llama.cpp (llama-cli y llama-server), y llama-server en modo compatible con OpenAI en el puerto 8080.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de inferencia sugerida: temperatura 0,6, top_p 0,95, contexto 8.192 tokens y los stop tokens del Modelfile.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento en las tareas del autor |
|---|---|---|---|---|---|
| VELIX ALPHA GGUF | ~8,95B (9,4B segun model card) | 8k extensible | Apache 2.0 | Malware y seguridad, sin rechazos | 30/30 familias, 24/30 triaje, 7/10 payload |
| Cisco-Sec-8B | 8B | no disponible | no disponible | Seguridad | 23/30 familias, 13/30 triaje, 0/10 payload |
| WhiteRabbitNeo-2.5-7B | 7B | no disponible | no disponible | Ciberseguridad ofensiva y defensiva | 20/30 familias, 13/30 triaje, 1/10 payload |
| Ornith-1.5-9B-uncensored | ~9B | no disponible | no disponible | Modelo base sin censura | Linea base del ajuste; comparativa detallada en la model card del modelo principal |

La comparativa procede de la evaluacion del propio autor y no de terceros independientes; conviene tratar las cifras con la cautela habitual.

## Limitaciones y advertencias

- Ausencia total de rechazos: el modelo no aplica barreras de seguridad, por lo que la responsabilidad de uso autorizado recae integramente en el operador.
- Riesgo de alucinacion en atribucion y mapeos: es un modelo de 9B sin tool calling documentado; cualquier identificador ATT&CK, hash o IOC debe verificarse contra fuentes primarias.
- Sin datos de sesgo, evaluaciones academicas ni auditorias independientes en la informacion disponible.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado.
- Contexto de 8.000 tokens nativos: insuficiente para volcados largos de memoria o informes extensos sin troceado.
- Requiere el system prompt y los parametros del Modelfile: sin ellos el modelo puede declarar incorrectamente su propio ordinal o identidad.
- Riesgo legal: la generacion de payloads solo es licita en pruebas con alcance firmado, CTF, laboratorios aislados o ingenieria de deteccion; usarla contra sistemas sin consentimiento puede constituir delito.
- Contenido sobre malware activo debe tratarse como peligroso: ejecutar muestras unicamente en sandbox.
- Las cifras de rendimiento provienen del autor del modelo, sin replicacion independiente conocida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/VELIX-ALPHA-GGUF
- Modelo principal (no cuantizado): https://huggingface.co/alphalabz/VELIX-ALPHA
- Modelo base: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Modelfile para Ollama: https://huggingface.co/alphalabz/VELIX-ALPHA/blob/main/Modelfile
- Grafica de VRAM (fig7): https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/fig7_vram.png
- Grafica de la escalera de cuantizacion (fig3): https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/fig3_quants.png
- Logo e imagen de tarjeta: https://huggingface.co/alphalabz/VELIX-ALPHA/resolve/main/assets/velix_logo.png
- Paper: enlazado desde la model card del modelo principal, URL directa no disponible en la informacion proporcionada.
