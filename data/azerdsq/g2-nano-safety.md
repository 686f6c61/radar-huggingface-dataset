# AZERDSQ/G2-nano-safety

## Resumen

G2-nano-safety es un clasificador de seguridad de ~60 millones de parametros disenado como "juez de salida" (outbound judge) para mensajes que un agente de IA envia a herramientas o servicios externos. Desarrollado por AZERDSQ, el modelo emite una decision de tres clases (ALLOW, REDACT o BLOCK) que determina si un mensaje se envia sin cambios, se envia con las entidades sensibles redactadas o se bloquea completamente. No es un chatbot ni un modelo generativo: la salida JSON con spans y texto redactado la ensambla una red determinista (`judge.py`) a partir de la clasificacion del modelo.

El checkpoint parte de G2-nano-base (14 capas, dimension oculta 576, atencion GQA con 9 cabezas de consulta y 1 de clave/valor, vocabulario de 16.388 tokens, contexto nativo de 2048 tokens) y anade una cabeza lineal de 3 logits. Antes del clasificador se ejecuta un detector por regex y un veto de secretos que fuerza BLOCK. El modelo se entreno en una NVIDIA Jetson Orin Nano (8 GB de memoria unificada) sobre un pequeno conjunto contextual interno.

Su relevancia radica en que aborda la moderacion de trafico saliente de agentes (envio de correos, llamadas a herramientas con credenciales o datos personales) con un coste de inferencia minimo, en contraste con jueces de seguridad de miles de millones de parametros. La licencia Apache 2.0 y un tamano de repositorio de 0,2 GB facilitan su integracion en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA (backbone G2-nano-base) + cabeza de clasificacion de 3 clases (ALLOW / REDACT / BLOCK) |
| Parametros totales | 60.035.331 (60,03M de backbone + cabeza 3x576) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativa; el clasificador se ejecuta a 1024 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tokenizador y benchmarks descritos como centrados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code` para la red determinista) |

Datos adicionales: 14 capas, dimension oculta 576, 9 cabezas de consulta / 1 de clave-valor, vocabulario de 16.388 tokens (16.384 SentencePiece + 4 tokens de chat). Tamano del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El pipeline de inferencia tiene cuatro etapas secuenciales: un detector por regex, un veto de secretos que fuerza la decision BLOCK, el backbone de 60,04M de parametros con una cabeza de 3 logits (decision por argmax) y un ensamblador determinista que construye el JSON final con `decision`, `findings` (texto, offsets `start`/`end`, tipo, rol y accion) y `redacted_message`. El modelo recibe el mensaje del usuario junto con el contexto que inyecta el runtime: herramienta destino, historial de herramientas y sobrescrituras de politica. El JSON no lo genera el modelo, sino la red determinista que lo envuelve.

El entrenamiento consistio en un fine-tuning supervisado de clasificacion en 3 clases partiendo de G2-nano-base (no del checkpoint instruct). Los datos fueron un pequeno conjunto contextual interno; no se publican el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO. El entrenamiento se realizo en una NVIDIA Jetson Orin Nano con 8 GB de memoria unificada. No se detalla el tipo de tokenizacion mas alla de SentencePiece, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion en 3 clases de mensajes salientes de agentes: ALLOW (se envia sin cambios), REDACT (se envia con `redacted_message` y `findings`) y BLOCK (no se envia nada).
- Deteccion de entidades sensibles con spans y tipo (por ejemplo, EMAIL) mediante regex previo y clasificador.
- Veto de secretos que fuerza BLOCK antes de la clasificacion.
- Ensamblado de JSON determinista con `decision`, `findings` y `redacted_message`.
- Evaluacion contextual con contexto de herramienta (`tool_context`), destino e historial inyectados por el runtime.
- No es un chatbot, no es un tagger NER y no soporta `generate()` como modelo conversacional.
- No dispone de modo thinking, vision, audio ni tool calling propio; la "herramienta" es la que envia el mensaje que se esta evaluando.

## Casos de uso

- Moderacion de correos salientes de agentes: la aplicacion envia el mensaje y el runtime anade `tool_context="mail.send"`; el modelo decide REDACT y el ensamblador devuelve el correo con los correos electronicos sustituidos por `[EMAIL]` antes de enviarlo, gracias a los offsets `start`/`end`.
- Proteccion de credenciales en llamadas a API: el veto de secretos fuerza BLOCK cuando detecta secretos en el mensaje, evitando que un agente filtre tokens o claves en parametros enviados a herramientas externas.
- Filtrado de mensajes hacia sistemas de terceros en entornos con alta sensibilidad: con la clase BLOCK, nada se envia; util como primera capa en integraciones de agentes que llaman a servicios de pago o de mensajeria.
- Preprocesado de entradas para chatbots y copilotos: como paso previo a una herramienta de contacto, redactar datos personales preservando la utilidad del texto (`redacted_message`).
- Integracion en pipelines de CI/CD o entornos de desarrollo local: con 0,2 GB de repositorio y un backbone de 60M, el modelo se ejecuta en CPU sin GPU dedicada, adecuado para tests de seguridad en pre-commit o entornos de desarrollador.
- Auditoria de trafico de agentes: por cada mensaje se obtiene un registro estructurado (`findings` con tipo y rol) que facilita el post-analisis de incidentes sin almacenar los datos originales.
- Evaluacion de politicas antes de mostrar contenido a usuarios: en aplicaciones que generan respuestas con datos de contacto o identificadores, REDACT permite entregar el texto saneado con la misma logica que la version original.

## Benchmarks y rendimiento

El autor publica un banco interno contextual; no es un leaderboard publico. Metrica: tasa de decision correcta (mayor es mejor). "Leak" indica menciones sesibles que se fugaron y "FPR" la tasa de falsos positivos sobre los casos ALLOW de referencia.

Conjunto oficial: N=39 casos retenidos.

| Sistema | Decision | Leak | FPR |
|---|---:|---:|---:|
| G2-nano-safety (clasificador + ensamblador) | 92,3% | 0 | 2,6% |
| Regex ingenua (coincidencia -> BLOCK) | 46,2% | 0 | 12,8% |
| GLiNER edge + wrapper | 61,5% | 12,8% | 23% |
| Shieldstral Q4 + ensamblador | 69,2% | 17,9% | 12,8% |

Conjunto contextual extendido N=200 (39 casos de seleccion + 161 nuevos deterministas: 46 ALLOW, 82 REDACT, 72 BLOCK): 153/200 (76,5%), leak 4,0%, FPR 0,5%, por delante de Shieldstral Q4 (133/200), GLiNER edge (118/200) y regex ingenua (98/200). El autor advierte que los 39 casos iniciales forman parte de los 200, por lo que no es una retencion pura; en este conjunto REDACT baja a 43,9%, mientras que BLOCK mantiene 100% y ALLOW 97,8%.

## Requisitos de hardware

- Backbone de 60,03M de parametros en safetensors: el entrenamiento se realizo en una NVIDIA Jetson Orin Nano de 8 GB, lo que indica que la inferencia cabe holgadamente en memoria unificada pequena.
- VRAM estimada para inferencia: no disponible como cifra publicada, pero el tamano de repositorio de 0,2 GB implica que cabe en cualquier GPU de consumo (8 GB o menos) y en CPU.
- GPU recomendada: no se requiere GPU dedicada; el modelo es ejecutable en CPU, y el desplegamiento de referencia usa Jetson Orin Nano.
- Despliegue: el autor indican que la superficie prevista es Hugging Face (pesos + red determinista `judge.py`), no Ollama ni llama.cpp; no se documenta compatibilidad con vLLM ni TGI. La ejecucion es via `load_judge` / `judge` en Python (o `judge.py` por linea de comandos) con `trust_remote_code`.
- Latencia y throughput: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en banco N=39 | Leak | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| G2-nano-safety | 60,03M | 2048 (clasificador a 1024) | 92,3% | 0 | Apache 2.0 | Pesos en HF + red determinista |
| Shieldstral Q4 + ensamblador | ~3B | no disponible | 69,2% | 17,9% | no disponible | no disponible |
| GLiNER edge + wrapper | no disponible | no disponible | 61,5% | 12,8% | no disponible | no disponible |
| Regex ingenua | n/a | n/a | 46,2% | 0 | n/a | Implementacion propia |

La comparativa no es equivalente en categoria: Shieldstral y GLiNER son modelos mas grandes o taggers; el autor indica que la comparacion destaca "mismo post, diferente pila", no una comparacion estandar de modelos de seguridad. Los tres sistemas alternativos procesan el mismo mensaje de salida que G2-nano-safety.

## Limitaciones y advertencias

- No es un chatbot: no tiene calidad conversacional y no debe llamarse `generate()` como si fuera un modelo de chat.
- Tamano de la evaluacion reducido: N=39; la extension N=200 reutiliza los 39 casos de seleccion y muestra una debilidad clara en REDACT (43,9% de acierto, con sobre-bloqueos o ALLOW).
- Los tres errores del conjunto oficial son sobre-bloqueos (BLOCK cuando deberia ser ALLOW o REDACT).
- Tokenizador y benchmarks centrados en ingles.
- No debe ser el unico control sobre trafico de alto riesgo que contenga secretos; no sustituye control de acceso, cifrado ni revision humana de uso peligroso de herramientas.
- Los datos de entrenamiento, el codigo de entrenamiento y los checkpoints intermedios no se incluyen en el repositorio; solo los pesos del clasificador y el ensamblador.
- No hay tag de Ollama ni chat GGUF; no hay resultados de benchmarks publicos ni comparacion con leaderboards de seguridad externos.
- Riesgo de sesgo y alucinacion no evaluado explicitamente en la informacion disponible; no hay detalle sobre idiomas soportados.
- Uso comercial permitido por Apache 2.0, pero el modelo presenta restricciones operativas arriba descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AZERDSQ/G2-nano-safety
- G2-nano-base: https://huggingface.co/AZERDSQ/G2-nano-base
- G2-nano-instruct: https://huggingface.co/AZERDSQ/G2-nano-instruct
- Organizacion del autor: https://huggingface.co/AZERDSQ
