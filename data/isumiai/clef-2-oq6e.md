# IsumiAI/clef-2-oQ6e

## Resumen

clef-2-oQ6e es una cuantización de precisión mixta en formato MLX del modelo Cloudflare/clef-2, un modelo de decisión multimodal. No es un modelo generativo al uso: recibe un estado (texto o imagen) y un esquema de preguntas tipadas (`noul`, `choice`, `score`) y devuelve una probabilidad para cada opción permitida en un único forward pass, sin generar texto. Lo desarrolla IsumiAI a partir de los pesos BF16 originales de Cloudflare, y está pensado para ejecutarse en hardware Apple Silicon mediante el runtime oMLX.

El interés de esta versión radica en la reducción de tamaño: el backbone original BF16 ocupa 113,6 GB y esta cuantización oQ6e lo deja en 48,0 GB (un 58 % menos), manteniendo una fidelidad muy alta respecto a la referencia en PyTorch. El backbone es un Qwen4-35B-A3B (arquitectura MoE) y la cabeza de esquema conjunta se mantiene intacta en BF16.

Es relevante ahora porque ofrece una vía práctica de desplegar un modelo de decisión estructurada de gran tamaño en un equipo de sobremesa con chip M-series, con salidas calibradas (probabilidades por opción) en lugar de texto libre, lo que simplifica su integración en pipelines de clasificación y enrutamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible (el nombre del backbone sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits, precision mixta, calibrada con matriz de importancia, group size 64); cabeza conjunta en BF16 |
| Idiomas soportados | no disponible (la prueba de fidelidad cubre ingles, chino y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 48,2 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. IsumiAI convirtió los pesos BF16 de Cloudflare/clef-2 con oMLX 0.8.6rc1 sobre un M5 Ultra. El backbone Qwen4-35B-A3B se cuantiza con el preset oQ6e (oQ mejorado, calibrado con matriz de importancia, group size 64 por defecto). La cabeza de esquema conjunta (`joint_head.safetensors`) se envía sin cambios en BF16. La capa MTP se omite porque Clef-2 no genera texto. Los ajustes por capa están en `config.json` y la cobertura de calibración en `oq_imatrix_report.json`; la capa de salida y el mezclador de hiperconexión no tenían entradas de calibración y usan cuantización simple.

Se editó un fichero upstream: se eliminó la clave `dropout`, solo de entrenamiento, de `joint_head_config.json`, porque oMLX 0.8.6rc1 la rechaza. No tiene efecto en inferencia y el `load_release_model` de Cloudflare la fija a 0 por defecto. La innovación técnica clave del modelo base es el modo de decisión: en lugar de decodificar tokens, calcula probabilidades sobre un conjunto cerrado de opciones en un solo paso.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades por opción para preguntas de tipo `choice` (opción, confianza y probabilidades), `score` (nivel esperado y probabilidades por nivel) y `noul` (probabilidad de verdadero).
- Entrada multimodal de texto e imagen (pipeline image-text-to-text); en esta release solo se probaron peticiones de texto.
- Salida sin generación de texto: una sola pasada forward, sin decodificación autorregresiva.
- Soporte multilingüe parcial verificado en inglés, chino y japonés en el conjunto de prueba.
- Integración vía endpoint `/v1/systemone` de oMLX, con respuesta con la misma forma que el `systemone` de Cloudflare.
- No soporta tool calling generativo ni razonamiento multi-paso en el sentido de un LLM conversacional; su función es la decisión sobre esquemas.

## Casos de uso

- Enrutamiento de tickets de soporte: con un estado textual y preguntas de tipo `choice` (departamento) y `score` (urgencia), el modelo devuelve la probabilidad de cada equipo y nivel, lo que permite priorizar y asignar sin generar texto.
- Detección de incidencias: una pregunta `noul` ("¿hay un servicio caído?") devuelve la probabilidad de verdadero, útil para disparar alertas automáticas.
- Moderación y clasificación de spam: el esquema `choice` permite clasificar reseñas o mensajes en categorías cerradas con confianza asociada.
- Triaje de facturas y documentos: combinando entrada de texto e imagen (aunque solo se probó texto), se pueden clasificar documentos por tipo y estado.
- Inferencia de relación textual (NLI): preguntas `choice` sobre implicación o contradicción entre pares de textos.
- Selección de herramientas: preguntas `choice` sobre qué herramienta corresponde a una petición, sustituyendo la generación de una llamada por una decisión probabilística.
- Clasificación local en Apple Silicon: al caber en 48 GB, permite ejecutar el modelo en un Mac de sobremesa para tareas de decisión sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comprobación de fidelidad (no un benchmark) frente a la referencia PyTorch BF16 con `joint_schema_model.py` en CPU, sobre 24 peticiones de texto en inglés, chino y japonés (74 preguntas en total):

| Modelo | Misma opción top que PyTorch BF16 | Gap medio | Gap máximo | Tamano del backbone |
|---|---|---|---|---|
| BF16 original en oMLX | 73 / 74 | 0,012 | 0,104 | 113,6 GB |
| oQ4e | 72 / 74 | 0,012 | 0,088 | 34,7 GB |
| oQ6e (este modelo) | 73 / 74 | 0,009 | 0,056 | 48,0 GB |
| oQ8e | 73 / 74 | 0,012 | 0,081 | 61,1 GB |

El checkpoint BF16 ejecutado en oMLX ya difiere de PyTorch tanto como los cuantizados, por lo que la mayor parte del gap proviene del runtime. Todas las discrepancias de opción top ocurrieron en preguntas donde la referencia PyTorch tenía confianza inferior a 0,53. oMLX prellena en fragmentos de 2048 tokens; prompts más largos o peticiones divididas con tráfico de chat compartiendo GPU desplazan ligeramente las probabilidades (unos 0,01 de gap medio en una prueba de fragmento de 64 tokens).

## Requisitos de hardware

- VRAM/unified memory: el repo ocupa 48,2 GB; el backbone oQ6e son 48,0 GB más la cabeza conjunta en BF16.
- Hardware objetivo: Apple Silicon; la conversión se hizo en un M5 Ultra. No se documenta soporte para GPU NVIDIA.
- Cabe en equipos Apple con memoria unificada suficiente (por encima de 48 GB); no está pensado para GPUs de consumo tipo RTX 4090 (24 GB).
- Despliegue: exclusivamente mediante oMLX 0.8.6rc1 o posterior, con Trust Remote Code activado (el tokenizador Qwen4 se distribuye como código personalizado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-oQ6e (este) | 55,96 B | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Cloudflare/clef-2 (base) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| IsumiAI/clef-2-oQ4e | no disponible | no disponible | MLX safetensors, 4 bits (34,7 GB) | Apache 2.0 | Hugging Face |
| IsumiAI/clef-2-oQ8e | no disponible | no disponible | MLX safetensors, 8 bits (61,1 GB) | Apache 2.0 | Hugging Face |

Las alternativas naturales son las otras cuantizaciones del mismo modelo base: oQ4e ocupa menos (34,7 GB) pero acierta 72/74 frente a 73/74 de oQ6e; oQ8e ocupa más (61,1 GB) sin mejorar el número de aciertos y con mayor gap máximo (0,081 frente a 0,056).

## Limitaciones y advertencias

- Solo se probaron peticiones de texto en esta release; el rendimiento con imagen no está verificado.
- El modelo no genera texto: no sirve para tareas conversacionales ni de generación libre.
- Las probabilidades pueden desplazarse ligeramente con prompts de más de 2048 tokens o con tráfico concurrente en la GPU.
- Discrepancias de opción top concentradas en preguntas de baja confianza (referencia por debajo de 0,53).
- Requiere oMLX 0.8.6rc1 o posterior y Trust Remote Code activado; no hay soporte documentado para otros runtimes.
- Dependencia de hardware Apple Silicon; no apto para GPUs de consumo estándar.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de decisión sobre opciones cerradas, el riesgo de alucinación de texto no aplica, pero sí el de calibración errónea de probabilidades.
- Licencia Apache 2.0, permite uso comercial; el modelo base es de Cloudflare y el backbone Qwen4-35B-A3B del equipo Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/IsumiAI/clef-2-oQ6e
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Cuantización oQ4e: https://huggingface.co/IsumiAI/clef-2-oQ4e
- Cuantización oQ8e: https://huggingface.co/IsumiAI/clef-2-oQ8e
- Licencia: LICENSE en el repositorio del modelo
