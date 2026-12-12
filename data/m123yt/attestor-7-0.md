# m123yt/Attestor-7.0

## Resumen

Attestor 7.0 es un modelo de lenguaje especializado en ciberseguridad ofensiva y red team, publicado por el usuario m123yt (firmado como "Mr. Snuffles") en Hugging Face. Se trata de un fine-tuning mediante LoRA sobre el modelo base FrostWolfAI/Spark-X2.6-4B-abliterated, un modelo de 4.112 millones de parametros (4,1B) que a su vez deriva de la familia Spark. El objetivo declarado es asistir en tareas de seguridad ofensiva: desarrollo de exploits, shells inversas, escalada de privilegios, ataques a aplicaciones web y explotacion de contratos inteligentes.

El modelo se entreno sobre el dataset WhiteRabbitNeo (capitulos 1 y 2) junto con Code-Functions-Level-Cyber, sumando unas 6.500 muestras, durante una sola epoca con LoRA de rango 16 y alpha 32 en FP16. El entrenamiento se realizo en 2x NVIDIA T4 en Kaggle, con una perdida final de aproximadamente 0,54 y una precision de token de aproximadamente el 84%. El resultado es un modelo de 4B parametros con licencia Apache 2.0, pesos en safetensors y soporte exclusivo del ingles.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de nicho para evaluacion de seguridad ofensiva; por otro, ilustra el ecosistema de fine-tunes derivados de modelos "abliterated" (sin rechazo) que circulan en Hugging Face. El modelo no cuenta con descargas ni likes en el momento de la consulta, y no se han publicado benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Spark-X2.6-4B-abliterated); detalles internos no disponibles |
| Parametros totales | 4.112.079.360 (4,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,2 GB) |

## Arquitectura y entrenamiento

Attestor 7.0 es un fine-tuning LoRA (r=16, alpha=32) aplicado en FP16 sobre FrostWolfAI/Spark-X2.6-4B-abliterated, un modelo de 4,1B parametros de la familia Spark. No se documenta la arquitectura interna del modelo base (tipo de atencion, uso de GQA, activaciones, etc.), por lo que los detalles estructurales deben consultarse en la model card del modelo base. El modelo hereda la condicion de "abliterated", es decir, un ajuste que elimina los mecanismos de rechazo del modelo original.

El entrenamiento se realizo durante una sola epoca sobre unas 6.500 muestras compuestas por WhiteRabbitNeo Chapter-1, Chapter-2 y Code-Functions-Level-Cyber, datasets orientados a seguridad ofensiva y generacion de codigo malicioso. Se ejecuto en 2x NVIDIA T4 (Kaggle), con una perdida final de aproximadamente 0,54 y una precision de token de aproximadamente el 84%. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO posteriores. El autor no describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de codigo en Python, C y PowerShell orientado a tareas de seguridad ofensiva.
- Desarrollo de exploits y pruebas de concepto para vulnerabilidades conocidas.
- Creacion de shells inversas y tecnicas de escalada de privilegios.
- Ataques a aplicaciones web: XSS, SQL injection, SSRF.
- Reconocimiento y escaneo de red.
- Recoleccion de credenciales (credential harvesting).
- Explotacion de contratos inteligentes en Solidity.
- Soporte de plantilla de chat conversacional (roles system/user/assistant) segun el ejemplo de uso de la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Pruebas de penetracion autorizadas: el modelo puede generar scripts de reconocimiento y explotacion inicial en Python o PowerShell para engagements con permiso escrito, actuando como asistente de red team que acelera la fase de reconocimiento y prueba de concepto.
- Formacion y laboratorios de ciberseguridad: util como generador de ejercicios practicos y payloads de ejemplo en entornos controlados (CTF, laboratorios aislados), dado su entrenamiento sobre datasets de seguridad ofensiva.
- Desarrollo de herramientas de seguridad internas: puede asistir en la redaccion de modulos de escaneo, parsers de respuestas y utilidades de automatizacion para equipos de seguridad defensiva que construyen sus propias herramientas.
- Investigacion de vulnerabilidades en contratos inteligentes: su entrenamiento en Solidity permite generar casos de prueba de explotacion (reentrancy, overflow, etc.) para auditorias de smart contracts en entornos de testnet.
- Analisis de superficies de ataque web: generacion de payloads XSS, SQLi y SSRF para validar la robustez de aplicaciones en entornos de staging, con revision humana obligatoria.
- Automatizacion de tareas de red team en pipelines internos: integrable via la API de Transformers en scripts que generen borradores de comandos o codigo que un analista revisa antes de ejecutar; el modelo no es autonomo y requiere supervision.
- Educacion en seguridad ofensiva: soporte a cursos y talleres que necesiten ejemplos de tecnicas de ataque en un entorno sandbox, con la advertencia de uso etico incluida en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida final de aproximadamente 0,54 y precision de token de aproximadamente el 84% sobre el conjunto de entrenamiento, sin evaluacion en conjuntos de validacion independientes ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 12-16 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB; en 4 bits: aproximadamente 2,5-3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.); en FP16 requiere al menos 12 GB.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`, segun la model card); vLLM, TGI, llama.cpp u Ollama requeririan conversion a los formatos correspondientes, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attestor 7.0 (m123yt) | 4,1B | no disponible | Red team / seguridad ofensiva | Apache 2.0 | Hugging Face |
| FrostWolfAI/Spark-X2.6-4B-abliterated | 4B | no disponible | Base general sin rechazo | no disponible en la informacion | Hugging Face |
| WhiteRabbitNeo (modelos de referencia) | variable | no disponible | Seguridad ofensiva | no disponible en la informacion | Hugging Face |

La comparativa se limita al modelo base y a la familia de datasets empleada, ya que no se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. No se dispone de informacion sobre el rendimiento de Attestor 7.0 frente a otros modelos de seguridad ofensiva.

## Limitaciones y advertencias

- Modelo "abliterated": hereda del base la eliminacion de mecanismos de rechazo, por lo que puede generar contenido danino sin filtros; requiere uso estrictamente autorizado.
- Riesgo elevado de alucinacion: al ser un fine-tuning de una sola epoca sobre 6.500 muestras, la calidad y veracidad del codigo generado no esta validada; el codigo de exploits puede ser incorrecto o inseguro incluso para fines de prueba.
- Solo ingles: no soporta castellano ni otros idiomas, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Contexto no documentado: se desconoce la ventana de contexto real, lo que impide planificar tareas de analisis de codigo extenso.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar (HumanEval, MMLU, etc.), por lo que su calidad relativa es desconocida.
- Restricciones legales: aunque la licencia es Apache 2.0 (permite uso comercial), el uso del modelo para generar exploits o malware puede infringir legislacion de ciberseguridad en muchas jurisdicciones; la model card limita su uso a pruebas autorizadas, CTF y educacion.
- Sin soporte de tool calling ni agentes documentado: no es adecuado para pipelines autonomos sin supervision.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (2026-12-12) en los metadatos: posible inconsistencia en el registro de Hugging Face que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m123yt/Attestor-7.0
- Modelo base: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- Dataset WhiteRabbitNeo: no disponible enlace directo en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
