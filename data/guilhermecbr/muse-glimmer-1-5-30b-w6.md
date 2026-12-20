# GuilhermeCBR/Muse-Glimmer-1.5-30B-W6

## Resumen

Muse-Glimmer-1.5-30B-W6 es una cuantizacion post-entrenamiento de tipo weight-only en 6 bits (W6) del modelo multimodal Muse Glimmer 1.5 30B publicado por Meta bajo licencia Apache 2.0. El checkpoint lo construye y mantiene la comunidad (usuario GuilhermeCBR) mediante la libreria compressed-tensors, con el objetivo de reducir el peso del modelo a aproximadamente el 42 % del original (23,47 GiB frente a 55,46 GiB en BF16) manteniendo una fidelidad muy alta respecto al modelo de referencia.

El modelo resuelve el problema de desplegar un modelo de 30B con torre de vision en hardware consumer (tarjetas RTX 3090 de 24 GB) sin recurrir a cuantizaciones de 4 bits que degradan la calidad. Segun las mediciones del autor, la perplexity frente a BF16 es practicamente identica (-0,3 % en el conjunto de asistente, +0,2 % y 0,0 % en texto y portugues de Brasil, ambos dentro del intervalo de confianza del 95 %), y la tasa de acuerdo top-1 con BF16 se situa en el 98,15 % / 97,67 % / 97,39 % en los tres conjuntos evaluados.

Su relevancia actual radica en que las cuantizaciones oficiales de Meta (NVFP4) estan orientadas a GPU Blackwell y no se sirven de forma nativa en Ampere, mientras que este checkpoint esta pensado y validado para vLLM sobre RTX 3090, con un pool de KV de 6,62 millones de tokens usando cuatro tarjetas con vision cargada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text de Meta; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens en las pruebas del autor (configuracion de servido con contexto de 1M) |
| Tipos de cuantizacion | W6 weight-only en todos los MLP (6 bits), con activaciones en 16 bits; KV cache FP8 en las capas globales |
| Idiomas soportados | no disponible (se evalua en texto en ingles y portugues de Brasil, pero no se declara la lista de idiomas) |
| Licencia | Apache 2.0 (con la politica de uso de Meta aplicable, `USAGE_POLICY.md`) |
| Formato de pesos | safetensors (formato compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B en la informacion proporcionada (tipo de transformer, atencion, torre de vision, datos de entrenamiento, tokens vistos o fases de RLHF/DPO). Lo unico confirmado es que se trata de un modelo multimodal image-text-to-text con torre de vision, ya que las pruebas de rendimiento del autor distinguen entre ejecuciones con y sin vision cargada.

La innovacion tecnica de este checkpoint concreto reside en el esquema de cuantizacion: todos los bloques MLP se almacenan en 6 bits (W6) con activaciones en 16 bits, generado con compressed-tensors y compatible con vLLM. El autor reporta que la cuantizacion se valida offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens, midiendo acuerdo top-1, cambio de perplexity y divergencia KL respecto a la distribucion de siguiente token del modelo original. Ademas, el checkpoint se ha probado con decodificacion especulativa usando el drafter DFlash-2 (siete tokens draft) y KV cache FP8 en las capas globales.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline image-text-to-text.
- Procesamiento de imagenes y texto combinados (torre de vision incluida en el modelo base).
- Razonamiento matematico: el autor reporta 0,9735 de exactitud en GSM8K (1.319 preguntas), practicamente identico al 0,9750 de BF16.
- Generacion de codigo: se evalua con cargas de codigo en las pruebas de velocidad (178 tok/s en cuatro RTX 3090).
- Contexto largo: soporta configuraciones de servido de hasta 1M de tokens, con prefill medido de 2.555 tok/s a 8K y 2.739 tok/s a 131K.
- Decodificacion especulativa: compatible con el drafter Muse-Glimmer-1.5-30B-INT4-assistant-vLLM (1,78 tokens por paso con INT4-vLLM).
- Multilingue: evaluado en texto en ingles y portugues de Brasil (PT-BR), con degradacion minima frente a BF16.
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en estaciones de trabajo con RTX 3090: el checkpoint ocupa 23,47 GiB, por lo que cabe en cuatro RTX 3090 (96 GB agregados) con vision cargada y un pool de KV de 6,62 millones de tokens, permitiendo servir conversaciones con imagenes y contexto muy largo en hardware Ampere sin GPU de datacenter.
- Atencion al cliente con imagenes: el pipeline image-text-to-text permite recibir capturas o fotos del usuario junto con texto; el contexto de hasta 1M tokens posibilita hilos largos con historial completo e imagenes adjuntas.
- Analisis de documentos y OCR conversacional: al combinar vision y contexto largo, el modelo puede procesar documentos escaneados y mantener el hilo de preguntas sobre ellos en una misma sesion.
- Generacion de codigo asistida: con 178 tok/s en cuatro RTX 3090 y una calidad de codigo casi identica a BF16 (97,67 % de acuerdo top-1 en el conjunto de texto), es adecuado para autocompletado y generacion de codigo en entornos de desarrollo internos.
- Razonamiento matematico en produccion: GSM8K de 0,9735 lo hace apto para tutoria o resolucion automatica de problemas aritmeticos donde se requiera fidelidad al modelo original.
- Sustitucion de BF16 en infraestructura existente: al mantener la perplexity dentro del intervalo de confianza respecto a BF16, puede reemplazar al modelo original en pipelines vLLM ya montados, reduciendo el peso de 55,46 GiB a 23,47 GiB y liberando VRAM para KV cache.
- Evaluacion comparativa de cuantizaciones: el repositorio del autor incluye recetas y mediciones de toda la familia (W4, W4W6, W6, W8, INT4), util para investigadores que estudien el compromiso calidad/tamano en cuantizacion weight-only.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta INT4 | Este checkpoint (W6) |
|---|---:|---:|---:|
| Tamano | 55,46 GiB | 14,92 GiB | 23,47 GiB |
| Top-1 vs BF16: asistente / texto / PT-BR | 100 % | 93,76 % / 90,13 % / 89,74 % | 98,15 % / 97,67 % / 97,39 % |
| Perplexity vs BF16: asistente / texto / PT-BR | 0 | -2,6 % / +2,6 % / +2,0 % | -0,3 % / +0,2 % (ns) / 0,0 % (ns) |
| KL vs BF16: asistente / texto / PT-BR | 0 | 0,0720 / 0,0677 / 0,0867 | 0,0175 / 0,0089 / 0,0161 |
| GSM8K (1.319 preguntas) | 0,9750 | 0,9727 | 0,9735 |
| 4x RTX 3090: prosa / codigo (tok/s) | 34-35 / 103 (medicion no directamente comparable) | 82-83 / 203 | 72-81 / 178 |
| Prefill 8K / 131K tokens (4 tarjetas) | no medido | no medido | 2.555 / 2.739 tok/s |
| Pool de KV con vision (4 tarjetas) | 1,31M | 7,75M | 6,62M |

Notas del autor: las mediciones de calidad son offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens; "(ns)" indica que el intervalo de confianza del 95 % incluye cero. Las velocidades se midieron en un solo host con tarjetas clase RTX 3090 sobre PCIe 3.0 sin NVLink, contexto de 1M tokens, siete tokens draft y KV cache FP8 en las capas globales; diferencias por debajo del 10 % no se consideran resueltas.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 23,47 GiB en disco; con KV cache y overhead de servido, no cabe en una sola RTX 3090 de 24 GB con vision y contexto largo. El autor lo sirve en configuraciones de 2 y 4 tarjetas RTX 3090 (tensor parallel 2, o tensor parallel 2 x pipeline parallel 2 con vision).
- GPU recomendadas: RTX 3090 (clase Ampere de 24 GB), en grupos de 2 o 4; no se reportan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en consumer GPU: si, en 2 o 4 RTX 3090; no en una sola tarjeta de 24 GB para el caso multimodal con contexto largo.
- Opciones de despliegue: vLLM (etiqueta del modelo y validado por el autor), con compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en 4x RTX 3090, 72-81 tok/s en prosa y 178 tok/s en codigo (decodificacion de una sola peticion con drafter DFlash-2); prefill de 2.555 tok/s a 8K y 2.739 tok/s a 131K. En 2x RTX 3090 solo texto, el autor indica que la velocidad no fue medida ("n/m") para este checkpoint.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 vs BF16 (asist./texto/PT-BR) | GSM8K | 4x RTX 3090 prosa/codigo (tok/s) | Licencia |
|---|---:|---|---:|---|---|
| Meta BF16 (original) | 55,46 | 100 % | 0,9750 | 34-35 / 103 | Apache 2.0 |
| Meta NVFP4 (evaluado weight-only) | 16,21 | 94,19 % / 92,17 % / 91,59 % | no medido | no medido (no se sirve en Ampere) | Apache 2.0 |
| Meta INT4 | 14,92 | 93,76 % / 90,13 % / 89,74 % | 0,9727 | no medido | Apache 2.0 |
| Muse-Glimmer-1.5-30B-W4 | 16,99 | 95,14 % / 92,67 % / 92,45 % | 0,9727 | 80-84 / 237 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-W8 | 29,39 | 98,93 % / 98,68 % / 98,50 % | 0,9750 | 61-64 / 126 | Apache 2.0 |
| Muse-Glimmer-1.5-30B-W6 (este) | 23,47 | 98,15 % / 97,67 % / 97,39 % | 0,9735 | 72-81 / 178 | Apache 2.0 |

El checkpoint W6 se situa entre W4 (16,99 GiB, mas rapido pero con menor fidelidad) y W8 (29,39 GiB, mas fiel pero mas lento y pesado), ofreciendo un punto intermedio con KL de 0,0175 frente a 0,0615 de W4 y 0,0083 de W8 en el conjunto de asistente.

## Limitaciones y advertencias

- Es una build comunitaria: no esta publicada, respaldada ni afiliada a Meta; los pesos derivan del modelo Apache 2.0 de Meta y se aplica la politica de uso de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- El recuento de parametros (30B) procede del nombre del modelo base y no esta verificado; el autor advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el.
- La cuantizacion W6 introduce una divergencia pequena pero no nula respecto a BF16 (KL de 0,0175 en asistente); en aplicaciones sensibles a la fidelidad exacta conviene validar con datos propios.
- Los datos de idiomas soportados no estan disponibles; las evaluaciones cubren solo texto en ingles y portugues de Brasil.
- El checkpoint no cabe en una unica GPU consumer de 24 GB para el caso multimodal con contexto largo; requiere configuraciones multi-GPU.
- Las mediciones de velocidad se hicieron en un host concreto (PCIe 3.0, sin NVLink) y el propio autor indica que diferencias por debajo del 10 % no son resueltas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente (creado el 19 de diciembre de 2026) sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Repositorio con codigo, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante INT4-vLLM del mismo autor: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Variante INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Variante W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Variante W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Variante W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter INT4-assistant-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
