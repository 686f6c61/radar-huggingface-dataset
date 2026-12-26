# hipfire-models/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo multimodal de tipo imagen-texto desarrollado originalmente por Liquid AI y redistribuido en formato cuantizado por hipfire-models. Se trata de una variante cuantizada en MQ4P (formato propietario del runtime hipfire) del modelo base LiquidAI/LFM3-VL-2B, que combina una torre de lenguaje de aproximadamente 1,7B parámetros con una torre de visión y un proyector, orientado a tareas de comprensión de imagen y generación de texto condicionada por imagen.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto derivado: el autor ha aplicado una receta de cuantización simétrica round-to-nearest sin calibración (sin imatrix, Hessian, GPTQ ni AWQ) sobre los pesos BF16 originales, produciendo un único fichero HFQM de 1.457.619.840 bytes que empaqueta tokenizer, plantilla de chat, torre de visión y proyector. Esto reduce el peso del repositorio a 1,5 GB, lo que permite desplegarlo en GPUs de gama media o consumer con soporte wave32.

Conviene señalar desde el principio que la propia model card advierte de que la perplejidad medida en WikiText-2 es alta (77,67 para MQ4P y 95,88 para Q8), por lo que el artefacto debe evaluarse con cautela antes de usarlo en producción. El modelo está sujeto a la LFM Open License v1.0, cuya sección 5 limita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible de forma explícita; el modelo base se describe como torre de lenguaje LFM3 más torre de visión y proyector (pipeline image-text-to-text) |
| Parámetros totales | No disponible de forma explícita; la torre de lenguaje se etiqueta internamente como `lfm3-1.7b` y el nombre del modelo indica 2B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MQ4P (formato propietario de hipfire, receta `lfm3-vl-2b-mq4p-rtn-symmetric/v1`); la torre de lenguaje usa MQ4G256V2 (qt44) en 153 matrices, Q8 en 13 filtros y el embedding atado, y F16 en 119 normas; visión y proyector en F16/F32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license_name: lfm1.0`); la sección 5 limita el uso comercial |
| Formato de pesos | HFQM (`lfm3-vl-2b.mq4p`, 1.457.619.840 bytes); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del checkpoint LiquidAI/LFM3-VL-2B en BF16. La arquitectura interna se corresponde con la del modelo base: una torre de lenguaje LFM3 (etiquetada como `lfm3-1.7b` en la receta de cuantización) acompañada de una torre de visión y un proyector, tal y como confirma el desglose de componentes del artefacto (matrices de lenguaje, visión y proyector cuantizadas de forma diferenciada). No se han publicado detalles del número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información disponible.

La innovación técnica destacable de esta distribución es la propia receta de cuantización: MQ4G256V2 (qt44) simétrico round-to-nearest aplicado a las 153 matrices de la torre de lenguaje, sin calibración, imatrix, Hessian, GPTQ ni AWQ, manteniendo en F16 las 119 normas, la torre de visión (83 matrices y 8 kernels) y el proyector (2 matrices), y en F32 41 vectores de visión y 4 del proyector. El comando de conversión es `hipfire-quantize --input raw --output publish/lfm3-vl-2b.mq4p --format mq4v2 --uniform --mq4v2-symmetric --include-vision --threads 12`. El fichero HFQM incluye tokenizer, plantilla de chat, torre de visión y proyector en un solo artefacto.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text), incluyendo descripciones de escenas visuales.
- Comprensión visual básica: la validación del autor reporta identificación de un perro tumbado boca arriba con las patas levantadas.
- Razonamiento explicativo en lenguaje natural: la validación muestra explicaciones sobre por qué flota el hielo.
- Generación de texto autorregresiva greedy (validada en gfx1151).
- Soporte de plantilla de chat incluida en el artefacto HFQM.
- No se especifica soporte de tool calling, function calling, modo agente, capacidades multilingües ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Descripción automática de imágenes en catálogos y pipelines de e-commerce: el modelo puede recibir una imagen y generar una descripción textual en castellano o en el idioma de la plantilla de chat, aprovechando la torre de visión incluida en el fichero HFQM.
- Moderación de contenido visual con etiquetado textual: a partir de una imagen, el modelo produce una descripción que puede alimentar reglas de revisión en un flujo de moderación semiautomatizado.
- Asistencia a personas con discapacidad visual mediante descripción de escenas: el formato imagen-texto permite generar narraciones breves de lo que aparece en una captura o fotografía.
- Etiquetado semiautomático de datasets de visión: el modelo genera descripciones iniciales que revisores humanos corrigen, reduciendo el coste de anotación en proyectos de investigación.
- Prototipado de asistentes multimodales en investigación: al ser un artefacto de 1,5 GB, permite experimentar con modelos visión-lenguaje en GPUs consumer con soporte wave32 sin necesidad de infraestructura de datacenter.
- Validación de pipelines de cuantización: el propio artefacto sirve como referencia para ingenieros que quieran reproducir la receta MQ4P simétrica RTN sobre otros checkpoints LFM3-VL y comparar perplejidad y calidad de generación.
- Análisis de documentación visual en entornos de laboratorio: el modelo puede leer diagramas o capturas y generar resúmenes textuales, siempre que la tarea no requiera OCR de precisión ni contexto largo (no disponible la longitud de contexto).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo de calidad es la perplejidad en WikiText-2:

| Conversión | Perplejidad WikiText-2 | Ventana evaluada |
|---|---|---|
| MQ4P (este artefacto) | 77,67 | 503 objetivos de los primeros 512 tokens |
| Q8 (conversión alternativa del mismo checkpoint VL) | 95,88 | 503 objetivos de los primeros 512 tokens |
| BF16 (referencia) | No medida | No disponible |

El autor advierte explícitamente de que esta única ventana no establece ventaja de calidad y que el checkpoint de texto LFM3-1.7B tiene pesos distintos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 1,457.619.840 bytes (aproximadamente 1,46 GB en disco). No se publica VRAM pico durante la inferencia; con la torre de lenguaje en MQ4P y la torre de visión en F16, un presupuesto de 2-4 GB de VRAM es razonable, pero no está confirmado.
- GPU recomendadas: el autor indica que se requiere un build de hipfire con soporte arch 26 MQ4P sobre una GPU wave32. Se ha validado en gfx1151 (APU AMD Strix Halo). La MI50 (gfx906) rechazó qt44 al cargar.
- Cabe en GPU consumer: sí, siempre que la GPU soporte wave32 y el runtime hipfire con arch 26; no hay lista oficial de GPUs compatibles.
- Opciones de despliegue: exclusivamente mediante el runtime hipfire (librería declarada `hipfire`), usando el PR de soporte MQ4P arch 26 en github.com/warpfront/hipfire/pull/1475. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles con el formato MQ4P.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hipfire-models/LFM3-VL-2B (este) | No disponible explícitamente; torre de lenguaje etiquetada 1,7B | No disponible | LFM Open License v1.0 (uso comercial limitado, sección 5) | Formato HFQM, runtime hipfire únicamente | Perplejidad WikiText-2: 77,67 (MQ4P) |
| LiquidAI/LFM3-VL-2B | Mismos pesos que el base | No disponible | LFM Open License v1.0 | Safetensors BF16 | Checkpoint original |
| Conversión Q8 del mismo checkpoint VL | Mismos pesos | No disponible | LFM Open License v1.0 | Formato hipfire | Perplejidad WikiText-2: 95,88 |
| LFM3-1.7B (checkpoint de texto) | Aproximadamente 1,7B | No disponible | LFM Open License v1.0 | Safetensors | Pesos distintos, no es multimodal |

No se dispone de datos para comparar con alternativas de otros fabricantes (por ejemplo, otros modelos visión-lenguaje de 2B) en la información proporcionada.

## Limitaciones y advertencias

- Perplejidad WikiText-2 elevada: 77,67 para MQ4P y 95,88 para Q8 en una ventana de 512 tokens; el autor advierte de que no se ha medido BF16 como referencia.
- La cuantización RTN simétrica sin calibración (sin imatrix, Hessian, GPTQ ni AWQ) suele degradar la calidad en tareas sensibles, especialmente en modelos pequeños.
- El artefacto se ha validado únicamente con generación greedy en gfx1151; no hay evaluación de robustez, sesgos ni alucinación publicada.
- No se ha publicado información sobre idiomas soportados, por lo que el comportamento multilingüe no se puede garantizar.
- La longitud de contexto no está documentada; no se debe asumir una ventana amplia.
- La GPU MI50 (gfx906) rechaza qt44 al cargar; el artefacto no es portable a todo el hardware AMD.
- El daemon de hipfire reportó `qwen3` pese al encabezado arch 26, lo que sugiere un posible desajuste de identificación en el runtime que conviene verificar.
- Licencia LFM Open License v1.0: la sección 5 limita el uso comercial; es imprescindible revisar el texto de la licencia antes de cualquier despliegue comercial.
- Modelo derivado: cualquier incidencia debe contrastarse con el checkpoint BF16 original LiquidAI/LFM3-VL-2B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hipfire-models/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Checkpoint BF16 de referencia (commit): https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/f0d0e1df7bbbfad5bee7ea013f07ab1e9045645e
- Licencia LFM Open License v1.0: https://huggingface.co/hipfire-models/LFM3-VL-2B/blob/main/LICENSE
- PR de soporte MQ4P arch 26 en hipfire: https://github.com/warpfront/hipfire/pull/1475
- Fuente del cuantizador (commit): https://github.com/warpfront/hipfire/commit/8842756ceea48659e4c74bf5cefb0031acdedfbf
