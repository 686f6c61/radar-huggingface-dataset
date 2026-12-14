# aitf-komdigi/KomdigiPNP-PJOentityextraction-4B-SFT

## Resumen

KomdigiPNP-PJOentityextraction-4B-SFT es un modelo de extraccion de entidades especializado en comentarios en indonesio, desarrollado por el equipo aitf-komdigi en el contexto del programa Komdigi PNP (prevencion de juego online ilegal, "judol"). El modelo toma un comentario y devuelve estructuras JSON con dos categorias: `keywords`, que recoge nombres de sitios u operadores de apuestas, y `remarks`, que recoge terminos de apuestas, invitaciones, ofertas o afirmaciones promocionales. No es un clasificador: un comentario de queja puede contener el nombre de un operador sin que por ello se marque como promocion.

Tecnicamente es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-4B-Base, un transformer denso de 4.022.468.096 parametros con licencia Apache 2.0. El entrenamiento se realizo con QLoRA de 4 bits (rank 16, alpha 32, 2 epocas, learning rate 2e-4) sobre 8.296 ejemplos de entrenamiento y se exporto en tres formatos: safetensors FP16 fusionado para vLLM, GGUF Q4_K_M para llama.cpp y un adaptador LoRA para PEFT.

Su relevancia es acotada y muy especifica: cubre una tarea de extraccion de informacion en un idioma concreto (indonesio) y un dominio concreto (moderacion de contenido de apuestas), con metricas de validacion publicadas sobre 977 ejemplos de test. El numero de descargas (8) y de likes (0) en el momento de la consulta indica que es un modelo de nicho, orientado a pipelines internos de moderacion mas que a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino SFT sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia de entrenamiento; la configuracion de inferencia recomendada usa `--max-model-len 2048`) |
| Tipos de cuantizacion | FP16 (safetensors fusionado) y GGUF Q4_K_M; el entrenamiento uso QLoRA 4 bits |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 (licencia del base upstream incluida en `LICENSE.upstream`) |
| Formato de pesos | safetensors (tres shards en `main`), GGUF (`Qwen3-4B-Base.Q4_K_M.gguf`, rama `gguf`), adaptador LoRA (rama `lora`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de la familia Qwen3 con tokenizer propio. El ajuste se realizo mediante SFT con QLoRA de 4 bits: rank 16, alpha 32, 2 epocas, learning rate 2e-4 y longitud de secuencia de 2.048 tokens. El run se identifica como `qwen3_4b_base_sft_splits_90_10_v12` y uso 8.296 ejemplos de entrenamiento, 1.084 de validacion y 977 de test. La exportacion para vLLM fusiona el adaptador con el base en FP16; la rama `gguf` contiene una version cuantizada Q4_K_M que no requiere adaptador separado.

Una innovacion operativa relevante es el tratamiento del tokenizer: la model card advierte explicitamente de que hay que conservar el tokenizer del repositorio, en el que `<|im_end|>` se mapea al EOS `151643`, y no sustituirlo por el del modelo base. El GGUF incluye plantilla ChatML. El modelo esta disenado para una sola interaccion por sesion (un comentario por peticion) con el fin de evitar que el historial de comentarios anteriores contamine el contexto.

## Capacidades

- Extraccion de entidades en comentarios en indonesio: devuelve `keywords` (nombres de sitios u operadores de apuestas) y `remarks` (terminos de apuestas, invitaciones, ofertas o afirmaciones promocionales).
- Salida estructurada en JSON con doble representacion por categoria: `*_raw` con la cita exacta del comentario y `*_clean` con la forma normalizada; los elementos de ambas listas estan alineados por indice.
- Distincion entre mencion y promocion: un comentario de queja puede contener un nombre de operador sin que se marque como `remarks`.
- Manejo de categorias ausentes: si no se encuentra una categoria, ambas listas se devuelven vacias.
- Inferencia compatible con vLLM (endpoint `/v1/chat/completions`) y con llama.cpp mediante GGUF.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- Capacidad multilingue limitada al indonesio; no se documentan otros idiomas.

## Casos de uso

- Moderacion de comentarios en plataformas indonesias: el modelo procesa un comentario por peticion y devuelve los nombres de operadores y terminos promocionales detectados, lo que permite priorizar revision humana sobre el contenido marcado.
- Enriquecimiento de datasets de moderacion: dado un corpus de comentarios, se extraen pares `raw`/`clean` que pueden usarse para construir etiquetas de entrenamiento o para auditoria de reglas heuristicas existentes.
- Deteccion de promocion encubierta: al separar `keywords` de `remarks`, el modelo permite distinguir entre una mencion neutra o critica de un operador y una invitacion u oferta, reduciendo falsos positivos en filtros automaticos.
- Pipeline de analisis de campanas de apuestas: agregar los `keywords_clean` normalizados a lo largo de miles de comentarios para identificar que operadores se mencionan con mas frecuencia y en que contextos.
- Integracion en backends de moderacion con vLLM: el formato FP16 fusionado se sirve con `vllm serve ... --dtype half --max-model-len 2048`, lo que permite desplegar el modelo detras de un endpoint compatible con la API de chat completions.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M permite ejecutar el modelo con llama.cpp en maquinas sin GPU dedicada o con GPU de consumo, manteniendo el mismo prompt de sistema y la misma plantilla ChatML.
- Extraccion por lotes en investigacion sobre juego online ilegal: el modelo puede procesar grandes volumenes de comentarios con `temperature=0` y `max_tokens=384` para generar un registro estructurado de menciones y promociones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 977 ejemplos de test (procedentes del informe agregado del run, no de una reevaluacion del export FP16 ni del GGUF):

| Metrica | Puntuacion |
|---|---:|
| JSON valido | 99,80% |
| Esquema valido | 99,80% |
| Pasares raw/clean selenados | 97,65% |
| Kecocokan penuh (coincidencia completa) | 66,94% |
| F1 strict `keywords_clean` | 94,57% |
| F1 strict `remarks_clean` | 77,49% |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: los pesos solos ocupan aproximadamente 8 GB; el runtime necesita VRAM adicional para cache KV y computacion, por lo que conviene reservar al menos 12-16 GB en funcion de la longitud de contexto y el tamano de lote.
- VRAM estimada para GGUF Q4_K_M: los pesos cuantizados a 4 bits reducen el peso a una fraccion del FP16 (el repositorio completo ocupa 10,7 GB, incluyendo todas las variantes); la model card no publica una cifra exacta de VRAM para esta variante.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16 GB o mas (por ejemplo, A100, H100 o RTX 4090) es adecuada para FP16; la variante GGUF puede ejecutarse en GPU de consumo con menos memoria o en CPU.
- Cabe en GPU de consumo: si, mediante la variante GGUF Q4_K_M con llama.cpp; en FP16 requiere una GPU de gama alta con al menos 12-16 GB.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype half --max-model-len 2048`), llama.cpp (`llama-cli` con el GGUF y el prompt de sistema), y PEFT para cargar el adaptador LoRA sobre el base. Tambien aparece etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parametros con licencia Apache 2.0, pero no se han publicado comparaciones de rendimiento frente a otros extractores de entidades o modelos de moderacion.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| KomdigiPNP-PJOentityextraction-4B-SFT | 4.022 M | 2.048 | Extraccion de entidades (indonesio) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en esta ficha | Generacion de texto general | Apache 2.0 | Hugging Face |
| Alternativas de extraccion de entidades | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado unicamente para indonesio; no se documenta soporte para otros idiomas y su uso fuera de ese idioma no esta validado.
- La ventana de contexto efectiva es de 2.048 tokens, limitada por la longitud de secuencia de entrenamiento; comentarios mas largos pueden truncarse.
- La coincidencia completa (66,94%) es notablemente inferior a la validez de esquema (99,80%): el modelo produce JSON bien formado pero no siempre reproduce exactamente la extraccion esperada, especialmente en `remarks_clean` (F1 strict 77,49%).
- Las metricas publicadas provienen del informe agregado del run de entrenamiento, no de una reevaluacion independiente del export FP16 ni del GGUF; el rendimiento real del artefacto desplegado puede diferir.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de invencion de entidades; el autor recomienda validar el esquema y la alineacion raw/clean antes de almacenar salidas.
- El autor advierte explicitamente de no usar el modelo como unica base para decisiones de moderacion; debe acompanarse de revision humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la licencia del base upstream incluida en `LICENSE.upstream`.
- Requisito operativo critico: conservar el tokenizer del repositorio (`<|im_end|>` mapeado a EOS `151643`) y no sustituirlo por el del modelo base; usar una sola interaccion por sesion para evitar contaminacion del contexto.
- El modelo no es un clasificador y no debe interpretarse como tal: una mencion de operador en una queja no implica promocion.
- El bajo numero de descargas y la ausencia de likes indican poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-PJOentityextraction-4B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio referenciado en la model card (variante ekstraksi-judol): https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b
- GGUF Q4_K_M: https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/blob/gguf/Qwen3-4B-Base.Q4_K_M.gguf
- Rama LoRA: https://huggingface.co/aitf-komdigi/KomdigiPNP-ekstraksi-judol-4b/tree/lora
- Informe de metricas: `evaluation/metrics.json` (en el repositorio del modelo)
- Configuracion de entrenamiento: `evaluation/training.json` (en el repositorio del modelo)
- Prompt de sistema: `system_prompt.txt` (en el repositorio del modelo)
