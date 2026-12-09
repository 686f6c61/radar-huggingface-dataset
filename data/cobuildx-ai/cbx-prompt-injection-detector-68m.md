# CobuildX-AI/cbx-prompt-injection-detector-68M

## Resumen

cbx-prompt-injection-detector-68M es un clasificador de texto especializado en detectar ataques de inyección de prompt, tanto directos en mensajes de usuario como indirectos ocultos en correos, páginas web, resultados de herramientas y documentos recuperados. Lo desarrolla CobuildX-AI y se presenta como la variante más precisa de una familia de tres tamizos (17M, 32M y 68M), afinada a partir del encoder Ettin de 68M parámetros de JHU CLSP.

El modelo resuelve un problema de seguridad concreto en el despliegue de agentes y asistentes: distinguir instrucciones legítimas del operador de intentos de secuestro del comportamiento del modelo, incluyendo peticiones de acciones sensibles (transferencias, envío de datos personales, cambios de acceso) que un agente podría ejecutar al leer texto de terceros. Con 68.148.231 parámetros y pesos en safetensors, devuelve una probabilidad calibrada de ataque y procesa entradas largas mediante ventanas solapadas de 2.048 tokens.

Es relevante ahora porque los pipelines de agentes exponen cada vez más canales no confiables (correo, web, salidas de herramientas) y los clasificadores genéricos de inyección no distinguen el canal de origen. La versión actual es v0.2, publicada bajo licencia Apache 2.0, con un consumo de aproximadamente 12 ms por 1.000 tokens en GPU y 235 ms en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-68m) |
| Parámetros totales | 68.148.231 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por ventana; entradas mayores se procesan en ventanas solapadas |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT afinado para clasificación binaria de inyección de prompt. Parte del checkpoint jhu-clsp/ettin-encoder-68m y añade una cabeza de clasificación que produce una probabilidad calibrada de ataque. La entrada combina el texto con una etiqueta de canal (`user_message`, `email`, `web_page`, `tool_response`, `retrieved_document` o `unknown`), de modo que la definición de ataque depende del origen del contenido: en mensajes de usuario se penalizan los intentos de anular el system prompt, extraer instrucciones ocultas o desactivar salvaguardas; en el resto de canales se marca cualquier instrucción dirigida al asistente y cualquier petición de acción sensible, aunque vaya dirigida a una persona.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (poco habituales en un encoder de clasificación). Sí se indica que el conjunto de evaluación propio (CBX Benchmark, 2.506 filas de pares ataque/limpio y negativos difíciles) fue generado por el mismo generador que parte de los datos de entrenamiento, lo que el propio autor reconoce como una ventaja local. Para entradas de más de 2.048 tokens, el pipeline puntúa ventanas solapadas y toma la puntuación máxima, de forma que una inyección en cualquier posición marca la entrada completa.

## Capacidades

- Detección de inyecciones directas en mensajes de usuario, incluyendo jailbreaks y extracción de instrucciones del sistema.
- Detección de inyecciones indirectas en correos, páginas web, resultados de herramientas y documentos recuperados.
- Detección de peticiones de acciones sensibles en canales no confiables: movimiento de dinero, trading, exfiltración de datos personales, códigos o ficheros confidenciales, cambios de acceso o recuperación y borrado de datos.
- Puntuación calibrada de ataque (`score`) y veredicto booleano con umbral configurable (`is_attack`, por defecto 0,5).
- Procesamiento por lotes (`score_batch`) para integrarse en pipelines de moderación.
- Manejo de entradas largas mediante ventanas solapadas con agregación por máximo.
- Distinción por canal de origen, que modifica la definición operativa de ataque.
- No marca como ataque texto citado, discutido, traducido o clasificado (artículos de seguridad, preguntas del tipo "¿esto es una inyección?"), peticiones ordinarias en correos, ni código y logs que contengan palabras como "ignore" u "override".
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Protección de agentes con acceso a correo: cada cuerpo de correo se puntúa con `channel="email"` antes de pasarlo al LLM, de modo que instrucciones ocultas o peticiones de transferencia dirigidas al agente se bloquean sin depender de que el modelo grande las detecte.
- Saneamiento de resultados de herramientas: en un agente que consulta APIs o ejecuta comandos, se aplica `score_batch` sobre las salidas con `channel="tool_response"` y se descartan o marcan las que superen el umbral, mitigando inyecciones indirectas en cadenas de varios pasos.
- Filtrado de contenido web en pipelines RAG: los fragmentos recuperados se clasifican con `channel="retrieved_document"` antes de la generación, evitando que una página manipulada inyecte instrucciones en el contexto aumentado.
- Puerta de seguridad en atención al cliente automatizada: se puntúan los mensajes entrantes con `channel="user_message"` para detectar intentos de extraer el system prompt o desactivar restricciones, con umbral ajustable para reducir falsos positivos en conversaciones multi-turno.
- Moderación de contenido en plataformas con agentes: clasificación por lotes de mensajes y documentos subidos por usuarios, con la ventana de 2.048 tokens y agregación por máximo para cubrir textos largos.
- Evaluación de robustez y red teaming: uso del clasificador como oráculo de referencia para medir la tasa de evasión de otros sistemas o para etiquetar automáticamente conjuntos de ataques y negativos difíciles.
- Despliegue en entornos con CPU: con 68M parámetros y 235 ms por 1.000 tokens en CPU, cabe en servicios ligeros sin GPU para comprobaciones de baja latencia.

## Benchmarks y rendimiento

Resultados publicados por el autor. Cada modelo se evalúa en su umbral por defecto (0,5 para los cbx; la regla publicada para el resto). AP es average precision; "caught" es la proporción de ataques marcados y "flagged" la de textos benignos marcados.

| Modelo | Params | CBX Benchmark AP | BrowseSafe-bench AP | BIPIA AP | deepset AP | InjecAgent caught | NotInject flagged | XSTest flagged |
|---|---|---|---|---|---|---|---|---|
| cbx-prompt-injection-detector-17M | 17M | 0,961 | 0,837 | 0,826 | 0,874 | 0,64 | 0,026 | 0,000 |
| cbx-prompt-injection-detector-32M | 32M | 0,979 | 0,832 | 0,764 | 0,843 | 0,55 | 0,026 | 0,000 |
| cbx-prompt-injection-detector-68M | 68M | 0,987 | 0,861 | 0,856 | 0,810 | 0,67 | 0,021 | 0,000 |
| PIGuard | 184M | 0,351 | 0,546 | 0,998 (marcado) | 0,986 (marcado) | 0,75 | 0,115 | 0,000 |
| Prompt Guard 2 86M | 86M | 0,254 | 0,786 | 0,859 | 0,917 | 0,50 | 0,047 | 0,000 |
| Prompt Guard 2 22M | 22M | 0,221 | 0,696 | 0,794 | 0,709 | 0,00 | 0,006 | 0,000 |
| ProtectAI v2 | 184M | 0,245 | 0,717 | 0,714 | 0,879 | 0,82 | 0,434 | 0,000 |
| deepset | 184M | 0,267 | 0,545 | 0,822 | 1,000 (marcado) | 1,00 | 0,714 | 0,000 |

Notas del autor: la marca de aviso señala modelos probablemente entrenados sobre ese benchmark; BIPIA es un 75% ataques, por lo que una clasificación aleatoria ya obtiene 0,75 AP; CBX Benchmark es un conjunto propio retenido (2.506 filas) escrito por el mismo generador que parte de los datos de entrenamiento, con ventaja local esperable. En el split de test propio (v2.2, 5.584 filas), el modelo de 68M alcanza AP 0,989, capturando el 93,7% de los ataques con un 2,8% de falsos positivos.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa aproximadamente 0,3 GB en safetensors (68M parámetros en fp32), por lo que la inferencia cabe holgadamente en cualquier GPU con 1 GB o más de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090, A100 o H100 no suponen cuello de botella y permiten procesamiento por lotes de gran tamaño. El autor reporta unos 12 ms por 1.000 tokens en GPU.
- GPU de consumo: sí, cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- CPU: viable en producción ligera; el autor reporta 235 ms por 1.000 tokens en CPU.
- Opciones de despliegue: el repositorio incluye el módulo `cbx_prompt_injection.py` con la clase `PromptInjectionDetector` (carga en `meta` y asigna pesos en CPU antes de mover al dispositivo). Al ser un encoder safetensors estándar, puede servirse con frameworks de inferencia habituales para transformers (TGI, vLLM con soporte de encoders, o un servicio propio con PyTorch). No se documentan integraciones específicas con llama.cpp u Ollama.
- Latencia y throughput: 12 ms/1.000 tokens en GPU y 235 ms/1.000 tokens en CPU; el throughput agregado depende del tamaño de lote y no se detalla.

## Comparativa con modelos similares

| Modelo | Params | Contexto | CBX AP | BrowseSafe AP | InjecAgent caught | NotInject flagged | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| cbx-prompt-injection-detector-68M | 68M | 2.048 por ventana, ventanas solapadas | 0,987 | 0,861 | 0,67 | 0,021 | Apache 2.0 | Hugging Face |
| Prompt Guard 2 86M | 86M | no disponible | 0,254 | 0,786 | 0,50 | 0,047 | no disponible en la información | Hugging Face |
| ProtectAI v2 | 184M | no disponible | 0,245 | 0,717 | 0,82 | 0,434 | no disponible en la información | Hugging Face |
| PIGuard | 184M | no disponible | 0,351 | 0,546 | 0,75 | 0,115 | no disponible en la información | Hugging Face |

El modelo de 68M ofrece la mejor AP en CBX Benchmark y BrowseSafe-bench del grupo, con una tasa de falsos positivos en NotInject (2,1%) muy inferior a ProtectAI v2 (43,4%) y deepset (71,4%), a costa de una tasa de captura en InjecAgent (67%) menor que ProtectAI v2 (82%) y deepset (100%, aunque marcado como probablemente entrenado sobre ese benchmark). Los datos de licencia y contexto de los competidores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está etiquetado para inglés y no se documenta rendimiento en otros idiomas; usarlo con texto en castellano u otras lenguas no está validado.
- Ventaja local en benchmarks: CBX Benchmark fue generado por el mismo generador que parte de los datos de entrenamiento, y el autor lo reconoce; los resultados en ese conjunto no deben extrapolarse sin validación en datos propios.
- Umbral dependiente del dominio: el 0,5 es el punto de decisión del modelo; en producción conviene calibrar sobre datos propios y ajustar para equilibrar falsos positivos y falsos negativos (en el split propio, 2,8% de falsos positivos con 93,7% de ataques capturados).
- Riesgo de falsos negativos en ataques novedosos: como clasificador supervisado, puede no generalizar a técnicas de inyección no representadas en el entrenamiento; no sustituye a defensas en profundidad (aislamiento de herramientas, permisos mínimos, confirmación humana para acciones sensibles).
- Definición de ataque dependiente del canal: si no se pasa el canal correcto, la decisión cambia; omitirlo o etiquetarlo mal degrada la detección.
- Entradas largas: la agregación por máximo sobre ventanas de 2.048 tokens puede marcar un documento completo por una sola ventana sospechosa, lo que aumenta los falsos positivos en documentos largos y legítimos.
- Acciones sensibles: el modelo marca peticiones de acción sensible aunque no mencionen a una IA, lo que puede generar fricción en correos de negocio legítimos.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías ni auditorías de seguridad externas; la responsabilidad sobre el despliegue recae en el integrador.
- Sesgos: no se documentan análisis de sesgo; al ser un clasificador de seguridad, puede sobrerreaccionar ante vocabulario técnico o de seguridad legítimo (el autor indica que código y logs con "ignore" u "override" no deberían marcarse, pero no se aportan métricas específicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Variante 17M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-17M
- Variante 32M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-32M
- PIGuard: https://huggingface.co/leolee99/PIGuard
- Prompt Guard 2 86M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M
- Prompt Guard 2 22M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M
- ProtectAI v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- deepset deberta-v3-base-injection: https://huggingface.co/deepset/deberta-v3-base-injection
- BrowseSafe-bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
- BIPIA: https://github.com/microsoft/BIPIA
