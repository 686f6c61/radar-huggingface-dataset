# manuelgscom/esanon-qwen3.5-0.8b

## Resumen

`esanon-qwen3.5-0.8b` es un modelo generativo de deteccion y anonimizacion de datos personales (PII) en textos en castellano, desarrollado por manuelgscom como parte de la coleccion esanon. Se trata de un ajuste completo (full fine-tuning) de `Qwen/Qwen3.5-0.8B` especializado en una unica tarea: localizar y extraer hasta 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, etc.) para poder eliminarlos antes de almacenar, compartir o enviar un texto a un servicio en la nube.

El modelo devuelve una lista JSON de valores detectados que codigo posterior localiza en el texto original, a diferencia de los clasificadores de la misma coleccion que etiquetan token a token. Con 0,8B de parametros y 535 MB en disco, es la variante mas ligera de las cuatro generativas de esanon y la unica medida en CPU (1.575 ms por texto frente a 239 ms en GPU). Su interes radica en ofrecer un detector de PII en castellano con licencia Apache 2.0, sin dependencia de APIs externas, orientado a cumplimiento del RGPD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (base Qwen3.5, fine-tuning completo) |
| Parametros totales | 0,8B (segun el nombre y la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors y GGUF (compatible con llama.cpp) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y se ha afinado con ajuste completo sobre datos especificos de deteccion de PII en castellano. La tarea es de tipo generativo: el modelo produce una lista JSON con los valores detectados y un componente de codigo posterior los busca en el texto para devolver sus posiciones. Esto lo diferencia de los clasificadores de la coleccion esanon (mmbert, mrbert), que etiquetan directamente cada token.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que los siete modelos de la coleccion se entrenaron sobre los mismos datos y se evaluaron con el mismo examen, `esanon-bench`, que incluye una parte sintetica (part A), una parte escrita por otro LLM (part B) y la parte MEDDOCAN (part C) de dominio clinico.

## Capacidades

- Deteccion de datos personales en castellano de Espana y America en 18 tipos distintos: nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones y doce tipos mas.
- Devuelve posiciones (offsets) de cada entidad detectada en el texto, lo que permite su eliminacion o enmascarado.
- Generacion de texto y conversacion (pipeline `text-generation`, tags `conversational`).
- Capacidad multimodal declarada en los tags (`image-text-to-text`), heredada del modelo base.
- Compatible con llama.cpp y GGUF para despliegue local.
- Soporte de ingles ademas de castellano.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Anonimizacion previa a envio a LLM en la nube: el modelo detecta los datos personales de un prompt y el codigo los enmascara antes de reenviarlo a una API externa, reduciendo la exposicion de informacion sensible.
- Cumplimiento del RGPD en pipelines de datos: integrado como etapa de preprocesado, elimina PII de registros antes de almacenarlos en bases de datos o lagos de datos.
- Redaccion de documentos legales o administrativos: localiza nombres, DNI y cuentas bancarias en escritos para producir versiones publicables o compartibles con terceros.
- Procesamiento de tickets de soporte: limpia conversaciones de atencion al cliente antes de analizarlas o entrenar modelos sobre ellas.
- Despliegue en entornos sin GPU: al ser la unica variante generativa medida en CPU (1.575 ms por texto en 28 hilos de EPYC 7B13), puede ejecutarse en servidores sin acelerador para volumenes moderados.
- Preprocesado de historiales clinicos (parte C, MEDDOCAN): util como primera capa de deteccion de PII en textos sanitarios, aunque con menor F1 que los clasificadores de la coleccion.
- Filtrado de datasets de entrenamiento: elimina datos personales de corpus en castellano antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre `esanon-bench`, F1 estricto en textos en castellano sobre 18 tipos:

| Parte del examen | F1 estricto |
|---|---:|
| Part A (sintetica) | 0,9647 |
| Part B (escrita por otro LLM) | 0,9541 |
| Part C (MEDDOCAN) | 0,8979 |

Ademas, el autor indica que no produce ninguna falsa alarma en 307 textos sin datos personales, con un tiempo por texto de 239 ms en GPU (RTX 5070) y 1.575 ms en CPU (28 hilos de AMD EPYC 7B13).

Comparativa dentro de la coleccion esanon (F1 estricto, parte B):

| Modelo | Tipo | F1 part A | F1 part B | F1 part C | Tiempo GPU |
|---|---|---:|---:|---:|---:|
| esanon-qwen3.5-4b | generativo | 0,999 | 0,998 | 0,940 | 656 ms |
| esanon-qwen3.5-2b | generativo | 0,997 | 0,996 | 0,928 | 329 ms |
| esanon-gemma-4-e2b | generativo | 0,998 | 0,995 | 0,930 | 458 ms |
| esanon-mmbert-base | clasificador | 0,986 | 0,984 | 0,914 | 26 ms |
| esanon-mrbert-es | clasificador | 0,991 | 0,981 | 0,925 | 25 ms |
| esanon-mmbert-small | clasificador | 0,985 | 0,974 | 0,899 | 28 ms |
| esanon-qwen3.5-0.8b | generativo | 0,965 | 0,954 | 0,898 | 239 ms |
| Qwen3.5-9B sin fine-tuning (mejor baseline) | generativo | 0,876 | 0,898 | 0,888 | 939 ms |

El autor cita tambien GLiNER2-PII con 0,746 de F1 en la parte B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,8B de parametros y 535 MB en disco, la inferencia en fp16/bf16 requiere aproximadamente 2 GB de VRAM, y en cuantizacion GGUF de 4 bits puede caber en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, RTX 5070) es suficiente; el autor midio 239 ms por texto en una RTX 5070.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM.
- Opciones de despliegue: transformers, llama.cpp (via GGUF), y cualquier runtime compatible con safetensors; no se documenta compatibilidad explicita con vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 239 ms por texto en GPU (RTX 5070) y 1.575 ms por texto en CPU (28 hilos de AMD EPYC 7B13), segun el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | F1 part B | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| esanon-qwen3.5-0.8b | generativo | 0,8B | 0,954 | Apache 2.0 | Hugging Face |
| esanon-mrbert-es | clasificador | no disponible | 0,981 | Apache 2.0 | Hugging Face |
| esanon-mmbert-small | clasificador | no disponible | 0,974 | Apache 2.0 | Hugging Face |
| GLiNER2-PII | detector dedicado | no disponible | 0,746 | no disponible | no disponible |
| Qwen3.5-9B sin fine-tuning | generativo | 9B | 0,898 | no disponible | Hugging Face |

Dentro de la coleccion esanon, los clasificadores (mrbert-es, mmbert-base, mmbert-small) superan a este modelo en F1 y son entre 8 y 10 veces mas rapidos en GPU, por lo que el autor recomienda preferir un clasificador salvo que se necesite especificamente un modelo generativo de este tamano.

## Limitaciones y advertencias

- Es el modelo mas debil de los siete de la coleccion esanon en F1 estricto (0,954 en parte B frente a 0,981-0,998 de los clasificadores y los generativos mayores).
- El autor advierte que "copia mal los nombres que no ha visto", lo que introduce errores en la extraccion de entidades no vistas en entrenamiento.
- Solo se ha medido en CPU para esta variante, con latencia de 1.575 ms por texto, lo que limita su uso en escenarios de alto volumen sin GPU.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento en textos largos.
- La deteccion se centra en castellano de Espana y America; el soporte de ingles existe pero no se aportan metricas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el cumplimiento del RGPD depende del pipeline completo, no solo del detector; conviene validar la tasa de falsos negativos en el dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluacion: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Variante 4B: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Variante 2B: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Variante Gemma: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b
- Clasificador mrbert: https://huggingface.co/manuelgscom/esanon-mrbert-es
- Clasificador mmbert-base: https://huggingface.co/manuelgscom/esanon-mmbert-base
- Clasificador mmbert-small: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Demo en video: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b/resolve/main/assets/demo.mp4
