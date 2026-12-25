# avgrocketman/Qwen4-35B-A3B-FITQ

## Resumen

Qwen4-35B-A3B-FITQ es un espejo autoalojado del modelo Qwen4-35B-A3B en formato FITQ a 4,0 bits por peso (bpw), publicado por el usuario avgrocketman en Hugging Face. El modelo original procede del repositorio `peasantsmith/Qwen4-35B-A3B-FITQ` (revision fijada `29ddf3cab7e63a905d47d64c5e72ac31d9f0b845`) y esta asociado al motor "Qwen4 engine" de Peasant Smith / Project Maya, con enlace al repositorio de codigo en GitHub.

Se trata de una variante MoE de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura "35B-A3B" del nombre del repositorio. La cuantizacion FITQ a 4,0 bpw reduce el peso de los archivos a aproximadamente 30,17 GB, lo que facilita el despliegue en infraestructura propia con menos VRAM que los pesos en precision completa. El repositorio se organiza como un espejo determinista de dos fragmentos (shard) pensado para carga en arranque en frio con la herramienta `maya-qwen4moe` (v1.2.41, `sm_75`, CUDA 13.0).

Su relevancia es limitada y practica: la ficha publicada en Hugging Face no incluye informacion sobre el entrenamiento, el rendimiento ni el uso previsto del modelo, y el repositorio tiene 0 descargas y 0 likes, por lo que debe tratarse como un artefacto de redistribucion tecnica mas que como una ficha de modelo completa. Los pesos y ficheros de tokenizador acompanantes se declaran bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según la nomenclatura 35B-A3B; no se detalla en la model card) |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | 3B (según la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ a 4,0 bpw (4 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y tokenizador, según la model card) |
| Formato de pesos | FITQ (`model.fitq`) + tokenizer.tar con `tokenizer.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json`, `chat_template.jinja`, `config.json`, `generation_config.json`, `tiktoken.model`, `LICENSE` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de indicar que se trata del modelo Qwen4-35B-A3B y que los pesos se distribuyen en un unico fragmento FITQ de 30.174.578.560 bytes (SHA-256 `ef91c387f3003f36cdcaab18b8b9fbcbb5e8ffcf02da825b2d0b9f2c6a135955`). Por la convencion de nombres "35B-A3B" se infiere una arquitectura de mezcla de expertos (MoE) con unos 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero la model card no confirma el numero de expertos, la top-k, la dimension de la cabeza de atencion ni si utiliza atencion lineal o hibrida.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa. El unico detalle tecnico relevante es el empaquetado: el repositorio original se ha reempaquetado como un espejo determinista de dos shards (pesos + tarball de tokenizador) con metadatos reproducibles (`--sort=name --mtime='UTC 2020-01-01' --owner=0 --group=0 --numeric-owner`), pensado para cargas en frio reproducibles con `maya-qwen4moe`.

## Capacidades

- Generacion de texto: capacidad basica esperada de un modelo de lenguaje, aunque no se detalla en la model card.
- Razonamiento y codigo: no disponible.
- Matematicas: no disponible.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue autoalojado en entornos con GPU de arquitectura `sm_75` (Turing): el repositorio esta explicitamente disenado para cargarse con `maya-qwen4moe` v1.2.41 sobre CUDA 13.0 y tarjetas `sm_75`, por lo que su caso de uso natural es la inferencia local en equipos con ese perfil de hardware.
- Espejo de codigo abierto para reproducibilidad de artefactos: los dos shards y el tarball deterministico permiten fijar una revision concreta (`29ddf3cab7e63a905d47d64c5e72ac31d9f0b845`) en pipelines de MLOps y validar integridad mediante el SHA-256 publicado.
- Carga en arranque en frio de servicios de inferencia: la estructura de dos shards esta pensada para reducir el tiempo de carga y el numero de operaciones de I/O en nodos que reinician maquinas con frecuencia.
- Inferencia cuantizada a 4 bits por peso en infraestructura propia: la cuantizacion FITQ a 4,0 bpw reduce el peso de los archivos a unos 30,17 GB, lo que facilita su despliegue en servidores con menos VRAM que los pesos sin cuantizar.
- Servidores de experimentacion y benchmarking interno: al ser un artefacto de redistribucion, sirve para evaluar el rendimiento del motor `maya-qwen4moe` sobre el modelo Qwen4-35B-A3B sin depender del repositorio original.
- Archivado de una version fijada del modelo: el repositorio fija una revision concreta del upstream y garantiza que las futuras descargas recuperen exactamente los mismos pesos y tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El unico dato objetivo es el tamano del shard de pesos FITQ, 30.174.578.560 bytes (unos 30,17 GB), que es el minimo aproximado de memoria para cargar los pesos cuantizados a 4,0 bpw; a este valor hay que sumar la memoria de activaciones y de cache KV, que no se detalla.
- GPU recomendadas: no se indican modelos concretos; la model card menciona el perfil de arquitectura `sm_75` (generacion Turing) y CUDA 13.0 como entorno validado.
- Encaje en GPU de consumo: no disponible; con unos 30,17 GB de pesos, el modelo no cabe en GPUs de consumo de 16 GB o 24 GB en una sola tarjeta a ese nivel de cuantizacion.
- Opciones de despliegue: el autor indica `maya-qwen4moe` v1.2.41 como motor de carga. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no proporciona informacion de rendimiento ni identificacion de alternativas comparable en parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion del modelo; deben asumirse los riesgos tipicos de un modelo de lenguaje sin evaluacion publicada.
- No hay informacion sobre la longitud de contexto soportada ni sobre idiomas; no debe asumirse un soporte multilingue amplio.
- Los parametros activos (3B) y totales (35B) se derivan del nombre del modelo, no de una descripcion tecnica en la model card.
- El repositorio no tiene descargas ni likes: es un artefacto recien creado (25 de diciembre de 2026) y de terceros, no una publicacion oficial.
- El despliegue esta documentado solo para `maya-qwen4moe` v1.2.41 sobre CUDA 13.0 y `sm_75`; no se garantiza compatibilidad con otros motores o arquitecturas.
- La licencia Apache-2.0 se declara en la model card para los pesos y el tokenizador, pero el repositorio no incluye un fichero de licencia discriminado en la ficha de Hugging Face; conviene comprobar el `LICENSE` dentro de `tokenizer.tar` antes de uso comercial.
- El acceso masivo al modelo se da por los archivos FITQ y el tarball de tokenizador; el `tokenizer.tar` incluye el `config.json` con la configuracion del modelo, pero la ficha de Hugging Face no detalla su contenido.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/avgrocketman/Qwen4-35B-A3B-FITQ
- Repositorio original (upstream): `peasantsmith/Qwen4-35B-A3B-FITQ` en Hugging Face
- Repositorio del motor: https://github.com/mw00/project-maya
- Revision fijada del upstream: `29ddf3cab7e63a905d47d64c5e72ac31d9f0b845`
- Subdirectorio upstream citado: `Qwen4-35B-A3B-FITQ-4.0bpw/`
- SHA-256 del shard de pesos: `ef91c387f3003f36cdcaab18b8b9fbcbb5e8ffcf02da825b2d0b9f2c6a135955`
