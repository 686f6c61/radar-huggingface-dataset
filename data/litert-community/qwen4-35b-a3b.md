# litert-community/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado originalmente por Qwen (Alibaba). Esta ficha cubre la version empaquetada por litert-community para ejecucion local en dispositivos mediante LiteRT-LM, el runtime de Google para inferencia on-device.

La relevancia de este empaquetado reside en que comprime el modelo base en ficheros unicos `.litertlm` autosuficientes que caben en equipos de 16, 24 y 32 GB o mas, con cuantizaciones Q2, Q3 y Q4 y una tabla de embeddings n-grama (PLE) de aproximadamente 10 GiB que se pagina bajo demanda desde disco. Soporta contexto de 128K a 256K por defecto y hasta 1M de tokens, vision a 768 px, modo thinking y tool calling en paralelo, todo con aceleracion nativa mediante Metal en Apple Silicon, WebGPU y TensorRT-RTX en NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 128K-256K por defecto; hasta 1M (configurable con `--max-num-tokens`) |
| Tipos de cuantizacion | Q4 (~4.1 bits/peso), Q3 (~3.4 bits/peso), Q2 (~2.4 bits/peso); capas densas sensibles a 8 bits, expertos MoE dispersos a 2-4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Tamano del repo | 78.2 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 35B de parametros totales y 3B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. El empaquetado LiteRT-LM mantiene las capas densas sensibles a 8 bits mientras que los expertos dispersos se cuantizan a 2-4 bits, y la tabla de embeddings n-grama por capa (PLE) de unos 10 GiB se pagina bajo demanda desde almacenamiento, permitiendo que el fichero Q2 de 20.5 GiB se ejecute en 16 GB de RAM.

No se dispone de informacion detallada sobre el dataset de entrenamiento, numero de tokens, composicion ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes a 768 px: capturas de pantalla, recibos, tablas, graficos y codigo.
- Modo thinking (razonamiento extendido) activable mediante `--thinking`.
- Tool calling en paralelo (parallel tool calling).
- Soporte de agentes y razonamiento multi-paso, verificado con Hermes Agent y tareas de codigo CLI.
- Reutilizacion de KV-cache multi-turno.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Compatible con servidor OpenAI-compatible (`litert-lm serve`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 128K-256K tokens (hasta 1M), lo que permite mantener historiales extensos y reutilizar KV-cache entre turnos.
- Agentes de codigo en local: con tool calling en paralelo y modo thinking, puede ejecutarse en portatiles de 16-32 GB para tareas de edicion de codigo multi-paso sin depender de la nube.
- Analisis de documentos e imagenes en el dispositivo: la vision a 768 px permite procesar capturas, recibos y tablas localmente, manteniendo la privacidad de datos sensibles.
- Asistentes privados on-device: al ejecutarse con LiteRT-LM en macOS, Windows, Linux, Android, iOS y web, es adecuado para aplicaciones donde los datos no deben salir del dispositivo.
- Generacion aumentada por recuperacion (RAG) local: el contexto de hasta 1M tokens permite indexar grandes volumenes de documentacion en un entorno sin conexion.
- Integracion en pipelines de desarrollo: el servidor OpenAI-compatible en `http://localhost:9379/v1` permite conectar Open WebUI, Hermes Agent o cualquier cliente compatible para automatizacion de flujos.
- Prototipado de agentes multimodales: la combinacion de vision, tool calling y thinking mode facilita experimentar con agentes que interactuan con interfaces graficas o documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun variante:
  - Q4 (Day-0): 27.4 GiB en disco / 16.9 GiB en GPU; recomendado para Macs de 32 GB+ y GPUs NVIDIA RTX de 24 GB.
  - Q3 (Balanced): 24.9 GiB en disco / 14.1 GiB en GPU; recomendado para Macs de 24 GB y portatiles RTX de 24 GB.
  - Q2 (Compact): 20.5 GiB en disco / 10.0 GiB en GPU; recomendado para Macs de 16 GB y GPUs NVIDIA RTX de 16 GB.
- GPU recomendadas: Apple Silicon (Metal), NVIDIA RTX (TensorRT-RTX via `--backend=npu`), WebGPU en Windows/Linux/web.
- Cabe en GPU consumer: si, en RTX de 16 GB (Q2) y 24 GB (Q3/Q4).
- Opciones de despliegue: LiteRT-LM (`litert-lm run` y `litert-lm serve`), servidor OpenAI-compatible en localhost:9379.
- Latencia y throughput: no disponible en la informacion proporcionada; la model card indica "velocidades interactivas" a contexto completo de 128K-256K en Metal y TensorRT-RTX, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (LiteRT-LM) | 35B totales / 3B activos | 128K-256K, hasta 1M | Apache 2.0 | Hugging Face (litert-community) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; debe asumirse el riesgo habitual de los LLM.
- Limitaciones de contexto o idioma: el contexto por defecto es 128K (Q2) o 256K (Q3/Q4); ampliar a 1M requiere configuracion explicita y puede afectar al rendimiento. Los idiomas soportados no estan detallados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La precision de vision y conocimiento es menor en Q2; la model card recomienda Q3 o Q4 para maxima precision.
- Requiere `litert-lm-nightly` (>= 0.21.0.dev20261213), una version preliminar que puede cambiar.
- El rendimiento depende del backend (Metal, WebGPU, TensorRT-RTX); no todos los backends ofrecen las mismas prestaciones.
- El fichero Q2 (20.5 GiB) se ejecuta en 16 GB de RAM gracias a la paginacion bajo demanda del PLE, lo que implica acceso a disco y puede afectar a la latencia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LiteRT-LM: https://developers.google.com/edge/litert-lm
- LiteRT: https://developers.google.com/edge/litert
- Guia CLI: https://developers.google.com/edge/litert-lm/cli/configuration
- Blog de LiteRT-LM sobre Qwen 4: https://huggingface.co/blog/litert-community/qwen4-in-litertlm
- ML Drift: https://developers.googleblog.com/ml-drift-next-gen-gpu-aiml-inference-at-the-edge/
- Hermes Agent: https://pypi.org/project/hermes-agent/
