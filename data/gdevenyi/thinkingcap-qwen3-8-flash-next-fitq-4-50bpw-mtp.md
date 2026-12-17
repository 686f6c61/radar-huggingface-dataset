# gdevenyi/ThinkingCap-Qwen3.8-Flash-Next-FITQ-4.50bpw-MTP

## Resumen

ThinkingCap-Qwen3.8-Flash-Next-FITQ-4.50bpw-MTP es un checkpoint cuantizado en formato FITQ 1.0 a 4,50 bits por peso sobre el modelo ThinkingCap-Qwen3.8-Flash-Next, un fine-tune multimodal de tipo MoE derivado de Qwen3.8-Flash-Next. El autor del artefacto es gdevenyi, que combina de forma quirurgica tres fuentes: el tronco cuantizado a 4,50 bpw de munekazu, el ajuste fino ThinkingCap de BottleCap AI (372 tensores densos BF16 transplantados sin perdida) y un drafter MTP (multi-token prediction) injertado desde el checkpoint de GPTware a 3,21 bpw.

El resultado es un modelo de 180.000 millones de parametros logicos (125.700 millones en el LM principal, aproximadamente 6.000 millones activos por token, mas 51.200 millones en PLE, 2.610 millones en MTP y 450 millones en el codificador ViT) que conserva la ventana de contexto nativa de 262.144 tokens y soporta entrada de imagen y texto. Su relevancia practica radica en que el peso total en disco es de 117,549 GiB, con los pesos no-PLE/no-vision (67,835 GiB) aptos para residir en RAM y VRAM de una estacion con una GPU de 16 GiB y 128 GB de RAM, mientras que el PLE de 48,28 GiB se pagina bajo demanda desde NVMe.

La verificacion criptografica del autor (`fitq.verify`) pasa sobre los 76.983 tensores, y el checkpoint es compatible con los motores sin modificar `turbo-tan/tqllm` (tqserve) y `project-maya` (maya-qwen4moe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4ExpForConditionalGeneration`) con PLE y MTP |
| Parametros totales | 180B logicos (125,7B core LM + 51,2B PLE + 2,61B MTP + 0,45B ViT) |
| Parametros activos | ~6B por token (mas PLE y MTP) |
| Longitud de contexto | 262.144 tokens (nativa) |
| Tipos de cuantizacion | FITQ 1.0 a 4,50 bpw (codigos t3, t3p5, t4, t5, t6; `plain8`, `int8row`, `exact` BF16) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | FITQ 1.0 (`model.fitq`, 126.217.237.632 bytes / 117,549 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con `Qwen4ExpForConditionalGeneration` como clase de arquitectura, que incorpora un modulo PLE (parameter-level embeddings) de 51,2B parametros y un drafter MTP de 2,61B para decodificacion especulativa. El codificador de vision es un ViT nativo de 0,45B (Qwen3-VL, 333 tensores: 222 en BF16 exacto y 111 en `int8row`), integrado directamente en `model.fitq` sin necesidad de un `mmproj` separado. El reparto de pesos es de 67,835 GiB para texto y MTP no-PLE/no-vision, 48,28 GiB de PLE en `int8row` paginado bajo demanda desde NVMe y 0,85 GiB de vision.

El proceso de construccion es un injerto quirurgico de tres fuentes. Del checkpoint de munekazu se hereda el tronco, expertos enrutados, PLE y vision cuantizados a 4,50 bpw, con una fidelidad publicada de KL WikiText de 0,02992, acuerdo Top-1 del 93,57% y +0,25% de PPL respecto a BF16. De BottleCap AI se transplantan los 372 tensores densos BF16 del fine-tune ThinkingCap (90 `plain8`, 240 BF16 exactos y 42 promociones `packed` a `plain8`), junto con `chat_template.jinja` y `tokenizer_config.json`. De GPTware se injerta el drafter MTP (1.579 registros y 4 tensores de compatibilidad router/HC promovidos a BF16 exacto). La verificacion `fitq.verify` reporta 76.983/76.983 tensores con SHA-256 valido, 418.033.648 escalas FP16 finitas y no nulas, y 11/11 ficheros fuente verificados. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del fine-tune ThinkingCap.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`) mediante ViT nativo Qwen3-VL.
- Decodificacion especulativa integrada mediante MTP injertado, con drafter usable segun la comprobacion de `maya-qwen4moe --info`.
- Ventana de contexto nativa de 262.144 tokens.
- Soporte de conversacion multi-turno segun `chat_template.jinja`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (idiomas no declarados).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo historial extenso sin truncar.
- Analisis de documentos con imagenes: al ser un modelo `image-text-to-text` con ViT nativo, puede procesar capturas, diagramas o paginas escaneadas junto a texto en una misma peticion.
- Razonamiento complejo en estaciones de trabajo: el modo de pensamiento (etiquetas think) permite tareas de analisis paso a paso en entornos con GPU de 16 GiB y 128 GB de RAM, donde el PLE se pagina desde NVMe.
- Despliegue en produccion con decodificacion especulativa: el MTP injertado acelera la generacion en `tqserve` y `maya-qwen4moe` sin cambios en el motor.
- Investigacion sobre cuantizacion FITQ: el checkpoint sirve como referencia reproducible con verificacion criptografica completa (`fitq.verify` PASS) para estudiar el impacto de 4,50 bpw frente a BF16.
- Evaluacion comparativa de fine-tunes: los scripts y reportes del repositorio del autor permiten reproducir las pruebas de evaluacion y comparar ThinkingCap frente al modelo base.
- Servido local con memoria limitada: con 67,835 GiB de pesos no-PLE aptos para RAM+VRAM y PLE paginado desde NVMe, es viable en hardware de consumo alto sin derrame de expertos a SSD.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| KL WikiText | 0,02992 | Heredado del tronco FITQ 4,50 bpw de munekazu |
| Acuerdo Top-1 | 93,57% | Frente a BF16 |
| Delta PPL vs BF16 | +0,25% | Heredado del tronco FITQ 4,50 bpw |
| Comparacion con GGUF Q4_K_XL | Superior | Segun el autor |
| Comparacion con NVFP4-DQ8 | Superior | Segun el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos no-PLE/no-vision ocupan 67,835 GiB; el PLE (48,28 GiB) se pagina bajo demanda desde NVMe; la vision ocupa 0,85 GiB.
- Configuracion objetivo declarada: 1 GPU de 16 GiB + 128 GB de RAM, con cero derrame de expertos a SSD.
- GPU recomendadas: no disponible en la informacion proporcionada; el checkpoint se construyo a partir de una referencia CMP170HX/A100-80GB, pero el autor declara compatibilidad con GPU de 16 GiB.
- Cabe en GPU de consumo: si, segun el autor, en una GPU de 16 GiB acompanada de 128 GB de RAM.
- Opciones de despliegue: `turbo-tan/tqllm` (`tqserve`) y `project-maya` (`maya-qwen4moe`), ambos sin modificaciones; el formato FITQ no es compatible con llama.cpp, Ollama ni vLLM segun la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen3.8-Flash-Next-FITQ-4.50bpw-MTP (este) | 180B logicos / ~6B activos | 262.144 | FITQ 1.0 4,50 bpw | qwen-community-1.0 | Hugging Face, 0 descargas |
| bottlecapai/ThinkingCap-Qwen3.8-Flash-Next | 180B logicos / ~6B activos | 262.144 | BF16 | qwen-community-1.0 | Hugging Face |
| munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB | 180B logicos / ~6B activos | 262.144 | FITQ 1.0 4,50 bpw | qwen-community-1.0 | Hugging Face |
| GPTware/Qwen3.8-Flash-Next-FITQ-3.21bpw | 180B logicos / ~6B activos | 262.144 | FITQ 1.0 3,21 bpw | qwen-community-1.0 | Hugging Face |

La diferencia clave de este checkpoint frente a los anteriores es la combinacion de los 372 tensores ThinkingCap transplantados, el MTP injertado y la vision nativa en un unico `model.fitq`. No se dispone de datos de rendimiento comparativo entre estos checkpoints mas alla de las metricas KL/PPL del tronco.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; el modo de pensamiento (etiquetas think) puede aumentar la longitud de la respuesta y el coste de inferencia.
- Idiomas soportados: no declarados en la model card; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: qwen-community-1.0, licencia "other"; es necesario revisar los terminos del fichero `LICENSE` antes de uso comercial.
- Compatibilidad restringida: el formato FITQ 1.0 solo funciona con `tqllm` (`tqserve`) y `project-maya` (`maya-qwen4moe`); no hay soporte conocido en llama.cpp, Ollama ni vLLM.
- Dependencia de NVMe: el PLE de 48,28 GiB se pagina bajo demanda, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Repositorio de 126,2 GB: la descarga y el almacenamiento requieren espacio significativo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.
- Los benchmarks publicados se limitan a metricas de fidelidad de cuantizacion (KL, Top-1, PPL), no a capacidades de tarea.

## Enlaces

- Hugging Face: https://huggingface.co/gdevenyi/ThinkingCap-Qwen3.8-Flash-Next-FITQ-4.50bpw-MTP
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Tronco FITQ 4,50 bpw: https://huggingface.co/munekazu/Qwen3.8-Flash-Next-FITQ-4.50bpw-CMP170HX-A100-80GB
- Donante MTP FITQ 3,21 bpw: https://huggingface.co/GPTware/Qwen3.8-Flash-Next-FITQ-3.21bpw
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de scripts y evaluacion: https://github.com/gdevenyi/qwen3.8-flash-next-thinkingcap-eval
- Motor de inferencia tqllm: https://github.com/turbo-tan/tqllm
- Motor project-maya: https://github.com/mw00/project-maya
- Especificacion FITQ: https://github.com/Morrowmake/fitq
