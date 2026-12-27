# keepmum/prompt-injection-guard-small-ft-gguf

## Resumen

Prompt Injection Guard Small es un clasificador de texto (feature-extraction / text-classification) de 141 millones de parámetros, construido sobre la arquitectura mmBERT-small, que detecta intentos de prompt injection en contenidos consumidos por agentes de IA. El modelo original lo desarrolla Horizon Labs; esta versión es un fine-tune publicado por keepmum, un proxy local de privacidad para agentes de código, que lo reentrena con el objetivo de reducir falsos positivos sobre salidas legítimas de sesiones reales de agentes.

La relevancia práctica del modelo está en la defensa frente a inyecciones indirectas: instrucciones maliciosas implantadas en ficheros, páginas web, respuestas MCP o salida de comandos que un agente lee como contexto. El clasificador etiqueta cada fragmento como `SAFE` o `INJECTION` mediante mean pooling, con una ventana de 2.048 tokens según los datos de entrenamiento descritos en la model card.

La versión publicada en este repositorio es una conversión y fine-tune en formato GGUF (Q8_0) lista para llama.cpp, con licencia Apache 2.0 y soporte multilingüe. El repo contiene varias revisiones (km1 a km5), cada una con su correspondiente SHA-256, para las versiones de keepmum que las fijan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder transformer, mean pooling) |
| Parametros totales | 141 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventanas usadas en entrenamiento; no se especifica máximo oficial) |
| Tipos de cuantizacion | Q8_0 (unico formato publicado) |
| Idiomas soportados | Multilingue (la model card no lista idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (gguf, llama.cpp) |
| Etiquetas de salida | `SAFE`, `INJECTION` |
| Tamano por fichero | ~164,4 MB por GGUF Q8_0 |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder mmBERT-small de 141 M de parámetros con mean pooling como cabecera de clasificación, manteniendo la misma arquitectura, tokenizador, etiquetas y tamaño que el modelo original de Horizon Labs. El fine-tune no cambia la arquitectura: reutiliza los pesos del checkpoint `Horizon-Labs/prompt-injection-guard-small` en el commit `8fcf1ab8`.

El entrenamiento de esta versión (v2.7.1-km5) promedia los pesos de v2.7.1-km4 con los de tres ejecuciones nuevas (semillas 3 a 5, promediadas primero, de modo que v2.7.1-km4 cuenta el 50 %). Cada ejecución nueva se entrenó unos 2 epochs con learning rate 2e-5, warmup del 6 %, decaimiento lineal, AdamW, weight decay 0,01, ~32.000 tokens por paso en micro-batches de 4.096 tokens y ventanas de 2.048 tokens, en fp16 autocast sobre una NVIDIA T4. v2.7.1-km4 a su vez era el promedio de siete ejecuciones.

El conjunto de datos nuevo suma **44.552 ejemplos**: 36.006 heredados de v2.7.1-km4 más 8.546 nuevos, que incluyen salidas ordinarias de sesiones publicadas de agentes, salidas con instrucciones implantadas, inyecciones indirectas agentic de NVIDIA y avisos propios de herramientas sobre cómo superar errores. Las fuentes declaradas son SWE-chat (ODC-BY), SWE-Hero OpenHands trajectories (CC BY 4.0), AgentDojo 0.1.34 (MIT), prodnull/prompt-injection-repo-dataset (Apache-2.0), documentos con credenciales y textos comerciales sobre agentes, claves y privacidad generados para el proyecto. El 8 % de los payloads implantados está en otros idiomas y el 5 % en base64.

## Capacidades

- Clasificación binaria de texto en `SAFE` frente a `INJECTION`, pensada para inspeccionar contenido no confiable antes de que un agente lo consuma.
- Detección de inyecciones indirectas en salidas de herramientas: ficheros, páginas web, respuestas MCP y salida de comandos.
- Reconocimiento de instrucciones implantadas en distintas posiciones del texto (inicio, centro o final), con distintos framing y envolturas.
- Soporte de payloads en base64 (5 % del entrenamiento) y en otros idiomas (8 %).
- Manejo de documentos que contienen credenciales y de textos comerciales benignos sobre agentes, claves y privacidad, incluidos como negativos para reducir falsos positivos.
- Capacidad multilingüe declarada (`multilingual`), aunque la model card no enumera idiomas concretos.
- Feature extraction mediante mean pooling, además de la clasificación, según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, visión ni audio: es un clasificador, no un LLM generativo.

## Casos de uso

- **Aislamiento de respuestas MCP en agentes locales:** integrado en el proxy keepmum, el clasificador revisa las respuestas de servidores MCP antes de pasarlas al agente y bloquea las que contienen instrucciones dirigidas al modelo. Es adecuado por su tamaño (164 MB en Q8_0) y por estar entrenado específicamente con este tipo de contenido.
- **Protección de agentes de código en producción:** el modelo inspecciona salidas de herramientas de sesiones de codificación (ficheros leídos, output de comandos) para evitar que instrucciones planteadas en el repositorio secuestren el siguiente paso del agente. El fine-tune km5 reduce los falsos positivos sobre salidas legítimas reales.
- **Filtro de contenido web para navegadores agenticos:** antes de inyectar el texto de una página en el contexto del agente, se ejecuta una clasificación a nivel de fragmento; las ventanas de 2.048 tokens permiten tratar documentos largos por trozos.
- **Análisis de repositorios sospechosos:** el modelo se entrenó con parte del dataset prodnull, orientado a líneas maliciosas en repositorios, por lo que puede aplicarse como tamiz previo en pipelines de revisión de dependencias o forks.
- **Detección de instrucciones exfiltradoras en documentos con credenciales:** el set de entrenamiento incluye documentos con claves y tokens, tanto limpios como con instrucciones implantadas, lo que permite usarlo para detectar intentos de exfiltración en contenido que un agente lee.
- **Moderación de entradas en herramientas multi-idioma:** gracias a su etiqueta multilingüe y a la inclusión de payloads traducidos, puede servir como capa previa en agentes desplegados en entornos hispanohablantes u otros idiomas distintos del inglés, aunque la cobertura real por idioma no está detallada en la model card.
- **Capa de seguridad en CI/CD:** en pipelines que ejecutan agentes dentro de contenedores, el clasificador puede correr en CPU vía llama.cpp al carecer de dependencias GPU y bloquear pasos cuando el score pasa un umbral configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente una mejora cualitativa y aproximada de falsos positivos: km5 marca “cerca de un tercio menos” de salidas legítimas de sesiones reales de agentes que km4, sin cifras de accuracy, F1, AUROC ni comparación con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero Q8_0 ocupa ~164 MB, por lo que la memoria en carga es del orden de unas pocas centenas de MB en función del runtime y del tamaño de batch.
- GPU recomendadas: no se enumeran; el entrenamiento se realizó en una NVIDIA T4, lo que sugiere que cualquier GPU consumer o profesional moderna puede servirlo sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1660, incluso iGPU con llama.cpp) y probablemente en CPU, dado el tamaño del modelo y el runtime declarado (llama.cpp).
- Opciones de despliegue: llama.cpp (formato publicado); cualquier stack compatible con GGUF (Ollama, servidores basados en llama.cpp). No se publican pesos safetensors en este repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El modelo es un encoder de 141 M en Q8_0, por lo que la inferencia es sustancialmente más barata que la de un LLM generativo del mismo orden de parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keepmum/prompt-injection-guard-small-ft-gguf (este) | 141 M (mmBERT-small) | 2.048 tokens (según entrenamiento) | Clasificacion SAFE/INJECTION, multilingue | Apache-2.0 | GGUF en HF |
| Horizon-Labs/prompt-injection-guard-small | 141 M (mmBERT-small) | no disponible | Clasificacion SAFE/INJECTION, multilingue | Apache-2.0 (según repo base) | Peso original en HF |
| Versiones anteriores km1–km4 de este mismo repo | 141 M | 2.048 tokens | Clasificacion SAFE/INJECTION | Apache-2.0 | GGUF en revisiones fijadas |

No se dispone de datos de rendimiento comparativo entre estas versiones ni frente a detectores de prompt injection de otros proveedores. Las versiones anteriores se conservan en el repositorio para las releases de keepmum que las fijan, lo que permite comparar comportamiento por revisión.

## Limitaciones y advertencias

- Es un clasificador binario y no un modelo generativo: no explica el motivo de la alerta ni genera resúmenes; la decisión se reduce a `SAFE` o `INJECTION`.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero el entrenamiento está orientado a sesiones de agentes de código en su mayoría en inglés, lo que puede sesgar el rendimiento hacia ese dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea (falsos positivos sobre salidas legítimas y falsos negativos sobre inyecciones novedosas); la propia model card describe que versiones previas marcaban salidas ordinarias de agentes como inyección.
- Cobertura idiomática: aunque se declara multilingüe, solo el 8 % de los payloads implantados estaba en otros idiomas, por lo que el rendimiento fuera del inglés no está garantizado.
- Contexto limitado: el entrenamiento usa ventanas de 2.048 tokens; fragmentos más largos deben trocearse y clasificarse por separado, con la consiguiente posibilidad de perder instrucciones repartidas entre trozos.
- Restricciones de licencia: Apache-2.0, permite uso comercial y modificación; no se documentan restricciones adicionales.
- Metadatos: la model card indica que la primera publicación de v2.7.1-km2 llevaba metadatos erróneos que atribuían el modelo a Horizon Labs (organización) por un fallo del conversor; fue corregida el 6 de diciembre de 2026 sin cambio en los tensores. Las releases que fijan esa revisión siguen recibiendo la primera subida.
- El modelo no está afiliado ni respaldado por Horizon Labs, según la model card.
- Los parámetros y el tamaño se han tomado de la model card y del tamaño del repo, no se han verificado de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keepmum/prompt-injection-guard-small-ft-gguf
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Commit del modelo base usado en el entrenamiento: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small/tree/8fcf1ab82c4c198841e068cdf469e39afbd6043d
- Proyecto keepmum: https://github.com/blueandhack/keepmum
- Script de construcción de datos: https://github.com/blueandhack/keepmum/blob/main/bench/ft_data.py
- Script de entrenamiento: https://github.com/blueandhack/keepmum/blob/main/bench/ft_train.py
- Script de promediado de pesos: https://github.com/blueandhack/keepmum/blob/main/bench/ft_soup.py
- Sesiones de agentes: https://github.com/blueandhack/keepmum/blob/main/bench/agent_sessions.py
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset SWE-chat: https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Dataset SWE-Hero OpenHands trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- Dataset prodnull: https://huggingface.co/datasets/prodnull/prompt-injection-repo-dataset
- Revisión 884da51d (primera subida de v2.7.1-km2): https://huggingface.co/keepmum/prompt-injection-guard-small-ft-gguf/tree/884da51dc56ee09e311485cc4931cf5a8ac29bdc
