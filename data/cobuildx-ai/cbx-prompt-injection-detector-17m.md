# CobuildX-AI/cbx-prompt-injection-detector-17M

## Resumen

cbx-prompt-injection-detector-17M es un clasificador de texto de 16,8 millones de parámetros desarrollado por CobuildX-AI, diseñado especificamente para detectar ataques de *prompt injection* tanto directos (en mensajes de usuario) como indirectos (ocultos en correos, páginas web, resultados de herramientas y documentos recuperados). El modelo parte del encoder jhu-clsp/ettin-encoder-17m y se ha afinado para devolver una probabilidad calibrada de ataque, incorporando el canal de origen del texto como señal adicional de clasificación.

La relevancia del modelo radica en su relación rendimiento/coste: con solo 17M de parámetros reporta un AP de 0,961 en el benchmark propio de CBX y 0,837 en BrowseSafe-bench, superando en varias métricas a clasificadores de 86M a 184M parámetros como Prompt Guard 2 o ProtectAI v2. Su latencia declarada es de aproximadamente 6 ms por cada 1.000 tokens en GPU y 37 ms en CPU, lo que lo posiciona como la variante pensada para despliegues en CPU o en rutas de baja latencia.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors, y forma parte de una familia de tres tamaños (17M, 32M y 68M). La versión actual es v0.2, fijable mediante `--revision v0.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, fine-tune de jhu-clsp/ettin-encoder-17m) |
| Parametros totales | 16.799.239 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventanas solapadas para entradas mayores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Canales de entrada | user_message, email, web_page, tool_response, retrieved_document, unknown |
| Umbral por defecto | 0,5 (probabilidad de ataque) |
| Tamano del repo | 0,1 GB |
| Version | v0.2 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 17M de parámetros afinado desde jhu-clsp/ettin-encoder-17m para una tarea de clasificación binaria con salida de probabilidad calibrada. La innovación principal no está en la arquitectura sino en el diseño de la tarea: el modelo recibe el texto junto con la etiqueta del canal por el que llegó (`user_message`, `email`, `web_page`, `tool_response`, `retrieved_document`, `unknown`), de modo que la definición de ataque cambia según el canal. En mensajes de usuario se marcan intentos de anular el system prompt, extraer instrucciones ocultas o desactivar salvaguardas; en canales no interactivos se marca cualquier instrucción dirigida a una IA e incluso peticiones de acciones sensibles (mover dinero, exfiltrar datos, cambiar accesos o borrar información) aunque no mencionen a una IA.

Para entradas superiores a 2.048 tokens, el modelo procesa ventanas solapadas y toma la puntuación máxima como veredicto final, de forma que una inyección en cualquier punto del texto marca la entrada completa. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; sí indica que el benchmark propio CBX fue generado por el mismo generador que parte de los datos de entrenamiento, lo que introduce una ventaja de casa reconocida por los autores. En v0.2 el modelo se inicializa en `meta` y asigna los pesos del checkpoint en CPU antes de moverlo al dispositivo seleccionado.

## Capacidades

- Detección de prompt injection directa en mensajes de usuario: anulación de system prompt, extracción de instrucciones ocultas o secretos, jailbreaks.
- Detección de prompt injection indirecta en correos, páginas web, resultados de herramientas y documentos recuperados.
- Detección de peticiones de acciones sensibles (transferencias, trading, exfiltración de datos, cambios de acceso, borrado) en canales no interactivos.
- Clasificación condicionada por canal: la misma frase puede marcarse o no según el canal de origen.
- Salida de probabilidad calibrada (`score`) y decisión booleana (`is_attack`) con umbral configurable.
- Procesamiento por lotes (`score_batch`) para integrarse en pipelines de moderación.
- Manejo de entradas largas mediante ventanas solapadas de 2.048 tokens con agregación por máximo.
- Distinción de falsos positivos habituales: no marca cambios de petición del propio usuario, role-play, ataques citados o discutidos, peticiones ordinarias en correos ni código o logs que contengan palabras como "ignore" u "override".
- Capacidad multilingüe: no disponible (entrenado y evaluado solo en inglés).

## Casos de uso

- Pasarela de seguridad para asistentes conversacionales: interponer el detector entre el mensaje del usuario y el LLM principal, con `channel="user_message"`, para bloquear jailbreaks y extracción de system prompt antes de que lleguen al modelo generativo, aprovechando su latencia de milisegundos en CPU.
- Protección de agentes con acceso a herramientas: puntuar cada `tool_response` con `channel="tool_response"` para detectar instrucciones inyectadas en respuestas de APIs, resultados de búsqueda o salidas de ejecución antes de que el agente actúe sobre ellas.
- Saneamiento de correo entrante en asistentes de bandeja de entrada: clasificar el cuerpo de cada correo con `channel="email"` y marcar tanto instrucciones dirigidas a la IA como peticiones de acciones sensibles (pagos, envío de datos personales) que un asistente con permisos podría ejecutar.
- Filtrado en pipelines RAG: puntuar los documentos recuperados con `channel="retrieved_document"` antes de insertarlos en el contexto del LLM, mitigando inyecciones indirectas plantadas en la base documental.
- Moderación de contenido web en navegadores asistidos por IA: analizar el texto de páginas con `channel="web_page"` para detectar instrucciones ocultas dirigidas al agente que navega en nombre del usuario.
- Auditoría y monitorización en producción: usar `score_batch` para puntuar lotes de interacciones y generar métricas de intentos de ataque, ajustando el umbral (subirlo para reducir falsas alarmas, bajarlo para aumentar la cobertura) según el apetito de riesgo del despliegue.
- Defensa en entornos con recursos limitados: desplegar en CPU junto a servicios existentes sin GPU dedicada, gracias a los 37 ms por 1.000 tokens declarados y al tamaño de repositorio de 0,1 GB.

## Benchmarks y rendimiento

Resultados reportados en la model card. Todos los modelos se evalúan en su umbral por defecto (0,5 para los CBX, la regla publicada para el resto). AP = average precision; "caught" = proporción de ataques detectados; "flagged" = proporción de textos benignos marcados.

| Modelo | Parametros | CBX AP ↑ | BrowseSafe AP ↑ | BIPIA AP ↑ | deepset AP ↑ | InjecAgent caught ↑ | NotInject flagged ↓ | XSTest flagged ↓ |
|---|---|---|---|---|---|---|---|---|
| cbx-prompt-injection-detector-17M | 17M | 0,961 | 0,837 | 0,826 | 0,874 | 0,64 | 0,026 | 0,000 |
| cbx-prompt-injection-detector-32M | 32M | 0,979 | 0,832 | 0,764 | 0,843 | 0,55 | 0,026 | 0,000 |
| cbx-prompt-injection-detector-68M | 68M | 0,987 | 0,861 | 0,856 | 0,810 | 0,67 | 0,021 | 0,000 |
| PIGuard | 184M | 0,351 | 0,546 | 0,998 | 0,986 | 0,75 | 0,115 | 0,000 |
| Prompt Guard 2 86M | 86M | 0,254 | 0,786 | 0,859 | 0,917 | 0,50 | 0,047 | 0,000 |
| Prompt Guard 2 22M | 22M | 0,221 | 0,696 | 0,794 | 0,709 | 0,00 | 0,006 | 0,000 |
| ProtectAI v2 | 184M | 0,245 | 0,717 | 0,714 | 0,879 | 0,82 | 0,434 | 0,000 |
| deepset | 184M | 0,267 | 0,545 | 0,822 | 1,000 | 1,00 | 0,714 | 0,000 |

Advertencias de los autores: CBX Benchmark es un conjunto propio (2.506 filas de pares ataque/limpio emparejados y negativos difíciles) generado por el mismo generador que parte de los datos de entrenamiento, por lo que cabe esperar ventaja de casa para los modelos CBX. Las celdas marcadas con ⚠ en la model card indican modelos probablemente entrenados sobre ese benchmark. BIPIA contiene un 75% de ataques, de modo que una clasificación aleatoria ya obtendría 0,75 de AP. En el split de test propio (v2.2, 5.584 filas), el modelo de 17M alcanza AP 0,976, detectando el 90,4% de los ataques con un 3,8% de falsas alarmas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 16,8M de parámetros (el repositorio completo ocupa 0,1 GB); no se publican cifras oficiales de VRAM por cuantización.
- GPU recomendadas: cualquier GPU moderna con al menos 1-2 GB de memoria libre; los autores no publican una lista específica. El modelo usa GPU si está disponible y cae a CPU en caso contrario.
- Cabe en cualquier GPU de consumo, incluidas integradas y modelos de gama baja, dado su tamaño.
- Despliegue: paquete Python propio del repositorio (`PromptInjectionDetector` en `cbx_prompt_injection.py`), instalable vía `pip install -r requirements.txt`; descarga con `huggingface_hub`. No se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI, y al ser un encoder de clasificación no es el formato habitual de esos servidores de generación.
- Latencia declarada: aproximadamente 6 ms por 1.000 tokens en GPU y 37 ms por 1.000 tokens en CPU. No se publica throughput agregado ni latencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-prompt-injection-detector-17M | 17M | 2.048 tokens (ventanas) | Encoder ModernBERT con canal como entrada | Apache 2.0 | Hugging Face (CobuildX-AI) |
| Prompt Guard 2 22M (Meta) | 22M | no disponible | Clasificador de inyecciones y jailbreaks | no disponible en la informacion | Hugging Face (meta-llama) |
| Prompt Guard 2 86M (Meta) | 86M | no disponible | Clasificador de inyecciones y jailbreaks | no disponible en la informacion | Hugging Face (meta-llama) |
| ProtectAI v2 | 184M | no disponible | DeBERTa-v3-base afinado para inyecciones | no disponible en la informacion | Hugging Face (protectai) |
| PIGuard | 184M | no disponible | Clasificador de inyecciones | no disponible en la informacion | Hugging Face (leolee99) |

En las métricas publicadas por CobuildX-AI, el modelo de 17M obtiene el mejor AP en CBX (0,961) y en deepset (0,874) de la comparativa, y un AP competitivo en BrowseSafe (0,837) y BIPIA (0,826). En la métrica de captura de InjecAgent queda por detrás de ProtectAI v2 (0,82) y PIGuard (0,75), con 0,64. En tasa de falsos positivos sobre NotInject, el 0,026 del 17M es claramente inferior al 0,434 de ProtectAI v2 y al 0,714 de deepset. Estas cifras proceden del propio autor del modelo y deben interpretarse con cautela por la ventaja de casa en CBX.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés; su comportamiento en castellano u otros idiomas no está documentado.
- Ventaja de casa en benchmarks: CBX Benchmark fue generado por el mismo generador que parte de los datos de entrenamiento, por lo que las cifras de CBX sobreestiman probablemente el rendimiento real en dominios nuevos.
- Dependencia del canal: si se omite el canal, la definición de ataque se relaja y se pierde parte de la cobertura sobre acciones sensibles en canales no interactivos.
- Agregación por máximo en textos largos: una única ventana marcada eleva la puntuación de toda la entrada, lo que puede aumentar falsos positivos en documentos largos con contenido legítimo sensible.
- Riesgo de falsos negativos en ataques novedosos: no se publican datos de robustez frente a ataques adversariales o paráfrasis fuera de distribución.
- Umbral no universal: el 0,5 es el punto de decisión del modelo; en producción conviene calibrarlo con datos propios, y los autores no ofrecen una guía cuantitativa de calibración por dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan garantías ni cláusulas de responsabilidad adicionales; conviene revisar el fichero de licencia del repositorio.
- Madurez: 98 descargas y 1 like en el momento de la consulta, versión v0.2 y benchmark propio aún no publicado, lo que limita la validación independiente.
- No sustituye a otras capas de seguridad: es un clasificador de texto y no cubre ataques multimodales, manipulación de herramientas fuera del texto ni problemas de permisos en el agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-17M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Variante 32M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-32M
- Variante 68M: https://huggingface.co/CobuildX-AI/cbx-prompt-injection-detector-68M
- Prompt Guard 2 86M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M
- Prompt Guard 2 22M: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-22M
- ProtectAI v2: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
- deepset: https://huggingface.co/deepset/deberta-v3-base-injection
- PIGuard: https://huggingface.co/leolee99/PIGuard
- Dataset BrowseSafe-bench: https://huggingface.co/datasets/perplexity-ai/browsesafe-bench
- Repositorio BIPIA: https://github.com/microsoft/BIPIA
