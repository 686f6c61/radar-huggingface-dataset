# itlabsofficial/frankenstein-35b-hybrid

## Resumen

Frankenstein 35B Hybrid es un modelo de lenguaje presentado por itlabsofficial bajo el identificador `frankenstein-gazi-v7-hybrid`. Segun la model card, se trata de una fusión en el espacio de pesos (weight-space fusion) sin entrenamiento adicional, bautizada como MoE-SynapSuture, que combina expertos de Qwen 3.8 180B, Qwen 3.6-35B-A3B y Korpus AI en un único contenedor firmado con Ed25519 con extensión `.gazi` de 16,76 GiB. El modelo se distribuye principalmente para su uso con el motor de escritorio Gazi AI Desktop, disponible para Windows y Linux.

La propuesta del autor se centra en ofrecer capacidades de código y razonamiento con un consumo de recursos reducido: la model card reporta 83,7 tok/s de decodificación en codigo y 69,0 tok/s en chat turco diario sobre una RTX 3050 de 6 GB de portátil con 16 GB de RAM, usando 5,1 GB de VRAM. También declara soporte de visión y MTP (multi-token prediction) integrados, y resultados de 68,0 % en SWE-bench Verified Mini (34/50) y 97,6 % en HumanEval.

La relevancia del modelo radica en su enfoque de despliegue local en hardware de consumo, con licencia Apache 2.0 y etiquetas que apuntan a un uso para programación y turco. No obstante, la información pública disponible es escasa y poco convencional: no hay pipeline declarado, no se listan idiomas en los metadatos y la mayor parte de las cifras proceden exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-SynapSuture (fusión en espacio de pesos sin entrenamiento, según el autor); no se detalla la arquitectura base |
| Parametros totales | 35B (según el nombre del modelo); no disponible el desglose exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye como contenedor `.gazi` de 16,76 GiB) |
| Idiomas soportados | turco e inglés mencionados en la model card; no hay lista oficial en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.gazi` firmado con Ed25519; no se indica disponibilidad de safetensors o GGUF |

## Arquitectura y entrenamiento

Según la model card, el modelo no se entrena: se construye mediante una técnica denominada MoE-SynapSuture, descrita como una fusión en el espacio de pesos (weight-space fusion) que combina los "expertos" más fuertes en código y razonamiento de Qwen 3.8 180B, Qwen 3.6-35B-A3B y Korpus AI en un único contenedor. El resultado se empaqueta en un archivo `.gazi` de 16,76 GiB firmado criptográficamente con Ed25519, pensado para ser cargado por el motor Gazi AI Desktop.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO, algo coherente con un enfoque declarado de zero-training. Tampoco se detalla la arquitectura interna resultante de la fusión (número de expertos, mecanismo de enrutamiento, atención, etc.). La model card menciona soporte integrado de visión (`has_vision: true`) y de MTP o multi-token prediction (`has_mtp: true`), pero sin describir su implementación técnica.

## Capacidades

- Generación de texto y razonamiento general, con énfasis declarado en código y matemáticas.
- Generación y finalización de código, con resultados reportados en HumanEval y HumanEval+.
- Resolución de tareas de ingeniería de software tipo SWE-bench (parcheo de repositorios).
- Capacidades multimodales de visión, según el indicador `has_vision: true` de la model card.
- MTP (multi-token prediction) integrado, según `has_mtp: true`, orientado a acelerar la decodificación.
- Conversación multilingüe, con turco e inglés mencionados explícitamente.
- No se documenta soporte de tool calling, function calling ni flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de programación en local: el modelo está pensado para integrarse en el IDE de escritorio Gazi AI y ofrece autocompletado y generación de código con 83,7 tok/s en una GPU de 6 GB, lo que permite trabajar sin conexión en portátiles modestos.
- Reparación de bugs en repositorios: sus resultados declarados en SWE-bench Verified Mini (68,0 %) sugieren uso para localizar y proponer parches en proyectos Python, aunque conviene validar cada parche con tests.
- Chat diario en turco: con 69,0 tok/s en una RTX 3050, es adecuado para asistentes conversacionales en turco en entornos de bajos recursos.
- Prototipado de funciones y tests unitarios: HumanEval+ al 91,5 % reportado lo hace útil para generar borradores de funciones y casos de prueba que luego se revisan manualmente.
- Análisis de capturas o diagramas: la capacidad de visión declarada permite extraer texto o describir imágenes en flujos de documentación técnica.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al caber en 5,1 GB de VRAM, encaja en equipos de desarrollo con GPUs consumer para tareas de asistencia continua.
- Evaluación comparativa de técnicas de fusión de pesos: investigadores interesados en weight-space fusion pueden usar el contenedor como caso de estudio, siempre que dispongan del motor Gazi AI.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| SWE-bench Verified Mini | 68,0 % (34/50); Django 76 % |
| HumanEval | 97,6 % |
| HumanEval+ | 91,5 % |
| Decodificación en código (RTX 3050 6 GB) | 83,7 tok/s con 5,1 GB VRAM |
| Chat turco diario (RTX 3050 6 GB) | 69,0 tok/s |

Estos datos proceden únicamente de la model card del autor y no se han verificado de forma independiente. No se publican resultados de MMLU, GSM8K ni otras evaluaciones estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,1 GB según la medición del autor en decodificación de código; el contenedor ocupa 16,76 GiB en disco.
- GPU recomendadas: RTX 3050 de 6 GB como mínimo medido; se espera margen en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque no hay cifras publicadas para estas.
- Cabe en GPU consumer: sí, según la model card, en una RTX 3050 de portátil con 16 GB de RAM de sistema.
- Opciones de despliegue: exclusivamente mediante Gazi AI Desktop (Windows y Linux) según la documentación disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 83,7 tok/s en código y 69,0 tok/s en chat turco en el hardware indicado; sin datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Frankenstein 35B Hybrid | 35B (declarados) | no disponible | Apache 2.0 | `.gazi` propietario | Gazi AI Desktop |
| Qwen 3.6-35B-A3B (fuente declarada) | 35B totales, A3B activos | no disponible | no disponible | safetensors/GGUF (habitual) | Hugging Face |
| Qwen 3.8 180B (fuente declarada) | 180B | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a las fuentes citadas por el propio autor, ya que no se dispone de datos verificables de rendimiento frente a alternativas de la misma categoría. No se han publicado comparativas independientes en la información disponible.

## Limitaciones y advertencias

- Los benchmarks y velocidades provienen exclusivamente de la model card del autor; no hay evaluación independiente que los respalde.
- El modelo se distribuye en un contenedor propietario `.gazi` que requiere el motor Gazi AI Desktop; no se ofrece safetensors ni GGUF, lo que limita la portabilidad y la auditoría.
- No se documentan la longitud de contexto, la composición del dataset ni el proceso de fusión con suficiente detalle técnico.
- El enfoque de weight-space fusion sin entrenamiento puede producir comportamientos impredecibles en tareas fuera de código y turco.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación de veracidad.
- Cobertura idiomática incierta: los metadatos no listan idiomas y la model card solo menciona turco e inglés.
- Aunque la licencia es Apache 2.0, el uso comercial está condicionado por la dependencia del motor propietario Gazi AI y por posibles licencias de los modelos fuente fusionados, que no se detallan.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/itlabsofficial/frankenstein-35b-hybrid
- Paquetes del motor Gazi AI: https://huggingface.co/itlabsofficial/gazi-ai
- Sitio oficial e IDE de escritorio: https://itlabsai.com
- Paper MoE-SynapSuture (Zenodo): https://doi.org/10.5281/zenodo.24791700
- GitHub: https://github.com/ITLABSofficial/gazi-ai
