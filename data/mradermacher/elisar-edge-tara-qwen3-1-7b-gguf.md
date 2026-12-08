# mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF

## Resumen

ELISAR-Edge-TARA-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo sallani/ELISAR-Edge-TARA-Qwen3-1.7B, un ajuste fino (LoRA) del modelo base Qwen3-1.7B de Alibaba, especializado en ciberseguridad para sistemas embebidos y entornos de automocion, IoT e ICS (sistemas de control industrial). El modelo esta orientado a tareas de analisis de amenazas y evaluacion de riesgos (TARA, Threat Analysis and Risk Assessment) conforme al estandar ISO 21434, el marco normativo de ciberseguridad para vehiculos. Esta publicado por mradermacher, un conocido cuantizador de la comunidad que genera versiones GGUF de modelos populares para su uso con llama.cpp y herramientas compatibles.

El modelo original parte de Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros con licencia Apache 2.0, y ha sido ajustado mediante LoRA sobre datos especificos de ciberseguridad. La model card lo etiqueta como "uncensored" y "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo ante consultas sensibles, algo habitual en modelos de seguridad ofensiva y defensiva. Los idiomas declarados son ingles y frances.

La relevancia de esta ficha radica en que combina un modelo pequeno (1.7B parametros), apto para despliegue en hardware modesto e incluso en el edge, con un dominio muy especializado y regulado como es la ciberseguridad automotriz bajo ISO 21434. El repositorio GGUF incluye 12 cuantizaciones estaticas desde Q2_K (0.9 GB) hasta f16 (3.5 GB), lo que facilita su ejecucion en CPU, GPUs de consumo y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con ajuste LoRA |
| Parametros totales | 1.720.574.976 (1.7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |
| Tamano del repositorio | 16.0 GB |
| Modelo base | sallani/ELISAR-Edge-TARA-Qwen3-1.7B (a su vez basado en Qwen3-1.7B) |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso decoder-only de la familia Qwen3. Sobre este modelo base se aplico un ajuste fino mediante LoRA (Low-Rank Adaptation) para especializarlo en tareas de ciberseguridad: analisis de amenazas, modelado de riesgos y evaluacion TARA conforme a ISO 21434, con enfasis en automocion, IoT e ICS. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

El modelo ha sido sometido a un proceso de "abliteration", una tecnica que identifica y elimina las direcciones de activacion asociadas a los rechazos de seguridad, de modo que el modelo responde sin las negativas tipicas ante consultas de seguridad ofensiva. Esta caracteristica, junto con la etiqueta "uncensored", implica que el modelo puede generar contenido que otros modelos rechazarian, lo que exige un uso responsable. El repositorio GGUF contiene unicamente cuantizaciones estaticas; segun la model card, no hay cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles y frances, orientada a dominios tecnicos de ciberseguridad.
- Analisis de amenazas (threat modeling) y evaluacion de riesgos (risk assessment) conforme a ISO 21434.
- Razonamiento sobre escenarios de ciberseguridad en automocion, IoT y sistemas de control industrial (ICS).
- Generacion de documentacion TARA: identificacion de activos, amenazas, vulnerabilidades y medidas de mitigacion.
- Modo sin censura (abliterated): responde a consultas de seguridad ofensiva sin rechazos.
- Soporte de conversacion multi-turno (pipeline conversacional).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento extendido (thinking mode) mas alla del que pueda heredar del modelo base Qwen3; no disponible.

## Casos de uso

- Analisis TARA automatizado: el modelo puede generar borradores de evaluaciones de riesgo conforme a ISO 21434 a partir de la descripcion de un componente o sistema embebido, identificando activos, amenazas y niveles de riesgo. Es adecuado por su especializacion en el dominio y su bajo coste computacional.
- Documentacion de ciberseguridad automotriz: redaccion de informes de amenazas, matrices de riesgo y planes de mitigacion para equipos de ingenieria que trabajan bajo la normativa UNECE R155 e ISO 21434.
- Asistente de analisis de vulnerabilidades en IoT/ICS: el modelo puede ayudar a razonar sobre superficies de ataque en dispositivos conectados y proponer contramedidas, ejecutandose en local gracias a su tamano reducido.
- Despliegue en el edge: con cuantizaciones de 0.9 a 1.4 GB, puede ejecutarse en dispositivos con recursos limitados (Raspberry Pi, mini-PC, portatiles sin GPU) mediante llama.cpp u Ollama, lo que permite asistencia de ciberseguridad offline en entornos air-gapped.
- Formacion y concienciacion: generacion de escenarios de ataque y ejercicios de mesa para equipos de seguridad, aprovechando el modo sin censura para cubrir tecnicas ofensivas sin restricciones.
- Prototipado rapido de pipelines de seguridad: al ser un modelo pequeno y con licencia Apache 2.0, sirve para validar flujos de analisis de riesgo antes de escalar a modelos mayores o integrarlo en herramientas internas.
- Traduccion tecnica ingles-frances en contextos de ciberseguridad: el modelo declara soporte para ambos idiomas, util en equipos europeos de automocion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~0.9 GB
  - Q3_K_M: ~1.0 GB
  - IQ4_XS / Q4_K_S / Q4_K_M: ~1.1-1.2 GB
  - Q5_K_M: ~1.4 GB
  - Q6_K: ~1.5 GB
  - Q8_0: ~1.9 GB
  - f16: ~3.5 GB
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB), e incluso en GPUs con 4-6 GB de VRAM usando cuantizaciones Q4 o inferiores.
- Ejecutable en CPU pura: con cuantizaciones Q4 (1.2 GB) funciona en portatiles y mini-PC; en Raspberry Pi 4/5 es viable con Q2_K o Q3_K_S, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para los pesos originales en safetensors, transformers con vLLM o TGI (aunque el modelo es pequeno y vLLM puede ser excesivo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (1.7B parametros), se espera una generacion fluida en GPU de consumo y aceptable en CPU con cuantizaciones bajas, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| ELISAR-Edge-TARA-Qwen3-1.7B-GGUF | 1.7B | no disponible | Ciberseguridad ISO 21434 (auto/IoT/ICS) | Apache 2.0 | GGUF |
| Qwen3-1.7B (base) | 1.7B | no disponible | Generalista | Apache 2.0 | safetensors, GGUF |
| Modelos de seguridad generalistas (p. ej. variantes de Llama/Mistral ajustadas) | 7B-8B tipicamente | variable | Ciberseguridad general | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa de rendimiento con alternativas. La comparativa se limita a parametros, licencia y especializacion. El modelo se distingue por su enfoque especifico en ISO 21434 y su tamano reducido, que lo hace desplegable en el edge, frente a alternativas generalistas de mayor tamano.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": puede generar contenido ofensivo o sensible sin rechazos; requiere supervision humana y politicas de uso claras en produccion.
- Riesgo de alucinacion: como todo modelo de 1.7B, puede inventar referencias normativas, clausulas de ISO 21434 o detalles tecnicos; no debe usarse como fuente normativa sin verificacion.
- Solo soporta ingles y frances; no hay soporte declarado de castellano, lo que limita su uso en equipos hispanohablantes sin traduccion previa.
- Longitud de contexto no documentada; no se debe asumir una ventana larga para documentos extensos.
- El ajuste LoRA sobre un modelo de 1.7B limita la profundidad de razonamiento en comparacion con modelos mayores; adecuado para borradores y asistencia, no para dictamenes de seguridad definitivos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado en contextos regulados (homologacion ISO 21434) recae en el usuario.
- El repositorio GGUF solo contiene cuantizaciones estaticas; no hay versiones con imatrix, lo que puede afectar ligeramente a la calidad en cuantizaciones muy bajas (Q2_K, Q3_K_S).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines agenticos complejos sin verificacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ELISAR-Edge-TARA-Qwen3-1.7B-GGUF
- Modelo base (ajuste LoRA): https://huggingface.co/sallani/ELISAR-Edge-TARA-Qwen3-1.7B
- Pagina de overview del cuantizador: https://hf.tst.eu/model#ELISAR-Edge-TARA-Qwen3-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
