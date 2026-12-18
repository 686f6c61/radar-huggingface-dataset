# jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF

## Resumen

El repositorio `jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF` es una redistribucion en formato GGUF del modelo `huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2`, una version "abliterated" (sin los mecanismos de rechazo habituales) del destilado de DeepSeek-R1 sobre la base Qwen-14B. El trabajo de cuantizacion original corresponde a `mradermacher`, y `jjmm` lo replica en el Hub. El modelo cuenta con 14.770.033.664 parametros (~14,8B) en pesos completos y un tamano de repositorio de 21,1 GB.

La relevancia de este artefacto es practica: ofrece el modelo en una bateria de cuantizaciones GGUF (desde Q2_K de 5,9 GB hasta Q8_0 de 15,8 GB) que permiten ejecutarlo en GPU de consumo mediante llama.cpp, Ollama o interfaces compatibles. Al tratarse de un derivado "uncensored", esta orientado a casos de uso donde se requiere eliminar rechazos por defecto, algo que exige cautela en produccion.

La informacion disponible no incluye detalles de arquitectura propios, datos de entrenamiento ni benchmarks, por lo que esta ficha se limita a documentar lo que el repositorio y la model card proporcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen-14B, segun el nombre del modelo base) |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); existen variantes con imatrix en el repo i1 de mradermacher |
| Idiomas soportados | en (segun metadatos) |
| Licencia | no disponible en el repo (la model card cita MIT para el repo original de mradermacher) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, el proceso de destilacion ni la composicion del dataset de entrenamiento en la documentacion proporcionada. Por el nombre del modelo se infiere que se trata de un transformer denso derivado de Qwen-14B, sobre el que se aplico un proceso de destilacion a partir de DeepSeek-R1 y posteriormente una tecnica de "abliteration" para eliminar los comportamientos de rechazo. El modelo base intermedio es `huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2`, y esta version GGUF es una cuantizacion estatica de ese modelo realizada por `mradermacher`.

La unica innovacion tecnica documentada en el repositorio es el propio proceso de cuantizacion: la model card indica `quantize_version: 2` y `output_tensor_quantised: 1`, y ofrece un grafico comparativo de perplejidad entre tipos de cuantizacion (enlazado desde el README). No se detallan hiperparametros de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational`.
- Razonamiento y cadenas de pensamiento derivadas del destilado de DeepSeek-R1 (la model card no lo detalla, pero es la naturaleza del modelo base).
- Comportamiento "abliterated/uncensored": se han eliminado los mecanismos de rechazo por defecto, lo que permite respuestas sin filtros en temas que otros modelos rechazan.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado (`en`).
- Vision, audio, thinking mode explicito: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar el efecto de la abliteration comparando sus respuestas con las del modelo original no abliterated, en entornos controlados de laboratorio.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa con temas sensibles donde otros modelos aplican rechazos sistematicos.
- Evaluacion de robustez de sistemas: usar el modelo como "red team" interno para probar filtros y moderadores de una plataforma antes de desplegarlos.
- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_S (8,7 GB) y Q4_K_M (9,1 GB) caben en GPU de 12-16 GB VRAM y permiten ejecutar el modelo en portatiles o estaciones con RTX 3060/4060 Ti/4070 mediante llama.cpp u Ollama.
- Experimentacion con cadenas de razonamiento: al ser un destilado de R1, permite probar prompts de razonamiento paso a paso en entornos donde no se quiere depender de APIs externas.
- Prototipado de asistentes conversacionales en ingles: conversaciones multi-turno con un modelo de ~15B ejecutado en local, util para desarrollo offline sin coste de API.
- Fine-tuning posterior: los pesos GGUF no son ideales para reentrenar, pero el modelo base en safetensors de `huihui-ai` puede servir como punto de partida para ajustes especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K (5,9 GB): ~6-7 GB VRAM.
  - Q3_K_M (7,4 GB): ~8 GB VRAM.
  - Q4_K_S / Q4_K_M (8,7-9,1 GB): ~9-10 GB VRAM, recomendadas por la model card.
  - Q5_K_M (10,6 GB): ~11-12 GB VRAM.
  - Q6_K (12,2 GB): ~13 GB VRAM.
  - Q8_0 (15,8 GB): ~16-17 GB VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4070 Ti, RTX 4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput alto o contexto largo.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M en tarjetas de 8-16 GB; Q6_K y Q8_0 requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; tambien es compatible con endpoints segun los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF (este) | ~14,8B | no disponible | no disponible | GGUF, 11 cuantizaciones | Abliterated, solo ingles |
| huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2 | ~14,8B | no disponible | no disponible | safetensors (modelo base) | Version sin cuantizar del mismo modelo |
| mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF | ~14,8B | no disponible | MIT (segun model card) | GGUF estatico | Repositorio original de cuantizacion |
| mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF | ~14,8B | no disponible | MIT (segun model card) | GGUF con imatrix | Variante con cuantizacion ponderada |
| DeepSeek-R1-Distill-Qwen-14B (original, no abliterated) | ~14,8B | no disponible | MIT (modelo original DeepSeek) | safetensors, GGUF | Sin abliteration; rechaza contenido sensible |

## Limitaciones y advertencias

- Al ser un modelo "abliterated/uncensored", no aplica los filtros de seguridad habituales; puede generar contenido sensible, ofensivo o potencialmente danino. No es apto para aplicaciones orientadas al publico sin moderacion externa.
- La abliteration suele degradar ligeramente la calidad y coherencia respecto al modelo original, aunque no hay datos cuantitativos en la informacion disponible.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay datos especificos, pero es inherente a los modelos destilados de ~15B.
- La licencia del repositorio `jjmm` no esta declarada; la model card menciona MIT para el repo original de `mradermacher`. Verificar antes de uso comercial.
- El modelo es una cuantizacion GGUF: no es adecuado para fine-tuning directo, solo para inferencia.
- Las cuantizaciones Q2_K y Q3_K tienen perdida notable de calidad segun el propio README (Q3_K_M marcado como "lower quality").
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-18: es un artefacto reciente y sin validacion comunitaria.
- El tag `endpoints_compatible` no garantiza que el modelo funcione en todos los endpoints; conviene verificar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
- Repositorio original de cuantizacion (mradermacher): https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF
- Variante con imatrix: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
