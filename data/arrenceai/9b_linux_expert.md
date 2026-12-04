# ArRENCEAI/9b_Linux_Expert

## Resumen

ArRENCE 9B Linux Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por ArRENCE AI, especializado en administración de sistemas Linux. Resuelve un problema concreto: ofrecer respuestas técnicamente correctas sobre systemd, montajes, fstab, SSH, permisos, ACLs, SELinux, AppArmor, journald, logrotate, redes, almacenamiento y reparación de sistemas de ficheros, sin necesidad de enviar consultas a servicios en la nube.

El modelo conserva la arquitectura y el contexto largo del Qwen3.5-9B original, con 8.953.803.264 parámetros totales, y se distribuye exclusivamente en formato GGUF (cuantizaciones Q4_K_M y Q5_K_M) para su uso en LM Studio, llama.cpp, Ollama y aplicaciones locales compatibles. Su principal argumento es la reducción de errores factuales frente al modelo base: según la model card, entre un 18% y un 43% menos de errores verificados por dos evaluadores automáticos sobre 300 preguntas de Linux reservadas para test.

Es relevante ahora porque los equipos de operaciones necesitan asistentes que funcionen en local, con licencia Apache-2.0 y sin dependencia de API externa, y porque el ajuste prioriza respuestas directas (modo thinking desactivado en la plantilla integrada) con una reducción del 27% en la longitud de las respuestas manteniendo cobertura equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3.5, identificador `qwen35` en llama.cpp); detalles internos de capas y atención no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 32.768 tokens recomendado en LM Studio; 16.384 por defecto; 8.192 en máquinas con poca memoria. El contexto nativo del modelo base no se especifica |
| Tipos de cuantizacion | GGUF Q4_K_M (5,63 GB) y Q5_K_M (6,47 GB) |
| Idiomas soportados | Inglés (`en`) únicamente, según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se distribuyen safetensors en el repositorio |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-9B, un transformer denso de algo menos de 9.000 millones de parámetros. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente indica que se trata de un ajuste supervisado sobre el modelo base y que la plantilla de chat incorpora el modo thinking desactivado por defecto. No se especifican innovaciones arquitectónicas propias: hereda las del Qwen3.5 original (velocidad, huella de memoria y contexto largo).

La información de entrenamiento disponible se limita a la evaluación: 300 preguntas de Linux reservadas, un test Longform-250 con 250 peticiones reales evaluadas contra 844 puntos clave extraídos de páginas de manual, y un test Recall-250. Los resultados se midieron con dos evaluadores automáticos (GLM-5.3-Flash y DeepSeek-V4.1-Flash) y con scripts. No hay datos publicados sobre el corpus de ajuste, el número de ejemplos ni la metodología exacta de alineación.

## Capacidades

- Generación de texto técnico especializado en administración de sistemas Linux: unidades y timers de systemd, montajes y fstab, SSH y gestión de claves, permisos y ACLs, SELinux y AppArmor, journald y logrotate, redes, almacenamiento y reparación de sistemas de ficheros.
- Respuestas directas sin cadena de razonamiento visible: el modo thinking está desactivado en la plantilla integrada, por lo que devuelve la respuesta final en lugar de un bloque de razonamiento.
- Uso de herramientas (tool calling / function calling): evaluado en BFCL v3, con un 90,0% de acierto en casos "simple" y un 88,8% en casos de "irrelevancia" (cuando no procede llamar a ninguna herramienta).
- Concisión controlada: cobertura de puntos clave equivalente al modelo base con un 27% menos de palabras.
- Capacidades multilingües: limitadas al inglés según la model card; no se declara soporte de castellano ni de otros idiomas.
- No se declaran capacidades de visión, audio ni agentes multi-paso autónomos más allá del uso de herramientas.

## Casos de uso

- Asistencia a administradores de sistemas en local: el modelo responde consultas sobre systemd, fstab, permisos y SELinux sin que el contenido salga de la máquina, lo que encaja en entornos con requisitos de confidencialidad o air-gapped.
- Redacción y revisión de unidades systemd y timers: puede generar ficheros `.service` y `.timer` con directivas correctas y explicar dependencias, lo que reduce errores en despliegues automatizados.
- Diagnóstico de arranque y montajes: con 16.384 tokens de contexto puede recibir fragmentos de `dmesg`, `journalctl` y `fstab` y proponer causas probables y comandos de verificación.
- Automatización con tool calling: su 90,0% en BFCL v3 "simple" permite integrarlo en asistentes que invocan funciones de inventario, ejecución remota o consulta de estado, con una tasa de abstención razonable (88,8% en casos sin herramienta adecuada).
- Soporte interno de helpdesk técnico: al responder en inglés de forma concisa y con menos errores factuales que el base, es adecuado para bases de conocimiento internas y bots de primera línea en equipos cuyo idioma de trabajo sea el inglés.
- Formación y documentación técnica: puede generar guías breves sobre SSH, claves, ACLs o logrotate con menor verbosidad, útil para runbooks y material de onboarding.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (5,63 GB) cabe en tarjetas de 8 GB, lo que permite tener el asistente siempre disponible en el portátil del administrador.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación propia del autor, no replicada de forma independiente):

| Benchmark | ArRENCE 9B Linux Expert | Qwen3.5-9B | Ornith-1.5-9B |
|---|---|---|---|
| Errores factuales (juez GLM-5.3-Flash) | 18% menos que Qwen3.5-9B | Referencia | 43–61% más errores que ArRENCE |
| Errores factuales (juez DeepSeek-V4.1-Flash) | 43% menos que Qwen3.5-9B | Referencia | 43–61% más errores que ArRENCE |
| Respuestas sin errores factuales (GLM) | 23% | 11% | No disponible |
| Respuestas sin errores factuales (DeepSeek) | 44% | 20% | No disponible |
| Longform-250, cobertura de puntos clave | 80,7% | 81,9% | No disponible |
| Longitud de respuesta | 27% menos palabras que Qwen3.5-9B | Referencia | No disponible |
| BFCL v3 "simple" | 90,0% | 93,8% | No disponible |
| BFCL v3 "irrelevance" | 88,8% | 84,2% | No disponible |
| Recall-250 (Q4_K_M vs Q5_K_M) | 211/250 (Q4_K_M) frente a 214/250 (Q5_K_M) | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales en la información disponible. Las cifras de errores factuales provienen de una evaluación del propio autor con jueces automáticos, no de una revisión independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8 GB para Q5_K_M (6,47 GB de pesos más overhead de contexto y caché KV) y en torno a 6,5–7 GB para Q4_K_M (5,63 GB de pesos).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q5_K_M; RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores son suficientes. Para contexto largo (32.768 tokens) conviene 12–16 GB. En entornos de servidor, A100 o H100 no son necesarias por tamaño, pero permiten mayor paralelismo y throughput.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB y con Q5_K_M en 8 GB ajustando el offload o reduciendo el contexto a 8.192. También funciona en equipos con memoria unificada (Apple Silicon).
- Opciones de despliegue: LM Studio (runtime llama.cpp reciente, necesario por la arquitectura `qwen35`), llama.cpp, Ollama y otras aplicaciones compatibles con GGUF. No se menciona soporte de vLLM ni TGI para estos pesos.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| ArRENCE 9B Linux Expert | 8,95B | Hasta 32.768 (recomendado) | Especialista en Linux, respuestas directas | Apache-2.0 | GGUF (Q4_K_M, Q5_K_M) |
| Qwen3.5-9B (base) | 9B | No especificado en la información disponible | Modelo generalista | No disponible en la información | Safetensors y otros |
| Ornith-1.5-9B | 9B (según nombre) | No disponible | Modelo generalista comparable | No disponible | No disponible |

Frente al modelo base, ArRENCE 9B Linux Expert pierde alrededor de 3,8 puntos en BFCL v3 "simple" (90,0% frente a 93,8%) y gana 4,6 puntos en "irrelevance" (88,8% frente a 84,2%), además de reducir errores factuales en el dominio Linux según la evaluación del autor. No se dispone de datos suficientes para comparar con otras alternativas especializadas en sistemas.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas, y la model card advierte de que las opciones de muestreo se validaron para evitar palabras no inglesas en las respuestas.
- Sesgos: no se documentan sesgos específicos, pero al ser un fine-tune sobre un modelo generalista puede heredar los del base, no evaluados en esta ficha.
- Alucinación: aunque reduce errores factuales frente al base según la evaluación del autor, sigue produciendo respuestas incorrectas (el 23–44% de respuestas sin errores implica que la mayoría contiene al menos uno en la evaluación con juez automático). No debe usarse como fuente única en cambios destructivos de sistemas.
- Evaluación no independiente: todos los benchmarks proceden del autor y emplean jueces automáticos; no hay replicación externa ni comparación con MMLU u otros benchmarks estándar.
- Contexto: el límite práctico recomendado es 32.768 tokens; superarlo o usar contextos muy largos en GPU de 8 GB puede provocar fallos de memoria.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la información proporcionada.
- Dependencia de runtime: requiere una versión reciente de llama.cpp que soporte la arquitectura `qwen35`; versiones antiguas fallan con error de arquitectura desconocida.
- Producción: no hay datos publicados de latencia, throughput ni comportamiento en cargas concurrentes, por lo que el dimensionamiento debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del autor: https://arrenceai.com
- X (Twitter) del autor: https://x.com/ArRENCEAI
- Facebook del autor: https://www.facebook.com/arrenceai
- YouTube del autor: https://www.youtube.com/@ArRENCEAI
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Berkeley Function Calling Leaderboard (BFCL v3): https://gorilla.cs.berkeley.edu/leaderboard.html
- Pesos Q5_K_M: https://huggingface.co/ArRENCEAI/9b_Linux_Expert/blob/main/ArRENCE-9B-Linux-Expert-Q5_K_M.gguf
- Pesos Q4_K_M: https://huggingface.co/ArRENCEAI/9b_Linux_Expert/blob/main/ArRENCE-9B-Linux-Expert-Q4_K_M.gguf
