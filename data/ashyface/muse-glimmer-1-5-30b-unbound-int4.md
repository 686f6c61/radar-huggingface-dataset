# ashyface/Muse-Glimmer-1.5-30B-Unbound-INT4

## Resumen

Muse-Glimmer-1.5-30B-Unbound-INT4 es una cuantización posterior al entrenamiento (PTQ) a INT4 del checkpoint BF16 nokeepai/Muse-Glimmer-1.5-30B-Unbound, a su vez derivado del modelo multimodal Muse Glimmer 1.5 30B de Meta. La publicación corre a cargo del usuario ashyface y su relevancia radica en ofrecer una versión de 16,02 GB que reduce el peso del checkpoint original para facilitar su despliegue en hardware con memoria limitada, en particular APU AMD Strix Halo (gfx1151).

Se trata de un modelo de pipeline image-text-to-text, es decir, con capacidad de entrada de imagen y texto. El formato de pesos es un empaquetado propietario de Meta denominado `fractional_q4` en SafeTensors, con escalas FP16 y offsets fraccionarios por grupo de 256. El codificador de visión emplea una mezcla de INT4 afín, INT8 simétrico y tensores sin cuantizar.

La ficha se basa únicamente en la información publicada en la model card: no hay datos de idiomas soportados, benchmarks ni validación de calidad de la visión. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | No disponible (el identificador indica 30B, recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 524.288 tokens configurados en la prueba de humo con Gufo; no se ejercitó el contexto completo |
| Tipos de cuantizacion | INT4 empaquetado (`fractional_q4`, códigos de 4 bits con escalas FP16 y offsets fraccionarios por grupo de 256) en texto; mezcla de INT4 afín, INT8 simétrico y sin cuantizar en visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors empaquetado (no GGUF, EXL3, AWQ ni GPTQ) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: no se indica si es un transformer denso o MoE, ni el número de capas, cabezas o dimensiones. El checkpoint es multimodal y separa los pesos de texto de los de visión; el cuarto shard contiene el codificador de visión, el adaptador y la proyección. Los pesos de texto se almacenan con el formato de cuantización de Meta `fractional_q4`, con codes de 4 bits y escalas FP16 más offsets fraccionarios por grupo de 256.

No se ha realizado ningún reentrenamiento ni ajuste fino: la publicación solo cambia la precisión de los pesos. Tampoco es el checkpoint INT4 oficial entrenado con cuantización consciente (QAT) de Meta. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, composición ni uso de RLHF o DPO. La model card indica que la generación de texto se probó someramente en AMD Strix Halo (`gfx1151`) con la extensión Muse Glimmer v0.6.0 de Gufo, un drafter DFlash2 suministrado por separado y 524.288 tokens de contexto configurados, sin ejercitar el contexto completo ni validar la calidad de la visión.

## Capacidades

- Generación de texto conversacional en turnos múltiples (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con codificador de visión incluido en el cuarto shard.
- Decodificación especulativa opcional mediante un drafter DFlash2 externo, no incluido en el repositorio.
- Ventana de contexto configurable de hasta 524.288 tokens en la prueba de humo (sin validación del rango completo).
- Capacidad de tool calling y de agentes: no disponible en la información publicada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Modo de razonamiento o *thinking*: no disponible.

## Casos de uso

- Despliegue local en APU AMD Strix Halo: es el escenario para el que se publica el checkpoint, con 16,02 GB de pesos y soporte verificado mediante la extensión Muse Glimmer v0.6.0 de Gufo. Permite ejecutar un modelo multimodal de 30B en un equipo sin GPU discreta de gran VRAM.
- Asistente conversacional multimodal de sobremesa: el pipeline image-text-to-text permite integrar capturas de pantalla o fotografías en conversaciones multi-turno, aprovechando la ventana de contexto amplia configurable.
- Procesamiento de documentos con imágenes: introducir páginas escaneadas o diagramas junto con preguntas en texto; la combinación de codificador de visión y modelo de lenguaje en un solo checkpoint simplifica la tubería.
- Generación asistida con decodificación especulativa: con el drafter DFlash2 externo se puede reducir la latencia en cargas de generación larga, siempre que el runtime lo soporte.
- Servicio de inferencia HTTP con Gufo: `gufo serve llm` expone el modelo con un nombre de servicio (`glm_1_5` en el ejemplo), adecuado para prototipos y pruebas de integración en red local.
- Evaluación de cuantizaciones PTQ: este checkpoint sirve como referencia para comparar la calidad de la cuantización `fractional_q4` frente al BF16 de origen en tareas de texto y visión, aunque el autor no publica resultados.
- Investigación sobre formatos de pesos empaquetados: útil para estudiar la integración de formatos `fractional_q4` en runtimes no estándar, dado que no es GGUF, EXL3, AWQ ni GPTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no reporta métricas estandarizadas de calidad ni de throughput y que los resultados del BF16 de origen o del INT4 oficial de Meta no deben atribuirse a esta conversión. Tampoco se han publicado medidas de latencia o tokens por segundo.

## Requisitos de hardware

- Tamaño del repositorio: 16,02 GB repartidos en cuatro shards de pesos.
- VRAM/RAM estimada para inferencia: no disponible de forma oficial; depende de la longitud de contexto, la configuración de caché KV y de si se carga un drafter. El tamaño de pesos da un suelo aproximado de 16 GB más caché activaciones.
- GPU probada: AMD Strix Halo (`gfx1151`), mediante la extensión Muse Glimmer v0.6.0 de Gufo.
- GPU NVIDIA/AMD discreta recomendada: no disponible; no se han publicado pruebas con A100, H100, RTX 4090 u otras.
- Cabeza en GPU de consumo: no confirmado; el tamaño de pesos de 16,02 GB queda por encima de la VRAM de tarjetas de 16 GB antes de contar cachés y activaciones.
- Opciones de despliegue: Gufo (`gufo serve llm --model ./muse-unbound-int4 --served-model-name glimmer_1_5`), con alternativa de decodificación especulativa `--speculative dflash2 --dflash-model /ruta/al/drafter`. vLLM, llama.cpp, Ollama y TGI no están confirmados: el formato no es GGUF, AWQ ni GPTQ, y la model card no los menciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| ashyface/Muse-Glimmer-1.5-30B-Unbound-INT4 | 30B (según identificador, sin verificar) | 524.288 configurados, no ejercitados | SafeTensors `fractional_q4` INT4, 16,02 GB | Apache 2.0 | Sin benchmarks publicados |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound (BF16) | 30B (según identificador) | No disponible | SafeTensors BF16 | Apache 2.0 | Es el origen de esta cuantización; mayor tamaño de pesos |
| meta-models/Muse-Glimmer-1.5-30B (INT4 oficial) | 30B (según identificador) | No disponible | INT4 QAT oficial de Meta | No disponible en la información | No debe usarse como resultado de esta conversión |

No se identifican en la información disponible otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Alucinación: no hay evaluación de calidad publicada; al ser una cuantización PTQ a 4 bits, es esperable cierta degradación frente al BF16 de origen, aunque no está cuantificada.
- Sin validación de visión: la prueba de humo solo cubrió generación de texto; la calidad del codificador de visión cuantizado (INT4/INT8/sin cuantizar) no ha sido verificada.
- Contexto no validado: los 524.288 tokens son valor configurado; no se ejercitó el rango completo.
- Formato restrictivo: los pesos no son GGUF, EXL3, AWQ ni GPTQ, por lo que la compatibilidad se limita a runtimes que implementen el empaquetado `fractional_q4` (la model card solo documenta la extensión de Gufo).
- Drafter externo obligatorio para la decodificación especulativa: DFlash2 no está incluido en el repositorio.
- Idiomas soportados desconocidos: no se publica listado ni evaluación multilingüe.
- Sin datos de cuantización consciente: no es el INT4 QAT oficial de Meta.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse el aviso de atribución upstream y la política de uso (`USAGE_POLICY.md`, `NOTICE` de nokeepai).
- Sin descargas ni likes en el momento de la ficha (0/0) y checkpoint creado el 2026-12-23: comunidad y validación externa inexistentes.
- El recuento de parámetros del identificador está sin verificar; no debe inferirse VRAM ni tamaño de pesos a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ashyface/Muse-Glimmer-1.5-30B-Unbound-INT4
- Modelo base (Unbound, BF16): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Aviso de atribución upstream: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound/blob/main/NOTICE
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Extensión Gufo para Muse Glimmer v0.6.0: https://github.com/franzmoca/muse-glimmer-gufo-extension/releases/tag/v0.6.0
- Configuración de cuantización empaquetada: `packed_quant_config.json` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Política de uso: `USAGE_POLICY.md` (en el repositorio)
