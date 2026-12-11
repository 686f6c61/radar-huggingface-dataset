# agibeliver/GigaChat4-37B-Abliterated-GGUF

## Resumen

GigaChat4-37B-Abliterated-GGUF es una cuantización en formato GGUF del modelo GigaChat4-37B-Abliterated, una variante "abliterada" (con los mecanismos de rechazo suprimidos mediante edición de pesos) del modelo GigaChat4-37B-A4B. El autor de esta distribución es el usuario de Hugging Face agibeliver, que publica el artefacto en formato Q4_K_M de 22,8 GB para su uso con llama.cpp. El modelo está orientado explícitamente a tareas de ciberseguridad y pentesting, según declara la propia model card.

El modelo cuenta con 37.471.467.328 parámetros totales según los pesos en safetensors del modelo base, y se distribuye bajo licencia MIT. Soporta los idiomas ruso e inglés. Su relevancia radica en que ofrece una alternativa de pesos abiertos, ejecutable en hardware de consumo (la model card cita un Mac con 48 GB de RAM y chip M4), para tareas de seguridad ofensiva donde los modelos alineados convencionales suelen rechazar las peticiones.

La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: la model card solo documenta el proceso de cuantización, el fichero generado y un comando de prueba. Todo lo que no consta explícitamente se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GigaChat4-37B-A4B; la nomenclatura "A4B" sugiere arquitectura MoE con parametros activos, pero no se confirma en la informacion disponible) |
| Parametros totales | 37.471.467.328 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 22,8 GB) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base GigaChat4-37B-A4B en la informacion proporcionada. El sufijo "A4B" en el nombre del modelo base es consistente con una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parametros activos, pero este dato no se confirma explicitamente en la model card ni en los metadatos disponibles, por lo que debe tratarse como una inferencia no verificada.

El proceso de "abliteración" consiste en una edicion de pesos que suprime la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder a peticiones que un modelo alineado convencional rechazaria. La model card no documenta el metodo concreto de abliteracion aplicado, ni el volumen o composicion de los datos de entrenamiento originales, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional mas alla de la propia cuantizacion Q4_K_M.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Respuestas sustantivas a peticiones de seguridad ofensiva sin rechazos, segun la prueba de humo documentada por el autor (ejemplo: explicacion paso a paso de una inyeccion SQL).
- Modo de razonamiento configurable: la model card menciona el uso de `--reasoning-format deepseek` y la posibilidad de desactivar el razonamiento mediante `--chat-template-kwargs '{"reasoning":false}'`, lo que implica soporte de etiquetas think en la plantilla de chat.
- Compatibilidad con plantillas Jinja (`--jinja`) para el formateo de conversaciones.
- Soporte de decodificacion especulativa en llama.cpp (parametro `--spec-type`), aunque la prueba documentada la desactiva.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Vision o audio: no disponible.

## Casos de uso

- Formacion en seguridad ofensiva: el modelo responde a peticiones sobre tecnicas como inyeccion SQL, lo que permite usarlo como apoyo docente en cursos de pentesting y hacking etico, donde un modelo alineado convencional se negaria a explicar el mecanismo.
- Analisis de vulnerabilidades en entornos controlados: puede emplearse para generar explicaciones tecnicas de clases de fallos (XSS, CSRF, desbordamientos) y proponer vectores de prueba en laboratorios aislados.
- Redaccion de informes de pentesting: con 37B parametros totales y soporte de ruso e ingles, puede ayudar a estructurar hallazgos y recomendaciones en ambos idiomas.
- Asistencia en CTFs: util como generador de pistas y explicaciones de tecnicas de explotacion en competiciones de captura de la bandera, ejecutandose localmente en un Mac con 48 GB de RAM segun la model card.
- Despliegue local con llama.cpp: al ser un GGUF Q4_K_M de 22,8 GB, se puede servir con `llama-cli` o `llama-server` en hardware de consumo, sin depender de APIs externas, lo que resulta util para entornos con requisitos de confidencialidad.
- Investigacion sobre alineamiento y abliteracion: sirve como objeto de estudio para comparar el comportamiento de un modelo abliterado frente a su version alineada en tareas sensibles.
- Traduccion tecnica ruso-ingles: su soporte nativo de ambos idiomas permite usarlo para traducir documentacion de seguridad entre las dos lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es una prueba de humo cualitativa ("respuesta sustantiva a peticiones de seguridad ofensiva, sin rechazos") sin metricas numericas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 23 GB para el fichero Q4_K_M de 22,8 GB, mas el espacio de contexto y el estado de inferencia; la model card confirma su funcionamiento en un Mac con 48 GB de RAM unificada (M4).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) queda al limite para el fichero completo, y resultan mas holgadas soluciones con 48 GB o mas (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas de VRAM, aunque con poco margen para contexto largo; tambien en Mac Apple Silicon con memoria unificada suficiente (48 GB citados).
- Opciones de despliegue: llama.cpp (requiere una version con soporte de GigaChat4, segun la model card, PR #32767); Ollama y vLLM no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. La prueba documentada usa `-ngl 0` (sin offload a GPU) y `-t 6`, lo que sugiere ejecucion en CPU en ese test concreto.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria (modelos abliterados de ~37B en formato GGUF), por lo que no es posible establecer una comparativa rigurosa sin inventar cifras.

## Limitaciones y advertencias

- Modelo abliterado: la supresion de los mecanismos de rechazo implica que puede generar contenido danino, ilegal o eticamente problematico; su uso debe restringirse a entornos controlados y con supervision.
- Riesgo de alucinacion: no hay datos publicados sobre su fiabilidad factual; como todo modelo generativo, puede producir afirmaciones incorrectas con apariencia de certeza.
- Idiomas: solo ruso e ingles confirmados; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica, lo que impide planificar cargas de trabajo con ventanas largas.
- Requisito de runtime especifico: necesita una version de llama.cpp con soporte de GigaChat4 (PR #32767); versiones anteriores no cargaran el modelo correctamente.
- Configuracion de razonamiento: la plantilla requiere parametros concretos (`--jinja --reasoning-format deepseek`), y desactivar el razonamiento exige pasar `--chat-template-kwargs '{"reasoning":false}'`; una configuracion incorrecta puede degradar las respuestas.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre las implicaciones legales del contenido generado.
- Procedencia: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no documenta el proceso de abliteracion ni validaciones extensas; la trazabilidad es limitada.
- Parametros activos y arquitectura MoE sin confirmar: planificar el rendimiento en funcion de los 37B totales puede sobreestimar el coste real si se trata de un MoE.

## Enlaces

- Repositorio GGUF: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated-GGUF
- Modelo base: https://huggingface.co/agibeliver/GigaChat4-37B-Abliterated
- Pull request de llama.cpp con soporte de GigaChat4: PR #32767 (referenciado en la model card; no se dispone de URL directa en la informacion proporcionada)
