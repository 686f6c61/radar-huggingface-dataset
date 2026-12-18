# h4bbo/Laguna-S-2.1-iq4r-v4

## Resumen

Laguna-S-2.1-iq4r-v4 es una cuantizacion de 4 bits del modelo Mixture-of-Experts Laguna S 2.1 de Poolside, empaquetada en un unico contenedor `.rad` para el motor de inferencia radiance sobre GPU AMD RDNA4 con ROCm. El modelo base tiene 118 000 millones de parametros totales con aproximadamente 8000 millones activos por token, 48 capas (12 de atencion global y 36 de ventana deslizante), 256 expertos enrutados con top-10 mas un experto compartido, y un vocabulario de 100 352 tokens. El contenedor ocupa 64,23 GiB (4,69 bits por peso sobre los 117 560 millones de parametros objetivo), aproximadamente el 29 % del checkpoint bf16 de 235 GB.

La particularidad de esta ficha es que solo se cuantizan los expertos enrutados (el 96,6 % de los parametros) mediante codigos de trellis computados de 4 bits tras una rotacion Walsh-Hadamard de 128 puntos, con escalas f32 por fila y por bloque de 128 columnas, ajustadas por GPTQ en orden de activacion. El resto del modelo (atencion, MLP denso de la capa 0, experto compartido, router, normas, embeddings y lm_head) permanece en bf16. Ademas, se fusiona el drafter DFlash de Poolside para decodificacion especulativa con bloques de 7 tokens.

Es relevante porque demuestra una via de despliegue de un MoE de gran tamano en hardware AMD consumer/profesional (RDNA4) mediante tiering de expertos entre VRAM, memoria de host fijada y disco NVMe, con una ventana de contexto entrenada de 1 048 576 tokens. La model card no publica resultados de calidad ("Coming soon"), por lo que la evaluacion de rendimiento queda pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (48 capas: 12 de atencion global y 36 de ventana deslizante; 256 expertos enrutados top-10 + 1 experto compartido) |
| Parametros totales | 118 000 millones (117,56 B objetivo de cuantizacion) |
| Parametros activos | ~8000 millones |
| Longitud de contexto | 1 048 576 tokens entrenados; la configuracion de ejemplo limita a 16 384 |
| Tipos de cuantizacion | Expertos enrutados en 4 bits (trellis computado, `tcq=16`, `tcq_code=mad`, 4,13 bpw); tronco en bf16; activaciones en int8 rotado (`w8a8_fwht128`); KV cache en int8 con escala por token y cabeza |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Contenedor `.rad` (radiance); 64,23 GiB, 4,69 bpw |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas, de las cuales 12 usan atencion global y 36 usan atencion de ventana deslizante. Cada capa MoE dispone de 256 expertos enrutados con seleccion top-10 y un experto compartido adicional. El vocabulario es de 100 352 tokens. La capa 0 tiene un MLP denso en lugar de expertos. La cuantizacion de esta variante aplica una rotacion Walsh-Hadamard de 128 puntos a los pesos de los expertos antes de la codificacion trellis, con codigos u4 (4 bits) y una tabla de trellis cuyos valores se calculan a partir del estado mediante un hash MAD en lugar de almacenarse, evitando lecturas de codebook en tiempo de servicio. Las escalas son f32 por fila y por cada 128 columnas, ajustadas por GPTQ en orden de activacion usando matrices Gram de calibracion registradas sobre un corpus de 72 documentos y 171 615 tokens.

Se fusiona el drafter DFlash de Poolside (`poolside/Laguna-S-2.1-DFlash`) en el mismo contenedor a bf16: 6 capas de atencion deslizante (ventana 512, tamano de bloque 16) que capturan las capas 1, 10, 19, 29, 38 y 47 del modelo objetivo, compartiendo embeddings y lm_head. Se sirve con 7 tokens especulativos por bloque. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo chat y completado, con API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Razonamiento intercalado nativo: la model card menciona etiquetas think preservadas entre turnos.
- Soporte de tool calling / function calling segun la model card.
- Decodificacion especulativa integrada mediante el drafter DFlash (7 tokens por bloque, con lookup de prompt como respaldo).
- Contexto largo de hasta 1 048 576 tokens entrenados (limitado a 16 384 en la configuracion de ejemplo).
- Capacidades multilingues: no disponible (idiomas no declarados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de contexto entrenada de 1 M de tokens y al razonamiento intercalado preservado entre turnos.
- Generacion de codigo en produccion: el soporte de tool calling y la API compatible con OpenAI permiten integrar el modelo en pipelines de CI/CD y asistentes de codigo con llamadas a herramientas.
- Analisis de documentos largos: resumen y extraccion de informacion sobre contratos, informes o bases de codigo completas aprovechando el contexto de hasta 16 384 tokens en la configuracion de ejemplo (ampliable si la VRAM y el tiering lo permiten).
- Agentes multi-paso: el razonamiento intercalado y el tool calling habilitan bucles de planificacion-accion con estado persistente entre turnos.
- Despliegue en hardware AMD RDNA4: escenario especifico de esta cuantizacion, que permite ejecutar un MoE de 118 B en dos Radeon AI PRO R9700 con tiering de expertos a memoria de host y disco NVMe.
- Servicio de inferencia local con contexto largo y presupuesto de VRAM limitado: el tiering `expert_tiered` con pool de host de ~63 GiB y tier de disco permite servir el modelo en estaciones de trabajo con NVMe rapido y RAM abundante.
- Evaluacion de tecnicas de cuantizacion trellis + rotacion Hadamard en MoE: la ficha y el recipe publicado sirven como referencia reproducible para investigadores que estudian cuantizacion post-entrenamiento de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Quality: Coming soon" y no incluye metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- El contenedor ocupa 64,23 GiB y no cabe completo en dos tarjetas de 32 GB. La configuracion probada usa `tp: 2` con `placement: expert_tiered`, manteniendo los expertos mas calientes en VRAM y escalonando el resto por un pool de host fijado (~63 GiB) y un tier de disco.
- GPU probadas: 2x Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm.
- Requiere una build de radiance con el plugin de arquitectura `laguna` (`laguna@0.1.0`, `w8a8_fwht128`) y los kernels RDNA4 (`libr4d`); el plugin esta en el arbol laguna-plugin, no en el arbol principal de radiance.
- Se recomienda un NVMe rapido (el contenedor pertenece a un tier de disco) y RAM de host suficiente para el pool fijado (~62-63 GiB).
- Opciones de despliegue: radiance (unico motor documentado para este contenedor). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: no disponibles. La model card advierte que los pasos de prefill transmiten expertos del pool por PCIe y estan limitados por el enlace; el decode lee los expertos a los que enruta.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de la misma categoria ni datos de rendimiento del modelo base Laguna S 2.1 frente a alternativas.

## Limitaciones y advertencias

- Calidad no verificada: la model card no publica resultados de calidad ni benchmarks; el uso en produccion sin evaluacion previa conlleva riesgo.
- Dependencia de hardware y software muy especificos: requiere GPU AMD RDNA4, ROCm, una build de radiance con el plugin `laguna` (fuera del arbol principal) y kernels `libr4d`. No es portable a CUDA sin trabajo adicional.
- Requisitos de infraestructura: necesita NVMe rapido y ~63 GiB de RAM de host fijada; el rendimiento de prefill esta limitado por PCIe.
- La ventana de contexto efectiva en la configuracion de ejemplo es de 16 384 tokens, muy inferior a los 1 048 576 entrenados; ampliarla exige mas VRAM y ajuste de tiering.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia OpenMDW-1.1: es una licencia "other" con terminos propios; conviene revisar `LICENSE.md` del modelo base antes de uso comercial.
- La cuantizacion afecta solo a los expertos enrutados; el tronco en bf16 eleva el peso total del contenedor respecto a una cuantizacion completa.
- El tokenizer del contenedor proviene de una reescritura local del `tokenizer.json` del checkpoint (difiere solo en el lookahead de salto de linea).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h4bbo/Laguna-S-2.1-iq4r-v4
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Drafter DFlash: https://huggingface.co/poolside/Laguna-S-2.1-DFlash
- Licencia: https://huggingface.co/poolside/Laguna-S-2.1/blob/main/LICENSE.md
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
