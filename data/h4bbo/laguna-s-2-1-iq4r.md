# h4bbo/Laguna-S-2.1-iq4r

## Resumen

Laguna-S-2.1-iq4r es una cuantizacion en 4 bits del modelo Laguna S 2.1 de Poolside, un Mixture-of-Experts (MoE) de 118.000 millones de parametros totales y aproximadamente 8.000 millones activados por token. El checkpoint original se distribuye en bf16 con 235 GB, y esta version lo reduce a un unico contenedor `.rad` de 64,23 GiB destinado al motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. La publica el usuario h4bbo bajo licencia OpenMDW-1.1, la misma del modelo base.

La relevancia de esta ficha esta en el enfoque de cuantizacion: solo se cuantizan los expertos enrutados (el 96,6 % de los parametros) mediante codigos trellis de 4 bits calculados con GPTQ en orden de activacion, tras una rotacion de Walsh-Hadamard de 128 puntos. El resto del modelo (atencion, experto compartido, router, normas, embeddings y lm_head) permanece en bf16 sin tocar. Ademas, el contenedor integra el drafter DFlash de Poolside para decodificacion especulativa con 7 tokens por bloque.

El modelo esta pensado para despliegues en hardware AMD de consumo profesional (probado en 2x Radeon AI PRO R9700, gfx1201) con tiering de expertos entre VRAM, memoria del host fijada y disco NVMe. No es un checkpoint portable a otros motores: requiere una build de radiance con el plugin de arquitectura `laguna@0.1.0` y los kernels `libr4d` para RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (48 capas: 12 de atencion global y 36 de ventana deslizante; 256 expertos enrutados con top-10 mas un experto compartido) |
| Parametros totales | 118.000 millones (modelo base) |
| Parametros activos | Aproximadamente 8.000 millones por token |
| Longitud de contexto | 1.048.576 tokens entrenados; la configuracion de ejemplo limita a 16.384 |
| Tipos de cuantizacion | 4 bits en expertos enrutados (trellis tcq=16, tcq_code=mad, ~4,13 bits por peso); bf16 en el trunk; cache KV int8 (i8); activaciones int8 rotadas (w8a8_fwht128) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Contenedor `.rad` (radiance); 64,23 GiB, 24.764 tensores (54,58 GiB de expertos trellis + 9,55 GiB en bf16) |
| Vocabulario | 100.352 tokens |
| Drafter especulativo | DFlash de Poolside, 6 capas de atencion deslizante (ventana 512, bloque 16), bf16, 7 tokens especulativos por bloque |

## Arquitectura y entrenamiento

El modelo base Laguna S 2.1 es un MoE con 48 capas que combina 12 capas de atencion global con 36 capas de atencion de ventana deslizante, 256 expertos enrutados con top-10 por token y un experto compartido. Esta cuantizacion no reentrena el modelo: aplica GPTQ sobre las proyecciones `ffn_gate_up_exps` y `ffn_down_exps` de las 47 capas con expertos (24.064 pesos), usando matrices de Gram de calibracion capturadas por radiance ejecutando el checkpoint en bf16 sobre un corpus de 72 documentos y 171.615 tokens. Los expertos enrutados menos de 4.096 veces en el corpus se ajustan contra la Gram de su capa en lugar de la propia.

La innovacion tecnica principal es el esquema trellis: cada peso de experto se almacena como codigos u4 con 2^16 estados cuyos valores se computan mediante un hash MAD en tiempo de servicio, sin leer tabla de codebook. Previamente se aplica una rotacion Walsh-Hadamard de 128 puntos y se usa una escala f32 por fila y por cada 128 columnas. Las activaciones se rotan a int8 (`w8a8_fwht128`). El drafter DFlash se fusiona en el mismo contenedor en bf16 y comparte embedding y lm_head con el modelo objetivo, capturando las capas 1, 10, 19, 29, 38 y 47. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens ni las etapas de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento intercalado: el servidor preserva las etiquetas think entre turnos de conversacion.
- Soporte de tool calling y function calling a traves de la API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Decodificacion especulativa con el drafter DFlash (7 tokens por bloque), con lookup de prompt como respaldo cuando el drafter declina una secuencia.
- Ventana de contexto de hasta 1.048.576 tokens en entrenamiento, con cache KV int8 escalada por token y cabeza.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el pipeline declarado es exclusivamente text-generation.
- Despliegue con tiering de expertos: mantiene los expertos mas calientes en VRAM y pagina el resto por memoria del host fijada y disco.

## Casos de uso

- Analisis de documentos extensos: con contexto de hasta 1.048.576 tokens (aunque la config de ejemplo lo limita a 16.384), el modelo puede procesar contratos, informes o bases de codigo completas en una sola pasada sin fragmentacion.
- Asistente de codigo en produccion: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en pipelines de CI/CD o IDE mediante un endpoint local, manteniendo los datos en infraestructura propia.
- Razonamiento multi-paso con modo thinking: tareas de planificacion, depuracion o resolucion de problemas donde el modelo alterna razonamiento explicito y respuesta final, conservando las etiquetas think entre turnos.
- Despliegue en infraestructura AMD: equipos con GPUs RDNA4 (por ejemplo 2x Radeon AI PRO R9700) que necesitan servir un MoE de 118B sin recurrir a hardware NVIDIA, usando el tiering de expertos para ajustar el coste de VRAM.
- Servicio de chat multi-turno con contexto largo: la cache KV int8 y el limite configurable de secuencias (max-num-seqs: 2 en la config de ejemplo) permiten atender conversaciones con historial extenso en un servidor local.
- Investigacion en cuantizacion: el contenedor sirve como referencia reproducible del esquema trellis con GPTQ en orden de activacion y rotacion Hadamard, util para estudiar el impacto de la cuantizacion selectiva de expertos en calidad y velocidad.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash integrado reduce la latencia de decodificacion en flujos de agente con muchas llamadas cortas, y puede desactivarse con `num-speculative-tokens: 0` para comparar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de tamano y compresion: contenedor de 64,23 GiB frente a los 235 GB del checkpoint bf16 (aproximadamente el 29 %), y ~4,13 bits por peso en los expertos enrutados. No se proporcionan cifras de perplejidad, MMLU, HumanEval ni latencia o throughput medidos.

## Requisitos de hardware

- VRAM: el contenedor de 64,23 GiB no cabe entero en dos tarjetas de 32 GB; la configuracion probada usa tiering con unos 63.000 MiB de pool en host y tier en disco.
- GPU probadas: 2x Radeon AI PRO R9700 (gfx1201, RDNA4) con ROCm.
- GPUs NVIDIA: no soportadas por esta build; requiere los kernels `libr4d` de RDNA4.
- Almacenamiento: el contenedor debe residir en un NVMe rapido, ya que el tier de disco participa en el servicio.
- Memoria del host: suficiente para el pool fijado (~62 GiB en la configuracion de ejemplo).
- Software: build de radiance con el plugin `laguna@0.1.0` y `w8a8_fwht128` (arbol laguna-plugin, no incluido en el arbol principal de radiance).
- Opciones de despliegue: servidor radiance con API OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card advierte que los pasos de prefill estan limitados por el enlace PCIe al transmitir expertos paginados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Laguna-S-2.1-iq4r (esta ficha) | 118B totales / ~8B activos | 1.048.576 entrenados | `.rad` 4 bits (radiance) | OpenMDW-1.1 | AMD RDNA4 |
| poolside/Laguna-S-2.1 (base) | 118B totales / ~8B activos | 1.048.576 | bf16 (235 GB) | OpenMDW-1.1 | Multi-GPU generico |
| poolside/Laguna-S-2.1-DFlash | Drafter de 6 capas | No disponible | bf16 | OpenMDW-1.1 | Multi-GPU generico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es el tamano (64,23 GiB frente a 235 GB) y el motor de inferencia objetivo.

## Limitaciones y advertencias

- Dependencia estricta de un motor y hardware concretos: solo funciona con radiance y kernels RDNA4; no es portable a vLLM, llama.cpp ni GPUs NVIDIA.
- El plugin `laguna@0.1.0` no esta en el arbol principal de radiance, lo que anade friccion de instalacion y riesgo de incompatibilidad con futuras versiones.
- El tiering de expertos implica que el rendimiento depende de la velocidad de PCIe y del NVMe; el prefill puede ser notablemente mas lento que en un despliegue con todos los pesos en VRAM.
- La cuantizacion selectiva puede degradar la calidad frente al bf16 original; no se publican evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado ni documentado en la model card.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- La licencia OpenMDW-1.1 se hereda del modelo base y del drafter; conviene revisar el archivo LICENSE.md del repositorio de Poolside antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria documentada.
- Las etiquetas de razonamiento think se preservan entre turnos; los clientes deben gestionarlas correctamente para no filtrarlas al usuario final.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/h4bbo/Laguna-S-2.1-iq4r
- Modelo base: https://huggingface.co/poolside/Laguna-S-2.1
- Drafter DFlash: https://huggingface.co/poolside/Laguna-S-2.1-DFlash
- Licencia OpenMDW-1.1: https://huggingface.co/poolside/Laguna-S-2.1/blob/main/LICENSE.md
- Motor de inferencia radiance: https://codeberg.org/StillDeadcode/radiance
