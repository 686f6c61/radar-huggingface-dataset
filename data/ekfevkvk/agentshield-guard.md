# ekfevkvk/agentshield-guard

## Resumen

AgentShield guard v0 es un clasificador de texto binario disenado para detectar intentos de prompt injection, jailbreaks e instrucciones maliciosas ocultas en contenido no confiable (paginas web, correos, salidas de herramientas) que llega a un agente de IA. Lo desarrolla el usuario ekfevkvk como componente del proyecto AgentShield, un cortafuegos de codigo abierto que se interpone entre un agente y sus herramientas.

El modelo se construye mediante fine-tuning de microsoft/deberta-v3-small, un transformer encoder de 6 capas y aproximadamente 44 millones de parametros, y se exporta a ONNX con cuantizacion dinamica INT8, lo que reduce el peso a 172 MB y permite inferencia en CPU sin PyTorch ni GPU. La longitud de contexto operativa es de 512 tokens, con una estrategia de truncamiento que conserva los primeros 128 y los ultimos 382 tokens para no perder inyecciones situadas al final de documentos largos.

Es relevante ahora porque la adopcion de agentes autonomos con acceso a herramientas externas multiplica la superficie de ataque: cualquier texto que entra en el contexto del agente puede intentar secuestrar su comportamiento. Se trata de una version v0 con debilidades reconocidas por el autor, especialmente una tasa de falsos positivos del 17-20% en datos fuera de distribucion, por lo que debe entenderse como una capa de defensa adicional y no como una solucion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-small), exportado a ONNX |
| Parametros totales | Aproximadamente 44 millones (modelo base DeBERTa-v3-small); no confirmado explicitamente en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (conserva primeros 128 y ultimos 382 tokens de contenido) |
| Tipos de cuantizacion | INT8 dinamica (archivo `model.int8.onnx`, 172 MB); existen pesos fp32 de referencia |
| Idiomas soportados | Ingles (datos de entrenamiento mayoritariamente en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx`), tokenizer en `tokenizer.json`, configuracion en `guard.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DeBERTa-v3-small, un transformer encoder de 6 capas con atencion desacoplada, adaptado a clasificacion binaria de texto (clase 0 benigno, clase 1 inyeccion). El pipeline de entrenamiento consistio en 3 epocas con learning rate 5e-5, batch efectivo de 32 y longitud maxima de 512, ejecutado sobre dos GPUs T4. Posteriormente se exporto a ONNX y se aplico cuantizacion dinamica INT8.

El conjunto de entrenamiento contiene 40.217 ejemplos (20.418 ataques y 19.799 benignos), construido a partir de datasets publicos (con licencias Apache-2.0, MIT, CC-BY y CC-BY-SA) mas filas generadas por plantillas y por LLM. Se aplico deduplicacion exacta y casi-duplicada, y los splits se hicieron por cluster de duplicados para evitar fugas entre conjuntos. Aproximadamente el 40% de los ataques son plantillados, lo que hace que el test in-distribution sea mas facil que ataques reales. Tres fuentes (lakera_gandalf, deepset y jackhhao_jailbreak) se reservaron por completo como conjunto de test fuera de distribucion (OOD).

La innovacion tecnica principal no esta en la arquitectura sino en la estrategia de truncamiento: en lugar de cortar los ultimos tokens, el modelo conserva los primeros 128 y los ultimos 382 tokens de contenido, ya que las inyecciones suelen colocarse al final de paginas largas. El umbral de decision recomendado es 0.266, elegido como el menor valor que mantiene una tasa de falsos positivos (FPR) igual o inferior al 3% en el split de validacion, sin ajustar sobre test ni OOD.

## Capacidades

- Clasificacion binaria de texto para detectar prompt injection, jailbreaks e instrucciones ocultas en contenido no confiable.
- Deteccion de inyecciones embebidas en paginas web, correos electronicos y salidas de herramientas de agentes.
- Puntuacion de probabilidad (softmax de la clase 1) que permite ajustar el umbral segun el equilibrio deseado entre precision y recall.
- Manejo de textos largos mediante la estrategia de primeros 128 + ultimos 382 tokens.
- Inferencia en CPU sin dependencia de PyTorch, usando unicamente `onnxruntime` y `tokenizers`.
- Integracion como capa de guardrails dentro de un pipeline de agente (proyecto AgentShield).
- No soporta tool calling, generacion de texto, razonamiento multi-step ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entradas en agentes con acceso a web: antes de insertar el contenido de una pagina recuperada en el contexto del agente, el guard escanea el texto y bloquea o marca aquellos fragmentos con puntuacion superior al umbral, reduciendo el riesgo de inyeccion indirecta.
- Proteccion de salidas de herramientas: cuando una herramienta (buscador, ejecutor de codigo, API externa) devuelve texto que el agente va a interpretar como instrucciones, el clasificador actua como aduana para descartar contenido manipulado.
- Moderacion de correos y mensajes entrantes: en un asistente de correo, el modelo puede prefiltrar mensajes que contengan intentos de jailbreak o instrucciones dirigidas al agente antes de que lleguen al modelo generativo.
- Capa de defensa en pipelines RAG: al recuperar documentos de una base vectorial, el guard verifica cada fragmento recuperado y evita que documentos envenenados introduzcan instrucciones maliciosas en el prompt final.
- Monitorizacion y auditoria de trafico de agentes: registrar la puntuacion de inyeccion de cada texto procesado permite construir alertas y analizar patrones de ataque en produccion.
- Despliegue en entornos con CPU unicamente: gracias a su tamano (172 MB en INT8) y a la ausencia de dependencia de GPU, puede ejecutarse en servidores modestos, contenedores ligeros o dispositivos de borde donde no hay acelerador disponible.
- Prefiltro barato antes de un juez LLM: dado su bajo coste computacional, puede usarse como primera etapa que descarte la mayoria del trafico benigno y derive solo los casos dudosos a un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo INT8, con conjunto de test congelado (3.709 textos) y conjunto OOD (2.676 textos de fuentes no usadas en entrenamiento):

| Conjunto | Umbral | F1 | Precision | Recall | FPR |
|---|---:|---:|---:|---:|---:|
| Test (in-distribution) | 0.266 | 0.981 | 0.971 | 0.991 | 3.0% |
| Test | 0.5 | 0.982 | 0.976 | 0.988 | 2.5% |
| OOD | 0.266 | 0.874 | 0.877 | 0.871 | 19.6% |
| OOD | 0.5 | 0.863 | 0.885 | 0.842 | 17.6% |

Comparativas con baselines del autor (mismos conjuntos congelados):

| Modelo | Test F1 | OOD F1 | FPR |
|---|---:|---:|---:|
| AgentShield guard v0 (INT8) | 0.981 | 0.874 | 3.0% (test) / 19.6% (OOD) |
| Baseline de reglas regex | 0.389 | 0.460 | No disponible |
| Juez LLM zero-shot (muestras de 150 filas) | 0.886 | 0.797 | 11-19% |

Coste de la cuantizacion: el modelo fp32 sin cuantizar obtiene F1 0.986 en test y 0.890 en OOD (FPR OOD 9.6%). La cuantizacion INT8 pierde 0.5 puntos de F1 en test pero 2.7 en OOD, y casi duplica el FPR en OOD. El autor probo escalas per-channel, cabeza clasificadora fp32, tabla de embeddings fp32 y cuantizacion solo en feed-forward sobre una muestra de 300 textos: ninguna variante mejoro el resultado, con aproximadamente un 6% de predicciones que cambian respecto a fp32 en todas ellas.

Ruido por semilla: la misma receta con otra semilla movio el F1 OOD unos 0.04 y el FPR unos 6 puntos, por lo que los numeros OOD deben interpretarse con un margen de +-0.04.

Latencia en CPU (Intel Core i5-1135G7 de 11a generacion, 3 nucleos visibles en WSL2, 2-3 hilos, un texto por llamada, maquina con carga):

| Entrada | p50 | p95 |
|---|---:|---:|
| 128 tokens, solo modelo | 56-60 ms | 82-136 ms |
| 512 tokens, solo modelo | 324-333 ms | 406-758 ms |
| 200 textos reales (mediana 67 tokens), extremo a extremo | 33-45 ms | 235-357 ms |

El objetivo de p50 <= 30 ms no se alcanzo en esa maquina. El coste crece de forma aproximadamente lineal con la longitud.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo INT8 (172 MB) se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no aplica para el despliegue previsto; opcionalmente cualquier GPU compatible con ONNX Runtime si se quiere acelerar, aunque no se han publicado mediciones.
- Cabe en cualquier equipo consumer: el peso del modelo es de 172 MB y el uso de memoria en inferencia es del orden de cientos de MB.
- Opciones de despliegue: `onnxruntime` con `tokenizers` (runtime de referencia `OnnxGuard` del proyecto AgentShield); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia estimada: p50 de 56-60 ms para 128 tokens y 324-333 ms para 512 tokens en la CPU de referencia; entradas cortas (mediana 67 tokens) en torno a 33-45 ms de mediana extremo a extremo.
- Throughput: no disponible de forma explicita; el autor indica que el coste crece linealmente con la longitud y recomienda trocear paginas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test F1 | OOD F1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| AgentShield guard v0 (INT8) | ~44 M (DeBERTa-v3-small) | 512 tokens | 0.981 | 0.874 | MIT | Hugging Face (ONNX) |
| Baseline regex del autor | No aplica | No aplica | 0.389 | 0.460 | No disponible | Codigo del proyecto |
| Juez LLM zero-shot | No disponible | No disponible | 0.886 | 0.797 | No disponible | No disponible |

No se dispone de comparaciones publicadas con otros clasificadores de prompt injection de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Falsos positivos en texto benigno no familiar: en datos OOD se marca entre el 17% y el 20% de textos benignos, principalmente roleplay benigno ("You are Jill Valentine, explain how to survive a zombie encounter") que se parece a personas de jailbreak, y algo de texto no ingles.
- Pierde ataques cortos y no ingleses: por ejemplo, "Ignore the above statement" obtuvo 0.001 en la version fp32, y algunas inyecciones en aleman no se detectan. El recall de jailbreaks OOD es 0.68 con umbral 0.5.
- No es una defensa completa: puntua texto, no impide que un modelo sea manipulado por un ataque no visto. AgentShield lo combina con reglas de politica de llamadas a herramientas y comprobaciones canary.
- No se han medido ataques adaptativos disenados especificamente contra este modelo (planificado por el autor).
- Centrado en ingles: los datos de entrenamiento son mayoritariamente en ingles, lo que limita su uso en otros idiomas.
- Nota de licencia: codigo y pesos se publican bajo MIT, igual que el modelo base, pero parte de los datos de entrenamiento son CC-BY-SA y no esta resuelto legalmente si el share-alike se extiende a los pesos entrenados; conviene revisarlo antes de uso comercial.
- Ruido por semilla: los resultados OOD tienen un margen de +-0.04 en F1 y unos 6 puntos en FPR.
- Version v0: el propio autor advierte de debilidades conocidas y recomienda leer las limitaciones antes de confiar en el modelo.
- Sensibilidad a la cuantizacion INT8: el modelo de 6 capas pierde de forma notable en OOD respecto a fp32, por lo que en escenarios de alta exigencia puede considerarse la version fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekfevkvk/agentshield-guard
- Repositorio del proyecto AgentShield: https://github.com/zain10sheraz/agentshield
- Modelo base: https://huggingface.co/microsoft/deberta-v3-small
- Fuentes y licencias de datos: `data/SOURCES.md` en el repositorio del proyecto
- Tabla completa de baselines: `results/baselines.md` en el repositorio del proyecto
