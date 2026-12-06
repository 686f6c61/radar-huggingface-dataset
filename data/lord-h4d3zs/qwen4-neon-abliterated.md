# Lord-H4D3ZS/qwen4-neon-abliterated

## Resumen

Qwen4-neon-abliterated es una version "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante edicion de pesos) del modelo Qwen3.6-35B-A3B de Alibaba Qwen. Lo publica el usuario Lord-H4D3ZS en Hugging Face bajo licencia Apache 2.0 y en formato GGUF para llama.cpp. El modelo base es una arquitectura MoE (mixture of experts) con 35.505.251.456 parametros totales, de los cuales solo una fraccion se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos).

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo artefacto: un MoE de gran tamano con activacion dispersa, un proceso de abliteration que elimina los mecanismos de rechazo del modelo original, y una orientacion declarada hacia coding, seguridad y DFIR (digital forensics and incident response) segun los tags del repositorio. Todo ello empaquetado en GGUF para inferencia local con llama.cpp.

El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 35,0 GB y acumula 10.850 descargas y 22 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; modelo base Qwen3.6-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos (MoE) en las que el total de parametros asciende a 35.505 millones pero solo se activan alrededor de 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion es el proceso de abliteration: una tecnica de edicion de pesos que identifica la direccion de activacion asociada al comportamiento de rechazo y la proyecta fuera de los pesos del modelo, de modo que el modelo deja de negarse a responder a ciertas peticiones. El autor no detalla la metodologia exacta ni el conjunto de datos de calibracion empleado para localizar esa direccion. El resultado se distribuye exclusivamente en GGUF, lo que implica que el proceso de abliteration se aplico presumiblemente sobre el modelo en precision completa y despues se convirtio a los formatos de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y resolucion de problemas, heredados del modelo base Qwen3.6.
- Generacion de codigo, con orientacion explicita segun el tag coding.
- Tareas de seguridad y DFIR (digital forensics and incident response), segun los tags del repositorio.
- Comportamiento sin rechazo (uncensored) gracias a la abliteration: responde a peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite desplegarlo tras una API compatible con el esquema de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis forense digital: el modelo puede resumir y correlacionar artefactos de un incidente (logs, lineas de tiempo, indicadores de compromiso) en conversaciones largas, aprovechando su orientacion declarada a DFIR y su comportamiento sin rechazo ante consultas sobre tecnicas de ataque.
- Red teaming y pruebas de penetracion: al no bloquear peticiones relacionadas con explotacion, resulta util para generar payloads de prueba, revisar configuraciones inseguras y documentar vectores de ataque en entornos controlados.
- Asistencia a desarrolladores en tareas de seguridad: revision de codigo en busca de vulnerabilidades, generacion de parches y explicacion de CWEs, apoyandose en el tag coding del modelo.
- Analisis de malware en laboratorio aislado: el modelo puede describir el comportamiento de muestras y proponer reglas de deteccion sin las negativas que impondria un modelo alineado.
- Generacion de codigo en pipelines internos: al ser un MoE con unos 3.000 millones de parametros activos, el coste por token es contenido y permite servir varias peticiones concurrentes en una sola GPU para tareas de autocompletado o generacion de tests.
- Despliegue local con llama.cpp: al distribuirse en GGUF, puede ejecutarse en estaciones de trabajo sin GPU de datacenter, lo que facilita su uso en entornos air-gapped donde no se permite enviar datos a APIs externas.
- Investigacion sobre alineacion y seguridad: sirve como referencia para estudiar como cambia el comportamiento de un modelo tras la abliteration, comparando respuestas con el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamano del repo (35,0 GB en GGUF), una cuantizacion de 4 bits rondaria los 18-20 GB, una de 5 bits los 22-25 GB y una de 8 bits los 35-38 GB; estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) podria alojar cuantizaciones de 4-5 bits; para 8 bits o precision completa se requeriria A100 40/80 GB o H100.
- Cabe en GPU de consumo: probablemente si, en cuantizaciones de 4 bits, en tarjetas con 24 GB o mas, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (libreria declarada), y por extension cualquier runtime compatible con GGUF como Ollama o servidores basados en llama.cpp. vLLM y TGI no se mencionan y habitualmente no cargan GGUF de forma nativa.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3.000 millones de parametros activos, el throughput por token deberia ser notablemente superior al de un denso de 35.000 millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-neon-abliterated (este) | 35.505 M | aprox. 3.000 M | no disponible | Apache 2.0 | GGUF | Abliterated, orientado a coding y DFIR, acceso gated |
| Qwen3.6-35B-A3B (base) | 35.505 M | aprox. 3.000 M | no disponible | Apache 2.0 | safetensors y otros | Modelo original alineado, rechaza peticiones sensibles |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | Apache 2.0 en la mayoria | GGUF y safetensors | Existen varias comunidades que publican versiones abliterated, pero no se dispone de datos verificables en esta busqueda |

No se dispone de informacion suficiente para comparar rendimiento (benchmarks) con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, instrucciones peligrosas o material ilegal. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar hechos, referencias o comandos; en contextos de seguridad esto es especialmente peligroso porque un comando mal generado puede danar sistemas.
- La abliteration puede degradar capacidades generales del modelo base (razonamiento, coherencia, seguir instrucciones); el autor no publica evaluaciones que cuantifiquen esa perdida.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Idiomas soportados no documentados: se desconoce el grado de competencia en castellano y en lenguas distintas del ingles y el chino.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar los terminos adicionales que imponga el autor.
- El modelo base Qwen3.6 puede tener sus propios terminos de uso que se heredan; verificar la compatibilidad antes de un despliegue comercial.
- El repositorio es de un autor individual (Lord-H4D3ZS) sin gobernanza corporativa: no hay garantias de mantenimiento, parches de seguridad ni soporte.
- Solo se distribuye en GGUF; no hay safetensors disponibles en este repositorio, lo que limita el ajuste fino y el uso con frameworks que requieren pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lord-H4D3ZS/qwen4-neon-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
