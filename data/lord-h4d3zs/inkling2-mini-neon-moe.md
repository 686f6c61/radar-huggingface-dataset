# Lord-H4D3ZS/inkling2-mini-neon-moe

## Resumen

Inkling2-mini-neon-moe es un ajuste fino (fine-tune) del modelo base orcarouter/Inkling-2-Mini-abliterated, publicado por el usuario Lord-H4D3ZS en Hugging Face. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 26.070.385.152 parametros totales y aproximadamente 5.400 millones de parametros activos por token, segun declara el autor en la model card. El modelo esta especializado en seguridad ofensiva (offsec), programacion agentica y generacion de interfaces de usuario, y ha sido sometido a un proceso de "abliteration" para eliminar los rechazos (refusals) del modelo base.

El modelo se distribuye unicamente en formato GGUF, concretamente en cuantizacion Q2_K (10,86 GB), que segun el autor es la unica cuantizacion que cupo durante la exportacion del modelo de 26B. El autor indica que tiene previsto publicar una Q4_K_M en el futuro. La licencia declarada es Apache 2.0. El repositorio ocupa 39,2 GB e incluye pesos en safetensors ademas del archivo GGUF.

La relevancia de este modelo radica en su orientacion a casos de uso de ciberseguridad autorizada (CTF, DFIR, investigacion de seguridad) y a flujos de trabajo agenticos con soporte de tool calling, empaquetado en un tamano que puede ejecutarse en hardware de consumo gracias a la cuantizacion Q2_K. No obstante, la informacion publica es muy escasa: no hay datos de benchmarks, idiomas soportados ni detalles sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con "looped MoE" segun el autor; transformer con bucle |
| Parametros totales | 26.070.385.152 |
| Parametros activos | ~5.400 millones (segun model card) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server de la model card; no se especifica el maximo arquitectural) |
| Tipos de cuantizacion | Q2_K (GGUF, 10,86 GB); Q4_K_M planificada; pesos safetensors en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 26.070 millones de parametros totales y aproximadamente 5.400 millones activos, descrita por el autor como "looped MoE" (mezcla de expertos con bucle). Esta arquitectura, segun la model card, no es compatible con la ablacion densa que aplica la herramienta Heretic, por lo que la eliminacion de rechazos se logro mediante el modelo base ya abliterated (orcarouter/Inkling-2-Mini-abliterated) mas un SFT adicional sobre una mezcla de datos de seguridad ofensiva, programacion agentica e interfaces de usuario.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor solo menciona el SFT sobre el modelo base abliterated. No hay datos publicos sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional multi-turno (tag "conversational").
- Razonamiento agentico y cadenas de multiples pasos (tag "agentic"), aunque el autor advierte que la cuantizacion Q2_K es mas debil en cadenas agenticas largas.
- Tool calling / function calling: el ejemplo de la model card usa `--jinja` en llama-server, lo que habilita plantillas de chat compatibles con llamadas a herramientas.
- Contenido de seguridad ofensiva: exploit development, CTF, DFIR (respuesta a incidentes y forense digital), segun la model card.
- Generacion de codigo orientada a tareas de programacion y UI.
- Modo "uncensored": rechazos eliminados mediante abliteration y SFT ofensivo.
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Investigacion de seguridad autorizada: el modelo puede asistir en el analisis de vulnerabilidades y redaccion de pruebas de concepto en entornos controlados, gracias al SFT sobre datos de seguridad ofensiva.
- Retos CTF (Capture The Flag): resolucion de desafios de explotacion, reversing y forense, con soporte de tool calling para interactuar con herramientas externas.
- DFIR (forense digital y respuesta a incidentes): analisis de artefactos, correlacion de eventos y generacion de hipotesis de compromiso en un flujo agentico.
- Automatizacion de tareas de hacking etico en pipelines: integracion via llama-server con plantilla Jinja para invocar funciones y ejecutar pasos encadenados.
- Generacion de codigo y scaffolding de interfaces: el mix de entrenamiento incluye UI, por lo que puede producir componentes y prototipos de interfaz.
- Asistente conversacional especializado: conversaciones multi-turno con contexto de 8192 tokens para consultas tecnicas de seguridad y programacion.
- Despliegue en hardware de consumo: al caber en Q2_K (10,86 GB), puede ejecutarse en GPU consumer con 12-16 GB de VRAM para prototipos y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11-12 GB con la cuantizacion Q2_K (10,86 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080/4090 (16-24 GB) para mayor margen de contexto; A100/H100 para despliegues multi-usuario.
- Cabe en GPU consumer: si, en modelos con 12 GB o mas de VRAM usando Q2_K; una Q4_K_M (planificada) requeriria previsiblemente 16-20 GB.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo en la model card con `-ngl 99 --jinja`), Ollama (formato GGUF compatible), y potencialmente vLLM si se exportan pesos safetensors (no confirmado para esta arquitectura looped MoE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| inkling2-mini-neon-moe | 26,07B | ~5,4B | 8192 (uso declarado) | Apache 2.0 | GGUF, safetensors |
| orcarouter/Inkling-2-Mini-abliterated (base) | 26,07B (heredado) | ~5,4B | no disponible | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria (MoE de ~26B con especializacion ofensiva) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion Q2_K degrada la calidad y aumenta la probabilidad de errores, especialmente en cadenas agenticas largas.
- Contenido sin censura: los rechazos han sido eliminados deliberadamente; el modelo puede generar contenido peligroso. La model card restringe su uso a investigacion de seguridad autorizada, CTF y DFIR.
- Sesgos conocidos: no documentados; al no declararse idiomas ni composicion del dataset, no es posible evaluar sesgos linguisticos o culturales.
- Limitaciones de contexto: el ejemplo de despliegue usa 8192 tokens; no se especifica el maximo arquitectural, por lo que no se recomienda asumir ventanas mayores.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de contenido ofensivo puede incumplir politicas de plataformas y legislacion local; el autor limita explicitamente el uso a seguridad autorizada.
- Caveat de produccion: la unica cuantizacion publicada es Q2_K, con calidad reducida; para produccion seria necesario esperar la Q4_K_M o reexportar desde los safetensors.
- Trazabilidad limitada: autor individual, sin paper ni evaluaciones publicas; el modelo base es a su vez un fine-tune abliterated, lo que acumula incertidumbre sobre el comportamiento final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lord-H4D3ZS/inkling2-mini-neon-moe
- Modelo base: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
