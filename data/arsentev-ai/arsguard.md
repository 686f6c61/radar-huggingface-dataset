# arsentev-ai/arsguard

## Resumen

ArsGuard es un clasificador de texto especializado en la deteccion de inyecciones de prompt indirectas, es decir, instrucciones maliciosas ocultas en correos, paginas web, documentos, resenas o salidas de herramientas que un agente de IA lee durante su ejecucion. Lo desarrolla arsentev-ai (Evgenii Arsentev) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones. El modelo se presenta como una capa de defensa que se situa entre el contenido no confiable y el agente.

Tecnicamente es un fine-tuning de `microsoft/mdeberta-v3-base`, un transformer encoder multilingue de DeBERTa-v2 con 278,8 millones de parametros totales. La tarea es clasificacion binaria de texto (inyeccion / no inyeccion) y trabaja de forma nativa en ingles, espanol y ruso, con datos de ataque redactados originalmente en cada idioma y no solo traducidos. El repositorio pesa 1,1 GB y se puede ejecutar en CPU o GPU sin llamadas a API externas.

Su relevancia actual radica en que los agentes que consumen contenido externo (bandejas de entrada, navegacion web, RAG sobre PDFs) son vulnerables a instrucciones inyectadas por terceros. ArsGuard ofrece una deteccion local, verificable y con metricas publicadas frente a alternativas como ProtectAI v2, sobre la que el autor reporta una ventaja muy amplia en textos nativos de espanol y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, via mdeberta-v3-base) |
| Parametros totales | 278.810.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, ru |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (deteccion de inyeccion de prompt) |
| Modelo base | microsoft/mdeberta-v3-base |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

ArsGuard parte de `microsoft/mdeberta-v3-base`, un encoder DeBERTa-v2 multilingue preentrenado con atencion desacoplada y un codificador de posiciones relativas. Sobre esa base se realiza un ajuste fino supervisado para clasificacion binaria, anadiendo una cabeza de clasificacion sobre la representacion del token especial. El modelo evalua un unico texto por inferencia, de modo que no modela conversaciones completas ni ataques repartidos en varios turnos.

El entrenamiento utiliza el dataset `arsentev-ai/arsguard-injections`, con aproximadamente 38.000 ataques redactados de forma nativa en cada idioma (ingles, espanol y ruso), no unicamente traducciones del ingles. La model card indica que se excluyeron todas las fuentes de entrenamiento con licencia no comercial o share-alike, de modo que el modelo, el codigo y el dataset resultantes son compatibles con uso comercial bajo MIT. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en un clasificador encoder).

## Capacidades

- Deteccion de inyecciones de prompt indirectas en correos, resenas, curriculos, facturas, paginas web, PDFs, logs y salidas de herramientas o APIs.
- Clasificacion binaria con puntuacion de probabilidad, lo que permite ajustar el umbral segun la tolerancia a falsos positivos.
- Funcionamiento nativo en ingles, espanol y ruso, con ataques redactados originalmente en cada idioma.
- Inferencia local en CPU o GPU, sin llamadas a API ni claves externas.
- Integracion como paquete de Python (`pip install arsguard`), linea de comandos que devuelve codigo de salida 1 al detectar, imagen Docker y servidor MCP para Claude, Cursor y Cline.
- No esta disenado para detectar jailbreaks directos de chat (el usuario atacando al modelo) ni ataques fragmentados en varios mensajes.

## Casos de uso

- Filtrado de bandejas de entrada para agentes de correo: antes de que un agente resuma o actue sobre un correo entrante, ArsGuard puntua el cuerpo del mensaje para bloquear instrucciones ocultas como cambios de IBAN o reenvios de correspondencia, un escenario que la propia model card usa como ejemplo.
- Proteccion de pipelines RAG: al recuperar fragmentos de PDFs, paginas web o bases documentales, se pasa cada fragmento por el clasificador antes de insertarlo en el contexto del LLM, evitando que un documento envenenado secuestre la respuesta.
- Validacion de salidas de herramientas en agentes: las respuestas de APIs, resultados de busqueda o logs que el agente consume se clasifican antes de incorporarse al razonamiento, lo que reduce el riesgo de inyeccion a traves de tool outputs.
- Moderacion de resenas y contenido generado por usuarios: el modelo detecta textos que contienen instrucciones dirigidas a asistentes de IA, util en plataformas que resumen opiniones o comentarios con LLMs.
- Guardrail en pipelines de CI/CD para agentes: la CLI con codigo de salida 1 permite integrar la deteccion como paso de validacion en flujos automatizados o en pruebas de regresion de seguridad.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse en local sin API externa, encaja en organizaciones que no pueden enviar contenido a servicios de terceros, con soporte nativo de espanol y ruso.
- Integracion en asistentes de codigo via servidor MCP: permite que herramientas como Claude, Cursor o Cline consulten el detector antes de procesar contenido no confiable.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un test independiente de 4.783 textos nativos, disjunto del entrenamiento (metrica no verificada de forma independiente, `verified: false`):

| Metrica | ArsGuard | ProtectAI v2 |
|---|---:|---:|
| Ataques detectados con umbral 0,5 | 99,5% | 61,2% |
| Ataques detectados con tasa de falsos positivos del 1% | 94,2% | 0,0% |
| Ataques detectados con tasa de falsos positivos del 5% | 97,8% | 0,0% |
| AUC | 0,995 | 0,530 |
| Falsos positivos en textos benignos dificiles del test (0,5) | 20,1% | 54,4% |
| Falsos positivos en 1.830 mensajes reales de OpenAssistant (0,5) | 0,9% | 10,8% |

Desglose por idioma citado en la model card (ataques detectados, ArsGuard frente a ProtectAI v2): ingles 98,8% frente a 59,6%; espanol 99,7% frente a 86,3%; ruso 99,7% frente a 37,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 278,8 M de parametros, la huella en FP32 ronda 1,1 GB de pesos; en FP16 aproximadamente 0,6 GB, mas activaciones y overhead del runtime.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para cargas moderadas, segun indica la model card ("runs locally on CPU or GPU").
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso interactivo basta una GPU consumer.
- Opciones de despliegue: `transformers` con `text-classification`, CLI del paquete `arsguard`, contenedor Docker y servidor MCP. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion (umbral 0,5) | Falsos positivos (mensajes reales) | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| ArsGuard | 278,8 M | no disponible | 99,5% | 0,9% | MIT | en, es, ru |
| ProtectAI v2 | no disponible | no disponible | 61,2% | 10,8% | no disponible | en (principalmente) |
| Otros detectores open source | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a ProtectAI v2, el unico modelo alternativo con datos en la informacion proporcionada. El autor senala que ProtectAI v2 es mejor para jailbreaks directos de chat en ingles, ambito en el que ArsGuard no esta especializado.

## Limitaciones y advertencias

- No detecta jailbreaks directos de chat, donde el usuario ataca al modelo en conversacion; para ese caso el autor recomienda ProtectAI v2.
- No detecta ataques repartidos en varios turnos o mensajes, ya que clasifica un unico texto por inferencia.
- No cubre memoria de agente envenenada que nunca pasa por el detector.
- Los falsos positivos suben al 20,1% en textos benignos deliberadamente dificiles (articulos que hablan sobre inyeccion de prompt), lo que exige revision de umbral en dominios sensibles.
- Es una capa de defensa, no una solucion completa: debe combinarse con herramientas de minimo privilegio y confirmacion humana.
- Las metricas publicadas no estan verificadas de forma independiente (`verified: false`) y proceden del propio autor.
- Cobertura linguistica limitada a ingles, espanol y ruso; otros idiomas no estan soportados de forma nativa.
- Riesgo de alucinacion no aplica como tal (es un clasificador, no un generador), pero si existe riesgo de clasificacion erronea en textos ambiguos o de dominio muy especifico.
- Licencia MIT: permite uso comercial sin restricciones, sin obligacion de compartir modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arsentev-ai/arsguard
- Dataset: https://huggingface.co/datasets/arsentev-ai/arsguard-injections
- Repositorio GitHub: https://github.com/arsentev-ai/arsguard
- Paquete PyPI: https://pypi.org/project/arsguard/
- DOI Zenodo: https://doi.org/10.5281/zenodo.24682051
- Licencia: https://github.com/arsentev-ai/arsguard/blob/main/LICENSE
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
