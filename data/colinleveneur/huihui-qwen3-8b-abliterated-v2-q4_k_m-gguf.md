# ColinLeveneur/Huihui-Qwen3-8B-abliterated-v2-Q4_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion GGUF en formato Q4_K_M del modelo Huihui-Qwen3-8B-abliterated-v2, una variante "abliterated" (es decir, con los mecanismos de rechazo suprimidos mediante edicion de direcciones de activacion) del Qwen3-8B de Alibaba. La conversion la ha realizado el usuario ColinLeveneur empleando llama.cpp a traves del espacio GGUF-my-repo de ggml.ai, y el resultado es un unico archivo de aproximadamente 5 GB pensado para inferencia local con llama.cpp.

El modelo subyacente es un transformer denso de 8.190.735.360 parametros (unos 8,19 mil millones) con licencia Apache 2.0 heredada de Qwen3-8B. La relevancia de esta publicacion es practica: ofrece el modelo base ya empaquetado en un formato listo para ejecutarse en hardware de consumo, sin necesidad de convertir pesos ni de disponer de GPU de数据中心. Es, por tanto, una pieza de infraestructura de despliegue mas que un modelo nuevo.

Conviene subrayar que la model card de este repositorio es minima: solo documenta el proceso de conversion y los comandos de uso con llama.cpp, y remite a la model card original de huihui-ai para cualquier detalle sobre entrenamiento, capacidades o evaluacion. No se han publicado resultados de benchmarks ni informacion sobre composicion del dataset en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); detalles no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo `huihui-qwen3-8b-abliterated-v2-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del Qwen3-8B original: un transformer denso de aproximadamente 8,19 mil millones de parametros. La variante "abliterated" de huihui-ai se obtiene aplicando tecnicas de abliteration, que identifican y eliminan las direcciones de activacion asociadas a la negativa a responder y las proyectan fuera de los pesos, reduciendo la tendencia del modelo a rechazar peticiones. Este repositorio no aporta informacion adicional sobre el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos solo podrian consultarse en la model card del modelo base original.

La innovacion tecnica de esta publicacion es puramente de formato: la conversion a GGUF Q4_K_M mediante llama.cpp y el espacio GGUF-my-repo. La cuantizacion Q4_K_M aplica 4 bits a la mayoria de tensores con mezcla de precisiones en capas sensibles, lo que reduce el peso del modelo hasta unos 5 GB manteniendo un compromiso razonable entre calidad y tamano. No hay decodificacion especulativa, atencion lineal ni otras optimizaciones propias documentadas en este repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `chat` del repositorio.
- Comportamiento "uncensored" o sin rechazo: la abliteration reduce las negativas del modelo base ante peticiones que normalmente rechazaria.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite servirlo mediante APIs compatibles.
- Inferencia local mediante llama.cpp (CLI y servidor).
- Capacidades especificas de Qwen3-8B (razonamiento, codigo, matematicas, tool calling, multilingue): no confirmadas en la informacion proporcionada para esta variante concreta; deben verificarse contra el modelo base.

## Casos de uso

- Inferencia local en estaciones de trabajo: el archivo GGUF Q4_K_M de unos 5 GB se ejecuta con llama.cpp en equipos sin GPU dedicada de gran capacidad, lo que permite experimentar con un modelo de 8B en local.
- Prototipado de asistentes conversacionales: gracias a la etiqueta `chat` y a la compatibilidad con endpoints, se puede levantar un servidor local (`llama-server`) y conectarlo a un frontend de chat para pruebas rapidas.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar como la supresion de direcciones de rechazo afecta al comportamiento del modelo y a sus sesgos, en entornos controlados.
- Generacion de texto creativo sin restricciones de contenido: para casos donde el modelo base rechaza temas sensibles por politica, esta variante ofrece respuestas sin bloqueo, siempre con supervision humana.
- Evaluacion comparativa de cuantizaciones: al ser una conversion Q4_K_M concreta, sirve para medir la perdida de calidad frente al modelo en precision completa en tareas de generacion.
- Despliegue en entornos air-gapped: el formato GGUF y el tamano contenido permiten llevar el modelo a maquinas sin conexion para tareas de procesamiento de texto internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa unos 5 GB; con overhead de contexto y cache KV, se recomienda al menos 6-8 GB de VRAM o de memoria unificada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090; en el ambito profesional, A100 o H100 si se busca mayor throughput, aunque el modelo es pequeno para estas GPUs.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU (Apple Silicon o x86) con llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y servidor), y por extension Ollama u otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (Huihui-Qwen3-8B-abliterated-v2 Q4_K_M) | 8,19 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Variante sin censura, cuantizada para local |
| Qwen3-8B (original) | 8,19 B | no disponible | safetensors | Apache 2.0 | Modelo base con alineacion estandar |
| Huihui-Qwen3-8B-abliterated-v2 (base de este repo) | 8,19 B | no disponible | safetensors | Apache 2.0 | Version abliterated sin cuantizar |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para produccion sin filtros externos y supervision.
- Riesgo elevado de alucinacion, comun en modelos de 8B, y no cuantificado en esta variante.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; no se han publicado evaluaciones de esa degradacion.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto en este repositorio; deben consultarse en la model card de huihui-ai.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de plataformas o normativa segun el caso de uso; la responsabilidad recae en el desplegador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ColinLeveneur/Huihui-Qwen3-8B-abliterated-v2-Q4_K_M-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
