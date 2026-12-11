# Mia-AiLab/Cyber-Frost-35B-EXL3-v2-12GB

## Resumen

Cyber-Frost-35B-EXL3-v2-12GB es una cuantizacion EXL3 de segunda generacion del modelo base Blackfrost-AI/Cyber-Frost-35B, un modelo de lenguaje de arquitectura MoE (mezcla de expertos) orientado a flujos de trabajo de ciberseguridad. La publica Mia-AiLab, laboratorio especializado en cuantizacion con el pipeline EXL3 v2, y esta pensada para ejecutarse con ExLlamaV3 (v1.7.1 o superior) y TabbyAPI sobre GPU de consumo. El objetivo es claro: ofrecer un modelo especializado en seguridad con un peso en VRAM de unos 10,15 GiB para pesos de texto, lo que permite desplegarlo en tarjetas graficas de 12 GB.

La relevancia de esta version radica en su calibracion especifica sobre tareas de seguridad y en el uso de una tabla Engram cuantizada de 9,84 GiB que vive en RAM del host y se mapea en memoria automaticamente, reduciendo drasticamente el espacio en disco y GPU frente a la version BF16 (40,96 GiB). El autor reporta una divergencia KL global de 0,0556 frente al modelo BF16 de referencia, con un 92,28% de acuerdo Top-1 y un incremento de perplejidad de solo el 0,25% sobre 59.937 tokens de asistente reservados para evaluacion.

El modelo conserva el paquete multimodal y especulativo del original: torre de vision en BF16 (0,83 GiB) y cabeza de borrador MTP cuantizada (0,42 GiB). Esto lo convierte en una opcion practica para entornos donde se necesita un asistente de seguridad con vision y decodificacion especulativa en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tag qwen4_moe; cuantizacion EXL3 v2 |
| Parametros totales | 6.313.101.808 (segun safetensors del repo; el nombre comercial indica 35B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 2.0 bpw (esta release); la serie incluye tambien 2.5 bpw y 4.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 (tag qwen4_moe) con 35B de parametros nominales, especializado mediante calibracion en flujos de ciberseguridad. La version aqui descrita es una cuantizacion EXL3 v2 realizada por Mia-AiLab con un pipeline propio que combina un esquema de cuantizacion por capas y una tabla Engram comprimida. La cuantizacion se situa en 2.0 bits por peso (bpw), lo que reduce los pesos de texto a 10,15 GiB en GPU y la tabla Engram a 9,84 GiB en RAM del host, frente a los 40,96 GiB en BF16 del modelo original.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card si documenta la evaluacion de fidelidad de la cuantizacion: divergencia KL completa sobre vocabulario con 60 conversaciones reservadas y 59.937 tokens de asistente, con resultados por dominio (herramientas, matematicas, codigo, chat general y ciberseguridad). La innovacion tecnica destacable es la integracion de decodificacion especulativa mediante una cabeza MTP cuantizada, que acelera la generacion sin sacrificar el acuerdo con el modelo BF16.

## Capacidades

- Generacion de texto y razonamiento general, con especial enfasis en dominios de ciberseguridad.
- Generacion de codigo, con un rendimiento medido de 90,99% de acuerdo Top-1 frente a BF16 en el dominio de codigo.
- Razonamiento matematico, con 94,62% de acuerdo Top-1 en el dominio de matematicas.
- Soporte de tool calling y function calling, evidenciado por el dominio "Tools (Single)" con 97,47% de acuerdo Top-1.
- Capacidades multimodales de vision gracias a la torre de vision BF16 incluida en el paquete.
- Decodificacion especulativa mediante cabeza MTP cuantizada, integrada en ExLlamaV3.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de alertas de seguridad: el modelo puede procesar descripciones de incidentes y generar resumenes tecnicos o hipotesis de causa raiz, aprovechando su calibracion especifica en ciberseguridad (aunque es el dominio con mayor divergencia KL, 0,1262).
- Generacion de reglas de deteccion: a partir de indicadores de compromiso o trazas, el modelo puede redactar reglas Sigma o YARA, apoyandose en su capacidad de codigo y su conocimiento del dominio.
- Asistente de triaje en SOC: con tool calling, puede consultar APIs de enriquecimiento de IOC y encadenar varios pasos de razonamiento para clasificar alertas.
- Revision de codigo con foco en seguridad: el modelo puede analizar fragmentos de codigo en busca de patrones vulnerables y proponer parches, con un acuerdo Top-1 del 90,99% frente a BF16 en generacion de codigo.
- Documentacion tecnica de incidentes: redaccion de informes post-mortem y runbooks a partir de notas y logs, con contexto suficiente para conversaciones multi-turno (longitud de contexto no disponible).
- Despliegue en estaciones de trabajo con GPU de 12 GB: al caber en tarjetas de consumo, permite tener un asistente de seguridad local sin enviar datos sensibles a la nube.
- Analisis de capturas o imagenes de paneles de administracion: la torre de vision permite interpretar capturas de pantalla de herramientas de seguridad y extraer informacion relevante.

## Benchmarks y rendimiento

La model card no incluye benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Los datos publicados son de fidelidad de cuantizacion y throughput, que se recogen a continuacion.

| Metrica | Valor |
|---|---|
| Divergencia KL global vs BF16 | 0,0556 |
| Acuerdo Top-1 global | 92,28% |
| Delta de perplejidad global | +0,25% |
| Tokens evaluados | 59.937 |
| KL en Tools (Single) | 0,0253 |
| KL en Matematicas | 0,0365 |
| KL en Generacion de codigo | 0,0551 |
| KL en Chat general | 0,0765 |
| KL en Ciberseguridad | 0,1262 |

| Carga de trabajo | Throughput (1x RTX PRO 6000) |
|---|---|
| Decodificacion 1 usuario | 239,7 tok/s |
| Decodificacion 4 usuarios | 657,5 tok/s (164,4 tok/s por usuario) |
| Decodificacion 8 usuarios | 1069,5 tok/s (133,7 tok/s por usuario) |
| Prefill 2K | 19.380 tok/s |
| Prefill 8K | 21.873 tok/s |

## Requisitos de hardware

- VRAM: 10,15 GiB para pesos de texto, mas cache KV; encaja en GPU de 12 GB.
- RAM del sistema: 16 GB o mas recomendados; la tabla Engram de 9,84 GiB se mapea en memoria desde el host.
- GPU recomendadas: RTX PRO 6000 (mediciones oficiales); cualquier GPU con 12 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 5070).
- Opciones de despliegue: ExLlamaV3 v1.7.1 o superior y TabbyAPI construido sobre ExLlamaV3 v1.7.1 o superior.
- Latencia y throughput: 239,7 tok/s en decodificacion de un usuario y 21.873 tok/s en prefill de 8K sobre RTX PRO 6000; tiempo de carga de 36,0 s.
- Espacio en disco: 21,70 GiB totales del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-EXL3-v2-12GB (este) | 6.313.101.808 en safetensors; 35B nominales | no disponible | EXL3 v2 2.0 bpw | Apache 2.0 | 10,15 GiB GPU, KL 0,0556 |
| Cyber-Frost-35B-EXL3-v2-16GB | 35B nominales | no disponible | EXL3 v2 2.5 bpw | Apache 2.0 | 12,03 GiB GPU, KL 0,0320, 94,14% Top-1 |
| Cyber-Frost-35B-EXL3-v2-24GB | 35B nominales | no disponible | EXL3 v2 4.0 bpw | Apache 2.0 | 17,65 GiB GPU, KL 0,0118, 96,55% Top-1 |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | 35B nominales | no disponible | BF16 | no disponible | Referencia de calidad, 40,96 GiB tabla Engram |

## Limitaciones y advertencias

- La cuantizacion a 2.0 bpw introduce perdida de fidelidad, especialmente en el dominio de ciberseguridad (KL 0,1262 y 88,05% Top-1), el mas degradado de la evaluacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en dominios tecnicos donde el modelo puede inventar indicadores, reglas o referencias.
- La longitud de contexto no esta documentada, por lo que no se puede garantizar el rendimiento en conversaciones largas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- Los idiomas soportados no estan documentados; el rendimiento fuera del ingles es incierto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Blackfrost-AI/Cyber-Frost-35B antes de desplegar en produccion.
- Requiere ExLlamaV3 v1.7.1 o superior; no es compatible con otros motores de inferencia como llama.cpp, vLLM u Ollama sin conversion adicional.
- El modelo no ha publicado benchmarks academicos estandar, por lo que la comparacion con alternativas de la misma categoria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-12GB
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Version 16GB de la serie: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-16GB
- Version 24GB de la serie: https://huggingface.co/Mia-AiLab/Cyber-Frost-35B-EXL3-v2-24GB
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil de Mia-AiLab: https://huggingface.co/Mia-AiLab
- Referencia en Hype (ML/AI News): https://hype.replicate.dev/
