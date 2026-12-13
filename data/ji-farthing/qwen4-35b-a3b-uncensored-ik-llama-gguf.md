# ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-ik-llama-GGUF es una cuantizacion en formato GGUF de la familia Qwen4, concretamente del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario ji-farthing. Se trata de una variante "abliterated" y sin censura (uncensored) del modelo original, orientada a generacion de texto y conversacion, con pesos cuantizados mediante imatrix para su uso con el motor ik_llama (una bifurcacion optimizada de llama.cpp). El repositorio esta marcado como de acceso restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de la descarga.

La nomenclatura "35B-A3B" sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, aunque el dato de parametros reales en safetensors del repositorio asciende a 55.518.065.792 (unos 55,5 mil millones), lo que apunta a una discrepancia entre el nombre comercial y el conteo efectivo de pesos. El modelo es de tipo text-only (solo texto), sin capacidades multimodales declaradas, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece una alternativa sin filtros de seguridad para desarrolladores e investigadores que necesitan evaluar comportamientos del modelo sin las capas de rechazo habituales, empaquetada en GGUF para despliegue en hardware de consumo o servidores con GPU modestas. El tag "mtp" sugiere soporte de multi-token prediction, y "endpoints_compatible" indica compatibilidad con endpoints de inferencia estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura A3B; detalles no disponibles |
| Parametros totales | 55.518.065.792 (55,5 mil millones, segun safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3 mil millones (según el sufijo A3B); no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para ik_llama) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de las etiquetas del repositorio. El sufijo "A3B" en el nombre es consistente con una arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token sobre un total nominal de 35 mil millones, si bien el conteo real de safetensors (55,5 mil millones) no coincide con esa cifra, lo que puede deberse a parametros no activos, embeddings o a una convencion de nombrado distinta. El tag "mtp" indica soporte de multi-token prediction, una tecnica de decodificacion especulativa que permite predecir varios tokens por paso para acelerar la inferencia.

El modelo deriva de OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" del Qwen4 original. La abliteration es una tecnica de edicion de pesos que elimina la direccion de rechazo en el espacio de activaciones, reduciendo la tendencia del modelo a negarse a responder. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se realizo con imatrix (matriz de importancia) para preservar la calidad en precision reducida, y esta optimizada para el motor ik_llama.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos sin filtros de seguridad.
- Razonamiento y respuesta a instrucciones en modo texto.
- Generacion de codigo y matematicas (capacidad esperable en la familia Qwen, aunque no confirmada en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponible el listado de idiomas.
- Modo thinking o razonamiento extendido: no confirmado.
- Capacidades de vision o audio: no, el modelo es text-only.
- Comportamiento sin censura (uncensored/abliterated): reduce los rechazos, lo que permite explorar respuestas que el modelo original bloquearia.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varian las respuestas al eliminar la direccion de rechazo, comparando con el Qwen4 original para analizar sesgos y comportamientos emergentes.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros estandar resultan limitativos.
- Evaluacion de cuantizaciones: al estar en GGUF con imatrix, sirve para medir la perdida de calidad frente al modelo en precision completa en tareas de generacion libre.
- Despliegue en hardware de consumo: la cuantizacion GGUF permite ejecutar un modelo de gran tamano en GPU con VRAM limitada o en CPU, usando ik_llama o llama.cpp.
- Experimentacion con decodificacion especulativa: el tag mtp permite probar tecnicas de multi-token prediction para acelerar la inferencia en pipelines de investigacion.
- Generacion de datos sinteticos: util para crear datasets de entrenamiento o evaluacion en dominios donde se necesita diversidad sin rechazos, con revision humana posterior.
- Chatbot de proposito general autoalojado: integrable en aplicaciones conversacionales donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 55,5 mil millones de parametros en GGUF requiere aproximadamente 30-35 GB en cuantizacion de 4 bits, 20-24 GB en 3 bits y 40-45 GB en 5-6 bits; en 8 bits superaria los 55 GB. Cifras orientativas, no confirmadas para esta cuantizacion concreta.
- GPU recomendadas: A100 80 GB o H100 para precision alta; RTX 4090 (24 GB) para cuantizaciones de 3-4 bits; multiples GPU consumer para 5-6 bits.
- Cabe en GPU de consumo: si, en cuantizaciones de 3-4 bits en una RTX 4090 o similar con 24 GB, o repartido entre varias GPU.
- Opciones de despliegue: ik_llama (motor objetivo), llama.cpp, y potencialmente Ollama o servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles; dependen de la cuantizacion, el hardware y el soporte de mtp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-ik-llama-GGUF (este) | 55,5B totales (nominal 35B-A3B) | No disponible | Apache 2.0 | GGUF, gated en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-A3B nominal | No disponible | No disponible | HF, pesos originales |
| Qwen4-35B-A3B (original) | 35B-A3B nominal | No disponible | No disponible | HF |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": elimina deliberadamente los filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en produccion.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones agresivas y en el modo sin censura, donde el modelo puede afirmar con seguridad informacion falsa.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas.
- Discrepancia entre el nombre (35B-A3B) y el conteo real de parametros (55,5B): conviene verificar el comportamiento real antes de asumir costes de inferencia.
- Longitud de contexto e idiomas no documentados: no se puede garantizar soporte para ventanas largas ni para castellano de forma especifica.
- Licencia Apache 2.0 permite uso comercial, pero el operador asume toda la responsabilidad legal sobre el contenido generado.
- Cuantizacion GGUF: perdida de calidad respecto al modelo original, mas acusada en bits bajos; no apta para vLLM/TGI sin conversion.
- Sin garantias de mantenimiento: repositorio de un autor individual con pocas descargas y likes, lo que reduce la fiabilidad a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-Uncensored-ik-llama-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio ik_llama: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
