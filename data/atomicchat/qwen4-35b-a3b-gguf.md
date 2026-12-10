# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal (texto e imagen) de arquitectura MoE desarrollado por Qwen (Alibaba). Esta ficha cubre la cuantizacion GGUF publicada por AtomicChat a partir de los pesos originales, con builds que incorporan la tabla de lookup n-gram y la actualizacion de pesos de prediccion multi-token (MTP) del 7 de diciembre de 2026. El modelo resuelve tareas de generacion de texto, razonamiento, codigo y comprension de imagen a texto, y su naturaleza MoE lo hace atractivo para inferencia local en hardware modesto.

El nombre comercial indica 35B, pero los pesos en safetensors del modelo base suman 56.376.690.560 parametros totales, con un subconjunto activo por token (la designacion A3B sugiere aproximadamente 3B activos, dato no confirmado de forma explicita en la informacion disponible). El repositorio GGUF ocupa 745 GB e incluye multiples niveles de cuantizacion, desde builds de 2 bits hasta opciones de mayor precision.

La relevancia actual de esta ficha radica en la ingenieria de despliegue: AtomicChat demuestra que un fichero de 24,23 GB (AD-IQ2_XS) puede ejecutarse bajo un limite de 8 GB de RAM en Linux haciendo que llama.cpp lea bajo demanda la tabla n-gram y las filas de expertos desde SSD, alcanzando 8,26 tokens/s en un EPYC de 16 hilos y 77,40 tokens/s en un M4 Max con 48 GiB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen), con prediccion multi-token (MTP) y tabla de lookup n-gram |
| Parametros totales | 56.376.690.560 |
| Parametros activos | aproximadamente 3B (segun denominacion A3B; no confirmado explicitamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en multiples niveles, incluido AD-IQ2_XS (24,23 GB); catalogo completo no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base; MLX 4-bit en repo separado |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 745,0 GB |
| Descargas / likes | 352.584 / 163 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y capacidad multimodal de imagen a texto. La model card de la cuantizacion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es la incorporacion de una tabla de lookup n-gram junto con la actualizacion de pesos de prediccion multi-token (MTP) del 7 de diciembre de 2026, que permite decodificacion especulativa a nivel de n-gramas.

La aportacion de AtomicChat se centra en el empaquetado para inferencia local: cada build GGUF incluye la tabla n-gram y esta construido con imatrix (cuantizacion con matriz de importancia). El diseno permite que llama.cpp lea de forma perezosa filas individuales de la tabla n-gram y de los expertos desde el SSD, lo que reduce el requisito de memoria en tiempo de ejecucion a costa de depender de almacenamiento rapido.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas en varios pasos.
- Generacion de codigo, incluida la escritura de geometria y escenas en Python a partir de instrucciones en lenguaje natural.
- Comprension de imagen a texto (pipeline image-text-to-text), con entrada de imagenes junto a texto.
- Prediccion multi-token (MTP) y decodificacion asistida por tabla n-gram para acelerar la generacion.
- Ejecucion en llama.cpp y en la aplicacion Atomic Chat, con compatibilidad de endpoints.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con poca RAM: usar el build AD-IQ2_XS (24,23 GB) con llama.cpp configurado para leer la tabla n-gram y los expertos desde SSD permite ejecutar el modelo bajo un limite de 8 GB de RAM en Linux, util para portatiles y servidores CPU-only.
- Estaciones de trabajo Apple Silicon: con la version MLX 4-bit o los GGUF en un M4 Max con 48 GiB de memoria unificada se obtienen 77,40 tokens/s, adecuado para asistentes interactivos y edicion de codigo en local.
- Generacion de codigo grafico y escenas 3D: el modelo escribio una escena completa de una calle de Shanghai de los anos 30 como geometria Python para un renderizador, caso replicable en herramientas de autoria procedural y prototipado visual.
- Asistentes conversacionales con entrada de imagen: al ser image-text-to-text, sirve para describir capturas, extraer informacion de imagenes y responder preguntas sobre ellas en una aplicacion de escritorio.
- Procesamiento por lotes en servidores CPU: con 8,26 tokens/s en un EPYC de 16 hilos, resulta viable para tareas asincronas de generacion de texto donde la latencia no es critica.
- Despliegue en aplicaciones de escritorio: la integracion con Atomic Chat y llama.cpp facilita empaquetar el modelo en clientes locales sin depender de la nube.
- Experimentacion e investigacion: la licencia Apache 2.0 y la disponibilidad de varios niveles de cuantizacion permiten comparar precision frente a rendimiento en un mismo modelo MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia del build AD-IQ2_XS:

| Entorno | Hardware | Memoria | Throughput |
|---|---|---|---|
| Linux CPU, llama.cpp | EPYC 16 hilos, limite de 8 GB de RAM, lectura desde SSD | 8 GB | 8,26 tokens/s |
| Apple Silicon, memoria unificada | M4 Max | 48 GiB | 77,40 tokens/s |

## Requisitos de hardware

- VRAM/RAM: el build AD-IQ2_XS ocupa 24,23 GB en disco y puede ejecutarse con un limite de 8 GB de RAM si se permite la lectura bajo demanda desde SSD; las cuantizaciones superiores requieren mas memoria, con cifras no disponibles.
- GPU recomendadas: no disponibles de forma explicita; el modelo se ha validado en CPU (EPYC) y en Apple Silicon (M4 Max).
- Consumer GPU: no se confirma compatibilidad con GPU de consumo en la informacion proporcionada; el caso validado es CPU y memoria unificada de Apple.
- Opciones de despliegue: llama.cpp, aplicacion Atomic Chat, mlx-vlm con la release MLX 4-bit en Apple Silicon, y API externa para la variante Uncensored.
- Almacenamiento: se recomienda SSD local, ya que llama.cpp lee filas de n-gram y de expertos bajo demanda.
- Latencia y throughput: 8,26 tokens/s en EPYC de 16 hilos con 8 GB de RAM y 77,40 tokens/s en M4 Max con 48 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF de AtomicChat) | 56,4B totales, ~3B activos | no disponible | apache-2.0 | GGUF, MLX 4-bit, API | Multimodal, MTP, tabla n-gram |
| Qwen4-35B-A3B Uncensored (GGUF) | mismos pesos base | no disponible | apache-2.0 | GGUF y API | Variante sin censura del mismo modelo |
| Qwen3.8-27B (GGUF de AtomicChat) | no disponible | no disponible | no disponible | GGUF | Referenciado en el mismo ecosistema del autor |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos del modelo ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar un rendimiento multilingue o de contexto largo.
- El rendimiento en el modo de 8 GB de RAM depende criticamente de un SSD rapido; con almacenamiento lento el throughput caera.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de desplegar en produccion.
- El repositorio ocupa 745 GB, por lo que descargar el conjunto completo requiere planificacion de almacenamiento; se recomienda descargar solo el nivel de cuantizacion necesario.
- La variante Uncensored es un repositorio distinto y no comparte las mismas garantias de alineacion.
- Los datos de parametros activos (~3B) se infieren de la denominacion A3B y no estan confirmados de forma explicita.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-MLX-AD-4bit
- GGUFs Uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Coleccion Qwen4 de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de la variante Uncensored: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Demo de escena 3D (tram-3d.html): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF/blob/main/assets/tram-3d.html
