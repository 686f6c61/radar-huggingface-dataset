# Mdavis99/Hy-MT3-1.8B-UK

## Resumen

Hy-MT3-1.8B-UK es un ajuste fino de pesos completos de tencent/Hy-MT3-1.8B (licencia Apache-2.0) desarrollado por Mdavis99, orientado a traduccion bidireccional ingles-ucraniano en registro conversacional y de uso cotidiano. El objetivo es corregir el estilo de la traduccion del modelo base, reduciendo calcos del ruso y mejorando la naturalidad gramatical en ucraniano, especialmente en vocabulario de comercio electronico, atencion al cliente y mensajeria. Es el modelo que impulsa la extension de navegador VTC Translate.

El modelo conserva la arquitectura y el tokenizador del base, con 1.791.080.448 parametros (1.8B) y un pipeline de text-generation/translation. Se distribuye en safetensors fp16 (3,3 GiB) y en dos cuantizaciones GGUF (Q8_0 de 1,8 GiB y Q4_K_M de 1,2 GiB), lo que permite ejecutarlo en CPU con llama.cpp u Ollama con unos 1,5 GB de RAM en Q4_K_M. Su relevancia actual reside en cubrir un par de idiomas poco servido (uk-en) con latencias de 196-328 ms por linea de chat (mediana 262 ms) en un modelo pequeño, desplegable en local.

No es un modelo universalmente superior al base: segun la evaluacion del autor, 12 de 20 frases de negocio produjeron salidas identicas, y hay regresiones detectadas (por ejemplo, traducir "receipt" como "чек" en lugar de "квитанцию"). La ventaja se concentra en texto conversacional en ucraniano; para texto formal o juridico conviene comparar ambas versiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, segun tag de modelos Transformers) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en metadatos; los ejemplos de ejecucion usan `-c 8192` y, en evaluacion, 4096 |
| Tipos de cuantizacion | fp16 (safetensors) y GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | uk, en (el base conserva capacidad en 33 idiomas segun el autor, pero solo uk-en esta ajustado) |
| Licencia | Apache-2.0 (licencia Hy-MT3 de Tencent, incluida como `LICENSE.txt`) |
| Formato de pesos | safetensors (`model.safetensors`, 3,3 GiB fp16), GGUF (`Hy-MT3-1.8B-UK-Q8_0.gguf` 1,8 GiB, `Hy-MT3-1.8B-UK-Q4_K_M.gguf` 1,2 GiB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pesos completos (no un LoRA) sobre tencent/Hy-MT3-1.8B, con la misma arquitectura densa y el mismo tokenizador que el base. El autor indica que el entrenamiento anadio vocabulario conversacional y de marketplace en ingles y ucraniano sobre la capacidad multilingue preexistente del base (33 idiomas). No se proporcionan detalles sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni hiperparametros de entrenamiento: todos esos datos son "no disponible".

El protocolo de evaluacion del autor compara base y ajuste con el mismo build de llama.cpp, ambos en Q4_K_M, CPU y `--jinja`, muestreando `temperature 0.7, top_p 0.6, top_k 20, repetition_penalty 1.05, max_tokens 256`. Se usaron 20 frases de negocio en ingles y 13 de chat/marketplace. Ademas se verifico con un chequeo de tokens rusos (`ы э ё ъ` y palabras rusas comunes) que el ajuste no introduce rusismos: 0/20 en ambos modelos.

## Capacidades

- Traduccion ingles -> ucraniano y ucraniano -> ingles en registro conversacional y de uso diario.
- Traduccion en las direcciones heredadas del modelo base (33 idiomas segun el autor), aunque no ajustadas.
- Mejora de terminologia de negocio: facturas ("рахунок-фактура"), garantias ("досі під гарантією"), envios ("посилка"), plazos.
- Estilo idiomatico en frases de chat: orden de palabras y casos gramaticales mas naturales en ucraniano.
- Compatible con la plantilla de chat Hy-MT3 (tags de rol `<|hy_User|>` / `<|hy_Assistant|>`, mas etiquetas think) que viaja embebida en el GGUF.
- Prompt de traduccion especifico: instraccion de producir solo el resultado traducido sin explicaciones adicionales.
- No consta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Traduccion en navegador: embebido como backend de la extension VTC Translate, traduce paginas y mensajes en ingles y ucraniano con llamadas por linea a un endpoint local compatible con OpenAI.
- Atencion al cliente en ucraniano e ingles: respuestas a mensajes de garantia, devoluciones o entregas; el modelo produce formulaciones nativas ("досі під гарантією") en lugar de calcos.
- Comercio electronico: traduccion de fichas, mensajes entre comprador y vendedor y correos de pedido con terminologia precisa ("рахунок-фактура", "посилка").
- Traduccion de correo empresarial: procesamiento de frases como "Please find the attachment below" con los equivalentes estandar ucranianos ("перегляньте додаток").
- Aplicacion de mensajeria o chat en tiempo real: la latencia mediana de 262 ms por linea (Q8_0, GPU GB10, 4 slots, ~80 tok/s) es compatible con traduccion interactiva.
- Despliegue en local sin GPU dedicada: el Q4_K_M (1,2 GiB) corre en CPU con llama.cpp u Ollama en equipos con ~1,5 GB de RAM, util para escritorios y entornos con privacidad estricta.
- Normalizacion de datos multilingues: traduccion por lotes de datasets en ingles para corpus en ucraniano, con temperatura baja (0.2) para texto cargado de terminologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) en la informacion disponible. El unico dato de evaluacion es un conjunto manual de 33 frases con salidas cualitativas:

| Fuente (EN) | Modelo base | Este ajuste | Observacion |
|---|---|---|---|
| Is the device still under warranty? | все ще у гарантії | досі під гарантією | frase nativa en ucraniano |
| Please find the attachment below. | знайдіть додаток | перегляньте додаток | equivalente estandar |
| The invoice is attached... | рахунок | рахунок-фактура | termino mas preciso |
| The deadline is next Friday. | наступний п'ятниця | наступної п'ятниці | el base tenia un error de caso |
| Please send me a receipt. | квитанцію | чек | regresion: "чек" es coloquial |
| Where did you put the keys? | Де ти поклав ключі? | Куди ти поклав ключі? | mas idiomatico |
| The package will arrive on Tuesday. | упаковка | посилка | correccion de termino |

En 12 de 20 frases de negocio las salidas fueron identicas en Q4_K_M. El chequeo de tokens rusos dio 0/20 en ambos modelos.

Metricas de inferencia reportadas: 196-328 ms por linea de chat (mediana 262 ms) en Q8_0 sobre GB10, `llama.cpp -ngl all`, 4 slots, ~80 tok/s; unos 150-200 ms en caliente con prompts repetidos.

## Requisitos de hardware

- VRAM estimada: ~1,8 GB para Q8_0 y ~1,2-1,5 GB para Q4_K_M; ~3,3 GiB para fp16 en safetensors (mas overhead de k-v cache).
- Cabe en cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) con `-ngl all`; tambien en GPU integrada o SoC de tipo GB10, segun los datos del autor.
- Ejecucion en CPU viable con Q4_K_M (~1,5 GB de RAM) usando llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja`), Ollama (requiere `ollama create` con el `Modelfile` del repo porque la conversion automatica del template Jinja pierde los marcadores de rol), vLLM y transformers estandar.
- Nota: el flag `--jinja` es obligatorio en llama.cpp para aplicar la plantilla de chat.
- Latencia y throughput: ~80 tok/s y mediana de 262 ms por linea en Q8_0 con 4 slots sobre GB10; datos para CPU o GPU consumer no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mdavis99/Hy-MT3-1.8B-UK | 1,8B denso | no disponible (ejemplos con 4096-8192) | traduccion uk-en conversacional | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| tencent/Hy-MT3-1.8B | 1,8B denso | no disponible | traduccion multilingue (33 idiomas) | Apache-2.0 | Hugging Face |
| Otros modelos de traduccion uk-en de ~1-2B | no disponible | no disponible | traduccion | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ajuste dirigido a ucraniano conversacional: en texto formal o juridico puede perder frente al modelo base; el propio autor recomienda comparar ambos.
- Regresiones conocidas: por ejemplo, traducir "receipt" como "чек" (coloquial) en lugar de "квитанцию".
- En 12 de 20 frases de negocio las salidas son identicas al base: las mejoras son de vocabulario y gramatica, no de calidad global.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 1,8B, tratarlo como traductor y no como asistente de razonamiento.
- Direcciones distintas de uk-en no estan ajustadas; calidad en otros idiomas depende enteramente del base.
- Ollama requiere crear el modelo manualmente desde el `Modelfile`: la conversion automatica de la plantilla Jinja es lossy y elimina los marcadores `<|hy_User|>`/`<|hy_Assistant|>`.
- Licencia Apache-2.0 con `LICENSE.txt` del modelo Hy-MT3 de Tencent incluido en el repo; revisar condiciones del base antes de uso comercial.
- No se documentan sesgos ni comportamiento con contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mdavis99/Hy-MT3-1.8B-UK
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Extension VTC Translate (repositorio): https://github.com/Hydroxide538/vtc-translate
