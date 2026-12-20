# ambarQ-models/ambarq-models

## Resumen

ambarQ Models es un repositorio agregado de archivos GGUF que alimenta ambarQ, un asistente de IA para Android que ejecuta la inferencia íntegramente en el dispositivo, sin conexión a servidores externos. El repositorio no contiene un modelo propio único, sino una colección de pesos cuantizados derivados de modelos abiertos de terceros (Qwen3.5, Qwen3, Qwen2.5, Qwen2.5-Coder, Gemma 3 y Gemma 4) junto con componentes auxiliares de memoria y búsqueda semántica.

El proyecto se orienta a inferencia local en telefonos clasificados por capacidad (clases S a D), con archivos que van desde aproximadamente 0,3 GB hasta 5 GB. La propuesta diferencial es privacidad por diseno: chats, memoria y documentos se almacenan cifrados en el dispositivo, sin cuenta de usuario, sin anuncios y sin entrenamiento con conversaciones del usuario. El repositorio tiene 9.878 descargas y 1 like, con un tamano total de 34,7 GB y licencia compuesta por archivo.

La relevancia actual radica en la combinacion de un catalogo curado de modelos pequenos (0,5B a 4B) con una capa de orquestacion en el dispositivo: un modelo de planificacion fine-tuneado por el propio equipo, busqueda de memoria con EmbeddingGemma 300M y reranking con bge-reranker-base. Todo ello pensado para funcionar en modo avion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base: Qwen, Gemma) |
| Parametros totales | No disponible (repositorio agregado; los modelos base van de 270M a 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Ingles (segun metadatos del autor) |
| Licencia | other / per-file-see-license-md (los modelos base Qwen y Gemma figuran como Apache-2.0 en la tabla del autor) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo fundacional propio. Agrega archivos GGUF ya convertidos de modelos abiertos de Alibaba Cloud (Qwen) y Google (Gemma), verificados por SHA-256 contra la subida original o por el nombre del conversor registrado dentro del archivo. Las conversiones proceden de Unsloth y de los repositorios oficiales de Qwen.

La capa de orquestacion si incluye trabajo propio: **Nomad Core** es un Qwen3 0.6B o Qwen2.5 0.5B fine-tuneado por ambarQ que planifica cada turno, mantiene notas de chat y construye memoria en el dispositivo. Se complementa con EmbeddingGemma 300M para busqueda de memoria y bge-reranker-base para ordenar resultados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general (clases S y A con modelos de 1,7B a 4B).
- Asistencia de codigo mediante la linea Nirvan, basada en Qwen2.5-Coder 1.5B y 0.5B.
- Procesamiento de documentos: PDF, Word, presentaciones y fotos de texto.
- Creacion de recordatorios mediante lenguaje natural.
- Busqueda web opcional bajo demanda del usuario.
- Chat privado "Shunya": sin historial, sin memoria, capturas bloqueadas y borrado al cerrar.
- Gestion explicita de memoria: ver, corregir, olvidar o desactivar.
- Ejecucion offline completa tras la descarga inicial del modelo.
- Seleccion automatica de modelo segun la clase de capacidad del telefono (S a D).

## Casos de uso

- Asistente personal offline en Android: el modelo responde consultas generales sin conexion, usando modelos de 0,5B a 4B segun la clase del dispositivo, lo que permite funcionar en modo avion y en zonas sin cobertura.
- Resumen y consulta de documentos locales: el usuario carga PDF, Word o presentaciones y pregunta sobre su contenido; el procesamiento ocurre en el dispositivo, evitando enviar documentos sensibles a la nube.
- Extraccion de texto de fotos: las imagenes de texto se procesan localmente para alimentar preguntas o notas, util en entornos con requisitos de privacidad.
- Gestion de recordatorios por voz o texto: el modelo interpreta la peticion y crea el recordatorio, aprovechando la capa de planificacion Nomad Core.
- Asistencia de programacion movil: la linea Nirvan (Qwen2.5-Coder 1.5B/0.5B) permite consultas de codigo y explicaciones de fragmentos desde el telefono.
- Chat sensible sin rastro: el modo Shunya elimina historial y memoria al cerrar, adecuado para consultas medicas, legales o personales que el usuario no quiere persistir.
- Recuperacion de memoria personal: la combinacion de EmbeddingGemma 300M y bge-reranker-base permite recuperar notas y conversaciones previas relevantes a la pregunta actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los archivos van desde aproximadamente 0,3 GB (modelos de 270M-0,5B) hasta 4,98 GB (Gemma 4 E4B Q4_K_M).
- Dispositivo objetivo: telefonos Android, clasificados por el propio sistema en clases S (mas capaz) a D (mas basico).
- El sistema recomienda modelos segun la capacidad medida del telefono, con un rango de 0,3 GB a 5 GB.
- Despliegue mediante llama.cpp (formato GGUF); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- VRAM, GPU recomendadas, latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambarQ Models (agregado) | 270M a 4B | No disponible | GGUF | other / per-file | Hugging Face |
| Qwen3 4B (base de Lok Max) | 4B | No disponible en esta ficha | GGUF oficial | Apache-2.0 | Hugging Face |
| Gemma 4 E4B-it (base de Drishti Max) | 4B | No disponible en esta ficha | GGUF (Unsloth) | Apache-2.0 | Hugging Face |
| Phi-4-mini (base de Anant) | No disponible en esta ficha | No disponible en esta ficha | GGUF | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos base citados por el autor; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un agregado de modelos de terceros, no un modelo unico; cada archivo tiene su propia licencia y procedencia.
- El autor declara soporte solo de ingles en los metadatos, aunque los modelos base Qwen y Gemma son multilingues: el comportamiento en castellano no esta verificado.
- La licencia es "other" con enlace a LICENSE.md por archivo; es necesario revisar cada archivo antes de uso comercial.
- No se publican datos de benchmarks, contexto maximo ni calidad de cuantizacion, lo que dificulta evaluar el rendimiento real.
- Riesgo de alucinacion inherente a modelos pequenos (0,5B a 4B) en tareas de razonamiento complejo.
- La aplicacion Android esta en fase de pruebas, no disponible aun en Google Play.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La busqueda web es opcional y requiere conexion, rompiendo el modo offline cuando se activa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ambarQ-models/ambarq-models
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Qwen3-4B GGUF oficial: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Qwen3-1.7B GGUF oficial: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Qwen3-0.6B GGUF oficial: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Qwen2.5-1.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Qwen2.5-0.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Qwen2.5-Coder-1.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Qwen2.5-Coder-0.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF
- Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Gemma 4 E4B-it GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Qwen3.5-4B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qwen3.5-2B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Qwen3.5-0.8B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Gemma 4 E2B-it GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
