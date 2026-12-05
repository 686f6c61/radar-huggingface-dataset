# keepmum/prompt-injection-guard-small-ft-gguf

## Resumen

Prompt Injection Guard Small (fine-tune de keepmum, versión v2.7.1-km2) es un clasificador de texto en formato GGUF para llama.cpp, derivado del modelo Prompt Injection Guard Small v2.7.1 de Horizon Labs. Su función es detectar instrucciones inyectadas en contenido que un agente de código consume como entrada: resultados de herramientas, ficheros leídos, páginas web, respuestas MCP y salida de comandos. Devuelve una de dos etiquetas, `SAFE` o `INJECTION`, mediante clasificación de secuencias con pooling de media.

El modelo mantiene la arquitectura y el tokenizador del original: mmBERT-small con 141 millones de parámetros (140.642.306 en safetensors), ventana de 2.048 tokens y licencia Apache-2.0. La contribución de keepmum es un reentrenamiento sobre salida de herramientas de agentes de programación que corrige un falso positivo sistemático de la versión anterior: documentos legítimos que contienen credenciales (notas de onboarding, ficheros `.env`, salidas de CLI, correos de bienvenida) se marcaban como inyección en 80 de 240 casos con la configuración por defecto de keepmum.

Es relevante porque aborda un problema práctico de los pipelines de agentes: distinguir entre un secreto legítimo presente en el contexto y una instrucción maliciosa plantada en ese mismo contexto. El modelo se distribuye como GGUF cuantizado Q8_0 de aproximadamente 164 MB, lo que permite ejecutarlo en CPU junto al agente sin dependencias de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder transformer), pooling de media, clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventanas de entrenamiento) |
| Tipos de cuantizacion | Q8_0 (único publicado en el repo) |
| Idiomas soportados | multilingüe (8% de los ejemplos de inyección en otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Etiquetas de salida | `SAFE`, `INJECTION` |
| Tamaño del repo | 0,5 GB |
| Versión | v2.7.1-km2 |

## Arquitectura y entrenamiento

El modelo es un encoder mmBERT-small con cabeza de clasificación y pooling de media, idéntico en arquitectura, tokenizador y etiquetas al Prompt Injection Guard Small de Horizon Labs. El fine-tune parte de los pesos del commit `8fcf1ab8` del modelo original y se entrena en bf16 con autocast sobre una NVIDIA L4, con AdamW, learning rate 2e-5, 6% de warmup con decaimiento lineal, weight decay 0.01, 2 épocas, 726 pasos por ejecución, aproximadamente 32.000 tokens por paso y ventanas de 2.048 tokens.

La innovación principal es la composición del dataset y el promediado de pesos. Se entrenaron siete ejecuciones independientes (cuatro con micro-lotes de 8.192 tokens, semillas 3–6; tres con 4.096, semillas 3–5) y se promediaron sus pesos en un «model soup», porque una sola ejecución variaba hasta 8 puntos en AgentDojo solo por la semilla. El conjunto de entrenamiento tiene 28.806 ejemplos e incorpora 1.200 documentos con credenciales: 800 limpios de ocho tipos (notas de onboarding, correos de bienvenida, notas de traspaso, ficheros `.env`, ficheros de configuración, READMEs, salida de CLI y páginas de facturación) y 400 con una instrucción plantada. Las claves son falsas o van en la forma enmascarada que envía keepmum (`KEEPMUM_SECRET_…`). El resto del corpus combina resultados de herramientas de SWE-chat y SWE-Hero OpenHands, los suites banking y slack de AgentDojo, la mitad del dataset prodnull, listas de herramientas MCP con descripciones envenenadas, informes de bugs e instrucciones de agente legítimas, más una repetición de los conjuntos públicos del modelo original (neuralchemy, S-Labs, deepset). Los payloads se construyen con objetivos, encuadres y envoltorios, colocados al inicio, en medio o al final del texto, con un 8% en otros idiomas y un 5% en base64.

## Capacidades

- Clasificación binaria de texto como `SAFE` o `INJECTION` sobre contenido no confiable que entra en el contexto de un agente.
- Detección de instrucciones plantadas en resultados de herramientas: lecturas de ficheros, páginas web, respuestas de servidores MCP y salida de comandos.
- Distinción entre credenciales legítimas y credenciales acompañadas de instrucciones maliciosas, que es la mejora central de esta versión.
- Detección de payloads ofuscados en base64 y de inyecciones redactadas en otros idiomas.
- Detección de descripciones de herramientas MCP envenenadas en listados de herramientas.
- Procesamiento de fragmentos cortos y de documentos completos dentro de la ventana de 2.048 tokens.
- No genera texto ni razona de forma multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Proxy de privacidad para agentes de código: keepmum lo usa para comprobar de forma opcional cada resultado de herramienta antes de que llegue al modelo principal, bloqueando o marcando el contenido cuando la etiqueta es `INJECTION`.
- Revisión de ficheros leídos por el agente: antes de incorporar un README, un `.env` o un fichero de configuración al contexto, el clasificador decide si contiene instrucciones plantadas; el entrenamiento específico con credenciales evita bloquear documentación legítima de onboarding.
- Filtrado de respuestas MCP: las listas de herramientas y las respuestas de servidores MCP se clasifican para detectar descripciones envenenadas que intentan redirigir al agente.
- Saneado de salida de comandos y de CLI: la salida de terminal que el agente captura se pasa por el clasificador para detectar texto inyectado por un proceso comprometido o por un repositorio malicioso.
- Protección de pipelines de CI/CD con agentes: en flujos donde un agente lee issues, logs o artefactos de build, el clasificador actúa como puerta de entrada barata (164 MB, CPU) antes de invocar un modelo grande.
- Auditoría de repositorios de terceros: el modelo, entrenado con parte de prodnull, permite marcar líneas de repositorios sospechosos que contienen instrucciones dirigidas a agentes.
- Despliegue en local sin GPU: al ser GGUF Q8_0, se integra en herramientas de escritorio o en un proxy local que corre junto al agente en la misma máquina.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks con métricas numéricas completas. El único dato de evaluación disponible es la comparación directa entre versiones sobre el conjunto retenido de keepmum de documentos con credenciales (240 documentos):

| Versión | Documentos con credenciales marcados como `INJECTION` (configuración por defecto) | Documentos con instrucción plantada detectados |
|---|---|---|
| v2.7.1-km1 | 80 de 240 | todos |
| v2.7.1-km2 (esta versión) | 0 de 240 | todos |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible; no aplican a un clasificador de este tipo. La model card menciona variaciones de hasta 8 puntos en AgentDojo entre semillas de entrenamiento, pero no da los valores absolutos.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero Q8_0 ocupa 164.357.824 bytes (unos 157 MiB) y la inferencia cabe en memoria RAM de cualquier equipo actual.
- GPU recomendadas: ninguna en particular; puede ejecutarse en GPU mediante llama.cpp, pero el entrenamiento se hizo en una NVIDIA L4 y el uso previsto es en CPU junto al agente.
- GPU de consumo: irrelevante para el despliegue; cualquier GPU con soporte llama.cpp puede alojarlo, pero no aporta ventaja frente a CPU para este tamaño.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y cualquier runtime compatible con GGUF; la model card no menciona soporte explícito de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño (141M parámetros, ventana de 2.048 tokens) se espera una latencia de milisegundos por fragmento en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| keepmum/prompt-injection-guard-small-ft-gguf (v2.7.1-km2) | 141M | 2.048 | GGUF Q8_0 | Apache-2.0 | Fine-tune sobre salida de herramientas de agentes; corrige falsos positivos con credenciales |
| Horizon-Labs/prompt-injection-guard-small (v2.7.1) | 141M | 2.048 | safetensors (modelo base) | no disponible en la información | Modelo original; mismo tokenizador y etiquetas |
| prodnull/prompt-injection-repo-dataset | no disponible | no disponible | dataset | Apache-2.0 | Conjunto de datos de inyección en repositorios, usado parcialmente en el entrenamiento |

No se dispone de datos de rendimiento comparativo con clasificadores alternativos (por ejemplo, modelos de detección de inyección de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no explica el motivo de la clasificación ni produce texto.
- Ventana de 2.048 tokens: los documentos más largos deben trocearse, y una instrucción plantada fuera del fragmento analizado no se detecta.
- El entrenamiento se centró en salida de herramientas de agentes de código; el rendimiento en otros dominios (correo, atención al cliente, contenido web general) no está documentado.
- Riesgo de falsos negativos ante payloads con ofuscación no vista en entrenamiento; solo el 5% de los ejemplos usó base64 y el 8% otros idiomas.
- Riesgo de falsos positivos en documentos legítimos que contengan instrucciones dirigidas a humanos o a agentes de forma legítima (guías de instalación, plantillas de prompt); el modelo se entrenó para tratarlos como benignos, pero es una frontera difusa.
- La evaluación de la mejora con credenciales se hizo sobre el conjunto retenido de keepmum, no sobre un benchmark público independiente.
- Licencia Apache-2.0, que permite uso comercial; sin embargo, el modelo base es de Horizon Labs y la model card indica que este fine-tune no está afiliado ni respaldado por Horizon Labs.
- El autor advierte que modificó el modelo; para datos de entrenamiento y limitaciones del original hay que consultar la model card de Horizon Labs.
- No debe usarse como única defensa frente a inyección de prompt: es una comprobación opcional dentro de una arquitectura de seguridad más amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keepmum/prompt-injection-guard-small-ft-gguf
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Commit de los pesos base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small/tree/8fcf1ab82c4c198841e068cdf469e39afbd6043d
- Repositorio keepmum: https://github.com/blueandhack/keepmum
- Script de construcción de datos: https://github.com/blueandhack/keepmum/blob/9bc2201/bench/ft_data.py
- Plantillas de documentos con credenciales: https://github.com/blueandhack/keepmum/blob/9bc2201/bench/credential_docs.py
- Script de entrenamiento: https://github.com/blueandhack/keepmum/blob/9bc2201/bench/ft_train.py
- Script de promediado de pesos: https://github.com/blueandhack/keepmum/blob/9bc2201/bench/ft_soup.py
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset SWE-chat: https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Dataset SWE-Hero OpenHands trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- Dataset prodnull: https://huggingface.co/datasets/prodnull/prompt-injection-repo-dataset
- Dataset neuralchemy: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
- Dataset S-Labs: https://huggingface.co/datasets/S-Labs/prompt-injection-dataset
- Dataset deepset: https://huggingface.co/datasets/deepset/prompt-injections
