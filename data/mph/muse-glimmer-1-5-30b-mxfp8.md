# mph/Muse-Glimmer-1.5-30B-MXFP8

## Resumen

Muse-Glimmer-1.5-30B-MXFP8 es una version cuantizada en MXFP8 del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario mph. Se trata de un modelo vision-language de tipo `MuseGlimmerForConditionalGeneration` que combina un decodificador denso de 52 capas con un codificador de vision ViT-G/14 de 50 capas, y que admite entradas de imagen y texto con una longitud de contexto de 1.048.576 tokens.

La cuantizacion se ha realizado con NVIDIA TensorRT Model Optimizer (ModelOpt) v0.48.0 en formato MXFP8: pesos en FP8 (E4M3) con una escala compartida de potencia de dos (E8M0) por cada bloque de 32 elementos, sin calibracion de activaciones. El checkpoint ocupa unos 33 GiB en disco frente a los aproximadamente 56 GiB del modelo padre en BF16, lo que reduce de forma sustancial los requisitos de memoria para servir el modelo.

Su relevancia radica en que ofrece una alternativa de despliegue mas ligera que el modelo original manteniendo una fidelidad alta respecto a la referencia BF16: la divergencia KL media medida es de 0,003618 frente a 0,031261 de la version oficial NVFP4, con una tasa de coincidencia top-1 del 97,66 %. No obstante, no se han publicado resultados de benchmarks de tarea sobre este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal: decodificador de 52 capas (39 de ventana deslizante y 13 de atencion completa, patron `[local, local, local, global]`), atencion con compuertas, 32 cabezas de consulta y 2 cabezas KV, SwiGLU; codificador de vision ViT-G/14 de 50 capas con adaptador y proyeccion |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala E8M0 compartida por bloque de 32 elementos, `quant_method: modelopt`); sin calibracion de activaciones; cache KV sin cuantizar (`kv_cache_quant_algo: null`) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint unificado de Hugging Face con `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo base es un vision-language de arquitectura densa. El decodificador consta de 52 capas que alternan ventana deslizante y atencion global siguiendo el patron `[local, local, local, global]`, con atencion con compuertas, 32 cabezas de consulta y 2 cabezas KV, y capas MLP SwiGLU. La torre de vision es un ViT-G/14 de 50 capas con un adaptador de vision y una proyeccion que conecta las representaciones visuales con el decodificador. No dispone de cabeza MTP (multi-token prediction). La longitud de contexto soportada es de 1.048.576 tokens.

La cuantizacion afecta a 416 capas lineales del decodificador: las proyecciones de atencion con compuertas (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`) y las del MLP (`gate_proj`, `up_proj`, `down_proj`). Permanecen en BF16 el codificador de vision (`model.vision_tower*`), el adaptador y la proyeccion de vision, los embeddings de tokens, `lm_head` y las RMSNorm. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Como innovacion tecnica destacable, el checkpoint esta preparado para decodificacion especulativa mediante el drafter DFlash-2 (`mph/Muse-Glimmer-1.5-30B-assistant-MXFP8`), con hasta 15 tokens especulativos, y para su despliegue en vLLM con los parsers de tool calling y razonamiento `muse_glimmer`.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes mediante el codificador ViT-G/14 con adaptador y proyeccion.
- Soporte de tool calling y function calling, con parser dedicado `muse_glimmer` en vLLM (`--enable-auto-tool-choice`).
- Soporte de modo de razonamiento, con parser de razonamiento especifico en vLLM (`--reasoning-parser muse_glimmer`).
- Capacidad de procesar contextos muy largos de hasta 1.048.576 tokens.
- Capacidades multilingues: la evaluacion de fidelidad incluye un estrato multilingue, pero no se detalla la lista de idiomas soportados.
- Decodificacion especulativa compatible con el drafter DFlash-2 para reducir la latencia de generacion.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: gracias a la ventana de 1.048.576 tokens, el modelo puede procesar informes, contratos o manuales tecnicos completos junto con sus figuras y diagramas en una sola pasada, evitando fragmentar el contexto.
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, manteniendo el contexto de la conversacion durante sesiones largas.
- Generacion de codigo asistida por imagenes: a partir de capturas de interfaces, diagramas de arquitectura o mensajes de error, el modelo puede producir codigo o explicaciones tecnicas, integrándose en herramientas de desarrollo mediante tool calling.
- Automatizacion de flujos con agentes: el soporte de function calling y de modo de razonamiento permite construir agentes que encadenen varias llamadas a herramientas, por ejemplo para consultar APIs, extraer datos de imagenes y redactar respuestas finales.
- Extraccion estructurada de informacion de documentos escaneados: el modelo puede leer facturas, formularios o tickets con imagenes y devolver campos estructurados, aprovechando el contexto largo para procesar lotes de documentos.
- Revision de contenido visual en pipelines de moderacion o control de calidad: el modelo puede describir y clasificar imagenes dentro de un flujo automatizado, con la ventaja de que la cuantizacion MXFP8 reduce el coste de servir el modelo en produccion.
- Asistente de investigacion sobre literatura cientifica: con 1.048.576 tokens de contexto, puede ingerir articulos completos con figuras y tablas y responder preguntas que crucen multiples secciones o documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark publico de tarea sobre este checkpoint. Lo que si se proporciona es una evaluacion de fidelidad distribucional frente al modelo padre en BF16, medida como divergencia KL sobre vocabulario completo en 136 contextos retenidos de 2.048 tokens (278.392 posiciones puntuadas):

| Candidato | KLD media | IC bootstrap 95 % | Mediana | Top-1 |
|---|---:|---|---:|---:|
| Este checkpoint (MXFP8) | 0,003618 | [0,002957, 0,004511] | 0,001084 | 97,66 % |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 0,031261 | [0,024903, 0,039628] | 0,009973 | 93,39 % |

Desglose por estrato de la KLD media:

| Estrato | Este checkpoint | NVFP4 oficial |
|---|---:|---:|
| Literario | 0,004789 | 0,045003 |
| Codigo | 0,002011 | 0,014423 |
| Enciclopedico | 0,003354 | 0,029621 |
| Multilingue | 0,004076 | 0,039442 |
| Cientifico | 0,003817 | 0,027306 |

Coincidencia top-1 con el padre BF16 por estrato:

| Estrato | Este checkpoint | NVFP4 oficial |
|---|---:|---:|
| Literario | 96,84 % | 90,85 % |
| Codigo | 98,69 % | 96,60 % |
| Enciclopedico | 97,54 % | 93,31 % |
| Multilingue | 97,46 % | 92,41 % |
| Cientifico | 97,78 % | 93,88 % |

La evaluacion de KLD se realizo con los pesos del modelo de lenguaje descuantizados a BF16, activaciones y cache KV en BF16, posiciones en modo teacher-forced y contextos solo de texto (sin ejecutar el codificador de vision). No cubre trazas multi-turno muestreadas, cuantizacion de activaciones ni cache KV cuantizada.

## Requisitos de hardware

- El checkpoint ocupa aproximadamente 33 GiB en disco, frente a unos 56 GiB del padre en BF16.
- La cuantizacion se creo y probo en una NVIDIA RTX PRO 6000 Blackwell (SM 12.0, 96 GiB).
- Con servicio MXFP8 empaquetado, las lineales del decodificador permanecen en E4M3; una carga en Transformers que descuantice esas lineales a BF16 ocupa aproximadamente la misma memoria residente que el modelo padre.
- Es necesario reservar margen para la cache KV, que no esta cuantizada.
- No se proporcionan estimaciones de VRAM para cuantizaciones alternativas ni datos de latencia o throughput.
- Opciones de despliegue documentadas: vLLM con `--quantization modelopt_mxfp8`, `--attention-backend FLASHINFER`, `--trust-remote-code` y configuracion especulativa DFlash-2 con 15 tokens especulativos. No se mencionan otras opciones como llama.cpp, Ollama o TGI.
- La model card advierte de que el soporte nativo de Muse Glimmer 1.5 en motores upstream aun esta en proceso de integracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `mph/Muse-Glimmer-1.5-30B-MXFP8` | 29,8 mil millones | 1.048.576 | MXFP8 (E4M3, bloque 32) | Apache 2.0 | KLD media 0,003618 frente a BF16; top-1 97,66 % |
| `meta-models/Muse-Glimmer-1.5-30B` | 29,8 mil millones | 1.048.576 | BF16 | Apache 2.0 | Modelo padre; ocupa unos 56 GiB en disco |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 29,8 mil millones | 1.048.576 | NVFP4 | Apache 2.0 | KLD media 0,031261; top-1 93,39 %; embedding tambien en NVFP4 |
| `mph/Muse-Glimmer-1.5-30B-assistant-MXFP8` | No disponible | No disponible | MXFP8 | No disponible | Drafter DFlash-2 para decodificacion especulativa |

No se dispone de informacion sobre otros modelos comparables de la misma categoria fuera de la familia Muse-Glimmer.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tarea; la unica evaluacion disponible mide fidelidad distribucional frente a BF16, no precision en tareas concretas.
- La evaluacion de KLD se hizo solo con contextos de texto y sin ejecutar el codificador de vision, por lo que la fidelidad de las rutas multimodales no esta cuantificada.
- La evaluacion no cubre trazas multi-turno muestreadas, cuantizacion de activaciones ni cache KV cuantizada; el rendimiento en produccion con esas configuraciones puede diferir.
- La cache KV no esta cuantizada, lo que incrementa el consumo de memoria en contextos muy largos.
- Una carga en Transformers que descuantice las lineales a BF16 anula la mayor parte del ahorro de memoria frente al modelo padre.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream aun esta en integracion, lo que puede afectar a la estabilidad del despliegue.
- No se detalla la lista de idiomas soportados ni sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- Riesgo de alucinacion no evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mph/Muse-Glimmer-1.5-30B-MXFP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version NVFP4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash-2: https://huggingface.co/mph/Muse-Glimmer-1.5-30B-assistant-MXFP8
- Guia de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- NVIDIA TensorRT Model Optimizer (ModelOpt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
