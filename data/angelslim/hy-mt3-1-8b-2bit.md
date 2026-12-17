# AngelSlim/Hy-MT3-1.8B-2bit

## Resumen

Hy-MT3-1.8B-2bit es una cuantizacion a 2 bits del modelo de traduccion multilingue Hy-MT3-1.8B de Tencent, publicada por AngelSlim. El modelo base pertenece a la tercera generacion de la familia Hy-MT de traduccion automatica neuronal, con variantes de 1.8B, 7B y 30B-A3B-MoE, y amplia la cobertura de idiomas de 38 a 102 respecto a Hy-MT2. La arquitectura es un transformer denso `hunyuan_v1_dense` de 32 capas, tamano oculto 2048, 16 cabezas de atencion y 4 cabezas KV, con un vocabulario de 120.818 tokens.

Este repositorio concreto no contiene pesos empaquetados a 2 bits, sino un checkpoint QDQ (quantize-dequantize): cada peso ya ha sido restringido a los valores que produciria un empaquetado real de 2 bits y se almacena de nuevo en BF16. El esquema de cuantizacion es uniforme de 4 niveles centrado en cero, con pesos mapeados a {-1.5, -0.5, 0.5, 1.5} multiplicados por una escala por bloque, equivalente a `Q2_0C` de llama.cpp. La relevancia practica es que permite ejecutar un modelo de traduccion de 1.8B con una huella de memoria muy reducida, a costa de una perdida medible de calidad en benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HunYuanDenseV1ForCausalLM (`hunyuan_v1_dense`), transformer denso, 32 capas, hidden size 2048, 16 cabezas de atencion / 4 cabezas KV |
| Parametros totales | 1.791.080.448 (~1.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (esquema uniforme de 4 niveles centrado en cero, {-1.5, -0.5, 0.5, 1.5} con escala por bloque); pesos almacenados como BF16 en formato QDQ; empaquetado real en GGUF `Q2_0C` |
| Idiomas soportados | 102 idiomas (38 de Hy-MT2 mas 64 nuevos) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, QDQ); GGUF `Q2_0C` en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de tipo decoder-only con 32 capas, dimension oculta de 2048, 16 cabezas de atencion y 4 cabezas KV (atencion con query grouping de razon 4:1), y un vocabulario de 120.818 tokens. La familia Hy-MT3 es la tercera generacion del modelo de traduccion multilingue de Tencent, con variantes de 1.8B, 7B y 30B-A3B-MoE; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion destacable de este repositorio es el metodo de cuantizacion: pesos restringidos a 4 niveles uniformes centrados en cero con escala por bloque, del mismo tipo que la Stretched Elastic Quantization (SEQ) de AngelSlim y el tipo `Q2_0C` de llama.cpp. El autor indica que el empaquetado real de estos pesos BF16 en `Q2_0C` reproduce el tamano esperado y genera traducciones coherentes. El checkpoint se distribuye en BF16 porque el tipo `Q2_0C` aun no esta fusionado en la rama master de llama.cpp (depende del PR #19357).

## Capacidades

- Traduccion automatica neuronal multilingue en 102 idiomas, incluidos 5 dialectos o lenguas minoritarias de China y 64 idiomas nuevos respecto a Hy-MT2.
- Traduccion sin explicaciones adicionales mediante prompt directo, segun el ejemplo de uso de la model card.
- Generacion de texto autoregresiva con plantilla de chat Jinja (`chat_template.jinja`), sin prompt de sistema por defecto.
- Muestreo configurado en `generation_config.json`: temperature 0.7, top_p 0.8, top_k 20, repetition_penalty 1.05.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el modelo puede integrarse en un paso de build que traduzca ficheros Markdown o cadenas de recursos a los idiomas objetivo, usando llama.cpp con el GGUF `Q2_0C` y un prompt de traduccion directa.
- Traduccion de atencion al cliente multilingue: con 102 idiomas cubiertos, puede procesar mensajes entrantes de usuarios en idiomas minoritarios o de nueva incorporacion y devolver la traduccion al idioma del agente, con una huella de memoria reducida que permite desplegarlo en servidores modestos.
- Localizacion de contenido en dispositivos con recursos limitados: al ser un modelo de 1.8B en 2 bits, cabe en equipos de consumo y en entornos edge, lo que permite traducir interfaces o notificaciones sin depender de la nube.
- Traduccion de articulos o publicaciones en lote: el modelo puede procesar grandes volumenes de texto en modo batch con llama-cli o llama-server, aprovechando la aceleracion KleidiAI SME2/dotprod en Arm que aporta el PR #19357.
- Evaluacion de calidad de traduccion en investigacion: el checkpoint QDQ permite reproducir exactamente el comportamiento de una cuantizacion a 2 bits antes de empaquetar, util para estudiar la degradacion por precision en modelos de traduccion.
- Prototipado de asistentes multilingues: integrado como componente de traduccion en un pipeline mayor (por ejemplo, traduccion de entrada y salida alrededor de un LLM principal), con coste de memoria minimo.

## Benchmarks y rendimiento

Resultados de la ejecucion propia de AngelSlim por precision (tabla de la model card):

| Variante | FLORES-200 | NewLang | WMT26 | Minority | Translation | IFMTBench |
|---|---|---|---|---|---|---|
| Hy-MT3-1.8B bf16 | 82.15 | 73.21 | 70.39 | 60.88 | 71.66 | 68.34 |
| Hy-MT3-1.8B Q8 | 82.00 | 73.26 | 70.42 | 60.60 | 71.57 | 66.74 |
| Hy-MT3-1.8B Q4_K_M | 81.10 | 70.94 | 68.83 | 58.35 | 69.81 | 66.01 |
| Hy-MT3-1.8B 2bit | 80.12 | 64.08 | 67.42 | 63.68 | 68.86 | 60.96 |
| Hy-MT3-1.8B 1.25bit | 80.06 | 63.08 | 67.11 | 62.74 | 68.25 | no disponible |

La model card advierte de que esta tabla es una ejecucion propia de AngelSlim y de que la ablacion de cuantizacion del informe tecnico de Hy-MT3 (tabla 8) se puntua con TransRubric, no con GEMBA, y no incluye filas de 1.25 bits ni 2 bits para el modelo de 1.8B: esas dos variantes son trabajo especifico de AngelSlim no cubierto por el paper.

## Requisitos de hardware

- VRAM estimada: con empaquetado real `Q2_0C`, el modelo de 1.8B ocupa aproximadamente 0.5 GB de pesos; en el repositorio QDQ en BF16 el tamano del repo es de 3.6 GB.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa `-ngl 0` (inferencia en CPU).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos ~1 GB de VRAM libre tras el empaquetado a `Q2_0C`; en BF16 QDQ requiere unos 4 GB.
- Opciones de despliegue: llama.cpp con el PR #19357 (rama `pr-19357-sme2-int2`) para el tipo `Q2_0C`; el repositorio `AngelSlim/Hy-MT3-1.8B-2bit-GGUF` ofrece un GGUF portable ya empaquetado que evita los pasos de conversion.
- Latencia y throughput: no disponibles; la model card sugiere medirlos con `llama-bench -m ... -ngl 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy-MT3-1.8B-2bit (este) | 1.8B, 2 bits | no disponible | no disponible | Hugging Face, GGUF `Q2_0C` |
| Hy-MT3-1.8B bf16 | 1.8B, BF16 | no disponible | no disponible | Hugging Face (tencent/Hy-MT3-1.8B) |
| Hy-MT3-1.8B Q4_K_M | 1.8B, 4 bits | no disponible | no disponible | Hugging Face |
| Hy-MT3-1.8B 1.25bit | 1.8B, 1.25 bits | no disponible | no disponible | Hugging Face (AngelSlim) |

Frente a las variantes de mayor precision, la version 2bit pierde 2.03 puntos en FLORES-200, 9.13 en NewLang, 2.97 en WMT26, 2.80 en Translation y 7.38 en IFMTBench respecto a BF16, pero gana 2.80 puntos en Minority (63.68 frente a 60.88). Frente a la variante 1.25bit, la 2bit es ligeramente superior en todos los benchmarks disponibles.

## Limitaciones y advertencias

- La cuantizacion a 2 bits degrada de forma notable el rendimiento en NewLang (-9.13 puntos frente a BF16) e IFMTBench (-7.38 puntos), por lo que no es adecuada para tareas que exijan maxima fidelidad.
- Los pesos se distribuyen en BF16 QDQ, no empaquetados; para obtener la reduccion de memoria real hay que convertirlos a GGUF `Q2_0C` con un PR de llama.cpp no fusionado en master.
- La licencia no esta indicada en la informacion proporcionada; debe consultarse el repositorio del modelo base antes de cualquier uso comercial.
- No se documenta la longitud de contexto soportada.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento fuera de tareas de traduccion.
- El modelo no incluye prompt de sistema por defecto en la plantilla de chat; el comportamiento depende del prompt de usuario.
- Los benchmarks de las variantes 2bit y 1.25bit son ejecuciones propias de AngelSlim no revisadas por pares ni cubiertas por el informe tecnico de Hy-MT3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Coleccion Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Coleccion Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- GGUF empaquetado: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit-GGUF
- Variante 1.25bit: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27673
- GitHub Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- GitHub AngelSlim: https://github.com/Tencent/AngelSlim/tree/main
- PR de llama.cpp con el tipo `Q2_0C`: https://github.com/ggml-org/llama.cpp/pull/19357
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
