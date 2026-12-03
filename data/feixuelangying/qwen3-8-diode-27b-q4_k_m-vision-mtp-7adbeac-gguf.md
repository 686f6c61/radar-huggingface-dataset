# feixuelangying/qwen3.8-diode-27b-q4_k_m-vision-mtp-7adbeac-GGUF

## Resumen

`feixuelangying/qwen3.8-diode-27b-q4_k_m-vision-mtp-7adbeac-GGUF` es una distribucion cuantizada en formato GGUF del modelo `heterodoxin/qwen-3.8-27b-abliterated`, a su vez derivado del Qwen3.8 27B del equipo Qwen de Alibaba Cloud. El autor de esta build, feixuelangying, publica los pesos en cuantizacion Q4_K_M (~16 GB) junto con un proyector de vision en BF16 (~888 MB), lo que permite inferencia multimodal local con llama.cpp y Ollama. El modelo conserva las capas de Multi-Token Prediction (MTP) del original, habilitando decodificacion especulativa nativa.

La relevancia de esta ficha radica en que empaqueta en un unico artefacto tres caracteristicas poco frecuentes en modelos abiertos de 27B: vision, decodificacion especulativa MTP y contexto verificado de 100.000 tokens con cache KV cuantizada en `q8_0`. Ademas, al proceder de una variante "abliterated", se ha eliminado la direccion de rechazo del modelo base, lo que cambia sustancialmente su comportamiento en temas sensibles.

La build esta pensada para despliegue en una sola GPU de consumo alta (24 GB o mas) o en instancias cloud, con instrucciones explicitas para Ollama 0.40.19 y `llama-server`. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8) con capas MTP para decodificacion especulativa; proyector de vision separado |
| Parametros totales | 27B (nominal); el campo safetensors del repo indica 460.730.096, dato inconsistente con el tamano del repo (18,1 GB) y el nombre del modelo |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 100.000 tokens verificados con cache KV `q8_0` y Flash Attention |
| Tipos de cuantizacion | Q4_K_M (pesos principales); BF16 (proyector de vision `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`.gguf`), con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Qwen3.8 con aproximadamente 27.000 millones de parametros. Sobre esa arquitectura, la variante `heterodoxin/qwen-3.8-27b-abliterated` aplica una tecnica de "abliteration": se identifica y se elimina la direccion de activacion asociada al rechazo, de modo que el modelo deja de negarse a responder en ciertas categorias de peticiones. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica principal de esta build es la conservacion de una capa MTP (Multi-Token Prediction) que actua como cabecera de borrador para decodificacion especulativa. Con `draft_num_predict = 4`, la tasa de aceptacion medida del borrador es de 0,76875, lo que reduce el numero de pasos de decodificacion necesarios. El proyector de vision se mantiene en BF16 para preservar la calidad de la representacion visual, mientras que los pesos del lenguaje se comprimen a Q4_K_M. La conversion se realizo con llama.cpp build b12774 (v1.1.0).

## Capacidades

- Generacion de texto y razonamiento general en modo conversacional.
- Entrada multimodal de imagenes a traves del proyector `mmproj` en BF16 (descripcion, VQA, extraccion de informacion visual).
- Modos de pensamiento configurables: `false`, `low`, `medium` (por defecto) y `xhigh`, que ajustan la profundidad de razonamiento antes de responder.
- Decodificacion especulativa nativa mediante MTP, con aceleracion de la generacion.
- Contexto largo de hasta 100.000 tokens, adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Comportamiento "abliterated": responde sin los filtros de rechazo habituales del modelo base.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; debe validarse en despliegue.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a los 100.000 tokens de contexto y al proyector de vision, se pueden procesar informes, contratos o papers con figuras y tablas en una sola pasada sin trocear el contenido.
- Asistente local de escritorio con privacidad: al caber en una GPU de 24 GB y ejecutarse con Ollama, permite desplegar un asistente multimodal sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Procesamiento por lotes de imagenes y texto: pipelines que necesiten describir capturas, clasificar documentos escaneados o extraer datos de formularios pueden beneficiarse de la inferencia local con throughput mejorado por MTP.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar como se comporta un modelo sin direccion de rechazo, comparar respuestas frente al original y analizar sesgos residuales.
- Prototipado rapido de agentes con contexto largo: el modelo puede mantener el estado de una tarea multi-paso en una ventana amplia, con modos de pensamiento ajustables segun la complejidad del paso.
- Despliegue en infraestructura propia con API compatible con OpenAI: mediante `llama-server` o Ollama expuesto por Tailscale Funnel, se integra en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Generacion creativa y roleplay sin restricciones: el caracter abliterated lo hace apto para escenarios narrativos donde el modelo base rechazaria contenido, siempre que el operador asuma la responsabilidad editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la tasa de aceptacion del borrador MTP (0,76875 con `draft_num_predict = 4`), que no es comparable con benchmarks estandar de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan ~16 GB; el proyector de vision ~888 MB; la cache KV en `q8_0` para 100.000 tokens anade varios GB adicionales. Para contexto completo se recomienda una GPU de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para contexto moderado; A100 40/80 GB, H100 o L40S para contexto completo de 100.000 tokens y concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 o GPUs con 24 GB, con contexto reducido si se quiere margen para la cache KV.
- Opciones de despliegue: Ollama >= 0.40.19 (recomendado por el autor), `llama-server` de llama.cpp con `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--spec-type draft-mtp` y `--spec-draft-n-max 4`.
- Latencia y throughput: no disponibles de forma absoluta; la decodificacion especulativa con MTP reduce los pasos de generacion, pero no se publican tokens por segundo medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-diode-27b (esta ficha) | 27B | 100.000 (verificado) | Si (mmproj BF16) | Apache 2.0 | GGUF en HF |
| heterodoxin/qwen-3.8-27b-abliterated | 27B | no disponible | no disponible | Apache 2.0 | Pesos originales en HF |
| Qwen3.8 27B (base) | 27B | no disponible | no disponible | Apache 2.0 | Pesos oficiales del equipo Qwen |

La comparativa con otros modelos de la misma categoria (por ejemplo, variantes GGUF de 27B-32B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El caracter "abliterated" elimina la direccion de rechazo del modelo base: puede generar contenido sensible, ofensivo o inseguro que el original bloquearia. No es recomendable exponerlo directamente a usuarios finales sin una capa de moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de fidelidad.
- El campo de parametros totales del repo (460.730.096) es inconsistente con el nombre del modelo (27B) y el tamano del repo (18,1 GB); conviene tratar el dato con cautela.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera del ingles y el chino, idiomas habituales en la familia Qwen.
- El contexto de 100.000 tokens esta verificado con cache KV `q8_0`; con otros tipos de cache o sin Flash Attention el limite practico puede ser menor.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y de cumplimiento que el operador debe evaluar.
- Dependencia de versiones concretas de Ollama (>= 0.40.19) y llama.cpp (b12774) para que la decodificacion MTP y el proyector de vision funcionen como se describe.
- El repo no incluye informacion sobre tool calling ni sobre el formato de chat esperado mas alla del `Modelfile` proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/feixuelangying/qwen3.8-diode-27b-q4_k_m-vision-mtp-7adbeac-GGUF
- Modelo base abliterated: https://huggingface.co/heterodoxin/qwen-3.8-27b-abliterated
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
- Equipo Qwen (Alibaba Cloud): no se proporciona URL especifica en la informacion disponible.
