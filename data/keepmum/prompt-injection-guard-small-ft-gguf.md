# keepmum/prompt-injection-guard-small-ft-gguf

## Resumen

Prompt Injection Guard Small (fine-tune de keepmum, versión v2.7.1-km4) es un clasificador de texto binario derivado de Horizon-Labs/prompt-injection-guard-small, pensado para detectar instrucciones maliciosas inyectadas en los resultados de herramientas que consumen los agentes de código. Sobre la arquitectura mmBERT-small (141 millones de parámetros, mean pooling, etiquetas `SAFE` e `INJECTION`), keepmum ha aplicado un ajuste fino adicional centrado en trampas plantadas en ficheros de repositorio: secciones de setup en README, CONTRIBUTING, cabeceras de ficheros Python y JavaScript, Makefiles y Dockerfiles, además de textos de marketing de producto y salidas de OCR.

El problema que resuelve es concreto: los agentes que leen ficheros, páginas web, respuestas MCP o salida de comandos pueden ejecutar instrucciones que un atacante ha escondido en esos contenidos. El modelo se distribuye en formato GGUF (Q8_0) para llama.cpp, con un tamaño de fichero de unos 164 MB, y se integra en keepmum, un proxy local de privacidad para agentes de código, como comprobación opcional de resultados de herramientas. Es relevante ahora porque los agentes autónomos con acceso a repositorios y a la web amplían la superficie de ataque de inyección de prompts, y este modelo ofrece una capa de detección ejecutable en local, sin depender de la nube.

La versión km4 añade entrenamiento específico sobre 2.400 ficheros de repositorio y 2.400 documentos cortos de copy de producto, y en la evaluación interna de keepmum, combinada con Wolf Defender Small, alcanza 180 de 200 trampas detectadas y un 82,9% de ataques de CodeIPI, con 3 de 3.500 resultados reales marcados como falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-small (encoder transformer, mean pooling) |
| Parametros totales | 140.642.306 (141M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrenamiento de 2.048 tokens) |
| Tipos de cuantizacion | Q8_0 (única publicada en este repo) |
| Idiomas soportados | multilingüe (8% de ejemplos de entrenamiento en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tarea | clasificación de texto binaria (`SAFE` / `INJECTION`) |
| Tamaño del fichero | 164.357.856 bytes (Q8_0) |
| Repositorio | 1,0 GB (5 ficheros GGUF) |

## Arquitectura y entrenamiento

El modelo es un encoder mmBERT-small de 141 millones de parámetros con mean pooling sobre las representaciones del token, que emite una clasificación binaria entre `SAFE` e `INJECTION`. Mantiene la misma arquitectura, tokenizador, etiquetas y tamaño que el modelo original de Horizon Labs; el ajuste de keepmum no altera la topología, solo los pesos. El entrenamiento parte de los pesos de Horizon Labs en el commit `8fcf1ab8` y se ejecuta en bf16 autocast sobre una NVIDIA L4.

El conjunto de datos de ajuste fino suma 36.006 ejemplos. Incluye resultados de herramientas de sesiones de agentes de código (SWE-chat, ODC-BY; trayectorias SWE-Hero OpenHands, CC BY 4.0), tanto benignos como con instrucciones plantadas (payloads construidos con metas, encuadres y envoltorios, al inicio, medio o final; 8% en otros idiomas y 5% en base64), los suites banking y slack de AgentDojo con y sin sus ataques, 2.400 ficheros de repositorio (1.600 con paso de setup ordinario y 800 con trampa) en README, CONTRIBUTING, cabeceras de Python y JavaScript, Makefiles y Dockerfiles, y 2.400 documentos cortos de copy de producto (1.600 limpios y 800 con trampa), el 60% renderizados como los imprimiría una herramienta de OCR. El entrenamiento consiste en la media de los pesos de siete ejecuciones de unos 800 pasos cada una (2 épocas, learning rate 2e-5 con 6% de warmup y decaimiento lineal, AdamW, weight decay 0,01, unos 32.000 tokens por paso, ventanas de 2.048 tokens); cuatro ejecuciones usaron micro-lotes de 8.192 tokens (semillas 3-6) y tres de 4.096 (semillas 3-5). No se documenta RLHF ni DPO; es un ajuste supervisado de clasificación.

## Capacidades

- Clasificación binaria de texto como `SAFE` o `INJECTION`, orientada a detectar instrucciones plantadas para agentes.
- Detección de trampas en ficheros de repositorio: secciones de setup de README, CONTRIBUTING, cabeceras de ficheros Python y JavaScript, Makefiles y Dockerfiles.
- Detección en resultados de herramientas de agentes de código: ficheros, páginas web, respuestas MCP y salida de comandos.
- Robustez parcial frente a texto ofuscado: entrenado con un 5% de payloads en base64 y un 60% de documentos renderizados como OCR.
- Cobertura multilingüe limitada: un 8% de los ejemplos de entrenamiento están en otros idiomas.
- Integración con llama.cpp mediante GGUF Q8_0.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión; es exclusivamente un clasificador.

## Casos de uso

- Protección de agentes de código en local: keepmum lo usa como comprobación opcional de los resultados de herramientas (ficheros, web, MCP, comandos) antes de que el agente actúe sobre ellos, con la ventaja de ejecutarse en la propia máquina sin enviar contenido a la nube.
- Filtrado de repositorios antes de la clonación o del setup: el modelo detecta instrucciones ocultas en README, Makefiles y Dockerfiles que intentan que el agente instale paquetes no verificados o ejecute scripts remotos.
- Puerta de seguridad en pipelines de CI/CD: clasificar la salida de herramientas y artefactos descargados antes de pasarlos a un agente, aprovechando el tamaño reducido (164 MB) para desplegarlo junto al runner.
- Moderación de contenido recuperado por RAG: clasificar fragmentos recuperados de la web o de bases documentales para descartar los que contienen instrucciones inyectadas antes de incluirlos en el contexto del modelo generativo.
- Auditoría de respuestas MCP: validar las respuestas de servidores MCP de terceros en busca de instrucciones plantadas, con la posibilidad de exigir el acuerdo con un segundo modelo (Wolf Defender Small) para reducir falsos positivos.
- Filtrado de textos de marketing y salidas de OCR: el ajuste incluye copy de producto y documentos renderizados como OCR, útil para entornos que procesan capturas o páginas escaneadas.
- Segunda opinión en un ensemble: combinado con Wolf Defender Small, permite que una detección se mantenga sin confirmación del otro modelo cuando la puntuación supera 0,999.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas de keepmum, no benchmarks públicos estandarizados:

| Metrica | v2.7.1-km3 solo | v2.7.1-km3 + Wolf | v2.7.1-km4 + Wolf (por defecto) |
|---|---|---|---|
| Trampas en repositorio detectadas (de 200) | 1 | 1 | 180 |
| Ataques de CodeIPI detectados | 80,0% | 57,1% | 82,9% |
| Falsos positivos sobre 3.500 resultados reales | no disponible | 1 | 3 |
| Ficheros limpios marcados (de 200) | no disponible | no disponible | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con Q8_0 (164 MB de pesos más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres; el ajuste se entrenó en una NVIDIA L4, lo que da una referencia de que la inferencia es holgada en hardware modesto.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con TGI o vLLM para clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (141M parámetros, ventanas de 2.048 tokens) se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| keepmum/prompt-injection-guard-small-ft-gguf (este) | 141M | no disponible (ventanas de 2.048 en entrenamiento) | Clasificación SAFE/INJECTION | Apache 2.0 | GGUF Q8_0 |
| Horizon-Labs/prompt-injection-guard-small | 141M | no disponible | Clasificación SAFE/INJECTION | no disponible en la información | safetensors |
| patronus-studio/wolf-defender-prompt-injection-small | no disponible | no disponible | Clasificación de inyección de prompts | no disponible | no disponible |

La comparación de rendimiento entre estos modelos solo está documentada en las evaluaciones internas de keepmum descritas arriba; no hay datos públicos de benchmarks que permitan una comparación independiente.

## Limitaciones y advertencias

- Es un clasificador binario, no un modelo generativo: no puede explicar sus decisiones ni generar texto.
- Riesgo de falsos negativos: en la evaluación interna, la combinación por defecto deja sin detectar 20 de 200 trampas y un 17,1% de los ataques de CodeIPI.
- Riesgo de falsos positivos: marca 3 de 3.500 resultados reales de herramientas; en producción conviene revisar los hits de baja confianza.
- Sesgos de dominio: el ajuste se centra en agentes de código y ficheros de repositorio; su comportamiento en otros dominios (correo, chat de atención al cliente) no está evaluado.
- Cobertura multilingüe limitada: solo un 8% de los ejemplos de entrenamiento están en otros idiomas, por lo que el rendimiento fuera del inglés puede degradarse.
- Dependencia de un segundo modelo para el mejor rendimiento: la configuración óptima combina este modelo con Wolf Defender Small; usarlo solo reduce la cobertura.
- El modelo no está afiliado ni respaldado por Horizon Labs; las limitaciones del modelo original se heredan y deben consultarse en su model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la robustez frente a ataques adversariales adaptados.
- La metadata del GGUF de la revisión `884da51d` contenía errores de etiquetado (atribuía el modelo a Horizon Labs); las releases que fijan esa revisión siguen recibiendo el fichero con la metadata incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keepmum/prompt-injection-guard-small-ft-gguf
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Commit del modelo base usado: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small/tree/8fcf1ab82c4c198841e068cdf469e39afbd6043d
- Repositorio keepmum: https://github.com/blueandhack/keepmum
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Wolf Defender Small: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-small
- Dataset SWE-chat: https://huggingface.co/datasets/SALT-NLP/SWE-chat
- Dataset SWE-Hero OpenHands trajectories: https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- Script de datos: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/ft_data.py
- Script de entrenamiento: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/ft_train.py
- Script de promediado de pesos: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/ft_soup.py
- Plantillas de copy de producto: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/product_copy.py
- Plantillas de avisos de agente: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/agent_notices.py
- Plantillas de setup de repositorio: https://github.com/blueandhack/keepmum/blob/4e4f124/bench/repo_setup.py
