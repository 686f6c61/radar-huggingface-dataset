# mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF es una coleccion de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1, un modelo multimodal de 9.197.093.888 parametros (aproximadamente 9,2 B) construido mediante tecnicas de fusion de modelos (model merging) sobre la familia Qwen3.5. El resultado combina 16 dominios especializados en un unico checkpoint con licencia Apache 2.0.

La relevancia de esta publicacion reside en que permite ejecutar localmente un modelo multimodal de ~9 B (vision, OCR, agentes GUI, codigo, matematicas, razonamiento espacial, medicina, comercio electronico, traduccion y multilingue) en hardware de consumo, gracias a los ficheros GGUF con cuantizacion entre 3,1 GB (i1-IQ1_S) y ~5,9 GB (i1-Q4_K_M). El pipeline declarado en el Hub es `translation`, aunque las etiquetas del modelo cubren dominios mucho mas amplios.

Este repositorio concreto contiene las variantes "i1", cuantizadas con pesos guiados por imatrix, y se complementa con un repositorio hermano de cuantizaciones estaticas. El autor advierte que, al tratarse de un modelo de vision, los ficheros `mmproj` necesarios para el proyector multimodal se alojan en el repositorio estatico, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5 multimodal fusionado mediante Uni-Merge/CalibFlow; el repositorio solo indica `transformers` + `gguf`) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K e imatrix (segun la lista de etiquetas del autor) |
| Idiomas soportados | enumerado, chino, multilingue (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversion desde Hugging Face Transformers; `convert_type: hf`, `quantize_version: 2`) |

## Arquitectura y entrenamiento

El modelo base es un checkpoint resultado de la fusion de 16 dominios ("DomainMix-16in1") sobre la arquitectura Qwen3.5 de 9 B, empleando el marco Uni-Merge, que remite al preprint arXiv:2612.38977 y a la etiqueta interna `calibflow`. Al tratarse de una fusion de pesos y no de un entrenamiento desde cero, no se dispone de datos sobre el corpus, el numero de tokens vistos ni las fases de alineacion (RLHF, DPO o refuerzo) que pudo haber recibido el modelo original de Qwen3.5 antes de la fusion.

Este repositorio en particular no es el modelo original, sino el resultado de aplicar cuantizacion GGUF de tipo "i1" (imatrix) sobre dicho checkpoint por parte de mradermacher, partiendo de la conversion de pesos `hf` y un tensor de calibracion imatrix de ~0,1 GB. Las etiquetas declaran soporte multimodal (VLM/MLLM) con modulo de vision y capacidades de OCR y agente GUI; el proyector multimodal (`mmproj`) no se incluye aqui y debe obtenerse del repositorio estatico. El resto de innovaciones tecnicas (decodificacion especulativa, atencion lineal, modos de razonamiento) no estan documentadas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y otros idiomas declarados como `multilingual`).
- Comprension multimodal: vision, OCR y analisis de imagenes, al tratarse de un VLM con etiquetas `mllm` y `vlm` (requiere cargar el `mmproj`).
- Interaccion con interfaces: etiquetas `gui` y `gui-agent`, orientadas a automatizacion de escritorio y navegacion.
- Programacion: etiqueta `coding`.
- Matematicas y razonamiento: etiquetas `math`, `reasoning` y `spatial-reasoning`.
- Dominios especializados inyectados por la fusion: salud/medicina (`medical`, `healthcare`), robotica encarnada (`embodied-ai`), comercio electronico (`ecommerce`) y traduccion (`translation`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), es decir, con el esquema de servidores compatibles con OpenAI.
- Soporte de tool calling y agentes multi-paso: no disponible en la informacion proporcionada (las etiquetas `gui-agent` sugieren uso agentico, pero no se documenta el mecanismo).

## Casos de uso

- Digitalizacion de documentos: uso del modelo con `mmproj` para OCR sobre facturas y formularios, extrayendo campos estructurados. La etiqueta `ocr` y el formato GGUF permiten ejecutarlo en una estacion de trabajo local de 8-12 GB de VRAM sin enviar datos sensibles a la nube.
- Automatizacion de tareas de escritorio: agente GUI que interpreta capturas de pantalla y genera acciones sobre ventanas o menus, aprovechando las etiquetas `gui-agent`; util en pruebas de regresion de interfaces o prototipado de RPA.
- Traduccion tecnica o de soporte en produccion: el modelo esta etiquetado como `translation` y soporta en/zh/multilingue; puede desplegarse en llama.cpp para traducir tickets o documentacion en flujos internos sin coste por token.
- Asistencia a programadores en entornos offline: con cuantizacion Q4_K_M (~5,9 GB) cabe en una GPU de consumo; se puede integrar en IDE o scripts de refactorizacion locales, aunque la etiqueta `coding` no especifica benchmarks.
- Pre-screening medico y apoyo documental: para prototipos de analisis de informes o imagenes medicas con supervisión humana obligatoria, aprovechando la especializacion `medical`/`healthcare` de la fusion; no apto para decision clinica.
- Robotica y entornos simulados: modelos etiquetados `embodied-ai` y `spatial-reasoning` pueden usarse como capa de razonamiento en simuladores (por ejemplo, para describir escenas o planificar movimientos), siempre que la latencia de un 9 B cuantizado sea aceptable.
- Atencion al cliente multilingue para comercio electronico: combinando `ecommerce`, `multilingual` y el esquema de endpoints compatible, se puede montar un endpoint HTTP en un servidor con `llama.cpp` o `Ollama` para responder consultas de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye tabla comparativa con MMLU, HumanEval, GSM8K ni metricas multimodales, y tampoco se dispone de datos de evaluacion del preprint Uni-Merge en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: entre ~3,1 GB (i1-IQ1_S, calidad "para desesperados") y ~5,9 GB (i1-Q4_K_M) para los pesos de texto; el proyector `mmproj` añade un pequeño extra no cuantificado en esta informacion. Recomendado el rango 4,5-5,9 GB (IQ3_S a Q4_K_M) para calidad utilizable.
- GPUs recomendadas: una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB ejecutan todas las cuantizaciones con holgura; A100/H100 no aportan ventaja practica dado el tamano del modelo.
- Cabe en GPU de consumo: si, en cualquier tarjeta con >6 GB de VRAM para Q4_K_M (con overhead de contexto), o >4 GB en las variantes Q2/IQ2.
- Opciones de despliegue: `llama.cpp`, `Ollama`, `koboldcpp` u otros backends GGUF; el servidor integrado de `llama.cpp` expone API compatible con OpenAI. `vLLM` y `TGI` no consumen GGUF directamente, por lo que requeririan el checkpoint Transformers original.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de descarga: el repositorio ocupa 114,7 GB por acumular todas las variantes; conviene descargar solo el fichero concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (i1-GGUF, este repo) | ~9,2 B | no disponible | Apache 2.0 | GGUF cuantizado, ~3,1-5,9 GB por variante |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 (base) | ~9,2 B | no disponible | Apache 2.0 | safetensors (Transformers), requiere GPU mayor |
| Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF (cuantizaciones estaticas de mradermacher) | ~9,2 B | no disponible | Apache 2.0 | GGUF estatico + `mmproj` |
| No disponible | - | - | - | no se dispone de otros comparables en la informacion |

La diferencia practica entre este repositorio y el estatico es el metodo de cuantizacion (i1 con pesos imatrix frente a cuantizaciones estaticas) y que aqui no se incluyen los ficheros `mmproj` para vision.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de IQ3 (IQ1, IQ2, Q2_K) degradan gravemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality". Para uso serio, partir de i1-IQ3_S (~4,6 GB) o superior.
- Es una fusion de 16 dominios: los pesos combinados pueden perder rendimiento en tareas generales frente al Qwen3.5 original, y no hay benchmarks que lo confirmen o desmientan.
- Riesgo de alucinacion no evaluado; en dominios medicos (`medical`, `healthcare`) cualquier salida debe revisarse por personal cualificado y no sustituye juicio clinico.
- Las capacidades automaticas de agente GUI no garantizan fiabilidad en produccion; requiere sandbox y supervision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo heredado de Qwen3.5 puede tener condiciones adicionales segun el repositorio original; conviene verificar el base_model antes de distribuir.
- Los ficheros `mmproj` necesarios para vision no estan en este repositorio; sin ellos el uso queda limitado a texto.
- Idiomas: la model card declara en, zh y multilingue, pero no hay evaluacion del nivel real en castellano.
- El repositorio pesa 114,7 GB y puede encarecer el almacenamiento si se clona entero.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Repositorio estaticoGGUF (incluye `mmproj`): https://huggingface.co/mradermacher/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Uni-Merge-Qwen3.5-9B-DomainMix-16in1-i1-GGUF
- Preprint citado: arXiv:2612.38977 (no se dispone de URL directa en la informacion)
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
