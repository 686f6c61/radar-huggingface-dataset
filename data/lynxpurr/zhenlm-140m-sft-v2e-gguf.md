# lynxpurr/ZhenLM-140M-SFT-v2e-GGUF

## Resumen

ZhenLM-140M-SFT-v2e-GGUF es la conversion a formato GGUF del modelo ZhenLM-140M-SFT-v2e, un modelo de lenguaje decoder-only entrenado desde cero en chino e ingles por el autor independiente lynxpurr. La familia "ZhenLM" (真, "verdadero" en chino) esta etiquetada como 140M, aunque el recuento real de parametros es de 137.847.552 segun la model card (162.423.552 segun los metadatos del Hub). El modelo se entreno integramente en una unica GPU de 16 GB, con 3.000 millones de tokens de preentrenamiento y 250 millones de tokens de SFT, y utiliza un vocabulario BPE de 32k con una ventana de contexto de 1.024 tokens.

Su relevancia es fundamentalmente educativa y de investigacion: demuestra que es posible construir un modelo conversacional bilingue chino-ingles desde cero con recursos muy limitados. No es un modelo de produccion: el propio autor lo describe como un artefacto de aprendizaje, con conocimiento factual de nivel GPT-2, aritmetica basada en una tabla de consulta estrecha y traduccion limitada a patrones de frase entrenados.

El repositorio GGUF ofrece dos cuantizaciones (Q8_0 y F16) y Modelfiles para Ollama. Es importante senalar que el autor advierte explicitamente de que Q4_K_M no es fiel para este modelo, ya que degrada el comportamiento aprendido durante el SFT. Ademas, el modelo ha sido marcado como "superseded" el 18 de diciembre de 2026 por una version sucesora denominada ZhenLM-140M-SFT-v2e-30b-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, entrenado desde cero |
| Parametros totales | 137.847.552 (model card); 162.423.552 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q8_0 (174 MB, por defecto) y F16 (326 MB); Q4_K_M desaconsejado por el autor |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Vocabulario | BPE de 32k tokens |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

ZhenLM-140M-SFT-v2e es un transformer decoder-only denso entrenado desde cero (no es un fine-tuning de un modelo preexistente). El preentrenamiento se realizo sobre 3.000 millones de tokens y posteriormente se aplico un SFT sobre 250 millones de tokens. Todo el proceso se llevo a cabo en una unica GPU de 16 GB, lo que convierte al modelo en un ejemplo de entrenamiento de bajo presupuesto.

La model card no detalla innovaciones tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas; se trata de una arquitectura transformer convencional con contexto de 1.024 tokens. La conversion a GGUF se realizo para permitir la ejecucion en llama.cpp y Ollama, con dos ficheros principales: Q8_0, que el autor designa como opcion de despliegue por defecto porque preserva el comportamiento aprendido, y F16, que en una comprobacion puntual de 5/5 coincidencias reproduce bit a bit la salida de PyTorch.

## Capacidades

- Generacion de texto conversacional en chino e ingles, siguiendo turnos de chat simples.
- Rechazo de algunas preguntas sobre eventos futuros en lugar de inventar respuestas.
- Manejo de un conjunto reducido de patrones de instruccion de traduccion chino-ingles.
- Capacidad aritmetica muy limitada, implementada de facto como una tabla de consulta estrecha y no como calculo real.
- Conocimiento factual de nivel GPT-2.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el modelo sirve para estudiar el efecto de 3B tokens de preentrenamiento y 250M de SFT sobre un transformer pequeno en una GPU de 16 GB, con el codigo y la evaluacion documentados en el repositorio base.
- Experimentos de cuantizacion y fidelidad: la comparacion entre Q8_0, F16 y Q4_K_M permite estudiar como la cuantizacion afecta al comportamiento aprendido (el autor reporta que Q4_K_M degrada la aritmetica de 42 a 72 y revierte la traduccion).
- Pruebas de pipelines de despliegue local: los Modelfiles de Ollama permiten validar flujos de `ollama create` y `ollama run` con un modelo de 174 MB, util como banco de pruebas para infraestructura de inferencia.
- Evaluacion de seguridad conversacional: su comportamiento de rechazo ante preguntas sobre eventos futuros lo hace util como caso de estudio de calibracion y honestidad en modelos pequenos.
- Demostracion de modelos bilingues de bajo coste: sirve para ilustrar las capacidades y limites de un modelo chino-ingles de 140M parametros en entornos sin GPU dedicada.
- Base para experimentos de fine-tuning adicional: al ser Apache-2.0 y de tamano reducido, puede utilizarse como punto de partida para probar tecnicas de SFT o DPO en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona datos internos de evaluacion: una mejora de aritmetica de 42 a 72 al pasar de Q4_K_M a Q8_0, y una afirmacion sobre holdout +6/+7 que el propio autor califica de sensible al rubric, ya que una segunda revision de 47 preguntas no la reprodujo (11 frente a 11).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con Q8_0 (174 MB de pesos) y alrededor de 0,5 GB con F16 (326 MB), mas el overhead del runtime de llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU consumer, incluso integradas o de gama baja, dado el tamano del modelo; tambien es viable la ejecucion en CPU.
- Cabe en cualquier GPU consumer actual (RTX 4090, RTX 3060, e incluso GPUs con 2-4 GB de VRAM).
- Opciones de despliegue: llama.cpp, Ollama (con los Modelfiles proporcionados), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se han publicado datos especificos de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZhenLM-140M-SFT-v2e-GGUF | 137,8M | 1.024 | zh, en | Apache-2.0 | Entrenado desde cero, artefacto de investigacion |
| GPT-2 (small) | 124M | 1.024 | en | MIT | Referencia de conocimiento factual segun el propio autor |
| Modelos comparables de 140M en llama.cpp | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

El autor situa explicitamente el conocimiento factual del modelo a nivel de GPT-2. No se dispone de comparativas adicionales con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento factual limitado a nivel GPT-2; no es apto para tareas que requieran conocimiento del mundo actualizado.
- La aritmetica no es calculo real, sino una tabla de consulta estrecha; no debe usarse para operaciones matematicas generales.
- La traduccion solo funciona para patrones de frase entrenados; no generaliza a texto arbitrario.
- Las respuestas largas pueden presentar repeticiones.
- La cuantizacion Q4_K_M no es fiel: degrada el comportamiento aprendido (aritmetica 42 a 72 y regresion en traduccion). Usar Q8_0 o F16.
- La afirmacion de mejora en holdout +6/+7 es sensible al rubric y no se reprodujo en una segunda revision de 47 preguntas (11 frente a 11).
- Contexto muy limitado (1.024 tokens), lo que restringe conversaciones multi-turno largas y documentos extensos.
- Modelo marcado como "superseded" el 18 de diciembre de 2026 por ZhenLM-140M-SFT-v2e-30b-GGUF; los ficheros siguen disponibles pero no son la version desplegada actual.
- No es un modelo de produccion segun el propio autor; es un artefacto de aprendizaje e investigacion.
- Licencia Apache-2.0 para los pesos, con atribuciones de datos upstream en el fichero NOTICE; revisar dicho fichero antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-GGUF
- Modelo base: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e
- Sucesor: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b-GGUF
