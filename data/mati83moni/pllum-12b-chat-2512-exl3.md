# Mati83moni/PLLuM-12B-chat-2512-EXL3

## Resumen

PLLuM-12B-chat-2512-EXL3 es una cuantizacion EXL3 (ExLlamaV3) del modelo PLLuM-12B-chat-2512, un LLM de chat de 12.000 millones de parametros desarrollado por el consorcio polaco PLLuM / HIVE AI (con participacion de CYFRAGOVPL, la entidad gubernamental de ciberseguridad de Polonia). El modelo original esta disenado para conversacion y generacion de texto en polaco e ingles, y esta pensado como infraestructura linguistica soberana para la administracion publica polaca.

Esta version concreta no es un modelo nuevo: es un empaquetado de pesos con compresion trellis a 4,5 bits por peso (bpw) en el decodificador y 6,0 bpw en la cabeza de salida, generado con exllamav3 v0.0.43 por el usuario Mati83moni. El objetivo es reducir el peso en disco a 7,99 GB (7,44 GiB) para que el modelo quepa en GPUs de 12 GB de VRAM, manteniendo la arquitectura completa del original: hidden_size 5120, 40 capas y vocabulario de 131.072 tokens.

La relevancia practica es doble: por un lado, permite desplegar un modelo de 12B en hardware de consumo; por otro, ilustra un problema conocido de Hugging Face, que contabiliza mal los parametros de los modelos EXL3 (muestra 3.993.946.112, unos 4B, cuando el modelo real tiene ~12B) porque los tensores trellis tienen formas distintas a las matrices originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral, segun tags), cuantizada en formato EXL3 |
| Parametros totales | ~12B reales (config.json: hidden_size 5120, 40 capas, intermediate_size 14336, vocab_size 131072); Hugging Face reporta 3.993.946.112 por el empaquetado trellis |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | EXL3 4,5 bpw en decodificador (4,505 incluyendo vectores de escala) y 6,0 bpw en la cabeza |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con empaquetado trellis EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base PLLuM-12B-chat-2512 es un transformer decoder-only de 12B parametros con 40 capas, dimension oculta de 5120 y capa intermedia de 14336, con un vocabulario de 131.072 tokens. Los tags del repositorio lo etiquetan como derivado de Mistral, lo que sugiere una inicializacion o destilacion a partir de esa familia, aunque la model card no detalla la composicion exacta del corpus de preentrenamiento ni el numero de tokens vistos. Tampoco se documentan en la informacion disponible las fases de alineacion (SFT, RLHF o DPO) ni si hubo un modo de razonamiento explicito con etiquetas think.

La innovacion tecnica de esta ficha es la cuantizacion: EXL3 comprime cada matriz de pesos en un sub-tensor `.trellis` de forma distinta a la original (por ejemplo, una matriz de [14336, 5120] pasa a un tensor int16 de [320, 896, 64]). El proceso se ejecuto con exllamav3 v0.0.43 sobre una NVIDIA L4 de 24 GB en AWS g6.2xlarge, con calibracion por defecto de 250 filas por 2048 columnas, en aproximadamente 75 minutos. El SQNR medio reportado por el conversor es de unos 33 dB, aunque el autor advierte que no se ha vuelto a medir en el espacio de pesos.

## Capacidades

- Generacion de texto conversacional en polaco e ingles, con enfasis en registro formal y administrativo propio del sector publico.
- Comprension lectora y respuesta a preguntas en polaco: el modelo obtiene 81,89 de accuracy en Belebele (pol_Latn) en modo 0-shot.
- Clasificacion de sentimiento y analisis de opiniones en polaco, evaluado en KLEJ PolEmo2.0-IN (74,65) y PolEmo2.0-OUT (77,13).
- Razonamiento de sentido comun y fisico en polaco: ARC-Challenge traducido (45,9 de acc) y Global PIQA (74,0 de acc).
- Conocimiento cultural y linguistico multilingue evaluado con INCLUDE (54,74 de acc en la configuracion Polish).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es exclusivamente text-generation.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al ciudadano en polaco: el modelo puede gestionar consultas administrativas multi-turno con un tono formal, aprovechando su especializacion en registro publico y su rendimiento en comprension lectora (81,89 en Belebele). Es adecuado porque el modelo base fue disenado por un consorcio publico precisamente para este tipo de despliegue.
- Clasificacion de opiniones y encuestas: con 74,65 de accuracy y F1 en PolEmo2.0-IN, sirve para etiquetar resenas de productos, comentarios en portales publicos o feedback ciudadano en cuatro clases de sentimiento, integrado en un pipeline de analisis por lotes.
- Analisis de sentimiento en dominios externos: los 77,13 de accuracy en PolEmo2.0-OUT indican capacidad de generalizacion a textos fuera del dominio de entrenamiento, util para monitorizar medios de comunicacion o redes sociales en polaco.
- Despliegue en estaciones de trabajo con GPU de 12 GB: al ocupar 7,99 GB en disco y 4,5 bpw, cabe en tarjetas como RTX 3060 de 12 GB, RTX 4070 Ti o RTX 4080, lo que permite prototipado local sin depender de la nube.
- Servicio de inferencia de baja latencia con TabbyAPI: el formato EXL3 esta optimizado para exllamav3 y TabbyAPI, de modo que se puede exponer una API compatible con OpenAI para aplicaciones de chat internas con throughput alto en una sola GPU.
- Investigacion linguistica en polaco: el modelo permite estudiar sesgos, calidad gramatical y cobertura lexica en un LLM entrenado especificamente para ese idioma, comparandolo con modelos multilingues genericos en tareas como Global PIQA o ARC-Challenge traducido.
- Evaluacion de tecnicas de cuantizacion: al publicarse los bpw por tensor, el SQNR y el metodo de calibracion, sirve como caso de estudio reproducible para medir el impacto de EXL3 4,5 bpw frente al modelo original en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (EXL3 4,5 bpw, ejecutados en una Tesla T4 con lm-eval 0.4.13, 0-shot). No estan verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| Belebele (pol_Latn) | acc | 81,89 |
| Belebele (pol_Latn) | acc_norm | 81,89 |
| KLEJ PolEmo2.0-IN | accuracy | 74,65 |
| KLEJ PolEmo2.0-IN | F1 micro | 74,65 |
| KLEJ PolEmo2.0-OUT | accuracy | 77,13 |
| KLEJ PolEmo2.0-OUT | F1 micro | 77,13 |
| ARC-Challenge (polaco, MT) | acc | 45,90 |
| ARC-Challenge (polaco, MT) | acc_norm | 46,59 |
| Global PIQA (polaco, cloze) | acc | 74,00 |
| Global PIQA (polaco, cloze) | acc_norm | 75,00 |
| INCLUDE (Polish) | acc | 54,74 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 8 GB para los pesos EXL3 4,5 bpw, mas overhead de contexto y cache KV; con contexto moderado se puede operar por debajo de 12 GB.
- GPU recomendadas: NVIDIA L4 (usada para la cuantizacion), RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090, A10, A100 y H100. Cualquier GPU con al menos 12 GB de VRAM es suficiente para el modelo en solitario.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas. No cabe en GPUs de 8 GB sin reducir contexto o aplicar tecnicas adicionales.
- Opciones de despliegue: exllamav3 y TabbyAPI son las vias nativas para el formato EXL3. llama.cpp, Ollama y TGI no soportan directamente el empaquetado trellis de EXL3, por lo que habria que recurrir a otra cuantizacion (GGUF, AWQ, GPTQ) del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cuantizacion se realizo en una L4 en unos 75 minutos, dato que no informa del rendimiento en inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base sin cuantizar ni de alternativas equivalentes en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| PLLuM-12B-chat-2512-EXL3 | ~12B (4,5 bpw) | no disponible | apache-2.0 | EXL3, exllamav3 / TabbyAPI |
| PLLuM-12B-chat-2512 (original) | ~12B | no disponible | apache-2.0 | safetensors, transformers / vLLM |
| Modelos Mistral 7B / 12B de referencia | 7B-12B | 8K-32K segun version | Apache 2.0 en versiones abiertas | safetensors, GGUF, amplio ecosistema |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF, vLLM, Ollama |

La ventaja competitiva de esta variante es el ajuste especifico al polaco y el reducido peso en disco; su desventaja es el ecosistema limitado de EXL3 frente a GGUF y la falta de soporte en herramientas como Ollama.

## Limitaciones y advertencias

- El conteo de parametros mostrado por Hugging Face (3.993.946.112) es erroneo por el empaquetado trellis de EXL3; el modelo real tiene ~12B. Cualquier herramienta que dimensione recursos a partir de ese dato subestimara los requisitos.
- Solo se declaran polaco e ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- No hay datos publicados sobre sesgos, toxicidad ni tasas de alucinacion. Al ser un modelo orientado a la administracion publica, conviene auditar sesgos politicos y de registro antes de usarlo en produccion.
- Los benchmarks son autodeclarados por el autor de la cuantizacion, no verificados, y se ejecutaron en una Tesla T4, un hardware modesto que puede afectar a la reproducibilidad.
- El SQNR de ~33 dB no se ha re-medido en el espacio de pesos; el impacto real de la cuantizacion 4,5 bpw frente al modelo original no esta cuantificado en las tareas evaluadas.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base CYFRAGOVPL/PLLuM-12B-chat-2512 por si anaden condiciones adicionales.
- El ecosistema de despliegue es estrecho: sin soporte nativo en llama.cpp, Ollama o TGI, la integracion en produccion queda ligada a exllamav3 y TabbyAPI.
- El repositorio tiene muy pocas descargas (75) y cero likes, lo que reduce la probabilidad de que los problemas se hayan detectado y corregido por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mati83moni/PLLuM-12B-chat-2512-EXL3
- Modelo base: https://huggingface.co/CYFRAGOVPL/PLLuM-12B-chat-2512
- Discusion que origino la cuantizacion: https://huggingface.co/CYFRAGOVPL/PLLuM-12B-chat-2512/discussions/1
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Paper de referencia (arXiv 2511.03823): https://arxiv.org/abs/2511.03823
- Perfil del autor de la cuantizacion: https://huggingface.co/Mati83moni
